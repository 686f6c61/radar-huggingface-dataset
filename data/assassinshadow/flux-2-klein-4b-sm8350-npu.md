# assassinshadow/FLUX.2-klein-4B-SM8350-NPU

## Resumen

FLUX.2-klein-4B-SM8350-NPU es una compilación del modelo de difusión FLUX.2 klein 4B de Black Forest Labs, adaptada por el usuario assassinshadow para ejecutarse en la NPU Hexagon v68 del SoC Snapdragon 888 (SM8350), presente en dispositivos como el Galaxy S21 Ultra. El paquete no es un checkpoint convencional de PyTorch o GGUF: contiene grafos binarios compilados con QAIRT 2.32 en formato w8a16 para la HTP, acompañados de tablas en float32 para el lado CPU y de un codificador de texto Qwen3-4B cuantizado en Q4_0.

El modelo resuelve dos tareas de generación de imagen: edición a partir de una imagen de referencia más una instrucción en lenguaje natural (cambio de pose, ropa, fondo o punto de vista) y texto-a-imagen puro mediante un segundo conjunto de grafos sin tokens de referencia. La relevancia es práctica: demuestra inferencia de un modelo de difusión de 4.000 millones de parámetros en un móvil Android de 2021 sin GPU dedicada, con tiempos de unos 155-174 segundos por imagen de 512 × 512, frente a los 17-31 minutos de stable-diffusion.cpp sobre GPU o CPU del mismo teléfono.

El repositorio ocupa 10,8 GB (unos 10,1 GB de archivos efectivos), está publicado bajo licencia Apache 2.0 y se distribuye a través de la aplicación AutoDroid Studio para Android.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (FLUX.2 klein) con bloques double-stream y single-stream; grafo compilado para Hexagon NPU (HTP v68) |
| Parámetros totales | 4.022.468.096 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; formas fijas: 512 tokens de texto + 1024 tokens de imagen (texto-a-imagen) o con tokens de referencia en edición |
| Tipos de cuantización | Grafos NPU en w8a16 (pesos 8 bits, activaciones 16 bits); codificador de texto Qwen3-4B en GGUF Q4_0; tablas auxiliares en float32 |
| Idiomas soportados | No disponible (instrucciones en lenguaje natural; el autor no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios propietarios de contexto QNN/HTP (`npu/*.bin`, `npu_t2i/*.bin`), GGUF Q4_0 para el text encoder, safetensors para el VAE, tablas `.raw` en float32 |

## Arquitectura y entrenamiento

El modelo base es FLUX.2 klein 4B, un transformer de difusión con 4.000 millones de parámetros en el que se distinguen 5 bloques double-stream (exportados como mitades de atención y de feed-forward: `dbla0-4.bin`, `dblf0-4.bin`) y 20 bloques single-stream (`sgl0-19.bin`). Sobre el transformer se fusionó un LoRA personalizado con fuerza 1.0 en las capas lineales antes de la exportación; el LoRA solo afecta a los bloques, de modo que el VAE, el codificador de texto y las tablas de `data/` son los del modelo original. El codificador de texto es Qwen3-4B en GGUF Q4_0 (procedente de unsloth/Qwen3-4B-GGUF) y el VAE de FLUX.2 se incluye como `flux2_vae_klein.safetensors`.

La conversión a la NPU implica una reescritura completa de cada bloque para la HTP: estados ocultos con forma `[1, C, 1, tokens]`, capas lineales como convoluciones 1×1 y pares rotatorios permutados dentro de los pesos q/k. Cada bloque se validó contra la implementación de diffusers, se exportó a ONNX y se compiló con QAIRT 2.32 como binarios de contexto w8a16 para v68, con 4 MB de VTCM (el máximo del chip) y calibración sobre entradas reales de dos ediciones en float del modelo fusionado. El residual stream permanece en CPU en float32 porque algunos tokens de texto presentan valores ocultos superiores a 50.000 que no caben en una codificación de 16 bits junto al resto; la CPU ejecuta el LayerNorm y la modulación de cada bloque y suma la actualización que devuelve la NPU. En la HTP, el segundo operando de `softmax(qkᵀ)·v` se convierte a 8 bits con una estrategia de división en parte recortada y resto para manejar tokens con |v| cercano a 90. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Edición de imagen guiada por instrucción: una imagen de referencia más una orden textual produce una imagen editada (nuevo ángulo, pose, ropa o escenario).
- Texto-a-imagen: un segundo conjunto de grafos (`npu_t2i/`) genera una imagen nueva solo a partir de texto, con 512 tokens de texto y 1024 tokens de imagen.
- Codificación de texto mediante Qwen3-4B Q4_0, con caché de prompt: 0,1 s en prompts repetidos frente a 72-177 s en prompts nuevos.
- Inferencia en 4 pasos de denoising fijos, con tablas de modulación y sigmas precalculadas.
- Ejecución completamente local en Android sobre la NPU Hexagon v68, sin dependencia de servicios en la nube.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Edición de retratos en el móvil: el usuario selecciona una foto y escribe una instrucción ("cambia la chaqueta por una roja", "gírame de perfil"); el modelo produce la edición en unos 174 s en un Galaxy S21 Ultra, con 100 s si el prompt se repite gracias a la caché del codificador de texto.
- Generación de avatares y variantes de personaje en AutoDroid Studio: el preset de avatar usa el modelo para dibujar apariencias, conjuntos y poses del personaje, integrándose en el flujo de la aplicación mediante la opción Settings → Drawing → Image model.
- Prototipado de texto-a-imagen sin conexión: con `npu_t2i/` se obtiene una imagen de 512 × 512 en unos 155 s (73 s con prompt repetido), útil en entornos sin red o con requisitos de privacidad.
- Pruebas de concepto de inferencia en dispositivo: el paquete sirve como referencia reproducible para compilar modelos de difusión a QNN/HTP, con métricas de fidelidad frente al modelo float (coseno 0,98 → 0,945 en las predicciones de ruido, PSNR 23,5 dB en la imagen final).
- Evaluación de hardware móvil: los tiempos por bloque (0,52 s por bloque transformer en el 888, 0,25 s en el 8 Gen 1) permiten comparar el rendimiento de la NPU entre generaciones de Snapdragon.
- Aplicaciones educativas o de demostración en Android: muestra el coste real de ejecutar un modelo de 4.000 millones de parámetros en un SoC de 2021, incluyendo la gestión de contextos QNN y el encadenado de procesos trabajadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de rendimiento y fidelidad en el Galaxy S21 Ultra (SM8350):

| Etapa | Dónde | Tiempo |
|---|---|---|
| Codificador de texto Qwen3-4B | CPU (el driver OpenCL 2.0 del Adreno 660 no compila los kernels GPU) | 72-177 s por prompt nuevo; 0,1 s si se repite |
| Imagen de referencia → latentes (VAE encoder) | NPU | 0,3 s |
| 4 pasos de denoising (30 grafos de transformer) | NPU | ~100 s |
| Latentes → imagen (VAE decoder) | NPU | 0,8 s |
| Edición completa 512 × 512 en la app | — | ~174 s (~100 s con prompt repetido) |
| Texto-a-imagen, 4 pasos (`npu_t2i/`) | NPU | ~66-70 s |
| Imagen texto-a-imagen completa 512 × 512 | — | ~155 s (73 s con prompt repetido) |

Comparación con stable-diffusion.cpp en el mismo teléfono: la misma edición tarda unos 17 minutos en GPU y 31 minutos en CPU. Fidelidad frente al modelo float (PyTorch, diffusers) con las mismas entradas: coseno de 0,98 a 0,945 en las predicciones de ruido durante los 4 pasos, PSNR de 23,5 dB y diferencia media de 7/255 en la imagen final; el decoder VAE coincide a PSNR 53,9 dB y los latentes del encoder a coseno 0,9998. En texto-a-imagen, PSNR de 18,5-21,8 dB frente al modelo float con el mismo prompt y ruido.

## Requisitos de hardware

- Dispositivo objetivo: Snapdragon 888 (SM8350, Hexagon v68), como el Galaxy S21 Ultra. Otras variantes v68 (por ejemplo el 778G) no están probadas. Los grafos no son compatibles con el Snapdragon 8 Gen 1 (SM8450), que tiene su propio repositorio.
- Memoria: el repositorio ocupa unos 10,1 GB en disco (3,6 GB corresponden a los grafos de texto-a-imagen); el modelo requiere almacenamiento suficiente en el teléfono y la app descarga los archivos.
- Memoria de trabajo de la NPU: 4 MB de VTCM, el máximo del chip. Un proceso solo puede mantener unos cuatro grafos en esta NPU y liberar un contexto reinicia el DSP, por lo que cada paso se ejecuta como una cadena de procesos trabajadores de vida corta, con el siguiente cargando mientras el actual computa.
- Cuello de botella: el 888 está limitado por carga; cada trabajador de dos grafos tarda ~1,7 s en cargar frente a ~1 s de cómputo.
- No cabe en GPU de consumo convencional en este formato: los binarios son específicos de la HTP v68 y no se ejecutan en CUDA, ROCm ni Metal. Para ejecutar el modelo base en GPU se necesitaría el checkpoint original de FLUX.2 klein 4B, cuyos requisitos no se detallan en la información disponible.
- Opciones de despliegue: AutoDroid Studio en Android (descarga y ejecución en el dispositivo). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para estos binarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / formas | Licencia | Disponibilidad |
|---|---|---|---|---|
| FLUX.2-klein-4B-SM8350-NPU (este) | 4.022.468.096 | 512 × 512, 4 pasos, formas fijas en compilación | Apache 2.0 | Hugging Face, app AutoDroid Studio |
| FLUX.2-klein-4B-SM8450-NPU | 4.000 millones (modelo base) | 512 × 512, 4 pasos | Apache 2.0 | Hugging Face; solo Snapdragon 8 Gen 1 |
| FLUX.2 klein 4B (black-forest-labs) | 4.000 millones | No disponible en la información | No disponible en la información | Hugging Face |
| stable-diffusion.cpp (ejecución en el mismo teléfono) | No disponible | No disponible | No disponible | Ejecución en GPU/CPU del teléfono; ~17-31 min por edición |

La diferencia clave frente a la variante SM8450 es el chip objetivo y la presencia del LoRA fusionado en el transformer de la versión SM8350; los conjuntos de grafos no son intercambiables entre chips. Frente a stable-diffusion.cpp, la ventaja es de aproximadamente un orden de magnitud en tiempo por imagen.

## Limitaciones y advertencias

- Resolución fija de 512 × 512, una única imagen de referencia (o ninguna con `npu_t2i/`) y 4 pasos de denoising; posiciones, tablas de modulación y formas de los grafos están fijadas en tiempo de compilación.
- Compilado y probado solo en Snapdragon 888 (SM8350); otros chips v68 como el 778G no están verificados y los grafos no cargan en el SM8450.
- El residual stream debe permanecer en CPU en float32 por valores ocultos superiores a 50.000 en algunos tokens de texto; esto condiciona la arquitectura de despliegue y el rendimiento.
- La cuantización w8a16 introduce desviaciones medibles frente al modelo float (PSNR 18,5-23,5 dB según la tarea), aunque el autor las describe como visualmente equivalentes.
- El codificador de texto se ejecuta en CPU porque el driver OpenCL 2.0 del Adreno 660 no compila los kernels GPU, lo que domina el tiempo total cuando el prompt es nuevo (72-177 s).
- La gestión de contextos QNN obliga a encadenar procesos trabajadores y a reiniciar el DSP al liberar contextos, con sobrecarga de carga de ~1,7 s por trabajador.
- No se declaran sesgos conocidos, riesgos de alucinación específicos ni lista de idiomas soportados; al ser un modelo de generación de imagen, los riesgos se centran en la fidelidad de la edición y en el uso indebido de imágenes de referencia.
- Licencia Apache 2.0 en el repositorio, pero el modelo base y los componentes de terceros (Qwen3-4B, FLUX.2 VAE, GGUF de leejet) pueden tener condiciones propias que conviene revisar antes de uso comercial.
- El paquete depende de la app AutoDroid Studio para su uso práctico; no se documenta una vía de ejecución alternativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/assassinshadow/FLUX.2-klein-4B-SM8350-NPU
- Modelo base FLUX.2 klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Variante para Snapdragon 8 Gen 1: https://huggingface.co/assassinshadow/FLUX.2-klein-4B-SM8450-NPU
- Codificador de texto Qwen3-4B GGUF: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- GGUF de referencia de FLUX.2 klein 4B: https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF
- AutoDroid Studio (Google Play): https://play.google.com/store/apps/details?id=com.assassinshadow.aiserver
