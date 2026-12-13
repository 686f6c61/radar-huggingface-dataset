# BasinShapers/flux2-klein-4b-webgpu

## Resumen

FLUX.2 [klein] 4B for WebGPU es una version cuantizada y reempaquetada del modelo de generacion de imagenes FLUX.2 [klein] 4B de Black Forest Labs, publicada por BasinShapers para ejecutarse integramente en el navegador mediante WebGPU. El paquete esta disenado para el kit de inferencia Kaminos (https://github.com/lyonsno/kaminos) y no requiere computo en servidor: la pagina descarga aproximadamente 3,2 GB (copias gzip de todos los componentes excepto la tabla de embeddings, de la que solo se piden por HTTP range requests las filas que usa el prompt), lo cachea y genera la imagen en la GPU del visitante.

El modelo base es un transformer de flujo rectificado (rectified flow) de 4B parametros para text-to-image, acompanado de un text encoder Qwen3-4B (truncado a las capas 0-26, leyendo los hidden states 9, 18 y 27) y un decodificador VAE. La cuantizacion es solo de pesos (weight-only): las activaciones y el residual stream permanecen en coma flotante, con pesos int4 en las lineales de bloque y en las proyecciones de embedding, modulacion y salida.

Su relevancia es practica: demuestra que un modelo de difusion de 4B puede ejecutarse en hardware de consumo dentro del navegador. En Chrome, una imagen de 512 x 512 a 4 pasos tarda 6-7 segundos en un Apple M4 Max y unos 14 segundos en un Apple M2 Pro de 16 GB; la pagina libera la memoria de trabajo de cada etapa antes de la siguiente, de modo que un Mac de 16 GB genera a 1024 x 1024 sin swapping.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flujo rectificado (rectified flow) para difusion; text encoder Qwen3-4B truncado; VAE decoder |
| Parametros totales | 4B (modelo base); desglose por componente no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; el text encoder se trunca a capas 0-26) |
| Tipos de cuantizacion | int4 (grupo 128, affine) en lineales de bloque del DiT; int4 (grupo 64, affine) en embedders, modulacion y proyecciones de salida; int4 (grupo 128, affine) en el text encoder; variantes 3-bit y 2-bit (grupo 64, affine) para el DiT; normas en f16; cuantizacion solo de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | binarios propios con `manifest.json` por carpeta (shape, formato, offset y SHA-256 por tensor); copias gzip (`.gz`); tabla de embeddings en f16 sin comprimir para range requests |

## Arquitectura y entrenamiento

El modelo base FLUX.2 [klein] 4B es un transformer de flujo rectificado para generacion de imagenes a partir de texto. Esta version mantiene esa arquitectura pero reorganiza los pesos en carpetas por componente: `te/` (text encoder Qwen3-4B con capas 0-26, pesos int4 grupo 128 y normas f16, 1,45 GB), `te/te-embed.bin` (tabla de embeddings de tokens en f16, 0,78 GB), `dit/` (transformer de flujo rectificado con lineales de bloque int4 grupo 128 y embedders, modulacion y proyecciones de salida int4 grupo 64, 2,07 GB), `vae/` (decodificador VAE y estadisticas de batch-norm de latentes, f16 y f32, 0,1 GB) y las variantes `dit-q3/` (3-bit, 1,64 GB) y `dit-q2/` (2-bit, 1,16 GB).

Los cambios respecto al original son de empaquetado e inferencia, no de entrenamiento: cuantizacion y reempaquetado en ficheros por bloque, truncado del text encoder a las capas que usa el pipeline, fusion de proyecciones que comparten entrada (por ejemplo query, key y value) y reordenacion de los pesos de convolucion 3x3 del VAE para ejecucion channels-last. Los codigos de 3 bits se empaquetan 32 por cada tres palabras de 32 bits y los de 2 bits, 16 por palabra. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en el navegador, con resoluciones de 512, 768 y 1024 pixeles.
- Generacion con 4 pasos de muestreo en el ejemplo documentado (512 x 512 en 6-7 s en M4 Max).
- Selector de nivel de compresion ("jank-level") que intercambia el DiT entre `dit/` (Mint, int4), `dit-q3/` (Weathered, 3-bit, visualmente similar) y `dit-q2/` (Off the Rails, 2-bit, borroso y deformado pero reconocible).
- Inferencia completamente local en la GPU del visitante mediante WebGPU, sin computo en servidor.
- Carga selectiva de embeddings por HTTP range requests, solicitando solo las filas que usa cada prompt.
- Gestion de memoria por etapas: libera la memoria de trabajo de cada etapa antes de la siguiente, permitiendo 1024 x 1024 en GPUs de 16 GB.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Demos interactivas de generacion de imagenes sin coste de servidor: la pagina descarga una vez unos 3,2 GB y genera en la GPU del visitante, eliminando el gasto de inferencia en la nube para prototipos y portfolios.
- Aplicaciones de privacidad estricta: al no enviarse el prompt ni los datos a un servidor, encaja en escenarios donde el contenido no puede salir del dispositivo del usuario.
- Herramientas creativas de navegador: integracion del paquete en editores web o widgets que necesitan generar ilustraciones a 512 o 768 pixeles con latencias de segundos en hardware Apple reciente.
- Educacion y experimentacion con cuantizacion: las variantes int4, 3-bit y 2-bit permiten comparar calidad frente a tamano en un mismo pipeline y hardware.
- Prototipado offline-first: la cache del navegador permite seguir generando tras la primera descarga, util en entornos con conectividad intermitente.
- Evaluacion de WebGPU como plataforma de inferencia: sirve como banco de pruebas para medir latencia y consumo de memoria de un modelo de difusion de 4B en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son tiempos de generacion medidos en el navegador:

| Escenario | Hardware | Resolucion | Pasos | Tiempo |
|---|---|---|---|---|
| Chrome | Apple M4 Max | 512 x 512 | 4 | 6-7 s |
| Chrome | Apple M2 Pro 16 GB | 512 x 512 | 4 | ~14 s |
| Chrome | Apple Mac 16 GB | 1024 x 1024 | no disponible | sin swapping (tiempo no disponible) |

## Requisitos de hardware

- Descarga inicial de aproximadamente 3,2 GB (gzip de todos los componentes excepto la tabla de embeddings); el repositorio completo ocupa 17,5 GB.
- VRAM estimada: no disponible de forma explicita; el autor indica que un Mac de 16 GB genera a 1024 x 1024 sin swapping gracias a la liberacion de memoria por etapas.
- GPU recomendadas: Apple M4 Max y Apple M2 Pro (16 GB) verificadas por el autor; no se documentan pruebas en NVIDIA (A100, H100, RTX 4090) ni en otras GPUs.
- Cabe en hardware de consumo con 16 GB de memoria unificada segun el autor; no se confirma en GPUs discretas de consumo.
- Opciones de despliegue: navegador Chrome con WebGPU mediante el kit Kaminos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un pipeline de difusion empaquetado para este runtime.
- Latencia y throughput: 6-7 s por imagen de 512 x 512 a 4 pasos en M4 Max y unos 14 s en M2 Pro 16 GB; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FLUX.2 [klein] 4B for WebGPU (este) | 4B | no disponible | Apache 2.0 | Hugging Face + demo en navegador | Cuantizado int4/3-bit/2-bit, runtime Kaminos WebGPU, ~3,2 GB de descarga |
| black-forest-labs/FLUX.2-klein-4B | 4B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; requiere runtime de difusion convencional |
| Alternativas de difusion de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La variante 2-bit (`dit-q2/`) produce imagenes borrosas y deformadas ("melted"), aunque reconocibles; no es adecuada para produccion cuando se requiera calidad.
- La variante 3-bit (`dit-q3/`) se describe como visualmente similar a int4, pero no se cuantifica la perdida de calidad con metricas.
- La cuantizacion es solo de pesos; las activaciones y el residual stream permanecen en coma flotante, lo que limita el ahorro de memoria frente a esquemas de cuantizacion de activaciones.
- El text encoder esta truncado a las capas 0-26 y solo se leen los hidden states 9, 18 y 27; cualquier uso fuera del pipeline FLUX.2 [klein] previsto no esta soportado.
- Dependencia de WebGPU y de Chrome: no se documenta compatibilidad con otros navegadores ni con GPUs discretas.
- El modelo base es de generacion de imagenes; no se documentan capacidades de texto, codigo, tool calling ni agentes, por lo que no debe evaluarse como modelo de lenguaje.
- Riesgo de sesgos y alucinacion visual inherente al modelo base: no se documentan evaluaciones de sesgo ni de fidelidad prompt-imagen en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base FLUX.2 [klein] 4B y del text encoder Qwen3-4B (tambien Apache 2.0) antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/BasinShapers/flux2-klein-4b-webgpu
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Demo en navegador: https://lyonsno.github.io/kaminos/inference-kit/klein/
- Codigo fuente del modelo en Kaminos: https://github.com/lyonsno/kaminos/tree/main/models/flux2-klein
- Repositorio Kaminos: https://github.com/lyonsno/kaminos
