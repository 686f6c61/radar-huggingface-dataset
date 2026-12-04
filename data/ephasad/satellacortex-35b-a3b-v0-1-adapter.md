# EphAsad/SatellaCortex-35B-A3B-v0.1-Adapter

## Resumen

SatellaCortex-35B-A3B-v0.1-Adapter es un adaptador LoRA de tipo PEFT publicado por el usuario EphAsad sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de la familia Qwen4. El adaptador no es un modelo autónomo: requiere el checkpoint original de Qwen4 para la inferencia y modifica únicamente una fracción mínima de los pesos (21.166.080 parámetros entrenables, el 0,0378% del total).

El objetivo declarado del autor es explorar la integración de razonamiento matemático y lógico, tool calling nativo, autoverificación, fundamentación en evidencias (grounding), recuperación de errores y manejo de la incertidumbre. Para ello se entrenó con una mezcla de datos que combina razonamiento (25%), trayectorias de agentes y tool calling (25%), verificación y corrección de errores (20%), razonamiento con evidencias (15%), retención de instrucciones generales (10%) y abstención ante incertidumbre (5%).

Es relevante ahora porque demuestra una estrategia de adaptación selectiva: en lugar de ajustar todos los módulos, el autor restringe el adaptador a proyecciones de atención y expertos compartidos, dejando intactos los routers MoE, los expertos enrutados y el encoder de visión, y verificando la integridad de los routers mediante checksums SHA-256. El adaptador se publica bajo licencia Apache 2.0 y ocupa 0,1 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B, transformer MoE con Gated DeltaNet y atención dispersa |
| Parametros totales | No disponible (el adaptador contiene 21.166.080 parámetros entrenables; el modelo base es 35B-A3B) |
| Parametros activos | No disponible (el modelo base es MoE con 3B activos según su denominación) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento del adaptador); contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en BF16 sin cuantización del backbone) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE que según la model card incorpora componentes de Gated DeltaNet (proyecciones de estado), atención dispersa con indexadores, expertos compartidos y enrutados, HyperConnection y un encoder de visión. El adaptador LoRA tiene rango 16, alpha 32, dropout 0,0, sin adaptación de bias, y se aplica a 310 módulos (620 matrices): 150 proyecciones de Gated DeltaNet, 40 proyecciones de atención dispersa y 120 proyecciones de expertos compartidos. Quedan explícitamente excluidos los routers MoE, los expertos enrutados, las compuertas de expertos compartidos, los componentes HyperConnection, los indexadores de atención dispersa, los embeddings N-gram, el encoder de visión y la cabeza de modelado del lenguaje.

El entrenamiento se realizó con supervisión LoRA en precisión BF16 sobre una NVIDIA A100 de 80 GB, con optimizador AdamW, learning rate 5e-5, acumulación de gradiente 8 y 488 pasos de actualización seleccionados, consumiendo 671.424 tokens de entrada. Los datos provienen de OpenMathInstruct-2 (NVIDIA), UltraChat 200k (H4) y APIGen Function Calling, complementados con ejemplos procedimentales deterministas originales para verificación, grounding, incertidumbre y recuperación de fallos de herramientas. La pérdida de desarrollo bajó de 1,069618 (Qwen4 original) a 0,821164 (adaptador seleccionado), una reducción relativa del 23,23%, medida sobre un subconjunto fijo de 12 ejemplos en dominio. La distancia de variación total media del router fue de 0,090124, con pesos de router congelados y verificados por SHA-256.

## Capacidades

- Generación de texto y razonamiento matemático y lógico (objetivo del 25% de la mezcla de entrenamiento).
- Tool calling y function calling nativo, con formato de chat y tool-call original de Qwen4 preservado.
- Trayectorias agénticas multi-paso (objetivo del 25% de la mezcla).
- Autoverificación y corrección de errores, incluyendo soluciones incorrectas que deben corregirse y correctas que deben preservarse.
- Razonamiento fundamentado en evidencias (grounding) y manejo de evidencias contradictorias.
- Manejo de incertidumbre y abstención cuando la información no permite una respuesta definitiva.
- Recuperación ante fallos simulados de herramientas.
- Capacidades del modelo base heredadas (visión, multilingüismo) no documentadas en la información disponible.

## Casos de uso

- Asistentes de razonamiento matemático: el adaptador se entrenó con OpenMathInstruct-2 para resolver problemas paso a paso y verificar el resultado antes de responder, lo que encaja en tutores o correctores automáticos.
- Agentes con tool calling: al preservar el formato nativo de Qwen4 y entrenar con APIGen, puede integrarse en pipelines que invocan APIs externas y encadenan llamadas multi-paso.
- Verificación de respuestas en producción: el objetivo de autoverificación y corrección permite usarlo como segunda pasada que detecta y corrige errores en salidas de otro modelo.
- Razonamiento documental con grounding: útil en sistemas RAG donde debe citar evidencias y señalar contradicciones entre fuentes.
- Gestión de incertidumbre en atención al cliente: el entrenamiento en abstención permite respuestas del tipo "no dispongo de información suficiente" en lugar de alucinar.
- Recuperación de fallos en orquestación de herramientas: adecuado para agentes que deben reaccionar ante errores de API y reintentar o reformular la llamada.
- Evaluación experimental de adaptación selectiva: como referencia para investigadores que estudian LoRA restringido a subconjuntos de módulos en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de desarrollo sobre un subconjunto fijo de 12 ejemplos en dominio:

| Checkpoint | Pérdida de desarrollo |
|---|---|
| Qwen4 original | 1,069618 |
| Paso ~160 | 0,847391 |
| Paso ~325 | 0,827861 |
| Adaptador paso 488 (seleccionado) | 0,821164 |

Reducción relativa: 23,23%. El propio autor advierte que esta evaluación es para monitorización de entrenamiento y selección de checkpoint, no para benchmarking independiente de capacidades.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen4-35B-A3B completo; la VRAM depende del checkpoint base, no disponible en la información.
- Entrenamiento realizado en una NVIDIA A100 de 80 GB en BF16, lo que da una referencia del orden de magnitud de memoria necesaria para el modelo base en precisión completa.
- No se dispone de datos sobre si cabe en GPU de consumo (RTX 4090, etc.) ni sobre cuantizaciones GGUF/AWQ del modelo base.
- Opciones de despliegue: Transformers con PEFT (según el ejemplo de la model card, usando `PeftModel` y `Qwen4MoeForConditionalGeneration` con `trust_remote_code=True`). Soporte en vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el checkpoint Qwen/Qwen4-35B-A3B y una versión de Transformers compatible con Qwen4; sin él no puede ejecutarse.
- El ejemplo de uso de la model card recurre a `trust_remote_code=True`, lo que implica ejecutar código del repositorio base; debe revisarse antes de habilitarlo.
- La evaluación reportada se basa en 12 ejemplos en dominio y no constituye una validación independiente de capacidades; el autor lo indica explícitamente.
- Los objetivos de entrenamiento (verificación, grounding, incertidumbre) son objetivos de diseño, no mejoras de capacidad establecidas de forma independiente.
- El contexto de entrenamiento es de 4.096 tokens; no se documenta el contexto efectivo del modelo base ni su comportamiento más allá de esa ventana.
- Idiomas soportados no documentados; el multilingüismo heredado del modelo base no está verificado para el adaptador.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los datasets de entrenamiento deben consultarse en `dataset_manifest.json` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1-Adapter
- Modelo completo fusionado: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset APIGen Function Calling: https://huggingface.co/datasets/argilla/apigen-function-calling
