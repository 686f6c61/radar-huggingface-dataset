# Esposter/image-studio

## Resumen

Esposter Image Studio es un paquete de artefactos ONNX derivados de Neta Lumina v1.0, preparados para ejecutar generación de imágenes texto-a-imagen íntegramente en el navegador mediante WebGPU y ONNX Runtime Web. No es un modelo original, sino una build derivada: el denoiser (Neta Lumina), el codificador de texto (Gemma 2 2B) y el autoencoder (el de FLUX.1-schnell) han sido convertidos a ONNX y, en el caso del denoiser y del codificador de texto, cuantizados a int8.

El objetivo es que una página web pueda generar imágenes aprovechando la GPU del propio usuario sin enviar datos a servidores externos. El repositorio pesa 6,7 GB y los archivos están troceados en fragmentos de como máximo 16 MiB, nombrados por el SHA-256 de su contenido para garantizar inmutabilidad. La versión de la build se resuelve mediante un archivo de bloqueo (`imageStudioLock.json`) alojado en el repositorio de Esposter en GitHub.

La relevancia de este paquete es de despliegue: demuestra un pipeline completo de difusión en cliente con cuantización int8 y particionado de pesos, útil para aplicaciones web con requisitos de privacidad o sin backend de inferencia. La licencia es mixta (Apache-2.0 para denoiser y autoencoder; términos de Gemma para el codificador de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión texto-a-imagen (denoiser Neta Lumina + codificador de texto Gemma 2 2B + autoencoder de FLUX.1-schnell), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (denoiser y codificador de texto); autoencoder sin cuantizar indicado |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el codificador es Gemma 2 2B) |
| Licencia | Apache-2.0 (denoiser y autoencoder) + Gemma Terms of Use y Gemma Prohibited Use Policy (codificador de texto) |
| Formato de pesos | ONNX, troceado en fragmentos de como máximo 16 MiB, nombrados por SHA-256 |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo: es una conversión y empaquetado de tres componentes. El denoiser es Neta Lumina v1.0, un modelo de difusión para texto-a-imagen, convertido a ONNX y cuantizado a int8. El codificador de texto es Gemma 2 2B con su tokenizador, también convertido a ONNX y cuantizado. El autoencoder (VAE) proviene de FLUX.1-schnell y se convierte a ONNX sin mención de cuantización. Además se incluye el binario wasm de ONNX Runtime Web con soporte WebGPU, troceado en partes.

El particionado en fragmentos de 16 MiB y el nombrado por hash del contenido son decisiones de empaquetado orientadas a CDN y caché: el nombre de un archivo no cambia lo que sirve. La build concreta se determina mediante `imageStudioLock.json`. No se proporcionan datos sobre el dataset de entrenamiento de Neta Lumina, el número de pasos de difusión, el scheduler ni hiperparámetros de muestreo en la información disponible.

## Capacidades

- Generación de imágenes texto-a-imagen en el navegador mediante WebGPU.
- Ejecución en cliente con ONNX Runtime Web: la inferencia ocurre en la GPU del usuario, sin backend remoto.
- Pipeline completo: tokenización y codificación de texto (Gemma 2 2B), denoising (Neta Lumina) y decodificación a imagen (VAE de FLUX.1-schnell).
- Carga por fragmentos de como máximo 16 MiB con verificación por nombre SHA-256.
- Resolución de versión de build mediante archivo de bloqueo (`imageStudioLock.json`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; el paquete es exclusivamente texto-a-imagen.
- Soporte multilingüe: no disponible (no se especifica).

## Casos de uso

- Generación de imágenes en aplicaciones web sin backend: la página carga los fragmentos ONNX y ejecuta la difusión en la GPU del cliente vía WebGPU, eliminando costes de servidor de inferencia y latencia de red en la generación.
- Herramientas creativas con requisito de privacidad: al no enviar prompts ni imágenes a un servidor, encaja en flujos donde el contenido del usuario no debe salir del dispositivo.
- Prototipado de funciones de imagen en productos SaaS: permite añadir generación de imágenes a una web estática o a una app de escritorio basada en web sin desplegar infraestructura de GPU.
- Aplicaciones offline o de baja conectividad: una vez cacheados los fragmentos (6,7 GB en total), la generación puede funcionar sin conexión si el navegador y el dispositivo lo permiten.
- Demos y portfolios interactivos: el particionado por hash y el lock file facilitan servir builds reproducibles desde CDN con caché agresiva.
- Investigación sobre cuantización int8 en difusión: el paquete permite comparar la calidad de Neta Lumina en ONNX int8 frente al checkpoint original en el repositorio de Neta Lumina.
- Integración en editores de imagen basados en navegador: el pipeline separado (text encoder, denoiser, VAE) permite reutilizar componentes, por ejemplo el VAE de FLUX.1-schnell para decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 6,7 GB; el denoiser está cuantizado a int8, lo que reduce el peso respecto al checkpoint original, pero no se indica el consumo en ejecución.
- GPU recomendadas: no disponible. El requisito funcional es un navegador con soporte WebGPU y una GPU compatible con WebGPU.
- GPU de consumo: no se confirma compatibilidad con modelos concretos (RTX 4090, etc.); depende del soporte WebGPU del navegador y del driver.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en el navegador; los artefactos ONNX también podrían ejecutarse con otros runtimes ONNX, aunque el paquete está orientado a `onnxruntime-web`.
- Latencia y throughput: no disponible.
- Almacenamiento: 6,7 GB para el conjunto completo de fragmentos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esposter Image Studio | Paquete ONNX int8 para navegador (WebGPU) derivado de Neta Lumina | no disponible | no disponible | Apache-2.0 + Gemma Terms | Hugging Face (Esposter/image-studio) |
| Neta Lumina (neta-art/Neta-Lumina) | Modelo de difusión texto-a-imagen original | no disponible | no disponible | Apache-2.0 | Hugging Face (checkpoints originales) |
| FLUX.1-schnell | Modelo de difusión texto-a-imagen (fuente del VAE) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación relevante es con Neta Lumina original: Esposter Image Studio no sustituye al checkpoint, sino que ofrece una build ONNX int8 troceada para ejecución en navegador. Para checkpoints y evaluación de calidad debe usarse el repositorio original de Neta Lumina. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es el modelo original: es una build derivada; para checkpoints y referencia de calidad hay que acudir a neta-art/Neta-Lumina.
- Licencia mixta: el codificador de texto Gemma 2 2B está sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy, que se aplican a cualquier uso y copia; descargarlo implica aceptar esos términos. El uso comercial debe revisarse contra ambas licencias.
- Requiere WebGPU: sin soporte WebGPU en el navegador o el dispositivo, el pipeline no funciona según lo documentado.
- Tamaño elevado para cliente: 6,7 GB de descarga y caché, con fragmentos de hasta 16 MiB; impacto en almacenamiento y tiempo de primera carga.
- Calidad tras cuantización int8: no se publican métricas de degradación frente al modelo original.
- Riesgo de alucinación visual y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad prompt-imagen para esta build.
- Idiomas soportados no especificados; el comportamiento multilingüe depende de Gemma 2 2B y de Neta Lumina.
- Sin benchmarks ni datos de latencia publicados; no apto para planificación de capacidad en producción sin medición propia.
- El nombre de los archivos es el SHA-256 de su contenido: cualquier cambio de build requiere actualizar el lock file; no se debe asumir estabilidad de nombres entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Esposter/image-studio
- Modelo base (Neta Lumina): https://huggingface.co/neta-art/Neta-Lumina
- Repositorio Esposter (lock file y código): https://github.com/Esposter/Esposter
- Sitio de Esposter: https://esposter.com
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use
- Licencias del paquete: https://huggingface.co/Esposter/image-studio/blob/main/README.md#licences
