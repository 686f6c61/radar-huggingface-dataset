# EphAsad/SatellaCortex-35B-A3B-v0.1-Adapter

## Resumen

SatellaCortex-35B-A3B v0.1 es un adaptador LoRA de ajuste supervisado sobre el modelo base Qwen4-35B-A3B, desarrollado por el usuario EphAsad. No se trata de un modelo independiente, sino de un conjunto de pesos de adaptación de 21.166.080 parametros entrenables (el 0,0378% del total del modelo cargado) que modifica exclusivamente proyecciones de atencion y de expertos compartidos, preservando intactos los enrutadores MoE, los expertos enrutados y el codificador de vision.

El objetivo del adaptador es explorar la integracion de razonamiento matematico y logico, tool calling nativo, autoverificacion, fundamentacion en evidencias, recuperacion de errores y manejo de incertidumbre. Para ello se entreno con una mezcla de datos que combina OpenMathInstruct-2, UltraChat 200k y APIGen Function Calling, junto con ejemplos procedurales propios orientados a verificacion y abstención.

Es relevante ahora porque propone una via de bajo coste computacional (entrenamiento en una unica A100 80GB, 671.424 tokens de entrada consumidos) para dotar a un MoE de 35B de comportamientos agenticos y de autoverificacion sin alterar el backbone ni el enrutamiento. El autor advierte que los objetivos de entrenamiento son disenos declarados y no mejoras de capacidad establecidas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 21.166.080 parametros entrenables en el adaptador (0,0378% del modelo cargado) |
| Parametros activos | no disponible (corresponde al modelo base) |
| Longitud de contexto | 4.096 tokens (entrenamiento); la del modelo base no se especifica |
| Tipos de cuantizacion | no disponible (entrenamiento en BF16 sin cuantizacion del backbone) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos con proyecciones Gated DeltaNet, atencion dispersa, expertos compartidos y componentes HyperConnection. La adaptacion se restringe mediante una lista explicita de rutas completas de modulos a 310 modulos: 150 proyecciones Gated DeltaNet, 40 proyecciones de atencion dispersa y 120 proyecciones de expertos compartidos. Quedan excluidos los enrutadores MoE, los expertos enrutados, las puertas de expertos compartidos, los componentes HyperConnection, los indexadores de atencion dispersa, los embeddings N-gram, el codificador de vision y la cabeza de modelado del lenguaje. La integridad de los parametros del enrutador se verifico con sumas SHA-256 antes y despues del entrenamiento.

Los hiperparametros son rank 16, alpha 32, dropout 0,0, learning rate 5e-5, optimizador AdamW, acumulacion de gradiente 8, 488 actualizaciones del optimizador y 671.424 tokens de entrada consumidos, todo en BF16 sobre una NVIDIA A100 80GB. La mezcla objetivo de tokens fue: 25% razonamiento matematico y logico, 25% tool calling y trayectorias agenticas, 20% verificacion y correccion de errores, 15% razonamiento fundamentado en evidencias, 10% retencion de instrucciones generales y 5% incertidumbre y abstención. Se conservo el formato nativo de chat y de llamadas a herramientas del modelo original. La perdida de desarrollo paso de 1,069618 en Qwen4 original a 0,821164 en el adaptador seleccionado (reduccion relativa del 23,23%), medida sobre un subconjunto fijo de 12 ejemplos en dominio. La distancia de variacion total media del enrutador fue de 0,090124.

## Capacidades

- Generacion de texto y razonamiento matematico y logico, reforzado con OpenMathInstruct-2.
- Tool calling y function calling nativo, entrenado con APIGen Function Calling y trayectorias agenticas.
- Autoverificacion y correccion de errores, incluyendo soluciones incorrectas que deben corregirse y correctas que deben preservarse.
- Razonamiento fundamentado en evidencias, con ejemplos de evidencias contradictorias.
- Manejo de incertidumbre y abstención cuando la informacion no permite una respuesta definitiva.
- Recuperacion ante fallos simulados de herramientas.
- Capacidades multilingues: no disponibles.
- Capacidades de vision: el codificador de vision del modelo base queda excluido de la adaptacion, por lo que el adaptador no las modifica.
- Modo thinking: no se menciona en la informacion disponible.

## Casos de uso

- Asistentes de razonamiento matematico: el adaptador incorpora ejemplos de OpenMathInstruct-2 y objetivos de correccion, adecuado para tutoria o resolucion paso a paso con verificacion de resultados.
- Agentes con tool calling: integrable en pipelines donde el modelo debe decidir que herramienta invocar y formatear la llamada segun el esquema nativo de Qwen4.
- Verificacion de respuestas en produccion: el entrenamiento en correccion de errores permite usarlo como revisor de salidas generadas por otro modelo o por el mismo en un bucle de autoverificacion.
- Sistemas de respuesta con abstención: util en dominios regulados donde es preferible declinar antes que alucinar, gracias al 5% de tokens dedicados a incertidumbre.
- Recuperacion ante fallos de API: los ejemplos de fallos simulados de herramientas lo hacen adecuado para orquestadores que deben reintentar o reformular llamadas.
- Razonamiento sobre documentacion contradictoria: el 15% de tokens de fundamentacion en evidencias lo orienta a tareas de sintesis con fuentes divergentes.
- Experimentacion en investigacion: al ser un adaptador de bajo rango sobre un MoE, sirve para estudiar el efecto de adaptar solo proyecciones de atencion y expertos compartidos sin tocar el enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida de desarrollo sobre 12 ejemplos en dominio:

| Checkpoint | Perdida de desarrollo |
|---|---:|
| Qwen4 original | 1,069618 |
| Paso ~160 | 0,847391 |
| Paso ~325 | 0,827861 |
| Adaptador paso 488 (seleccionado) | 0,821164 |

Reduccion relativa: 23,23%. El autor indica explicitamente que esta evaluacion sirve para monitorizar el entrenamiento y seleccionar checkpoint, no como benchmark independiente de capacidad.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia.
- VRAM estimada: no disponible para el modelo base; el adaptador anade una sobrecarga despreciable (21M de parametros en BF16, unos 42 MB).
- GPU de entrenamiento utilizada: NVIDIA A100 80GB.
- GPU recomendadas para inferencia: no disponibles en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del modelo base de 35B, que en cuantizaciones de 4 bits podria requerir del orden de 18-20 GB, pero este dato no lo aporta la model card.
- Opciones de despliegue: Transformers con PEFT y una version de Transformers compatible con Qwen4; se requiere el procesador Qwen4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el checkpoint original de Qwen4-35B-A3B no puede usarse.
- Los objetivos de entrenamiento son disenos declarados por el autor, no mejoras de capacidad verificadas de forma independiente.
- La evaluacion se basa en 12 ejemplos en dominio, insuficiente para inferir rendimiento general.
- Contexto de entrenamiento limitado a 4.096 tokens; no se especifica si el adaptador degrada el contexto nativo del modelo base.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion no cuantificado; el entrenamiento en abstención no elimina el problema.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia Apache 2.0 para el adaptador; deben respetarse ademas las condiciones del modelo base Qwen4.
- El codificador de vision y la cabeza de lenguaje no se adaptan, por lo que las capacidades multimodales heredadas no se han ajustado.
- Requiere ejecutar codigo personalizado del procesador Qwen4; el autor recomienda revisarlo antes de habilitarlo.
- Uso comercial permitido por licencia, pero sin garantias de calidad en produccion dada la ausencia de benchmarks.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1-Adapter
- Modelo completo fusionado: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset NVIDIA OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset Hugging Face H4 UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset APIGen Function Calling: https://huggingface.co/datasets/argilla/apigen-function-calling
