# BuboAI/gemma4-e4b-vision-lora-sk-v2

## Resumen

BuboAI/gemma4-e4b-vision-lora-sk-v2 es un adaptador LoRA de FP16 publicado por BuboAI sobre el modelo base google/gemma-4-E4B-it. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (516 tensores FP16 distribuidos en 42 capas, 139,6 MB) pensado para ser cargado dinámicamente en tiempo de ejecución sobre el modelo base. Su rango es r=32 con alpha=32,0, rsLoRA activado y un factor de escala efectivo de 5,6569.

El adaptador está orientado a despliegues en el ecosistema Apple: se distribuye como pack compatible con mlx-swift-lm (mediante LoRAContainer) y con BuboCoreMLRunner (formato lora_pack), lo que permite ejecutarlo tanto en GPU unificada de Apple Silicon vía MLX como en la Neural Engine mediante CoreML. El tag de idioma es "sk", lo que apunta a un ajuste específico para eslovaco, aunque la model card no detalla el corpus de entrenamiento.

Su relevancia radica en el patrón de despliegue: un adaptador pequeño e intercambiable en caliente que permite especializar un modelo multimodal de Google en un dispositivo iOS o macOS sin reentrenar ni redistribuir los pesos completos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer multimodal google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador de 139,6 MB; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | FP16 (adaptador); cuantizacion del modelo base no disponible |
| Idiomas soportados | sk (eslovaco, segun tag de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors/MLX (compatible con mlx-swift-lm y CoreML lora_pack) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 con alpha 32,0 y rsLoRA habilitado, lo que da una escala efectiva de 5,6569. Consta de 516 tensores en FP16 repartidos en 42 capas del modelo base. Al ser un adaptador, la arquitectura subyacente es la del modelo google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4 con capacidad de visión; la model card no aporta detalles sobre número de parámetros, configuración de atención ni ventana de contexto del base.

No se especifica el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El único dato de especialización es el tag de idioma "sk", que sugiere un ajuste orientado a eslovaco o a una tarea concreta identificada con esas siglas. Tampoco se documentan innovaciones técnicas propias más allá del empaquetado dual para MLX y CoreML ANE, que es el rasgo diferencial del adaptador.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 E4B-it (no verificables en la información disponible).
- Procesamiento de visión: el nombre del adaptador incluye "vision" y el base es multimodal, por lo que se presupone soporte de entrada de imágenes, aunque la model card no lo detalla.
- Especialización lingüística en eslovaco (tag "sk"), sin métricas publicadas que lo confirmen.
- Carga e intercambio en tiempo de ejecución: el adaptador puede swappearse dinámicamente sobre el base mediante LoRAContainer en mlx-swift-lm.
- Ejecución en Neural Engine de Apple Silicon a través de BuboCoreMLRunner en formato lora_pack.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.

## Casos de uso

- Aplicaciones iOS con inferencia local: el adaptador se carga sobre el modelo base en un iPhone o iPad mediante mlx-swift-lm, permitiendo especialización en eslovaco sin enviar datos a la nube y aprovechando la GPU unificada del dispositivo.
- Procesamiento de documentos escaneados en macOS: al heredar la capacidad de visión del base, podría usarse para extraer y responder preguntas sobre imágenes o PDFs en eslovaco dentro de una app de escritorio con CoreML.
- Asistentes de atención al cliente en eslovaco: el ajuste "sk" permitiría adaptar las respuestas del base al registro y vocabulario del mercado eslovaco en un chatbot embebido en una app móvil.
- Intercambio de adaptadores por tarea: al ser un LoRA de 139,6 MB, una misma app puede descargar y alternar adaptadores especializados (idioma, dominio) sin redistribuir el modelo completo, reduciendo el tamaño de las actualizaciones.
- Prototipado rápido en Apple Silicon: investigadores pueden evaluar el efecto del ajuste eslovaco sobre Gemma 4 E4B-it en un Mac con MLX antes de comprometerse a un despliegue mayor.
- Pipelines de accesibilidad: transcripción y descripción de imágenes en eslovaco para usuarios con discapacidad visual, ejecutadas íntegramente en el dispositivo por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: el adaptador ocupa 139,6 MB en FP16; el consumo total depende del modelo base google/gemma-4-E4B-it, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: Apple Silicon (serie M) para MLX; la Neural Engine (ANE) de los chips A-series y M-series para la ruta CoreML.
- Cabe en hardware de consumo: sí, siempre que el modelo base quepa en la memoria unificada del dispositivo Apple; no se especifica el mínimo necesario.
- Opciones de despliegue: mlx-swift-lm (LoRAContainer) y BuboCoreMLRunner (lora_pack). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/gemma4-e4b-vision-lora-sk-v2 | LoRA sobre Gemma 4 E4B-it | Adaptador 139,6 MB | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it | Modelo base multimodal | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| Adaptadores LoRA estándar (PEFT) | LoRA genérico | Variable | Heredado del base | Según base | Hugging Face |

No se dispone de información sobre otros adaptadores LoRA específicos para eslovaco o para despliegue en Apple Silicon con los que comparar directamente.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar y cargar google/gemma-4-E4B-it para funcionar.
- La model card no documenta el dataset de entrenamiento, por lo que se desconocen los sesgos introducidos por el ajuste "sk".
- Riesgo de alucinación heredado del modelo base, sin evaluación específica publicada para este adaptador.
- El tag de idioma "sk" no va acompañado de evaluación lingüística; no hay garantía de calidad en eslovaco más allá de la intención declarada.
- Sin benchmarks ni métricas de rendimiento: no es posible validar su calidad frente al base sin evaluación propia.
- Dependencia de runtimes concretos (mlx-swift-lm, BuboCoreMLRunner): no es portable a vLLM, llama.cpp u otros stacks sin conversión.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial está condicionado por la licencia del modelo base Gemma, que no se detalla en la información disponible.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e4b-vision-lora-sk-v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
