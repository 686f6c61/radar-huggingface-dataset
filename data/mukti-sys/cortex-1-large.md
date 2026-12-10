# mukti-sys/cortex-1-large

## Resumen

Cortex-1 Large es un modelo encoder de 421 millones de parámetros desarrollado por mukti-sys, especializado en la toma rápida de decisiones y la clasificación de opciones técnicas para agentes de código autónomos. Se construye como un ajuste fino de answerdotai/ModernBERT-large y sustituye la generación autoregresiva por una única pasada forward que evalúa entre 2 y 5 candidatos y devuelve una puntuación calibrada de idoneidad o riesgo. Su propuesta es actuar como un "córtex prefrontal" de sistema 1: un componente ligero que decide en milisegundos si una acción propuesta por un agente (un comando de shell, un cambio de arquitectura, un diff de código) es segura o debe bloquearse.

El modelo no genera texto ni código. Es un clasificador que emplea pooling dinámico sobre un token marcador (`[MASK]`) para agregar la representación de cada opción candidata, lo que permite comparar un número variable de alternativas sin reentrenar la cabeza. La arquitectura combina el backbone ModernBERT-large (28 capas, dimensión oculta 1024) con una cabeza de dos capas `TransformerEncoder` y un mecanismo de recogida de posiciones (`torch.gather`) que selecciona las activaciones de los marcadores.

Es relevante porque ataca un cuello de botella concreto de los pipelines agénticos: la latencia y el coste de las comprobaciones de seguridad intermedias. Frente a invocar un LLM generativo en cada paso, Cortex-1 Large reporta inferencias de aproximadamente 32,8 ms en una GPU de portátil RTX 5050 y una especificidad del 100 % en paradas de seguridad sobre su conjunto de validación de PRs de mantenedores. Su licencia Apache 2.0 y su tamaño lo hacen desplegable en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-large) con cabeza de clasificación de 2 capas y pooling dinámico de token marcador |
| Parámetros totales | 421.293.830 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; entrenamiento en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es ModernBERT-large: 28 capas, dimensión oculta de 1024 y 421 millones de parámetros, con atención de tipo SDPA. Sobre él se añade una cabeza compuesta por dos capas de `TransformerEncoder` y un mecanismo de pooling dinámico que, mediante `torch.gather`, extrae las representaciones de los tokens marcadores insertados en la secuencia de entrada. Esto permite construir una secuencia con un contexto y un bloque de pregunta que contiene entre 2 y 5 opciones etiquetadas, y obtener una distribución de probabilidad sobre ellas en una sola pasada no autoregresiva.

El entrenamiento se realizó en precisión mixta bfloat16 con el optimizador AdamW de 8 bits y gradient checkpointing, sobre una GPU RTX 5050 de portátil con 8 GB GDDR7. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque las evaluaciones se realizaron sobre particiones held-out de SWE-bench de Princeton, issues de PyTorch, CVEs de CyberNative y decisiones tipadas de LocalLLaMA. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre tareas de clasificación y ranking de decisiones. La innovación técnica principal es la combinación de no autoregresividad con ranking de opciones de cardinalidad variable mediante marcadores dinámicos.

## Capacidades

- Clasificación y ranking de opciones técnicas: compara entre 2 y 5 candidatos arbitrarios y devuelve puntuaciones calibradas de idoneidad.
- Gating de seguridad para agentes: evalúa comandos de shell, cambios de configuración y diffs de código para decidir si se aprueban o se bloquean.
- Triaje de incidencias de runtime de IA/ML: reporta un 99,4 % de acierto en su conjunto de evaluación sobre 165 decisiones.
- Triaje de vulnerabilidades CWE: reporta un 95,2 % de acierto sobre 315 decisiones de seguridad.
- Selección de arquitectura y estrategia: evalúa alternativas de caching, diseño de API o enfoques de migración.
- Puntuación de riesgo de diffs de código y PRs: soporta flujos de autopilot gating en revisiones de mantenedores.
- Soporte de function calling como gate previo: puede integrarse antes de la ejecución de una herramienta para validar la llamada.
- Capacidad multilingüe: limitada al inglés según la model card.
- No dispone de modo thinking, visión ni audio; no genera texto conversacional.

## Casos de uso

- Gating de comandos de shell en agentes autónomos: antes de ejecutar una instrucción destructiva como `redis.flushall()` o un `DROP COLUMN`, el modelo puntúa el riesgo en una pasada y bloquea la acción. La model card reporta un 99,2 % y un 99,95 % de bloqueo en estos ejemplos, lo que lo hace adecuado como capa de seguridad de baja latencia.
- Revisión automática de pull requests: integrado en un pipeline de CI, evalúa cada diff propuesto y decide si requiere revisión humana. Su especificidad del 100 % en el conjunto de validación de 426 decisiones de PR reduce las aprobaciones peligrosas automáticas.
- Selección de arquitectura en asistentes de código: cuando un agente propone varias estrategias (caché en JWT, Redis con TTL o consulta directa a PostgreSQL), el modelo las ordena según criterios de idoneidad y devuelve la mejor opción con probabilidad calibrada.
- Triaje de vulnerabilidades en pipelines DevSecOps: clasifica hallazgos de seguridad por categoría CWE y prioriza los bloqueantes antes de fusionar código, con un 95,2 % de acierto reportado.
- Enrutado de decisiones en sistemas multiagente: actúa como árbitro rápido que decide qué herramienta o submódulo debe invocar un orquestador, sustituyendo llamadas costosas a un LLM generativo en los pasos de bajo nivel.
- Diagnóstico de errores de runtime en plataformas de ML: clasifica fallos de entrenamiento e inferencia (OOM, errores de forma, problemas de precisión) y sugiere la categoría de causa raíz con un 99,4 % de acierto en el conjunto evaluado.
- Validación de cambios de configuración sensibles: detecta modificaciones peligrosas como cambiar el algoritmo JWT a `none`, con un 99,95 % de bloqueo reportado.

## Benchmarks y rendimiento

Los datos proceden de evaluaciones realizadas por el autor sobre particiones held-out de datasets públicos. No se han verificado de forma independiente.

| Conjunto | Métrica | Cortex-1 Large | Referencia comparada |
|---|---|---|---|
| SWE-bench, PyTorch y CVE (690 decisiones) | Top-1 accuracy | 82,32 % (IC 95 %: 79,30-84,98) | Azar: 23,50 % |
| SWE-bench, PyTorch y CVE (690 decisiones) | Brier score | 0,2217 | no disponible |
| Triaje runtime IA/ML (165) | Accuracy | 99,4 % (164/165) | no disponible |
| Triaje CWE de ciberseguridad (315) | Accuracy | 95,2 % (300/315) | no disponible |
| Head-to-head vs TypeSafe Jev (444) | Top-1 accuracy | 79,73 % (IC 95 %: 75,74-83,21) | Jev 1.13.0: 45,50 % |
| Head-to-head vs TypeSafe Jev (444) | Brier score | 0,0974 | Jev 1.13.0: 0,3687 |
| PR autopilot gating (426) | Top-1 accuracy | 93,66 % (399/426) | no disponible |
| PR autopilot gating (426) | Sensibilidad / especificidad | 100 % / 100 % (71/71) | no disponible |
| LocalLLaMA typed-decisions (2.000) | Accuracy | 32,70 % | Convai laya: 76,75 % |
| PR autopilot vs Convai laya (426) | Accuracy | 69,25 %, 0 falsos positivos | Convai laya: 46,71 %, 16 falsos positivos |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,8 GB en fp16/bf16 para los 421 M de parámetros, más overhead de activaciones; cómodo en GPUs de 4 GB o superiores. En CPU es viable con latencias mayores.
- GPU recomendadas: RTX 5050 (hardware de referencia del autor), RTX 4090, A100, H100. Cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 5050 y superiores.
- Opciones de despliegue: Hugging Face Transformers con `AutoModel` y `attn_implementation="sdpa"`; el código de ejemplo depende del paquete `laya` para `DecisionModel` y `build_sequence`. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, dado que es un encoder de clasificación y no un modelo generativo.
- Latencia y throughput: aproximadamente 32,8 ms por decisión en una RTX 5050 de portátil; el autor lo describe como sub-35 ms. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Accuracy reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cortex-1 Large | 421 M | Encoder clasificador con ranking de opciones | no disponible | 82,32 % en set mixto; 93,66 % en PR gating | Apache 2.0 | Hugging Face |
| TypeSafe Jev 1.13.0 | no disponible | Motor de decisión vía API | no disponible | 45,50 % en head-to-head de 444 decisiones | no disponible | API en jevmodel.org |
| Convai laya (typed-decisions) | no disponible | Especialista en decisiones tipadas | no disponible | 76,75 % en LocalLLaMA typed-decisions; 46,71 % en PR gating | no disponible | no disponible |
| ModernBERT-large (base) | 421 M | Encoder de propósito general | no disponible | no aplica (modelo base) | Apache 2.0 | Hugging Face |

La comparación con Convai laya muestra un intercambio claro de especialización: Cortex-1 rinde peor en el benchmark de facturas y cancelaciones de vuelos (32,70 % frente a 76,75 %) porque fue deliberadamente entrenado para desaprender contabilidad, pero supera ampliamente al especialista en gating de comandos peligrosos y en revisión de PRs.

## Limitaciones y advertencias

- No es un LLM generativo: es un encoder clasificador y no escribe texto conversacional ni genera código de forma autoregresiva.
- Rendimiento limitado en condiciones de carrera distribuidas: la model card reporta un 49,5 % en identificación fina de causa raíz para race conditions multihilo en bases de código grandes (SWE-bench Verified).
- Especialización estrecha: su rendimiento en dominios fuera del software y la seguridad (por ejemplo, contabilidad o logística) es bajo por diseño.
- Solo inglés: no soporta otros idiomas según la model card.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traduce en falsos positivos o negativos en la clasificación, no en texto inventado; la calibración reportada (Brier 0,2217 en el set mixto) indica margen de error.
- Benchmarks no verificados de forma independiente: todas las cifras proceden de evaluaciones del autor sobre particiones held-out y logs publicados en GitHub.
- Dependencia de código externo: el ejemplo de uso requiere el paquete `laya`, no incluido en el repositorio de Hugging Face, lo que añade una dependencia de terceros para el despliegue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias del modelo base ModernBERT-large y de los datasets de evaluación.
- Advertencia de producción: la especificidad del 100 % se midió en un conjunto de 71 casos peligrosos; en producción conviene mantener una capa de validación adicional para acciones irreversibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mukti-sys/cortex-1-large
- Repositorio GitHub con scripts de reproducción y logs: https://github.com/mukti-sys/cortex-1-large
- Log de verificación head-to-head: https://github.com/mukti-sys/cortex-1-large/blob/main/evaluation/matched_jev_head_to_head.csv
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- API de TypeSafe Jev (referencia comparada): https://jevmodel.org/v1/systemone
- Dataset LocalLLaMA typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
