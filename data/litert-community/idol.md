# litert-community/Idol

## Resumen

Idol es un modelo de generación de 3D Gaussian splats a partir de una única fotografía, desarrollado originalmente por speridlabs y distribuido aquí por litert-community en formato LiteRT/TFLite para ejecución on-device en Android. Toma una imagen de un objeto y produce una representación 3D en forma de Gaussian splat que puede rotarse, incluyendo las caras laterales y traseras que la foto original no muestra.

Esta ficha corresponde a la conversión LiteRT del modelo base `speridlabs/idol` con el LoRA `idol-turbo` (5 pasos de denoising, sin guidance), junto con el decodificador octree, el decodificador de Gaussianas, el encoder VAE de FLUX.2 y el removedor de fondo BiRefNet. El encoder de imágenes DINOv3 se distribuye por separado en un repositorio con control de acceso. El repositorio pesa 6,1 GB y ofrece dos variantes: una forma por defecto (65.536 Gaussianas, más rápida) y la forma del primer lanzamiento en `262k/` (262.144 Gaussianas, mayor fidelidad).

La relevancia actual reside en que demuestra un pipeline completo de image-to-3D ejecutándose íntegramente en un smartphone (Galaxy S26) con LiteRT 2.3.0, sin depender de la nube, con tiempos de 158 a 351 segundos según el estado térmico del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión (denoiser con LoRA idol-turbo) + decoder octree + decoder de Gaussianas + encoder VAE FLUX.2 + encoder DINOv3 + BiRefNet para segmentación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | FP16 en GPU (forma por defecto); FP16 con acumulación FP32 en la forma `262k/`; int8 probado pero no ejecutable en GPUs móviles |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (grafos para `CompiledModel`) |

## Arquitectura y entrenamiento

El pipeline combina varios componentes: un denoiser de difusión basado en el modelo `speridlabs/idol` con el LoRA `idol-turbo` aplicado (5 pasos de denoising, sin classifier-free guidance), un decodificador octree, un decodificador de Gaussianas, un encoder VAE de FLUX.2, un encoder de imágenes DINOv3 (repositorio aparte con acceso restringido) y un removedor de fondo BiRefNet que se ejecuta en CPU. La salida es un fichero PLY con 65.536 Gaussianas (2.048 anchors) en la forma por defecto, o 262.144 Gaussianas (8.192 anchors) en la forma `262k/`.

La conversión a LiteRT se realizó con litert-torch. En la forma por defecto, los bloques 1–22 del denoiser comparten un único grafo y los grafos 1–6 del decodificador de Gaussianas comparten otro, de modo que la app copia los pesos de cada bloque antes de la llamada; esto reduce el número de compilaciones (1 grafo al arranque, 19 durante la foto) a costa de una menor fidelidad de render (32,3–34,4 dB PSNR frente a 41,4–46,6 dB en la forma `262k/`). No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de 3D Gaussian splats a partir de una única fotografía de un objeto.
- Renderizado de vistas laterales y traseras no visibles en la imagen de entrada.
- Segmentación y eliminación automática del fondo mediante BiRefNet (ejecutado en CPU).
- Ejecución on-device en Android con LiteRT 2.3.0, usando GPU para las redes principales y CPU para BiRefNet.
- Salida en formato PLY con 65.536 o 262.144 Gaussianas según la variante.
- Dos formas intercambiables con la misma app y el mismo runner de Python: raíz del repo (por defecto) y `262k/`.
- No es un modelo de texto: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Escaneo 3D de productos en comercio electrónico: un usuario fotografía un objeto con el móvil y obtiene un splat 3D rotable para mostrarlo en una ficha de producto, sin necesidad de subir la imagen a la nube gracias a la ejecución on-device.
- Catalogación de inventario o patrimonio: digitalización rápida de piezas físicas en campo con un smartphone, generando un PLY reutilizable en visores 3D o motores como Unity/Unreal.
- Prototipado de assets para AR/VR: creación rápida de modelos 3D aproximados a partir de fotos de referencia para previsualizar en aplicaciones de realidad aumentada antes de modelar en detalle.
- Herramientas creativas para usuarios finales: apps de móvil que convierten una foto en un objeto 3D interactivo para compartir en redes o incrustar en escenas, aprovechando que todo el cómputo ocurre en el dispositivo.
- Documentación técnica de piezas mecánicas o repuestos: captura de una pieza concreta para generar una representación 3D consultable, útil en manuales de reparación o soporte postventa.
- Investigación en visión 3D on-device: banco de pruebas para estudiar pipelines de difusión + Gaussian splatting en GPUs móviles, con datos medidos de latencia, memoria pico (5,42 GiB VmHWM, 5,73 GiB GPU) y comportamiento térmico.
- Educación y demostraciones: ejemplo reproducible de conversión de un modelo de difusión a LiteRT con litert-torch y despliegue en Android.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y fidelidad de render en dispositivo, no benchmarks académicos estándar.

| Metrica | Forma por defecto (raiz) | Forma `262k/` |
|---|---|---|
| Gaussianas por splat | 65.536 (2.048 anchors) | 262.144 (8.192 anchors) |
| Precision GPU | FP16 | FP16 con acumulacion FP32 |
| Galaxy S26, primera foto tras arranque (telefono frio) | 158 s | 267 s |
| Galaxy S26, telefono ya caliente (thermal status 3) | 329–351 s | 339–449 s |
| Pixel 11 Pro, primera foto tras arranque | 343 s | no medido |
| PSNR de render a 4 vistas frente al default del autor (umbral 25 dB) | 32,3–34,4 dB | 41,4–46,6 dB |

Desglose de la forma por defecto en Galaxy S26 (primera foto, telefono frio): BiRefNet en CPU 7,4 s; encoder DINOv3 10,6 s; encoder VAE 5,2 s; denoiser (5 pasos) 119,8 s; decoder octree 9,1 s; decoder de Gaussianas 5,5 s; escritura PLY 0,1 s. Memoria residente pico 5,42 GiB y memoria GPU pico 5,73 GiB.

## Requisitos de hardware

- VRAM/GPU memory estimada: 5,73 GiB de memoria GPU pico (kgsl) y 5,42 GiB de memoria residente pico (VmHWM) medidos en Galaxy S26 con la forma por defecto.
- GPU recomendadas: GPU móvil integrada en SoC de gama alta (Galaxy S26 / SM-S942Q medido; Pixel 11 Pro medido en 343 s). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer de escritorio: no disponible (no se han publicado pruebas).
- Opciones de despliegue: LiteRT 2.3.0 con `CompiledModel` en Android (app de ejemplo en `android/`) y runner de Python incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 158 s por foto en frío y 329–351 s en caliente en Galaxy S26 (forma por defecto); 267 s en frío con la forma `262k/`. El teléfono limita la frecuencia de la GPU de 1.300 a 500 MHz durante la generación, y tras 12 minutos de ejecuciones continuas la frecuencia se mantiene en 222–282 MHz.
- Compilación de grafos: 1 grafo al arranque (2 s) y 19 durante la foto (20 s) en la forma por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Idol (esta ficha) | no disponible | no aplica | 158 s por splat en Galaxy S26 (65.536 Gaussianas) | Apache 2.0 | Hugging Face, LiteRT |
| speridlabs/idol (modelo base) | no disponible | no aplica | 262.144 Gaussianas por defecto; PSNR 41,4–46,6 dB como referencia | no disponible en la informacion proporcionada | Hugging Face |
| litert-community/DINOv3-ViT-H16plus-Idol-LiteRT | no disponible | no aplica | componente del pipeline (encoder de imagen) | licencia propia, repo con acceso restringido | Hugging Face (gated) |

No se dispone de datos de benchmarks comparativos con otros modelos de image-to-3D en la información proporcionada.

## Limitaciones y advertencias

- La forma por defecto sacrifica fidelidad de render (32,3–34,4 dB PSNR) frente a la forma `262k/` (41,4–46,6 dB); si la calidad visual es crítica, debe usarse `262k/` asumiendo mayor latencia.
- El rendimiento depende fuertemente del estado térmico del dispositivo: en un teléfono caliente la latencia se duplica o triplica (de 158 s a 329–351 s).
- La cuantización int8 no funciona en las GPUs móviles probadas; una entrada de 512×512 degrada la salida por debajo del umbral de 25 dB (13,5–22,9 dB).
- El denoiser no compiló para la NPU del Galaxy S26; la ejecución en CPU es más lenta.
- El encoder DINOv3 necesario para el pipeline está en un repositorio separado con acceso restringido y licencia propia, lo que condiciona el uso completo del modelo.
- No hay información sobre sesgos, alucinaciones o comportamiento con objetos fuera de la distribución de entrenamiento.
- Aunque la licencia del repositorio es Apache 2.0, los componentes de terceros (DINOv3, FLUX.2 VAE, BiRefNet) pueden tener licencias distintas que deben revisarse antes de uso comercial.
- No es un modelo de lenguaje: no debe evaluarse ni usarse para tareas de texto, razonamiento o diálogo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Idol
- Modelo base: https://huggingface.co/speridlabs/idol
- LoRA idol-turbo: https://huggingface.co/speridlabs/idol-turbo
- Encoder DINOv3 (repo con acceso restringido): https://huggingface.co/litert-community/DINOv3-ViT-H16plus-Idol-LiteRT
