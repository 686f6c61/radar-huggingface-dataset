# experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource-GGUF

## Resumen
Qwen3.5-2B-MobileAgent-Dev-MultiSource-GGUF es una cuantizacion en formato GGUF del modelo experimental Qwen3.5-2B-MobileAgent-Dev-MultiSource, desarrollado por experimentalmachines. Se trata de un modelo vision-lenguaje de aproximadamente 1.880 millones de parametros, afinado a partir de Qwen/Qwen3.5-2B, especializado en actuar como agente de interfaz grafica (GUI agent) sobre capturas de pantalla de telefonos Android. El modelo resuelve la tarea de interpretar una captura de pantalla junto con un objetivo en lenguaje natural y proponer la siguiente accion sobre la interfaz.

El repositorio contiene dos artefactos: el modelo de lenguaje cuantizado a 4 bits (Q4_K_M) y el proyector de vision en F16 (mmproj), ambos generados con llama.cpp. Su proposito es permitir la reproduccion exacta de las evaluaciones realizadas por el autor sobre hardware movil mediante llama.cpp, y no se presenta como un modelo listo para produccion.

El autor lo etiqueta explicitamente como modelo de desarrollo ("not recommended") y recomienda usar en su lugar LFM3-VL-2B-MobileAgent. Es relevante para investigadores que trabajen en agentes moviles, ya que documenta un pipeline completo de datos, entrenamiento y evaluacion reproducible, con licencia Apache-2.0 heredada de la base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-2B con proyector de vision) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de servicio indicada: `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector de vision) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1.880 millones de parametros, al que se anade un proyector de vision para procesar capturas de pantalla (pipeline image-text-to-text). La variante GGUF incluye el modelo de lenguaje cuantizado a 4 bits en formato Q4_K_M y el proyector de vision convertido a F16 desde el modelo fusionado, generados con llama.cpp en el commit `cd959bae9`.

El autor indica que el modelo fue entrenado exclusivamente sobre demostraciones grabadas ("recorded demonstrations") y que nunca interactuo con un telefono real durante el entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La entrada se limita a un objetivo en ingles y una captura de pantalla por paso, con una memoria de historial de texto de 8 pasos.

## Capacidades
- Comprension de capturas de pantalla de interfaces moviles (Android) mediante el proyector de vision.
- Generacion de la siguiente accion a ejecutar sobre la GUI a partir de un objetivo en lenguaje natural.
- Razonamiento de corto plazo sobre un historial de texto de hasta 8 pasos.
- Conversacion multimodal image-text-to-text.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: limitado al historial de 8 pasos descrito.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso
- Reproduccion de evaluaciones: el modelo permite replicar exactamente los resultados publicados por el autor usando los mismos ficheros GGUF y llama.cpp, lo que resulta util para verificar experimentos de agentes moviles.
- Investigacion en agentes GUI: sirve como linea base para estudiar como un modelo de 2B parametros interpreta capturas de pantalla y propone acciones sobre Android.
- Desarrollo de pipelines de datos: el proyecto asociado incluye constructores de datos y arneses de benchmark, por lo que el modelo puede usarse para validar nuevas anotaciones o demostraciones grabadas.
- Pruebas en hardware de baja capacidad: al ser un GGUF Q4_K_M de un modelo de 2B, puede ejecutarse en entornos con recursos limitados mediante llama.cpp para experimentar con inferencia local.
- Comparacion de tecnicas de cuantizacion: permite medir el impacto de Q4_K_M frente al modelo base en tareas de percepcion de interfaz.
- Docencia y divulgacion: ilustra el ciclo completo de un modelo vision-lenguaje aplicado a agentes moviles, desde el afinado hasta el despliegue en formato GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 1.9 GB, por lo que la inferencia en Q4_K_M cabe holgadamente en GPUs de consumo con 4 GB o mas de VRAM; el proyector de vision en F16 anade una cantidad adicional no especificada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer reciente deberia poder ejecutarlo.
- Cabe en GPU de consumo: si, dado el tamano del modelo y la cuantizacion a 4 bits.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`; el autor no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-2B-MobileAgent-Dev-MultiSource-GGUF | 1,88 B | 8192 tokens | Apache-2.0 | Version GGUF de desarrollo, no recomendada |
| LFM3-VL-2B-MobileAgent | no disponible | no disponible | no disponible | Alternativa recomendada por el propio autor |
| Qwen/Qwen3.5-2B | no disponible | no disponible | Apache-2.0 | Modelo base sin afinado para agentes moviles |

## Limitaciones y advertencias
- Modelo de investigacion: el autor advierte explicitamente de que no debe dejarse actuar sin supervision en un telefono con cuentas, mensajes o pagos reales.
- Solo acepta objetivos en ingles y una captura de pantalla por paso.
- Memoria limitada a un historial de texto de 8 pasos.
- Entrenado unicamente con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, lo que puede provocar un comportamiento deficiente ante estados de interfaz no vistos.
- Riesgo de alucinacion en la identificacion de elementos de la pantalla o de acciones validas.
- El autor lo marca como "not recommended" y sugiere usar LFM3-VL-2B-MobileAgent en su lugar.
- Licencia Apache-2.0 heredada de Qwen/Qwen3.5-2B, que permite uso comercial, pero el estado de desarrollo desaconseja su uso en produccion.
- No se han publicado datos de sesgos ni de benchmarks en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource-GGUF
- Modelo base (no cuantizado): https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource
- Alternativa recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
