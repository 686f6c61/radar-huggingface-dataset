# AXERA-TECH/MiniMax-H3-AX8860

## Resumen

MiniMax-H3-AX8860 es un paquete de pesos y kernels del modelo generativo de vídeo MiniMax-H3, adaptado por AXERA-TECH para ejecutarse íntegramente sobre la NPU AX8860 de AXERA. El modelo original es un sistema multimodal de difusión (DiT) que genera vídeo y audio estéreo sincronizado a partir de texto, una imagen de primer fotograma o hasta tres imágenes de referencia. Esta versión no es un modelo nuevo, sino una conversión de despliegue: el text encoder, el vision encoder, el DiT y los VAE de vídeo y audio se ejecutan todos en la NPU, con muestreo destilado de 4 pasos y sin CFG.

El interés de esta ficha es doble. Por un lado, documenta la variante de inferencia edge/NPU de un modelo de vídeo de gran tamaño, con cifras concretas de latencia y memoria (por ejemplo, 520 s para un clip de 5 s a 768p 16:9 con un pico de 39,0 GiB de memoria NPU). Por otro, sirve como referencia de cómo se empaqueta un pipeline de difusión completo (texto, visión, DiT y VAE) para hardware no-GPU, con binarios precompilados para aarch64 y servidor HTTP incluido.

La relevancia actual está en que permite desplegar generación de vídeo con audio en placas con NPU, sin GPU dedicada, manteniendo la paridad de resolución 768p con la versión oficial. El repositorio ocupa 48,4 GB e incluye dos directorios de modelo independientes: uno para texto-a-vídeo y primer fotograma-a-vídeo, y otro para referencia-a-vídeo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con text encoder, vision encoder (ViT), VAE de vídeo y VAE de audio; ejecución completa en NPU |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (limitada por la longitud de secuencia del DiT; con 2-3 imágenes de referencia a 768p se supera el límite actual) |
| Tipos de cuantización | no disponible (kernels precompilados para AX8860; no se documentan formatos de cuantización) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | other (pesos propiedad de MiniMax; uso sujeto a la licencia del repositorio upstream de MiniMax-H3) |
| Formato de pesos | kernels y manifiestos propietarios en `axmodels/`, pesos en `dit/`, `text_encoder/`, `vit/`, `vae/`; binarios aarch64 en `bin/` |
| Resolución de salida | 768p (1536×672, 1344×768, 1024×768, 768×768, 768×1024, 768×1344) y 480p solo 16:9 (864×480) |
| Duración | 3 s (73 fotogramas) y 5 s (124 fotogramas) |
| Frecuencia de vídeo | 24 fps |
| Audio | 32 kHz estéreo |
| Pasos de muestreo | 4, sin CFG |
| Tamaño del repositorio | 48,4 GB |
| Hardware objetivo | AXERA AX8860 (4 núcleos NPU, SDK 0.6.0) |

## Arquitectura y entrenamiento

El pipeline es un sistema de difusión condicionada por texto e imagen. El text encoder procesa el prompt, el vision encoder (ViT) codifica las imágenes de primer fotograma o de referencia, y un DiT realiza la denoización en 4 pasos destilados sin classifier-free guidance. Los latentes resultantes se decodifican con un VAE de vídeo y un VAE de audio, produciendo un MP4 con vídeo H.264 y audio AAC estéreo a 32 kHz. La adaptación de AXERA consiste en compilar todos estos componentes a kernels ejecutables en la NPU AX8860, con un manifiesto `axdiffusion.json` que describe el modelo y directorios separados para cada submodelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por preferencias; esos datos corresponden al modelo upstream MiniMax-H3 y no se detallan en la información proporcionada. La innovación técnica destacable en esta variante es el muestreo destilado de 4 pasos sin CFG, que reduce el coste de inferencia, y la ejecución íntegra en NPU con un consumo de memoria del sistema muy bajo (unos 1,1 GiB de RSS en 768p), trasladando toda la carga a la memoria de la NPU.

## Capacidades

- Generación de vídeo a partir de texto (`txt2video`) con prompt descriptivo.
- Generación de vídeo a partir de una imagen de primer fotograma (`img2video`).
- Generación de vídeo a partir de 1 a 3 imágenes de referencia (`ref2video`), incorporando sujetos y escenas de las referencias.
- Generación de audio estéreo a 32 kHz sincronizado con el vídeo.
- Selección de relación de aspecto: 21:9, 16:9, 4:3, 1:1, 3:4 y 9:16 en 768p; solo 16:9 en 480p.
- Selección de duración: 3 s (73 fotogramas) o 5 s (124 fotogramas).
- Soporte de prompts en chino e inglés.
- Interfaz de línea de comandos, servidor HTTP asíncrono (`/v1/videos`) y página web integrada.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo generativo de vídeo, no un LLM de agentes.

## Casos de uso

- Generación de clips publicitarios cortos: con 768p y 5 s en 16:9, el modelo produce vídeo con audio listo para redes; el tiempo de 520 s por clip en NPU es adecuado para renderizado por lotes en servidor.
- Previsualización de guiones gráficos: a partir de una imagen de primer fotograma, `img2video` anima un storyboard concreto, útil en preproducción audiovisual para validar encuadres antes del rodaje.
- Vídeo con consistencia de personaje: `ref2video` con 1-3 imágenes de referencia mantiene el sujeto y la escena en el clip, aplicable a series de contenido con un mismo personaje o producto.
- Formatos verticales para redes: el preset 9:16 a 768p (768×1344) permite generar contenido para móvil; conviene indicar composición vertical en el prompt para evitar el fallo de orientación documentado.
- Prototipado en hardware edge: al ejecutarse en NPU AX8860 con bajo consumo de memoria del sistema, encaja en despliegues sin GPU dedicada, como servidores de bajo perfil o equipos integrados.
- Automatización vía API: el servidor HTTP asíncrono `/v1/videos` permite integrar la generación en pipelines de contenido, encolando trabajos y recogiendo resultados.
- Generación de audio y vídeo conjuntos: útil para clips con locución o ambiente sonoro, ya que el modelo emite audio estéreo a 32 kHz en el mismo paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de rendimiento publicados son de latencia y memoria en AX8860:

| Tarea (768p, 16:9, 5 s) | Tiempo total | Denoización (4 pasos) | Decodificación de vídeo | Pico de memoria NPU |
|---|---|---|---|---|
| Texto a vídeo | 520 s | 478 s | 41 s | 39,0 GiB |
| Primer fotograma a vídeo | 576 s | 517 s | 43 s | 42,0 GiB |
| Referencia a vídeo (1 imagen) | 575 s | 521 s | 41 s | 41,4 GiB |

| Tarea (480p 16:9) | 3 s | 5 s |
|---|---|---|
| Texto a vídeo | 67 s | 126 s |
| Primer fotograma a vídeo | 73 s | 165 s |
| Referencia a vídeo (1 imagen) | 102 s | 166 s |
| Referencia a vídeo (2 imágenes) | 121 s | no disponible |

Datos adicionales: el arranque con todos los pesos en NPU tarda unos 26 s; la memoria NPU residente tras la carga es de unos 29,5 GiB, con picos de 32-36 GiB en 480p; la codificación VAE de la imagen de primer fotograma o referencia añade 4-6 s al total.

## Requisitos de hardware

- Hardware obligatorio: NPU AXERA AX8860 de 4 núcleos con SDK 0.6.0; no se documenta ejecución en GPU.
- Memoria NPU: unos 29,5 GiB residentes tras la carga; picos de 33,5-39,2 GiB en 768p y 32-36 GiB en 480p.
- Memoria del sistema: unos 1,1 GiB de RSS en 768p, muy baja.
- No cabe en GPU de consumo: el despliegue está atado a la NPU AX8860; no hay rutas documentadas para RTX 4090, A100, H100 ni similares.
- Despliegue: binarios precompilados `axdiffusion-cli` y `axdiffusion-server` para aarch64, más servidor HTTP y página web en el puerto 18500.
- Dependencia externa: `ffmpeg` en el PATH para MP4 H.264/AAC; sin él, la salida es Motion-JPEG AVI y WAV.
- Latencia y throughput: ver tabla de rendimiento; en 480p 16:9 texto a vídeo, 67 s para 3 s y 126 s para 5 s en peticiones consecutivas dentro de un proceso residente.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / duración | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AX8860 | Texto/imagen/referencia a vídeo con audio, DiT | 768p y 480p; 3 s y 5 s; 24 fps; audio 32 kHz | NPU AX8860 | other (upstream MiniMax) | Hugging Face, 48,4 GB |
| MiniMax-H3-Image-AX8860 | Modelo de imagen de la misma familia | no disponible | NPU AX8860 | other | Hugging Face (mismo autor) |
| MiniMax-H3 (upstream) | Texto/imagen a vídeo con audio | 768p oficial | no disponible | licencia upstream MiniMax | Repositorio upstream de MiniMax |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que no es posible comparar calidad de generación.

## Limitaciones y advertencias

- Los pasos de muestreo están fijos en 4; no se documenta la posibilidad de aumentar pasos para mejorar calidad.
- En 480p solo existe la relación de aspecto 16:9.
- En composiciones verticales (3:4, 9:16) con prompts de escenas horizontales, el modelo puede generar el plano tumbado; se recomienda indicar explícitamente composición vertical y sujetos de pie.
- `ref2video` con 2-3 imágenes de referencia solo está validado en 480p 3 s (2 imágenes); a 768p, varias referencias superan la longitud de secuencia máxima actual.
- Solo se documentan prompts en chino e inglés; el rendimiento en castellano no está verificado.
- Riesgo de alucinación visual y de artefactos propios de modelos de difusión; no se documentan sesgos específicos.
- Licencia "other": los pesos son propiedad de MiniMax y el uso comercial queda sujeto a la licencia del repositorio upstream de MiniMax-H3; debe revisarse antes de producción.
- Dependencia de hardware propietario (AX8860) y de binarios aarch64 precompilados; no hay ruta documentada para otros aceleradores.
- El tiempo de generación es alto (520 s para 5 s de vídeo a 768p), lo que limita su uso interactivo y lo orienta a procesamiento por lotes.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-AX8860
- Repositorio del programa de inferencia (C++, CLI, servidor HTTP y web): https://github.com/AXERA-TECH/axdiffusion.cpp
- Documentación de la API HTTP: `docs/api.md` en el repositorio anterior
- Modelo de imagen de la misma familia: https://huggingface.co/AXERA-TECH/MiniMax-H3-Image-AX8860
- Modelo upstream MiniMax-H3: no disponible en la información proporcionada
