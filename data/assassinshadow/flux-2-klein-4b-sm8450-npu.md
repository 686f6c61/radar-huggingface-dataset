# assassinshadow/FLUX.2-klein-4B-SM8450-NPU

## Resumen

FLUX.2 klein 4B SM8450 NPU es un port compilado del modelo de edición de imágenes FLUX.2 klein 4B de Black Forest Labs para la NPU Hexagon (v69) del SoC Snapdragon 8 Gen 1 (SM8450). No es un checkpoint convencional: el autor (assassinshadow) ha reescrito cada bloque del transformer de difusión y lo ha exportado a ONNX y compilado con QAIRT 2.32 como context binaries QNN en precisión w8a16, de forma que la inferencia se ejecuta en la NPU del teléfono en lugar de en CPU o GPU. El paquete incluye además los grafos de text-to-image (sin imagen de referencia) añadidos el 2026-12-01.

El modelo resuelve dos tareas: edición de imagen guiada por instrucción en lenguaje natural (cambiar pose, ropa, fondo o punto de vista a partir de una foto de referencia) y generación de imagen a partir de texto. La salida está fijada a 512 × 512 píxeles y 4 pasos de denoising; las formas de los tensores, las tablas de modulación y las posiciones están congeladas en tiempo de compilación, lo que es la clave de la aceleración pero también su principal restricción.

La relevancia es práctica: el mismo edit que tarda unos 17 minutos con stable-diffusion.cpp en la GPU del Galaxy S22 Ultra y 31 minutos en su CPU se completa en unos 81 segundos en la NPU, y una generación text-to-image en 75-86 segundos. El codificador de texto es Qwen3-4B cuantizado a Q4_0, ejecutado en GPU vía OpenCL con una versión parcheada de stable-diffusion.cpp. El conjunto pesa unos 9,8 GB y se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (FLUX.2 klein 4B) con codificador de texto Qwen3-4B; bloques compilados como context binaries QNN para Hexagon v69 |
| Parametros totales | 4.022.468.096 (modelo base FLUX.2 klein 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el codificador de texto usa 512 tokens de texto y el transformer 1024 tokens de imagen (formas fijas) |
| Tipos de cuantizacion | w8a16 en los grafos NPU (activaciones de 16 bits, pesos de 8 bits); Q4_0 en el codificador de texto GGUF; flujo residual en float32 en CPU |
| Idiomas soportados | no disponible (las instrucciones se procesan vía Qwen3-4B, multilingüe, pero el autor no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (.bin) + tablas float32 (.raw) + GGUF Q4_0 para el codificador de texto + safetensors para el VAE |

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.2 klein 4B, un transformer de difusión con 5 bloques double-stream (cada uno dividido en mitad de atención y mitad feed-forward) y 20 bloques single-stream, más un VAE codificador y decodificador. Para el port, cada bloque se reescribió para el HTP: los estados ocultos se representan como `[1, C, 1, tokens]`, las capas lineales se convierten en convoluciones 1×1 y los pares rotatorios se permutan dentro de los pesos q/k. Cada bloque se validó contra el bloque equivalente de diffusers, se exportó a ONNX y se compiló con QAIRT 2.32 como w8a16 para v69 con 8 MB de VTCM, calibrado sobre las entradas reales de dos ediciones en float (y tres ejecuciones text-to-image para el segundo conjunto de grafos).

Hay tres decisiones técnicas destacables. Primera, el flujo residual permanece en CPU en float32 porque algunos tokens de texto llevan valores ocultos por encima de 50.000 que ningún tensor de 16 bits puede representar junto al resto; la CPU hace el LayerNorm y la modulación de cada bloque y suma la actualización, mientras la NPU devuelve las actualizaciones con gating. Segunda, en v69 el segundo operando de `softmax(qkᵀ)·v` se convierte a 8 bits, y como algunos tokens dependientes del prompt tienen |v| cercano a 90 frente a ~0,5 del resto, cada grafo divide v en una parte recortada y el resto, cada una con su propia escala de 8 bits. Tercera, el chip solo mantiene unos cuatro grafos en memoria a la vez y liberar un contexto reinicia el DSP, así que cada paso se ejecuta como una cadena de procesos trabajadores de vida corta, cargando el siguiente mientras el actual computa.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni sobre si hubo RLHF o DPO; esos datos corresponden al modelo original de Black Forest Labs y no se detallan en la información proporcionada.

## Capacidades

- Edición de imagen guiada por instrucción: una imagen de referencia más una orden en lenguaje natural produce una imagen editada (giro de vista, nueva pose, cambio de ropa, nuevo entorno).
- Generación text-to-image: los grafos de `npu_t2i/` dibujan una imagen nueva solo a partir de texto, sin imagen de referencia.
- Comprensión de instrucciones en lenguaje natural mediante el codificador Qwen3-4B, que aporta capacidades multilingües al parsing del prompt.
- Ejecución íntegra en dispositivo: no requiere conexión ni servidor; el VAE codificador, el denoising y el VAE decodificador corren en la NPU.
- Integración con la app AutoDroid Studio, que descarga los ficheros y ejecuta el runner (lado CPU, cadena de workers y paso del codificador de texto).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de imagen, no un LLM de propósito general.
- No hay modo thinking, visión de entrada para descripción ni audio.

## Casos de uso

- Edición de fotos en el móvil sin conexión: el usuario elige una foto y escribe "cambia la camiseta a rojo" o "gírame de perfil"; el modelo produce la edición en unos 81 segundos en un Galaxy S22 Ultra, sin enviar la imagen a ningún servidor, lo que es relevante para privacidad.
- Generación de avatares y looks: en el preset de avatar de AutoDroid Studio, el modelo dibuja apariencias, atuendos y poses del personaje a partir de descripciones, útil para apps de personalización.
- Prototipado de variaciones de producto: generar variantes de color, ángulo o contexto de un objeto a partir de una foto de referencia, con la ventaja de que todo ocurre en el dispositivo durante una demostración o visita comercial.
- Creación de contenido para redes en movilidad: iterar sobre una foto propia con instrucciones de estilo o escenario y obtener un resultado en menos de dos minutos sin depender de la nube.
- Pruebas de concepto de inferencia en NPU: sirve como referencia técnica para desarrolladores que quieran compilar sus propios modelos de difusión para Hexagon v69, ya que el autor documenta el proceso completo de conversión.
- Aplicaciones educativas o de investigación sobre eficiencia energética: comparar latencia y consumo de NPU frente a GPU y CPU en el mismo dispositivo (81 s frente a 17 y 31 minutos respectivamente).
- Generación de ilustraciones rápidas en entornos sin conectividad, como field work o dispositivos aislados, con la limitación de 512 × 512 y 4 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo de imagen. Sí hay métricas de fidelidad y latencia frente al modelo float:

| Metrica | Resultado |
|---|---|
| Coseno de predicciones de ruido (4 pasos, edición) | 0,98 → 0,945 |
| PSNR de imagen final de edición vs. float | 23,5 dB (diferencia media 7/255) |
| PSNR del decodificador VAE vs. float | 53,9 dB |
| Coseno de latentes del codificador VAE | 0,9998 |
| PSNR text-to-image vs. float (mismo prompt y ruido) | 18,5-21,8 dB |

| Etapa (Galaxy S22 Ultra, SM8450) | Ubicacion | Tiempo |
|---|---|---|
| Codificador de texto Qwen3-4B (+ carga) | GPU OpenCL | ~17 s |
| Imagen de referencia → latentes (VAE encoder) | NPU | 0,2 s |
| 4 pasos de denoising (30 grafos) | NPU | ~61 s |
| Latentes → imagen (VAE decoder) | NPU | 0,5 s |
| Edición completa 512 × 512 | | ~81 s |
| Text-to-image, 4 pasos | NPU | 36-46 s |
| Imagen text-to-image completa 512 × 512 | | 75-86 s |
| Edición con stable-diffusion.cpp en GPU | GPU | ~17 min |
| Edición con stable-diffusion.cpp en CPU | CPU | ~31 min |

## Requisitos de hardware

- SoC objetivo: Snapdragon 8 Gen 1 (SM8450, Hexagon v69) con 8 MB de VTCM. El Snapdragon 888 y anteriores no pueden cargar los grafos por falta de VTCM; chips más nuevos deberían cargar binarios v69 pero no están probados.
- Almacenamiento: unos 9,8 GB para el conjunto completo, de los cuales 3,6 GB son los grafos de text-to-image.
- Memoria: no se especifica la RAM necesaria; el modelo se probó en un Galaxy S22 Ultra.
- GPU: no se requiere GPU dedicada; el codificador de texto se ejecuta en la GPU integrada vía OpenCL con stable-diffusion.cpp parcheado.
- Opciones de despliegue: exclusivamente el runner de AutoDroid Studio (Android). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que son context binaries QNN más tablas raw, no un checkpoint general.
- Latencia: aproximadamente 81 s por edición y 75-86 s por generación text-to-image a 512 × 512 y 4 pasos; el throughput no se detalla más allá de estos tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| FLUX.2 klein 4B SM8450 NPU (este) | 4,02 B | 512 × 512, 4 pasos, formas fijas | Apache-2.0 | Solo NPU Hexagon v69 vía AutoDroid Studio | ~81 s por edición en S22 Ultra |
| FLUX.2 klein 4B (original) | 4,02 B | resolución y pasos configurables | Apache-2.0 | PyTorch/diffusers en GPU | Referencia float; calidad superior en flexibilidad, sin optimización móvil |
| stable-diffusion.cpp (mismo modelo en GPU/CPU del teléfono) | 4,02 B | 512 × 512 | Apache-2.0 | GPU o CPU del dispositivo | ~17 min en GPU y ~31 min en CPU, mucho más lento que la NPU |

No se dispone de datos de otros ports de difusión para Hexagon v69 en la información proporcionada que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Salida fija de 512 × 512, una sola imagen de referencia (o ninguna con `npu_t2i/`) y exactamente 4 pasos de denoising; posiciones, tablas de modulación y formas de los grafos están congeladas en compilación.
- Las poses se describen con palabras; no hay esqueletos de pose ni control estructural.
- No es un checkpoint de propósito general: requiere el runner de AutoDroid Studio para el lado CPU, la cadena de workers y el paso del codificador de texto.
- Solo probado en Snapdragon 8 Gen 1; el rendimiento en chips más nuevos es desconocido y los antiguos no pueden cargarlo.
- La calidad sigue a FLUX.2 klein 4B a 4 pasos, inferior a la del modelo float con más pasos; el PSNR de 23,5 dB en edición indica diferencias perceptibles aunque visualmente similares.
- Riesgo de alucinación visual y de interpretación errónea de instrucciones ambiguas, inherente a los modelos de difusión guiados por texto.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base, es previsible que reproduzca sesgos de su dataset de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los componentes (FLUX.2 klein 4B y VAE de Black Forest Labs, Qwen3-4B de Alibaba Cloud, conversión GGUF de Unsloth), todas Apache-2.0 según la model card.
- El proceso de compilación depende de QAIRT 2.32 y de un flujo de conversión no trivial; la reproducibilidad para terceros no está garantizada sin el código del runner.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assassinshadow/FLUX.2-klein-4B-SM8450-NPU
- Modelo base FLUX.2 klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- GGUF del codificador de texto (Unsloth): https://huggingface.co/unsloth/Qwen3-4B-GGUF
- GGUF de FLUX.2 klein 4B (leejet): https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF
- App AutoDroid Studio (Google Play): https://play.google.com/store/apps/details?id=com.assassinshadow.aiserver
