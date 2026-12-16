# decisionmodels/REAX-1.4

## Resumen

REAX 1.4 es un modelo de decisión publicado por decisionmodels, un laboratorio descentralizado que opera en la subred 92 de Bittensor, donde distintos mineros entrenan modelos de decisión en competición abierta. El modelo no es un generador de texto al uso: recibe un estado y un conjunto de preguntas tipadas (por ejemplo, elección entre opciones con criterios), y devuelve una distribución de probabilidad sobre cada opción mediante una interfaz compatible con Jev.

Técnicamente es un ensamblado de tres modelos de decisión independientes que se ejecutan conjuntamente en una única GPU. La Parte U es utopia-lab/utopia-r2-v1 (linaje Gemma 4, 31B, cargada en FP8), la Parte K es MachinePulseAI/karpo-decision-31B en cuantización NVFP4 y la Parte D es vllm-sr/d3-ultra (27B, linaje Qwen, cargada en FP8). La respuesta final es la media aritmética con pesos iguales (1/3 cada una) de las probabilidades de las tres partes.

Su relevancia radica en que demuestra una estrategia de agregación heterogénea: al combinar modelos de bases distintas (Gemma frente a Qwen) que cometen errores distintos, el ensamblado obtiene una ganancia medible sobre cada componente individual. El repositorio ocupa 135,2 GB e incluye copias byte a byte de las tres partes y el motor de inferencia REAX Engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de tres modelos de decisión basados en transformers (Parte U: Gemma 4 31B; Parte K: Gemma-4-31B; Parte D: Qwen 27B) |
| Parametros totales | No disponible de forma agregada; componentes de 31B (U), 31B (K) y 27B (D) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en las partes U y K; las peticiones más largas se resuelven solo con la parte D (cobertura parcial) |
| Tipos de cuantizacion | FP8 block-128 (partes U y D), NVFP4 (parte K) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

REAX 1.4 no entrena un modelo desde cero, sino que ensambla tres modelos de decisión ya entrenados por mineros de la competición REAX Generalist en la subred 92 de Bittensor. Cada parte es un transformer afinado para tareas de decisión: produce una probabilidad por cada opción tipada de cada petición. La Parte U proviene de utopia-lab/utopia-r2-v1, una entrada de la Ronda 2 de la competición, con linaje karpo-decision-31B / Gemma 4. La Parte K es MachinePulseAI/karpo-decision-31B (Gemma-4-31B) en la cuantización NVFP4 de machinez. La Parte D es vllm-sr/d3-ultra, un modelo de 27B de linaje Qwen que aporta diversidad de base y, según el autor, es la principal fuente de ganancia del promedio.

La innovación técnica destacable es la agregación por media de probabilidades con pesos iguales entre modelos de familias distintas, ejecutada en una sola GPU mediante el REAX Engine (modo reax14, licencia MIT, con kernels de la familia karpo bajo Apache 2.0). El motor envía cada petición a las tres partes, promedia sus probabilidades por opción y devuelve todas las opciones suministradas. El autor no documenta detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en las partes.

## Capacidades

- Modelo de decisión: devuelve probabilidades sobre opciones tipadas (por ejemplo, preguntas de tipo "choice" con criterios) en lugar de texto libre.
- Interfaz compatible con Jev: la API de petición y respuesta sigue el formato Jev (solo interfaz, sin implicar respaldo ni salidas idénticas).
- Cobertura de áreas declarada por el autor: conocimiento (65,9), lenguaje (77,2), recuperación (77,7), herramientas (89,1) y artes (68,0) según el Decision Index 0.3.
- Gestión de peticiones largas: las peticiones de más de 32.768 tokens se responden solo con la parte D, marcando cobertura parcial en la procedencia.
- Sin rechazos: el autor indica que no se rechaza ninguna petición.
- Servidor HTTP local: endpoints GET /healthz y POST /v1/systemone en 127.0.0.1:8080.
- Modo de puntuación offline mediante el Decision Index kit, con ejecución en contenedor aislado (--network none, --read-only).
- Multilingüe: no disponible; solo inglés declarado.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un estado textual (por ejemplo, "una parcela llegó tarde") y una pregunta de elección entre equipos con criterios, el modelo devuelve probabilidades por equipo para asignar el ticket al área adecuada.
- Clasificación de riesgo con incertidumbre calibrada: en lugar de una etiqueta dura, el modelo entrega una distribución de probabilidad sobre opciones tipadas, útil para umbrales de confianza en procesos de compliance o triaje.
- Enrutamiento de consultas en pipelines de recuperación: con un área de "retrieval" puntuada en 77,7, el modelo puede decidir qué fuente o índice consultar antes de recuperar documentos.
- Selección de herramientas en agentes: el área de "tools" obtiene 89,1, por lo que el modelo es adecuado para elegir entre herramientas disponibles en un flujo de agente antes de ejecutar la acción.
- Evaluación automática de decisiones en competiciones o simulaciones: la interfaz de probabilidades permite puntuar políticas de decisión en suites de evaluación como el Decision Index 0.3.
- Procesamiento de peticiones muy largas: las peticiones de hasta más de 32.768 tokens se atienden con la parte D, con cobertura parcial declarada, útil en documentos extensos donde se requiere una decisión puntuada.
- Servicio local de baja latencia: con una mediana de 133 ms en el muestreo secuencial del autor, puede desplegarse como microservicio interno de decisión en una única GPU.

## Benchmarks y rendimiento

Los datos siguientes son mediciones propias del autor, internas y no puntuaciones oficiales de leaderboard.

| Medida | Resultado | Base |
|---|---|---|
| Decision Index 0.3 público, suite completa, índice nativo | 75,63 (bruto 81,33) | Ejecución extremo a extremo del motor y configuración liberados con el kit y scorer oficiales, 26 nov 2026; 140.178 peticiones puntuables respondidas (complete: true), 0 faltantes, 0 rechazadas |
| Habilidad por área: conocimiento / lenguaje / recuperación / herramientas / artes | 65,9 / 77,2 / 77,7 / 89,1 / 68,0 | Misma ejecución |
| Latencia mediana / media / p80 | 133 / 723 / 414 ms | Motor y configuración liberados, muestra uniforme de 1.000 llamadas de la suite pública, una RTX PRO 6000, una petición a la vez, 1.000 respondidas (p95 1.070 ms) |

La petición más larga de la ejecución pública completa tardó 294,69 s. El resumen de latencia procede de la muestra secuencial separada. El autor indica que la comparativa con las partes individuales sobre la suite pública completa es una medición propia y no puntuaciones oficiales, pero el texto disponible no incluye los valores numéricos de esa comparativa.

## Requisitos de hardware

- VRAM estimada: pico de memoria asignada de aproximadamente 84 GiB con las tres partes cargadas simultáneamente (U y D en FP8 block-128, K en NVFP4).
- GPU recomendada: una NVIDIA RTX PRO 6000 Blackwell de 96 GB con driver con CUDA 13 / SM120. El autor indica explícitamente que el modelo está pensado para una sola GPU de ese tipo.
- GPU de consumo: no disponible; el requisito de 84 GiB de pico excede la VRAM de las GPU de consumo habituales.
- Otros requisitos: Linux, Docker con NVIDIA Container Toolkit, al menos 300 GB de disco libre y 64 GiB de RAM (128 GiB recomendados durante la carga de pesos).
- Opciones de despliegue: REAX Engine en modo reax14 (imagen Docker propia, tag reax14-release-20261126, commit 2cccfee650459a3f49fdf33cef1080ac12ac55f6); servidor HTTP local con /healthz y /v1/systemone; ejecución offline con el Decision Index kit. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 133 ms, media de 723 ms, p80 de 414 ms y p95 de 1.070 ms en una muestra secuencial de 1.000 llamadas con una petición a la vez. El autor recomienda un timeout de cliente de al menos 1.800 s para peticiones muy largas. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX 1.4 (ensamblado) | 31B + 31B + 27B | 32.768 (U y K); D para peticiones más largas | Decision Index 0.3: 75,63 nativo (81,33 bruto) | Apache 2.0 | Hugging Face, 135,2 GB |
| utopia-lab/utopia-r2-v1 (Parte U) | 31B | 32.768 | No disponible en la información proporcionada | No disponible | Hugging Face |
| MachinePulseAI/karpo-decision-31B (Parte K) | 31B | 32.768 | No disponible en la información proporcionada | No disponible | Hugging Face (también en NVFP4) |
| vllm-sr/d3-ultra (Parte D) | 27B | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |

El autor afirma que el ensamblado supera a cada parte individual en la suite pública completa, pero los valores numéricos de esa comparación no aparecen en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgo.
- Riesgo de alucinación: el modelo no genera texto libre, sino probabilidades sobre opciones suministradas; el riesgo se traslada a la calibración de esas probabilidades, que no está documentada.
- Limitaciones de contexto: las partes U y K tienen un límite de 32.768 tokens; las peticiones más largas se responden solo con la parte D y se marcan con cobertura parcial (403 de 140.620 peticiones en la suite pública).
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Licencia: Apache 2.0 para el modelo, pero las partes incorporan modelos base de terceros con sus propias licencias y avisos, recogidos en ATTRIBUTION.md, NOTICE y la carpeta licenses/; conviene revisarlos antes de uso comercial.
- Caveat de producción: el modelo requiere hardware muy específico (RTX PRO 6000 Blackwell de 96 GB, CUDA 13 / SM120) y el motor de inferencia es propio del proyecto; no hay soporte documentado para servidores de inferencia estándar.
- La compatibilidad con Jev describe solo la interfaz de petición y respuesta, no implica respaldo ni salidas idénticas.
- Las métricas de rendimiento son mediciones internas del autor, no puntuaciones oficiales de leaderboard.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/REAX-1.4
- Resultados del Decision Index: https://huggingface.co/datasets/decisionmodels/REAX-1.4-decision-index/tree/main/runs/reax14-public-0.3-20261126
- Parte U: https://huggingface.co/utopia-lab/utopia-r2-v1
- Parte K: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Parte K en NVFP4: https://huggingface.co/machinez/karpo-decision-31B-NVFP4
- Parte D: https://huggingface.co/vllm-sr/d3-ultra
- REAX Engine: https://github.com/reaxlabs/reax-engine
- Kernels karpo-decision: https://github.com/machinepulse-ai/karpo-decision
