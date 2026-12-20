# AXERA-TECH/MiniMax-H3-AX8860

## Resumen

MiniMax-H3-AX8860 es un paquete de despliegue optimizado para ejecutar el modelo de generación de vídeo MiniMax-H3 íntegramente sobre la NPU de cuatro núcleos de los SoC Axera AX8860 y AX8860P, mediante el runtime `axdiffusion.cpp` desarrollado por AXERA-TECH. No se trata de un modelo nuevo, sino de una implementación de inferencia en el borde (edge) que ejecuta toda la cadena —codificador de texto, codificador visual, DiT, VAE de vídeo y VAE de audio— en la NPU, con muestreo destilado de 4 pasos sin CFG y salida simultánea de vídeo a 24 fps y audio estéreo a 32 kHz.

La relevancia de esta ficha radica en que demuestra generación de vídeo con audio en hardware de borde con un presupuesto de memoria muy ajustado: el modo de bajo consumo (`--memory low`) con refinamiento en dos etapas reduce el pico de memoria NPU de 39–42 GiB (modo residente de una etapa) a 8,4–9,9 GiB, con una aceleración de 3,7× en la generación de 5 segundos a 1344×768. El repositorio ocupa 87,0 GB y se distribuye en dos directorios independientes: `MiniMax-H3-AX8860` (texto a vídeo y primer fotograma a vídeo) y `MiniMax-H3-Ref2V-AX8860` (vídeo a partir de imagen de referencia).

El modelo soporta chino e inglés, se publica bajo licencia `other` y se integra con un servidor HTTP con interfaz web incorporada y una API asíncrona `/v1/videos`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE de vídeo y VAE de audio; codificadores de texto y visual ejecutados en NPU |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en FP8 (`dit_fp8/`) y pesos de refinamiento (`refine/`); no se detallan otras cuantizaciones |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | other |
| Formato de pesos | Pesos propietarios del runtime `axdiffusion.cpp`; no se indica safetensors ni GGUF |
| Pipeline | text-to-video |
| Tamaño del repositorio | 87,0 GB |
| Hardware objetivo | SoC Axera AX8860 / AX8860P (NPU de 4 núcleos) |
| Resolución de salida | Hasta 1344×768; 6 relaciones de aspecto oficiales (de 21:9 a 9:16) |
| Duración de vídeo | 5 s (121 fotogramas) y 15 s (361 fotogramas) a 24 fps |
| Audio | Estéreo a 32 kHz generado de forma sincronizada |
| Muestreo | Destilado de 4 pasos, sin CFG |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base MiniMax-H3 (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se detalla es la arquitectura de inferencia: un DiT que opera en espacio latente, acompañado de un VAE de vídeo y un VAE de audio, con codificadores de texto y visual que también se ejecutan en la NPU. La generación utiliza muestreo destilado de 4 pasos sin classifier-free guidance, lo que reduce el número de evaluaciones del DiT por fotograma.

La innovación técnica destacable es el pipeline de refinamiento en dos etapas del modo `--memory low`: la primera etapa genera el vídeo completo (y el audio) a 672×384 en 4 pasos; a continuación se aplica un aumento de resolución 2× en el espacio latente y una etapa de refinamiento a 1344×768 (2 pasos para 5 s, 3 pasos para 15 s), seguida de la decodificación con el VAE de refinamiento. Además, los pesos se cargan por capas desde disco de forma perezosa, lo que permite un arranque en frío de 2–3 s y un consumo en reposo de unos 3 GiB.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de vídeo a partir de primer fotograma (img2video) y de primer y último fotograma (`--last-image`).
- Generación de vídeo a partir de 1–3 imágenes de referencia (modelo independiente `MiniMax-H3-Ref2V-AX8860`, tarea `ref2video`).
- Salida de vídeo a 24 fps y audio estéreo a 32 kHz.
- Resoluciones de 240p, 360p, 480p y 768p, y hasta 1344×768 en modo de dos etapas.
- Seis relaciones de aspecto oficiales, de 21:9 a 9:16 (incluida vertical 9:16).
- Duraciones de 3 s, 5 s y 15 s según el preset.
- Servidor HTTP con interfaz web incorporada y API asíncrona `/v1/videos`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el pipeline es exclusivamente de generación de vídeo.

## Casos de uso

- Generación de vídeo publicitario en el borde: el modo de dos etapas produce clips de 5 s a 1344×768 en unos 140 s con un pico de 8,4 GiB, lo que permite crear piezas promocionales en placas AX8860 sin depender de GPU en la nube.
- Creación de contenido vertical para redes sociales: el preset 9:16 a 768p en modo residente genera clips de 3 s en un único paso, adecuado para publicaciones de formato móvil.
- Animación de imágenes fijas: la tarea `img2video` con primer y último fotograma permite interpolar transiciones de cámara entre dos imágenes, útil para storyboards y previsualización de planos.
- Vídeos de producto a partir de imágenes de referencia: el modelo Ref2V acepta de 1 a 3 imágenes y genera clips de 5 s a 768p, aplicable a catálogos de comercio electrónico.
- Generación de vídeo con audio para formación y presentaciones: la salida simultánea de vídeo a 24 fps y audio a 32 kHz evita un pipeline de posproducción separado en clips de hasta 15 s.
- Prototipado rápido de prompts y composición: los presets de 240p, 360p y 480p (19 s, 39 s y 67 s para 3 s) permiten iterar sobre el texto de entrada antes de lanzar una generación a 768p.
- Servicio de generación de vídeo en red local: el servidor `axdiffusion-server` expone `/v1/videos` de forma asíncrona, lo que permite integrar la generación en aplicaciones internas sin exponer el modelo a Internet.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y memoria del runtime, no benchmarks de calidad del modelo (no hay MMLU, HumanEval ni métricas de FVD). Se reproducen a continuación las cifras de rendimiento publicadas.

Modo de dos etapas con `--memory low` (SDK V0.13.1, AX8860, 4 pasos):

| Tarea | Preset | Tiempo total | Primera etapa (4 pasos) | Ampliación y ajuste | Refinamiento | Decodificación de vídeo | Pico de memoria NPU |
|---|---|---:|---:|---:|---:|---:|---:|
| Texto a vídeo | 5 s 1344×768 (121 fotogramas) | 140 s | 73 s | 5,6 s | 30 s (2 pasos) | 14 s | 8,4 GiB |
| Primer fotograma a vídeo | 5 s 1344×768 (121 fotogramas) | 160 s | 77 s | 5,6 s | 30 s (2 pasos) | 14 s | 9,9 GiB |
| Texto a vídeo | 15 s 1344×768 (361 fotogramas) | 543 s | 297 s | 15 s | 160 s (3 pasos) | 50 s | 9,2 GiB |
| Primer fotograma a vídeo | 15 s 1344×768 (361 fotogramas) | 557 s | 304 s | 15 s | 159 s (3 pasos) | 50 s | 10,7 GiB |

Modo residente de una etapa (SDK V0.13.1, primera petición):

| Tarea | Preset | Tiempo total | Pico de memoria NPU |
|---|---|---:|---:|
| Texto a vídeo | 768p 16:9, 5 s | 521 s | 39,0 GiB |
| Primer fotograma a vídeo | 768p 16:9, 5 s | 581 s | 39–42 GiB |
| Texto a vídeo | 768p 1:1, 3 s | 116 s | 33,5–42,0 GiB |
| Texto a vídeo | 768p 1:1, 5 s | 228 s | 33,5–42,0 GiB |

Presets rápidos de baja resolución (modo residente, SDK V0.6.0):

| Resolución | Duración | Tiempo | Memoria NPU residente |
|---|---:|---:|---:|
| 480p | 3 s | 67 s | 31–36 GiB |
| 480p | 5 s | 126 s | 31–36 GiB |
| 360p | 3 s | 39 s | 31–36 GiB |
| 240p | 3 s | 19 s | 31–36 GiB |

El modo de dos etapas con `--memory low` supone una aceleración de 3,7× y un ahorro de memoria del 78 % frente al modo residente de una etapa para 5 s a 1344×768.

## Requisitos de hardware

- Hardware obligatorio: SoC Axera AX8860 o AX8860P con NPU de 4 núcleos. También existe una variante AXCL para host aarch64 con tarjeta PCIe AX8860, aunque el modo de bajo consumo y los presets de dos etapas solo se han probado en la versión nativa de placa.
- SDK: se recomienda la versión V0.13.1 (versión en la que se midieron el modo de bajo consumo y los presets de dos etapas); el modo residente de una etapa es compatible con V0.6.0 o superior.
- Memoria NPU con `--memory low`: 8,4–10,7 GiB según tarea y duración; en reposo, unos 3 GiB. El sistema operativo del host consume aproximadamente 1,1 GiB.
- Memoria NPU en modo residente de una etapa: 31–42 GiB, lo que exige las configuraciones de mayor capacidad.
- No aplica el concepto de VRAM de GPU: la inferencia se ejecuta en NPU, no en GPU NVIDIA o AMD. No hay datos de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Opciones de despliegue: binarios nativos `bin/native/axdiffusion-cli` y `bin/native/axdiffusion-server` en placa, o `bin/axdiffusion-*` con AXCL en host aarch64.
- Dependencia opcional: `ffmpeg` en la placa para empaquetar MP4 con H.264 y AAC; sin él se generan AVI Motion-JPEG y WAV.
- Arranque en frío del modo de bajo consumo: 2–3 s, gracias a la carga perezosa de pesos por capas desde disco.
- No se publican cifras de throughput más allá de los tiempos totales por clip recogidos en la sección de benchmarks.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La categoría es generación de vídeo texto-a-vídeo con audio sobre hardware de borde, y no se han facilitado parámetros, contexto, resultados de calidad ni licencias de alternativas. Por tanto, la comparativa se marca como no disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AX8860 | no disponible | no disponible | 140 s por clip de 5 s a 1344×768 en AX8860 (modo de dos etapas) | other | Hugging Face, 42.372 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos concretos en la información disponible; es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial.
- Dependencia de hardware propietario: el paquete solo funciona en SoC Axera AX8860/AX8860P (o AXCL en host aarch64 con tarjeta PCIe); no es portable a GPU convencionales.
- El modo de bajo consumo y los presets de dos etapas solo se han validado en la versión nativa de placa; el soporte en AXCL no está confirmado.
- Los tiempos publicados corresponden a la primera petición tras el arranque del proceso; no se documenta el comportamiento en carga sostenida ni con peticiones concurrentes.
- La longitud de contexto, el número de parámetros y la composición del entrenamiento no están disponibles, lo que impide evaluar sesgos del modelo base.
- Solo se declaran chino e inglés como idiomas soportados; no hay información sobre el comportamiento con otros idiomas.
- Los presets de 240p a 480p en modo residente requieren 31–36 GiB de memoria NPU, muy por encima del modo de bajo consumo, lo que limita su uso en placas de menor capacidad.
- No se han publicado métricas de calidad del vídeo generado (FVD, fidelidad al prompt, coherencia temporal), por lo que el rendimiento solo puede evaluarse en términos de latencia y memoria.
- El repositorio completo ocupa 87,0 GB; la descarga selectiva por directorios es necesaria para reducir el espacio en disco.
- Los archivos descargados de Hugging Face carecen de permisos de ejecución; es obligatorio aplicar `chmod +x` antes del primer uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-AX8860
- Runtime `axdiffusion.cpp` (incluye `docs/api.md`): https://github.com/AXERA-TECH/axdiffusion.cpp
- Página corporativa de Axera Semiconductor: https://www.axera-tech.com/en/about
- Web de Axera Semiconductor: https://axera-tech.com/en
