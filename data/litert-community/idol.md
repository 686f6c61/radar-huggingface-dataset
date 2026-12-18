# litert-community/Idol

## Resumen

Idol es un modelo de generacion de 3D Gaussian splats a partir de una sola fotografia de un objeto, desarrollado originalmente por speridlabs y empaquetado por litert-community para su ejecucion en dispositivos Android mediante LiteRT. El pipeline completo transforma una imagen 2D en una representacion 3D navegable que incluye las superficies no visibles en la fotografia original, generando 262.144 Gaussianas en su configuracion por defecto o 65.536 en la variante optimizada para velocidad.

Esta ficha cubre la conversion a LiteRT del modelo base `speridlabs/idol` combinado con el LoRA `idol-turbo` (5 pasos de denoising sin guidance), junto con los decodificadores de octree y de Gaussianas, el encoder VAE de FLUX.2 y el eliminador de fondo BiRefNet. El encoder de imagenes DINOv3 se distribuye por separado en un repositorio con acceso restringido.

Su relevancia radica en que demuestra que la generacion image-to-3D con Gaussian splatting puede ejecutarse completamente en un telefono movil de gama alta (Galaxy S26, Pixel 11 Pro) sin conexion a servidores, en tiempos de 158 a 267 segundos en frio, con un consumo de memoria pico de aproximadamente 5,4 GiB en RAM y 5,7 GiB en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (denoiser con LoRA idol-turbo) + decodificadores de octree y Gaussianas + encoder VAE FLUX.2 + BiRefNet + encoder DINOv3 (repo separado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; modelo image-to-3D) |
| Tipos de cuantizacion | FP16 (GPU), con acumulacion fp32 en la variante 262k; int8 probado sin exito en GPUs moviles |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (graphs para `CompiledModel`), convertidos con litert-torch |

## Arquitectura y entrenamiento

Idol es un pipeline de generacion 3D compuesto por varias redes encadenadas: un eliminador de fondo BiRefNet (ejecutado en CPU), un encoder de imagenes DINOv3 (en repositorio separado y con acceso restringido), un encoder VAE basado en FLUX.2, un denoiser de difusion con el LoRA `idol-turbo` que opera en 5 pasos sin classifier-free guidance, un decodificador de octree que produce 2.048 u 8.192 anclas y un decodificador de Gaussianas que emite 65.536 o 262.144 Gaussianas. La salida se serializa como archivo `.ply`.

La conversion a LiteRT emplea grafos compartidos: en la forma por defecto, los bloques 1-22 del denoiser comparten un unico grafo y los grafos 1-6 del decodificador de Gaussianas comparten otro, de modo que la aplicacion copia los pesos de cada bloque antes de cada llamada. Esto reduce el numero de compilaciones (1 grafo al arrancar la app y 19 durante la generacion de la primera foto) a cambio de una fidelidad algo menor frente a la salida de referencia del autor. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni si hubo RLHF o DPO; el modelo base `speridlabs/idol` no detalla estos datos en la informacion proporcionada.

## Capacidades

- Generacion de 3D Gaussian splats a partir de una unica fotografia de un objeto.
- Inferencia de geometria y apariencia en las caras no visibles de la fotografia original (el splat puede rotarse completamente).
- Eliminacion automatica de fondo mediante BiRefNet integrado en el pipeline.
- Generacion de 65.536 Gaussianas (forma por defecto) o 262.144 Gaussianas (forma `262k/`, configuracion por defecto del autor).
- Ejecucion completamente on-device en Android mediante LiteRT `CompiledModel`, con soporte de GPU (FP16) y CPU (BiRefNet).
- Salida en formato `.ply` estandar, compatible con visores de Gaussian splatting.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica a este tipo de modelo).

## Casos de uso

- **Captura 3D de producto en tienda o almacen**: un operario fotografia un articulo con el movil y la app genera un splat 3D navegable en menos de 3 minutos, util para catalogos e-commerce sin necesidad de escaneres dedicados.
- **Prototipado rapido de assets 3D para videojuegos**: artistas pueden obtener una base 3D a partir de una referencia fotografica y refinar despues en herramientas de modelado, acelerando la fase de bloqueo.
- **Realidad aumentada en movil**: el splat generado en el propio dispositivo puede superponerse en escenas AR sin subir la imagen a un servidor, preservando la privacidad del usuario.
- **Inventario y documentacion de patrimonio**: fotografiar piezas de museo o elementos arquitectonicos para generar representaciones 3D ligeras que se pueden rotar y compartir.
- **Asistentes de compra en aplicaciones**: integracion en apps de comercio electronico para que el usuario vea un objeto desde angulos que no aparecen en la foto del vendedor.
- **Generacion de contenido para redes sociales**: creadores que quieren publicar modelos 3D interactivos de objetos cotidianos sin equipo profesional.
- **Pruebas de concepto en investigacion de Gaussian splatting**: el repositorio incluye un runner en Python y una app Android de ejemplo, utiles para evaluar la viabilidad de pipelines on-device.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y fidelidad en dispositivos reales, no benchmarks academicos estandar.

| Metrica | Forma por defecto (raiz) | Forma 262k (`262k/`) |
|---|---|---|
| Gaussianas por splat | 65.536 (2.048 anclas) | 262.144 (8.192 anclas) |
| Precision GPU | FP16 | FP16 con acumulacion fp32 |
| Galaxy S26, primera foto en frio | 158 s | 267 s |
| Galaxy S26, telefono caliente (thermal status 3) | 329-351 s | 339-449 s |
| Pixel 11 Pro, primera foto en frio | 343 s | No medido |
| PSNR 4 vistas frente a salida del autor | 32,3-34,4 dB | 41,4-46,6 dB (38,7-45,0 dB en 3 fotos de FLUX.2 klein 4B) |

Desglose de tiempos en Galaxy S26 (primera foto en frio, forma por defecto): eliminacion de fondo 7,4 s (CPU), encoder DINOv3 10,6 s, encoder VAE 5,2 s, denoiser 5 pasos 119,8 s, decodificador de octree 9,1 s, decodificador de Gaussianas 5,5 s, escritura PLY 0,1 s. Memoria pico: 5,42 GiB en RAM (VmHWM) y 5,73 GiB en GPU (kgsl).

## Requisitos de hardware

- **VRAM / memoria GPU**: aproximadamente 5,73 GiB de pico en GPU movil (kgsl) para la forma por defecto; 5,42 GiB de RAM pico.
- **GPU recomendadas**: Galaxy S26 (SM-S942Q) y Pixel 11 Pro son los dispositivos medidos. No se han publicado mediciones en GPUs de escritorio ni en aceleradores como A100, H100 o RTX 4090.
- **Consumer GPU**: el modelo esta orientado a GPU integradas en moviles Android; no hay datos de ejecucion en GPUs de consumo para escritorio.
- **Opciones de despliegue**: LiteRT `CompiledModel` en Android (app de ejemplo en `android/`), runner en Python incluido en el repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo image-to-3D).
- **Latencia y throughput**: 158 s por splat en frio en Galaxy S26; 329-351 s en caliente; 343 s en Pixel 11 Pro. El telefono limita la frecuencia de GPU de 1.300 a 500 MHz durante la generacion por throttling termico.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La comparativa interna entre las dos formas del propio modelo se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- La forma por defecto sacrifica fidelidad frente a la salida de referencia del autor (32,3-34,4 dB de PSNR frente a 41,4-46,6 dB en la forma 262k), por lo que no es adecuada si se requiere maxima calidad visual.
- El rendimiento depende fuertemente del estado termico del dispositivo: en un telefono caliente los tiempos se duplican o triplican.
- La cuantizacion a int8 no funciono en las GPUs de los telefonos probados; la compilacion del denoiser para la NPU del Galaxy S26 tampoco tuvo exito.
- Una entrada de 512 x 512 hace que incluso el pipeline PyTorch del autor no alcance el umbral de 25 dB (13,5-22,9 dB), por lo que se requiere entrada de 1.024 x 1.024.
- El encoder DINOv3 esta en un repositorio separado con acceso restringido y licencia propia, lo que anade una dependencia externa al despliegue.
- El modelo esta entrenado para fotografias de un unico objeto; no se documenta comportamiento en escenas con multiples objetos o fondos complejos mas alla de lo que resuelve BiRefNet.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio de DINOv3 tiene su propia licencia que debe revisarse por separado.
- No se dispone de informacion sobre sesgos, alucinaciones geometricas o calidad en categorias de objetos no representadas en el entrenamiento.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/Idol
- Modelo base: https://huggingface.co/speridlabs/idol
- LoRA turbo: https://huggingface.co/speridlabs/idol-turbo
- Encoder DINOv3 (acceso restringido): https://huggingface.co/litert-community/DINOv3-ViT-H16plus-Idol-LiteRT
