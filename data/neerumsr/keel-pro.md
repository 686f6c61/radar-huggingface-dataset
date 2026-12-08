# neerumsr/keel-pro

## Resumen

Keel-Pro es un adaptador LoRA de tipo decision model publicado por el usuario neerumsr sobre el modelo base Qwen/Qwen3.5-27B. Su función no es la generación libre de texto, sino la clasificación estructurada: recibe un `state` (por ejemplo, el texto de un ticket de soporte) y una o varias preguntas tipadas (`choice`, `score` o `noul`, equivalente a sí/no) y devuelve una distribución de probabilidad sobre las opciones disponibles. Se integra en el ecosistema Keel como el pin opcional `decider-pro-1.0.0`, servido mediante un sidecar local, mientras que Keel-Lite (modelo ONNX para CPU) permanece como opción por defecto.

El modelo se distribuye como adaptador PEFT en safetensors (repo de 0,9 GB) y se apoya en los pesos completos de Qwen3.5-27B, que deben descargarse por separado. Está pensado para tareas de enrutamiento, evaluación automática (llm-as-judge) y toma de decisiones dentro de pipelines de agentes, donde se necesita una salida probabilística calibrada en lugar de texto libre.

Su relevancia actual radica en que ofrece pesos abiertos con licencia Apache-2.0 y ejecución en GPU propia, con una latencia mediana declarada de 245 ms por petición en una RTX 5090. El autor reporta un índice público de 62,73 sobre la suite completa del Decision Index 0.3 (139.677 peticiones), aunque advierte explícitamente de que el modelo aún no ha sido evaluado en la puntuación Full privada del board oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-27B |
| Parametros totales | No disponible (el adaptador pesa 0,9 GB; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Carga en 4 bits (`--load-4bit`); build GGUF con Q4_K_M de 16,8 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

Keel-Pro no es un modelo completo, sino un adaptador LoRA/QLoRA entrenado sobre Qwen/Qwen3.5-27B, un transformer denso de 27.000 millones de parámetros. El adaptador se sirve mediante un sidecar loopback (`serve/keel_pro_server.py`) que expone el modelo como servicio de decisión tipada: para cada pregunta devuelve la opción elegida, un nivel de confianza y el vector de probabilidades sobre las alternativas.

El entrenamiento utilizó los splits de entrenamiento de conjuntos de datos públicos que hay detrás de 24 de los 37 benchmarks del Decision Index, en el formato de prompt propio de DI, sin emplear nunca las filas de evaluación de DI. El autor reconoce que este solapamiento con datos públicos puede inflar el resultado del índice público respecto a la puntuación privada Full. Se compararon tres candidatos (it7, it8 y soup78) sobre la muestra `dev`, y la muestra `report` se puntuó una sola vez, únicamente para soup78. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación de decisiones tipadas: preguntas de tipo `choice` (elección entre criterios), `score` (puntuación) y `noul` (sí/no), con salida probabilística.
- Enrutamiento de peticiones: asignación de tickets o consultas a equipos o categorías según criterios definidos en la propia pregunta.
- Evaluación automática (llm-as-judge): puntuación de respuestas o estados mediante preguntas de score y sí/no.
- Integración en pipelines de agentes: el modelo actúa como componente de decisión dentro de flujos multi-paso gestionados por Keel.
- Salida calibrada: devuelve `choice`, `confidence` y `probabilities`, lo que permite umbrales y derivación a revisión humana.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de generación libre, código, matemáticas, visión ni audio; el pipeline declarado es text-classification.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket como `state`, se formula una pregunta `choice` con criterios como facturación, técnico o cuenta, y el modelo devuelve la probabilidad de cada equipo. Encaja porque la salida probabilística permite fijar umbrales de confianza y derivar los casos dudosos a un humano.
- Triaje de incidencias en producción: clasificación automática de alertas o mensajes de error en categorías de severidad mediante preguntas `score` o `noul`, integrándose en el sidecar local que Keel consulta por HTTP.
- Evaluación automática de respuestas de otros LLM: uso como juez que responde preguntas de sí/no o de puntuación sobre la calidad de una salida, con la ventaja de que las probabilidades permiten agregar varias evaluaciones.
- Moderación y filtrado por criterios: preguntas `noul` sobre un estado para decidir si un contenido cumple una política concreta, con la confianza como señal para escalar casos límite.
- Decisión dentro de agentes multi-paso: el modelo actúa como componente de selección de siguiente acción o herramienta dentro de un flujo orquestado por Keel, sustituyendo al decider por defecto cuando se necesita mayor precisión.
- Despliegue en infraestructura propia con requisitos de privacidad: al ejecutarse en GPU local mediante el sidecar y pesos abiertos, permite procesar estados sensibles sin enviarlos a APIs externas.
- Experimentación e investigación en modelos de decisión: al publicarse todas las respuestas de la ejecución de 62,73 en un dataset re-puntuable, sirve como base reproducible para comparar metodologías de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el Decision Index público 0.3:

| Modelo | Muestra | Indice publico | IC 95% | Latencia mediana |
|---|---|---:|---|---:|
| Keel-Pro (soup78), motor rapido | suite publica completa (139.677 peticiones) | 62,73 | — (suite completa) | 245 ms (p80 438, media 528) |
| Keel-Pro (finalista, soup78) | report | 61,96 | 58,98–64,42 | 329 ms |
| Keel-Pro (soup78), motor rapido | report | 61,66 | 58,83–64,28 | 316 ms (media 844, p80 847) |
| Keel-Pro (finalista, soup78) | dev | 62,06 | 56,63–64,13 | 321 ms |
| Keel-Pro it7 (ejecucion unica) | dev | 60,32 | 55,09–62,68 | 319 ms |
| Jev 1.14 | suite completa | 60,70 | — | — (indice publico del board DI; Full 60,24) |
| Mejores entradas del board DI 0.4.1 | suite completa | 73–75 | — | board DI, 2026-11-21 (p. ej. karpo-decision-31B 75,05; GLiDE 27B 72,49) |
| Keel-Lite (`decider-3.0.0`) por HTTP | dev | 5,27 | 4,68–8,11 | 19 ms |
| Qwen3.5-9B sin ajuste (prompt del kit) | dev | 10,13 | 7,80–13,75 | 125 ms |

Puntuaciones por área en la ejecución pública completa: knowledge 0,476; language 0,642; retrieval 0,639; tools 0,841; arts 0,565. HLE está restringido y se contabiliza como 0, lo que rebaja la puntuación en torno a 1,2 puntos. El autor sitúa el resultado público de 62,73 en torno al puesto 99 de 346 del board, y aclara que 61,96 está al nivel de Jev 1.14 (60,70), no por encima, ya que ese valor cae dentro del intervalo de confianza. Las latencias se midieron en una RTX 5090 de 32 GB, no en la RTX PRO 6000 del board. No hay puntuación Full privada porque el modelo no se ha enviado al board.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 27B; con carga en 4 bits (`--load-4bit`) se sitúa aproximadamente en el rango de 16-18 GB, aunque la cifra exacta no está publicada. En precisión completa requeriría del orden de 54 GB o más.
- GPU recomendadas: el autor reporta mediciones en una RTX 5090 de 32 GB; el board de referencia usa RTX PRO 6000. Para el despliegue en 4 bits son adecuadas GPUs consumer de gama alta con 24 GB o más, como la RTX 4090 o la RTX 5090.
- Cabe en GPU consumer: sí, con cuantización de 4 bits y 24 GB o más de VRAM.
- Opciones de despliegue: sidecar propio `serve/keel_pro_server.py` con PEFT; build GGUF para llama.cpp (Q4_K_M de 16,8 GB); recetas de Docker, Compose y Kubernetes en la guía de despliegue del repositorio.
- Latencia y throughput: mediana de 245 ms por petición, p80 de 438 ms y media de 528 ms en la ejecución completa sobre RTX 5090. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice publico DI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keel-Pro | 27B (base) + LoRA | No disponible | 62,73 (suite completa, autodeclarado) | Apache-2.0 | Pesos abiertos en HF |
| Jev 1.14 | No disponible | No disponible | 60,70 (Full 60,24) | No disponible | En el board DI |
| karpo-decision-31B | 31B | No disponible | 75,05 | No disponible | En el board DI |
| GLiDE 27B | 27B | No disponible | 72,49 | No disponible | En el board DI |
| Keel-Lite (`decider-3.0.0`) | No disponible (ONNX CPU) | No disponible | 5,27 (muestra dev) | No disponible | Integrado en Keel |

Microsoft-Decision-1 no figura en el Decision Index, por lo que el autor indica que no existe una cifra comparable.

## Limitaciones y advertencias

- El resultado de 62,73 es autodeclarado y no verificado; el modelo no tiene puntuación Full privada en el board oficial.
- El entrenamiento usó splits de entrenamiento de datasets públicos vinculados a 24 de los 37 benchmarks de DI, en el formato de prompt de DI; cabe esperar que la puntuación privada sea inferior a la pública.
- El índice público de 62,73 quedaría en torno al puesto 99 de 346, muy por detrás de las mejores entradas de 27-31B (73-75).
- HLE está restringido y se contabiliza como 0, de modo que la cifra es un límite inferior.
- Solo soporta inglés, lo que limita su uso en entornos en castellano sin trabajo adicional.
- No es un modelo generativo: no debe emplearse para producir texto libre, código o razonamiento abierto.
- Riesgo de alucinación y sesgo: no se documentan análisis específicos en la información disponible; al ser un fine-tune de Qwen3.5-27B, hereda los sesgos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3.5-27B.
- El despliegue requiere descargar por separado los pesos del modelo base (27B) además del adaptador.
- La integración depende del ecosistema Keel y de su sidecar; no es un modelo autónomo listo para usar con vLLM o TGI de forma estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neerumsr/keel-pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Build GGUF: https://huggingface.co/neerumsr/keel-pro-GGUF
- Dataset de resultados re-puntuables: https://huggingface.co/datasets/neerumsr/keel-pro-di-results
- Repositorio Keel: https://github.com/sivamatic/Keel
- Resultados del Decision Index: https://github.com/sivamatic/Keel/blob/main/artifacts/parity/pro/di-results.md
- Guía de servicio del sidecar: https://github.com/sivamatic/Keel/blob/main/artifacts/parity/pro/SERVE.md
- Guía de despliegue: https://github.com/sivamatic/Keel/blob/main/docs/deployment.md
- Dataset Decision Index: https://huggingface.co/datasets/apolinario/decision-index
