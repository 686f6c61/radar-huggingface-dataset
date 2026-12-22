# halfmoon-mind/still-seedvr2

## Resumen

still-seedvr2 es una conversión a Core ML del modelo SeedVR2-3B de ByteDance-Seed, un diffusion transformer de un solo paso para restauración de vídeo e imagen. El modelo original se publicó junto al artículo SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training (arXiv:2506.05301). halfmoon-mind ha adaptado los pesos a paquetes ML Program ejecutables en iOS 18+ y macOS, cuantizando el DiT a 4 bits y fijando la resolución de salida a un único fotograma de 512 × 512 píxeles.

La relevancia de esta conversión es que traslada un modelo de restauración de aproximadamente 3.000 millones de parámetros a dispositivos Apple, incluyendo iPhone 14 Pro (A16) y posteriores, con un pico de memoria de unos 0,6 GiB en GPU. La app Still (한컷) lo descarga bajo demanda y lo aplica fotograma a fotograma. El modelo sintetiza detalle: el detalle restaurado es una predicción, no evidencia del detalle capturado originalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con VAE encoder/decoder; conversión Core ML ML Program |
| Parametros totales | ~3B (modelo base SeedVR2-3B); pesos cuantizados a 4 bits en el DiT |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (image-to-image, fotograma fijo 512 × 512) |
| Tipos de cuantizacion | 4-bit linear con bloques de 32 pesos (GPU DiT); 4-bit grouped palette con grupo 16 y bloques 0 y 31 en FP16 (ANE DiT); FP16 en encoder y decoder |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (.mlpackage); pesos originales en safetensors |
| Tamano del repo | 4,9 GB |
| Resolucion de salida | 512 × 512 (fotograma único) |
| Libreria | coreml |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo subyacente, SeedVR2-3B, es un diffusion transformer de un solo paso entrenado con post-entrenamiento adversario (diffusion adversarial post-training) para restauración de vídeo. La conversión a Core ML separa el pipeline en tres componentes: un VAE encoder que convierte el fotograma de baja calidad en un latente de forma [4096, 16]; un DiT de 32 bloques que aplica un único paso Euler (x0 = noise − v) sobre ese latente; y un VAE decoder que reconstruye la imagen a 512 × 512. Los índices de ventana y las posiciones rotatorias se fijan como constantes para ese tamaño.

El DiT se divide en 7 chunks para GPU (SeedVR2DiT0…6) y 10 chunks más pequeños para Neural Engine (SeedVR2DiTANE0…9). Se precalculan y almacenan algunos términos fijos del paso único: el timestep embedding para t = 1000, el embedding de condicionamiento de texto tras txt_in y el ruido con semilla 42. El encoder y el decoder usan convoluciones 3D causales plegadas a 2D, lo que reduce su tamaño y el coste de compilación e inferencia en Neural Engine en torno a 3–5×. La atención se reescribe como productos matriciales con softmax y RMSNorm divide cada token por su magnitud máxima antes de elevar al cuadrado, para evitar desbordamiento en FP16. En FP32 estas modificaciones igualan la pasada original con diferencia máxima 0.

## Capacidades

- Restauración y superresolución de imagen a partir de un fotograma de baja calidad, con salida fija de 512 × 512.
- Síntesis de detalle mediante un único paso de difusión (one-step restoration).
- Procesamiento por teselas para imágenes mayores: la app corta en teselas de 512 px con solapamiento de 64 px y cruce en una costura de 32 px.
- Ejecución en dispositivo (on-device) en iOS 18+ y macOS sobre GPU o Neural Engine, sin dependencia de servidor.
- Selección de variante según hardware: GPU DiT en A16/A17, ANE DiT en A18+ y M4+.
- No soporta tool calling, agentes, razonamiento multilingüe ni capacidades de texto; es exclusivamente image-to-image.

## Casos de uso

- Mejora de fotografías en apps móviles: la app Still descarga el modelo bajo demanda y restaura capturas de baja resolución en 512 × 512 en unos 5 s por fotograma en iPhone 14 Pro (GPU) o unos 2,3 s en iPhone 16 Pro (ANE).
- Restauración de fotogramas de vídeo antiguo o comprimido: al operar fotograma a fotograma con un paso único, permite procesar secuencias sin el coste de un muestreo iterativo.
- Digitalización de documentos y fotos escaneadas: el pipeline de teselas con solapamiento de 64 px permite recomponer imágenes mayores manteniendo coherencia en las costuras.
- Herramientas de edición fotográfica on-device: al ejecutarse íntegramente en Neural Engine o GPU local, evita subir imágenes privadas a la nube.
- Investigación en restauración de imagen: los paquetes Core ML permiten reproducir el forward pass del modelo original (diferencia máxima 0 en FP32) en entornos Apple.
- Prototipado de pipelines de superresolución en iOS: la interfaz de tensores float16 documentada ([1,3,512,512] → [4096,16] → [1024,2560]/[58,2560] → [1,3,512,512]) facilita integrar el modelo en apps Swift.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card sí reporta métricas de rendimiento en dispositivo y fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| Encoder (Neural Engine, 2D-folded) | carga 0,1 s; ejecución 0,2 s por fotograma |
| DiT, 7 chunks (A16 GPU) | carga 2,8 s; ejecución 5,0 s por fotograma |
| DiT, 10 chunks (A18+ / M4+ ANE) | carga ~2,7 s; ejecución ~2,3 s por fotograma |
| Decoder (Neural Engine, 2D-folded) | carga 0,05 s; ejecución 0,37 s por fotograma |
| Pico de memoria (A16 GPU, captura de cuatro teselas) | ~0,6 GiB para toda la app |
| Pico de memoria (decoder plegado) | 151 MiB (vs 290 MiB del decoder 3D-conv y 1,7 GiB del original) |
| Pico de memoria por chunk ANE DiT | ~20–110 MiB, sin uso de GPU |
| Fidelidad de cuantización GPU DiT (4-bit) | 34,5 dB respecto a la salida del modelo FP32 en un fotograma de prueba |
| Diferencia en FP32 frente a la pasada original | 0 (máxima diferencia) |

## Requisitos de hardware

- Inferencia en dispositivo Apple con iOS 18+ o macOS; no se documenta despliegue en GPU NVIDIA.
- GPU DiT (SeedVR2DiT0…6): recomendado en A16/A17; pico de memoria ~0,6 GiB para la app completa con captura de cuatro teselas.
- ANE DiT (SeedVR2DiTANE0…9): requiere A18+ o M4+; cada chunk cabe en el presupuesto del compilador de Neural Engine (≤ 269 MB, ≤ 4 bloques) con un pico de ~20–110 MiB por chunk.
- Encoder y decoder en Neural Engine: 66 MB y 108 MB respectivamente en FP16 plegado a 2D.
- No cabe en GPU de consumo tipo RTX 4090 mediante esta conversión: los paquetes son ML Program y no hay formato GGUF ni safetensors listos para llama.cpp, vLLM u Ollama en este repositorio.
- Opciones de despliegue: Core ML en apps iOS/macOS; el modelo base SeedVR2-3B puede ejecutarse en PyTorch en hardware con GPU, pero sus requisitos no se detallan en la información disponible.
- Latencia: 5,0 s por fotograma en iPhone 14 Pro (GPU) y ~2,3 s en iPhone 16 Pro / Mac M4 (ANE), en carga en caliente con un modelo residente a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| still-seedvr2 (esta ficha) | ~3B (DiT 4-bit) | fotograma fijo 512 × 512 | Apache 2.0 | Core ML en HF |
| ByteDance-Seed/SeedVR2-3B | ~3B | vídeo e imagen, resolución variable | Apache 2.0 | PyTorch en HF |
| numz/SeedVR2_comfyUI | ~3B (FP16) | imagen, integración ComfyUI | Apache 2.0 | safetensors en HF |

La comparativa se limita al linaje del propio modelo: no se dispone de datos de benchmarks frente a alternativas de superresolución como Real-ESRGAN o SwinIR en la información proporcionada.

## Limitaciones y advertencias

- El detalle restaurado es una predicción del modelo, no evidencia del detalle capturado; puede introducir artefactos o rasgos inexistentes.
- Resolución de salida fija a 512 × 512; imágenes mayores requieren teselado con solapamiento de 64 px y costura de 32 px, lo que puede generar discontinuidades.
- La cuantización 4-bit del DiT introduce una pérdida de fidelidad de 34,5 dB respecto al modelo FP32 en el fotograma de prueba.
- En A16/A17 el Neural Engine de iOS 18 calcula mal los pesos comprimidos sub-byte, por lo que esos dispositivos deben usar la variante GPU.
- El modelo no procesa texto ni idiomas; no es adecuado para tareas de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la conversión declara modificaciones bajo la sección 4(b) y depende de los pesos originales de ByteDance-Seed.
- El ruido está fijado a la semilla 42 y el condicionamiento de texto al prompt positivo publicado; no hay control de prompt en esta conversión.
- El decoder se usa antes del clamp y la corrección de color de la CLI; la app toma color y luz de la entrada por debajo de ~16 px, lo que puede alterar el resultado si se integra fuera de esa app.

## Enlaces

- Hugging Face: https://huggingface.co/halfmoon-mind/still-seedvr2
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Artículo: https://arxiv.org/abs/2506.05301
- Código: https://github.com/ByteDance-Seed/SeedVR
- Repackaging FP16 de referencia: https://huggingface.co/numz/SeedVR2_comfyUI
