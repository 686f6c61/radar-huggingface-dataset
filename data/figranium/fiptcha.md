# figranium/fiptcha

## Resumen

Fiptcha es un modelo vision-lenguaje especializado en la resolución local de CAPTCHA, desarrollado por Figranium. Se obtiene mediante ajuste fino supervisado de `microsoft/Florence-2-base-ft` sobre una mezcla de tres conjuntos de datos públicos de CAPTCHA (VenusBench-CAPTCHA, Open_CaptchaWorld y hammer888/captcha-data) y se distribuye cuantizado dinámicamente a INT8 en formato ONNX. Su objetivo es servir como motor de resolución de CAPTCHA dentro de flujos de automatización de navegador y de agentes de uso de ordenador, sin requerir GPU ni PyTorch en tiempo de inferencia.

La relevancia del modelo reside en su perfil de despliegue: unos 431 MB repartidos en cinco submodelos ONNX INT8, ejecutables con `onnxruntime` y `transformers`/`tokenizers` sobre CPU, portátiles con Apple Silicon o contenedores sin acelerador. Cubre tareas de OCR de texto distorsionado, localización visual de objetivos de clic (icono, texto, rompecabezas de deslizador, arrastre, rotación de imagen) y razonamiento visual sobre el desafío.

Arquitectura Florence-2: codificador visual DaViT acoplado a un codificador-decodificador estilo BART de 6+6 capas. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0. La model card declara un rendimiento de 79,5 % en IoU@0,5 y un IoU medio de 0,669 sobre 39 muestras de validación de VenusBench-CAPTCHA, métricas no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Florence2ForConditionalGeneration: codificador visual DaViT (depths=[1,1,9,1], dim_embed=[128,256,512,1024]) + codificador-decodificador BART (6 capas encoder, 6 capas decoder, d_model=768, 12 cabezas de atencion) |
| Parametros totales | no disponible (el checkpoint float32 merged ocupa ~883,4 MB, lo que sugiere un orden de ~230 M, pero no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada visual de 768x768 que produce 577 tokens visuales; no se declara ventana de texto) |
| Tipos de cuantizacion | INT8 dinamica por canal (QInt8) en ONNX; checkpoint float32 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX INT8 (5 submodelos) y safetensors float32 en el checkpoint merged |
| Tamano en disco | ~431 MB (ONNX INT8 total) / ~883,4 MB (checkpoint float32) |
| Libreria de inferencia | onnxruntime, transformers, tokenizers |
| Tarea (pipeline) | image-text-to-text |
| Modelo base | microsoft/Florence-2-base-ft |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Florence-2: un codificador visual DaViT que procesa la imagen redimensionada a 768x768 y genera 577 tokens visuales, seguido de un codificador multimodal y un decodificador autorregresivo estilo BART de 6 capas cada uno, con d_model=768 y 12 cabezas de atención. La inferencia se estructura en cinco submodelos ONNX: `vision_encoder.onnx` (90 MB), `embed_tokens.onnx` (38 MB), `encoder_model.onnx` (42 MB), `decoder_model.onnx` (131 MB) y `decoder_with_past_model.onnx` (124 MB), este último con caché KV para los pasos de decodificación posteriores.

El ajuste fino se realizó sobre una mezcla de tres conjuntos públicos: VenusBench-CAPTCHA (split test, sobremuestreado 15x, con anotaciones para `<OCR>` y `<CAPTION_TO_PHRASE_GROUNDING>`), Open_CaptchaWorld (split train, sobremuestreado 10x, con clics puntuales mapeados a cajas y preguntas VQA) y hammer888/captcha-data (40.000 muestras de texto distorsionado para `<OCR>`). Las imágenes se normalizaron con media y desviación estándar de CLIP/ImageNet y cada ejemplo se formateó como par (imagen, prefijo, sufijo) con los prefijos de tarea `<OCR>`, `<VQA>` y `<CAPTION_TO_PHRASE_GROUNDING>`. No se declara el número total de tokens de entrenamiento, la composición exacta del dataset final ni si hubo RLHF o DPO.

La innovación técnica principal es el empaquetado INT8 ONNX con cuantización dinámica por canal, pensado para ejecución en CPU sin PyTorch. El modelo emite directamente acciones estructuradas, como `Click(box=(x, y)),Type(content='...')` para OCR o coordenadas `<loc_x1><loc_y1><loc_x2><loc_y2>` en escala 0–999 para localización visual.

## Capacidades

- OCR de CAPTCHA de texto distorsionado mediante el prefijo `<OCR>`, con salida de acción estructurada que incluye el contenido a teclear.
- Localización visual de objetivos de clic mediante `<CAPTION_TO_PHRASE_GROUNDING>`: objetivos de clic de icono, de clic de texto, de rompecabezas de deslizador, de fin de arrastre y de rotación de imagen.
- Respuesta a preguntas visuales (VQA) sobre el desafío, con verificación de texto alfanumérico y de etiquetas.
- Razonamiento visual sobre el desafío de CAPTCHA, según la model card.
- Salida de coordenadas en cajas delimitadoras normalizadas (escala 0–999) aptas para inyección directa en automatización de navegador.
- Ejecución en CPU con `onnxruntime`, sin GPU ni PyTorch en inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo está pensado como componente dentro de un agente de uso de ordenador.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Modo thinking, visión general, audio: no disponible.

## Casos de uso

- Automatización de navegador con resolución local de CAPTCHA: el modelo se integra como motor que recibe la captura del desafío y devuelve la acción (clic en coordenadas o texto a introducir), sin enviar imágenes a servicios externos y con ~431 MB en disco, lo que encaja en contenedores CPU-only.
- Agentes de uso de ordenador (computer-use): el agente detecta un desafío, invoca a Fiptcha para obtener la caja del objetivo y ejecuta el clic; la salida en coordenadas normalizadas simplifica la conversión a coordenadas de pantalla.
- Pruebas de extremo a extremo de flujos web propios: equipos de QA que validan sus propios formularios con CAPTCHA pueden automatizar la verificación en CI con un modelo local, evitando dependencias de red y de terceros.
- Despliegue en portátiles y dispositivos Apple Silicon: al ejecutarse con `onnxruntime` sobre CPU, es viable en estaciones de trabajo sin GPU dedicada para tareas de scraping controlado o investigación sobre robustez de CAPTCHA.
- Investigación sobre seguridad de CAPTCHA: sirve como línea base reproducible para medir la resistencia de esquemas de desafío (texto distorsionado, deslizador, rotación) frente a un modelo vision-lenguaje pequeño y cuantizado.
- Procesamiento OCR de imágenes con texto distorsionado: más allá del CAPTCHA, el prefijo `<OCR>` puede reutilizarse para extraer texto de capturas de baja calidad en pipelines de digitalización.
- Contenedores sin acelerador en producción: al no requerir PyTorch, reduce el tamaño de la imagen Docker y el consumo de memoria frente a un despliegue equivalente en float32.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| VenusBench-CAPTCHA (val.jsonl, 39 muestras de grounding) | CAPTCHA Visual Grounding | IoU@0,5 (accuracy) | 79,5 |
| VenusBench-CAPTCHA (val.jsonl, 39 muestras de grounding) | CAPTCHA Visual Grounding | IoU medio | 0,669 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La muestra de validación es de solo 39 ejemplos, por lo que la métrica tiene un intervalo de confianza amplio.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo está diseñado para CPU. El conjunto ONNX INT8 ocupa ~431 MB en disco y el checkpoint float32 ~883,4 MB.
- GPU recomendadas: no aplica; el modelo se ejecuta con `onnxruntime` en CPU. No se declara soporte de aceleración GPU.
- ¿Cabe en GPU de consumo? Sí, pero el objetivo declarado es CPU; no se documenta un camino de despliegue en GPU.
- Opciones de despliegue: `onnxruntime` con `transformers` y `tokenizers`; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Perfil de memoria: adecuado para portátiles, dispositivos Apple Silicon y contenedores CPU-only según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fiptcha | no disponible (checkpoint float32 de ~883,4 MB) | no disponible | Florence-2 fine-tuneado para CAPTCHA, ONNX INT8 | Apache 2.0 | Hugging Face, npm, GitHub |
| microsoft/Florence-2-base-ft | ~230 M (modelo base declarado) | no disponible | Vision-lenguaje generalista | MIT (según el modelo base) | Hugging Face |
| VenusBench-CAPTCHA (referencia de datos) | no aplica | no aplica | Conjunto de evaluación de CAPTCHA | no disponible | Hugging Face Datasets |

No se dispone de datos de benchmarks de modelos comparables de resolución de CAPTCHA en la informacion proporcionada, por lo que la comparación de rendimiento se limita a la métrica declarada por el autor. Fiptcha se distingue de Florence-2-base-ft por el ajuste específico a CAPTCHA y por el empaquetado INT8 ONNX orientado a CPU.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en inglés; no se declaran capacidades multilingües.
- La evaluación declarada se apoya en 39 muestras de validación de un único conjunto (VenusBench-CAPTCHA); las métricas no están verificadas de forma independiente y pueden no generalizar a otros tipos de CAPTCHA.
- Riesgo de alucinación en la salida estructurada: coordenadas o texto OCR incorrectos pueden provocar acciones erróneas en el navegador; conviene validar la salida antes de ejecutarla.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de datasets públicos de CAPTCHA, puede heredar los sesgos de composición de esos conjuntos.
- Limitaciones de contexto: no se declara ventana de contexto textual; la entrada visual se fija a 768x768 y 577 tokens visuales, lo que puede degradar el rendimiento con capturas de muy alta resolución o desafíos fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución; el modelo base Florence-2-base-ft tiene su propia licencia que conviene revisar.
- Uso legítimo: la resolución automática de CAPTCHA puede contravenir los términos de servicio de sitios de terceros y la legislación aplicable; el uso previsto es la automatización de sistemas propios, pruebas y evaluación de seguridad.
- El modelo requiere `onnxruntime` y `transformers`/`tokenizers`; no se documentan integraciones con servidores de inferencia estándar ni con aceleración GPU.
- El checkpoint float32 merged (~883,4 MB) no está cuantizado y requiere más memoria que el conjunto ONNX INT8.

## Enlaces

- Hugging Face: https://huggingface.co/figranium/fiptcha
- GitHub: https://github.com/figranium/fiptcha
- Paquete npm: https://www.npmjs.com/package/fiptcha
- Licencia: https://github.com/figranium/fiptcha/blob/main/LICENSE
- Modelo base: https://huggingface.co/microsoft/Florence-2-base-ft
- Dataset VenusBench-CAPTCHA: https://huggingface.co/datasets/inclusionAI/VenusBench-CAPTCHA
- Dataset Open_CaptchaWorld: https://huggingface.co/datasets/OpenCaptchaWorld/Open_CaptchaWorld
- Dataset hammer888/captcha-data: https://huggingface.co/datasets/hammer888/captcha-data
