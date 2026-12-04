# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo multimodal AesCode-32B de Microsoft, un finetune de Qwen3-VL-32B-Instruct especializado en generar codigo HTML y CSS a partir de capturas de pantalla. El modelo recibe una imagen (una slide, un poster, un dashboard o una pagina de producto) y produce el marcado necesario para recrearla. Esta version concreta, publicada por el usuario divinetribe, aplica una ablacion de la direccion de rechazo sobre la torre de lenguaje y mantiene la torre de vision en bfloat16 para preservar la calidad del procesamiento de imagenes.

El modelo resuelve un problema muy concreto: la traduccion de diseno visual a codigo funcional, una tarea que combina comprension visual fina con generacion de codigo estructurado y esteticamente correcta. Frente a los modelos de proposito general, AesCode incorpora un entrenamiento con recompensas multimodales desacopladas que optimiza tanto el cumplimiento de reglas como la calidad visual del resultado. El backbone es Qwen3-VL-32B, con 33.357.390.064 parametros totales y una ventana de contexto que hereda de la familia Qwen3-VL.

La relevancia de esta build radica en su formato: MLX de 8 bits, unos 34 GB en disco, ejecutable de forma local y offline en un Mac con chip de la serie M mediante mlx-vlm. No requiere claves de API ni telemetria. La licencia Apache 2.0 facilita su integracion en productos comerciales, aunque la ablacion introduce consideraciones eticas y de seguridad que conviene evaluar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration), vision tower + language tower |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits en la torre de lenguaje; bfloat16 en la torre de vision (351 tensores `vision_tower.*`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen3-VL-32B-Instruct, un transformer multimodal con una torre de vision y una torre de lenguaje. AesCode anade un entrenamiento especifico con recompensas multimodales desacopladas (decoupled cross-modal rewards), descrito en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). Este enfoque optimiza por separado el cumplimiento de reglas de generacion y la calidad visual del resultado, lo que permite que el modelo produzca HTML y CSS que no solo son correctos sintacticamente, sino que reproducen fielmente la estetica de la imagen de referencia.

Sobre esta build concreta, divinetribe aplica una ablacion direccional de rechazo (Arditi et al. 2024) unicamente sobre la torre de lenguaje, tomando la direccion de la capa 44 de 64. La torre de vision queda intacta. Posteriormente se cuantiza solo la torre de lenguaje a 8 bits, mientras que los 351 tensores de vision se mantienen en bfloat16. El autor indica que la cuantizacion no anade conocimiento ni corrige errores, solo reduce el tamano a costa de cierta precision. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo HTML y CSS a partir de imagenes: recrea slides, posters, dashboards y paginas de producto.
- Comprension visual multimodal: lectura de capturas de pantalla, identificacion de elementos de interfaz y extraccion de texto.
- Generacion de texto y razonamiento general heredados de Qwen3-VL-32B-Instruct.
- Capacidades de codigo y matematicas propias del backbone Qwen3-VL.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Recreacion de disenos en produccion: el modelo recibe una captura de una slide o poster y genera el HTML y CSS con estilos inline, listo para integrar en un CMS o sistema de plantillas. Es adecuado porque su entrenamiento especifico optimiza la fidelidad visual del resultado.
- Generacion de paginas de producto: a partir de una captura de una pagina de ecommerce, el modelo produce el marcado de la ficha, incluyendo estructura, jerarquia de encabezados y textos alternativos para imagenes. La build fue validada precisamente con una pagina de producto real.
- Auditoria SEO y de accesibilidad sobre capturas: el modelo puede analizar una pagina visualmente y emitir recomendaciones sobre jerarquia de encabezados, textos alternativos y legibilidad, como demuestra la prueba descrita en la model card.
- Prototipado rapido de interfaces: un disenador puede convertir un mockup en codigo funcional sin escribir CSS manualmente, acelerando la iteracion entre diseno y desarrollo.
- Migracion de disenos legacy: digitalizar capturas de interfaces antiguas o documentos escaneados para reconstruirlas como paginas web modernas.
- Generacion de dashboards y visualizaciones: el modelo interpreta graficos y tablas en una imagen y genera la estructura HTML correspondiente, util para equipos de analisis que documentan paneles.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm sin conexion, es adecuado para entornos con requisitos de confidencialidad donde no se permite enviar capturas a servicios en la nube.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo original, evaluados sobre 300 muestras de estilo infografico y puntuados por cumplimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Estos resultados corresponden al modelo original en precision completa. No se han publicado resultados de benchmarks especificos para esta cuantizacion de 8 bits en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 34 GB en disco para los pesos en 8 bits; se recomienda al menos 36-40 GB de memoria unificada disponible para inferencia comoda.
- GPU recomendadas: chips Apple Silicon de la serie M con memoria unificada suficiente (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max y superiores). No es compatible con GPU NVIDIA de forma nativa en este formato.
- Cabe en consumer GPU: si, en Macs de gama alta con memoria unificada amplia; no en GPUs de consumo con 8-16 GB de VRAM.
- Opciones de despliegue: mlx-vlm (recomendado), con soporte de generacion por linea de comandos. Otras opciones como llama.cpp, vLLM u Ollama no estan confirmadas para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit | 33,36 B | no disponible | Imagen a HTML/CSS, multimodal | Apache 2.0 | Hugging Face, MLX |
| Qwen3-VL-32B-Instruct | 32 B aprox. | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | Multimodal general propietario | Propietaria | API |
| GPT-5.5 | no disponible | no disponible | Multimodal general propietario | Propietaria | API |

La comparativa directa mas relevante es con Qwen3-VL-32B-Instruct, su backbone, que obtiene 61.10 frente a 85.89 de AesCode en la tarea especifica de generacion de codigo estetico. Frente a los modelos propietarios, AesCode supera en la metrica Overall del benchmark del paper, aunque estos se evaluaron sin imagen de referencia.

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido que el modelo original rechazaria. Es responsabilidad del usuario evaluar y filtrar las salidas en produccion.
- La cuantizacion a 8 bits reduce la precision respecto a bf16; el autor advierte que no anade conocimiento ni garantiza la correccion de las salidas.
- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion en la lectura de imagenes: textos pequenos, graficos complejos o capturas de baja calidad pueden producir transcripciones erroneas.
- La licencia Apache 2.0 permite uso comercial, pero la combinacion de ablacion y cuantizacion puede requerir revision legal y de seguridad adicional segun el contexto de despliegue.
- La ventana de contexto no esta documentada en la informacion disponible, lo que dificulta planificar conversaciones o documentos largos.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a entornos con GPU NVIDIA sin reconversion.
- Los benchmarks disponibles corresponden al modelo original en precision completa, no a esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base AesCode-32B: https://huggingface.co/microsoft/AesCode-32B
- Backbone Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Version 4 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Paper AesCode (arXiv:2610.18860): https://arxiv.org/abs/2610.18860
- Paper de ablacion de rechazo (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
