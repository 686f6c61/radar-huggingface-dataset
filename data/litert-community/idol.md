# litert-community/Idol

## Resumen

Idol es un modelo de generacion de 3D Gaussian splats a partir de una sola imagen, desarrollado por speridlabs. Esta ficha corresponde a la version convertida a LiteRT por la comunidad (litert-community) para su ejecucion on-device en Android sobre GPU, transformando una fotografia de un objeto en una representacion 3D completa de 65.536 o 262.144 Gaussianos que puede rotarse, incluyendo las vistas laterales y traseras que no aparecian en la imagen original.

La relevantcia actual radica en que demuestra la viabilidad de ejecutar un pipeline generativo 3D completo (eliminacion de fondo, codificacion de imagen, denoising, decodificadores octree y gaussiano) directamente en un telefono movil sin conexion a servidores, usando LiteRT 2.3.0 y GPUs de dispositivo. El repositorio pesa 6,1 GB e incluye el denoiser con el LoRA idol-turbo (5 pasos, sin guidance), los decodificadores, el VAE encoder de FLUX.2 y BiRefNet para eliminacion de fondo.

La arquitectura concreta no se detalla en la informacion disponible (pipeline image-to-3D con componentes diffusion-based y decodificadores octree/Gaussian), y el contexto, parametros e idiomas no estan publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline image-to-3D con denoiser (difusion, 5 pasos con LoRA idol-turbo), decodificadores octree y gaussiano, VAE encoder y BiRefNet; conversiones a grafos LiteRT ejecutables en Android |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (GPU); sin cuantizacion int8 operativa en las GPU del telefono probado; biRefNet y componentes en CPU |
| Idiomas soportados | no disponible (modelo de vision, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT (TFLite) para CompiledModel; se emite salida .ply |

## Arquitectura y entrenamiento

El modelo base es speridlabs/idol, del que este repositorio es una version cuantizada/convertida. El pipeline incluye: BiRefNet para eliminar el fondo (ejecutado en CPU), DINOv3 ViT-H/16plus como encoder de imagen (en un repositorio separado y gated), el VAE encoder de FLUX.2, un denoiser con LoRA idol-turbo (5 pasos, sin guidance), un decodificador octree y un decodificador gaussiano, cuyo resultado se serializa a .ply.

No se publican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO. Tecnica destacable: la version por defecto comparte un unico grafo para los bloques 1-22 del denoiser y otro para los grafos 1-6 del decodificador gaussiano, copiando los pesos de cada bloque antes de la llamada, lo que reduce el tiempo de compilacion en el dispositivo. La ejecucion es en GPU a FP16 (la primera version usa ademas acumulacion fp32). Se descartaron variantes con pesos int8 (no ejecutan en GPU movil) y embeddings 512x512 (calidad insuficiente).

## Capacidades

- Generacion de 3D Gaussian splats a partir de una unica fotografia de un objeto.
- Renderizacion con vistas rotadas, incluyendo lados y trasera no visibles en la imagen original.
- Eliminacion automatica de fondo de la imagen de entrada (BiRefNet).
- Soporte de dos configuraciones: 65.536 Gaussianos (version por defecto, 2.048 anclas) y 262.144 Gaussianos (carpeta 262k, 8.192 anclas).
- Ejecucion on-device en Android mediante LiteRT CompiledModel sobre GPU.
- No dispone de capacidades de texto, tool calling, agentes ni procesamiento de lenguaje natural.

## Casos de uso

- Prototipado rapido de activos 3D para videojuegos y AR: convertir una foto de un objeto en un splat visualizable en 158 s en un Galaxy S26 para previsualizar modelos sin modelado manual.
- Catalogacion 3D de productos en comercio electronico: el usuario fotografia un articulo y obtiene una vista 3D rotable para la ficha de producto en el dispositivo.
- Aplicaciones de realidad aumentada movil: integrar el splat generado en escenas AR sin depender de servicios en la nube, aprovechando la privacidad del procesamiento local.
- Escaneo de patrimonio o inventario domestico con movil: capturar objetos en una sola foto y generar una representacion 3D sin conexion.
- Asistencia a la accesibilidad y deteccion de objetos: generar vistas alternativas de un objeto para facilitar la comprension espacial en aplicaciones con baja vision.
- Produccion de contenido creativo offline: artistas que trabajan sin internet pueden convertir fotos de referencia en splats a 65.536 Gaussianos con la version por defecto (menor calidad pero mas rapida).
- Investigacion educativa en modelos generativos 3D: analizar la ejecucion de pipelines de difusion y decodificadores gaussianos en hardware movil con metricas de latencia y termica publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de PSNR frente a modelos de referencia, solo calibraciones internas con la salida por defecto del autor. Datos publicados:

| Metrica | Valor |
|---|---|
| PSNR render 4 vistas vs salida por defecto del autor (version por defecto) | 32,3–34,4 dB |
| PSNR render 4 vistas vs salida por defecto del autor (262k) | 41,4–46,6 dB |
| Tiempo foto a .ply, Galaxy S26, telefono frio (por defecto, 65.536 Gaussianos) | 158 s |
| Tiempo foto a .ply, Galaxy S26, telefono frio (262k, 262.144 Gaussianos) | 267 s |
| Tiempo por foto con telefono caliente (thermal status 3, version por defecto) | 329–351 s |
| Tiempo por foto con telefono caliente (thermal status 2, 262k) | 339–449 s |
| Desglose (frio, por defecto) | BiRefNet CPU 7,4 s; DINOv3 10,6 s; VAE encoder 5,2 s; denoiser 5 pasos 119,8 s; octree decoder 9,1 s; Gaussian decoder 5,5 s; PLY writer 0,1 s |
| Memoria pico residente | 5,42 GiB |
| Memoria pico GPU | 5,73 GiB |
| Grafos compilados (inicio + durante foto) | 1 (2 s) + 19 (20 s) |

## Requisitos de hardware

- VRAM/memoria: 5,42 GiB de memoria residente y 5,73 GiB de memoria GPU en pico (Galaxy S26), requisito real de dispositivo movil con al menos ~6 GiB disponibles.
- No cabe en GPU de consumo como RTX 4090 para este formato concreto, aunque el modelo base speridlabs/idol podria ejecutarse en GPU de escritorio usando pesos originales no disponibles en esta fuente.
- Hardware probado: Samsung Galaxy S26 (SM-S942Q) con LiteRT 2.3.0; GPU movil a FP16.
- Opciones de despliegue: aplicacion Android incluida en `android/` y runner Python; LiteRT CompiledModel; no consta soporte de vLLM, llama.cpp u Ollama (no es un modelo de lenguaje).
- Latencia: 158 s en telefono frio con la version por defecto; en torno a 330-450 s en telefono caliente; el denoiser consume la mayor parte (120-280 s).
- Nota importante: en la variante 262k el GPU usa FP16 con acumulacion fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida 3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Idol (esta version) | no disponible | no disponible | 65.536 o 262.144 Gaussianos | Apache 2.0 | Hugging Face, Android on-device |
| speridlabs/idol (base) | no disponible | no disponible | 262.144 Gaussianos por defecto | no disponible | Hugging Face |
| speridlabs/idol-turbo (LoRA) | no disponible | no disponible | LoRA acelerador (5 pasos) | no disponible | Hugging Face |
| Otros modelos image-to-3D (TRELLIS, TripoSR, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No constan comparativas publicadas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion visual: el splat genera las vistas no visibles de la imagen original por inferencia, por lo que las superficies ocultas son sintetizadas y pueden no corresponder al objeto real.
- El encoder DINOv3 ViT-H/16plus se aloja en un repositorio separado y con acceso restringido (gated) bajo su propia licencia, por lo que no todo el pipeline queda bajo Apache 2.0.
- Degradacion termica: en uso continuado (12 minutos), el rendimiento cae de 158 s a 329-351 s por throttling de GPU movil.
- La version por defecto tiene calidad notablemente inferior a la del autor (32,3-34,4 dB PSNR frente a 41,4-46,6 dB en la variante 262k).
- Pesos int8 no ejecutan en GPU movil; la compilacion para NPU del denoiser no funciona en el Galaxy S26.
- La entrada de resolucion 512x512 produce calidad insuficiente (13,5-22,9 dB) frente al umbral de 25 dB.
- Licencia Apache 2.0 en el repositorio, pero verificar compatibilidad de la licencia del DINOv3 gated para uso comercial completo.
- Requiere al menos ~6 GiB de memoria de dispositivo; no es apto para telefonos de gama baja.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Idol
- Modelo base: https://huggingface.co/speridlabs/idol
- LoRA acelerador: https://huggingface.co/speridlabs/idol-turbo
- Encoder DINOv3 (gated): https://huggingface.co/litert-community/DINOv3-ViT-H16plus-Idol-LiteRT
