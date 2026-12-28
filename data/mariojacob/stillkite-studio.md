# mariojacob/stillkite-studio

## Resumen

Stillkite Studio (ID `mariojacob/stillkite-studio`) no es un modelo de IA generativa en sentido estricto, sino un catalogo firmado de checkpoints de generacion de imagenes para la aplicacion de escritorio Stillkite Studio. El repositorio aloja un manifiesto `models.json` con firmas Ed25519, una lista de checksums SHA-256 y los avisos de licencia, mientras que los pesos reales permanecen en los repositorios de sus publicadores originales (SG161222, Stability AI y el espejo de Stable Diffusion 1.5).

El catalogo agrupa cuatro checkpoints de difusion latente: RealVisXL V5.0 Lightning, SDXL Base 1.0, RealVisXL V5.0 y Stable Diffusion 1.5. La propuesta de valor es operativa: la aplicacion descarga cada checkpoint desde una revision exacta de Hugging Face, verifica tamano y digest SHA-256, y permite generar imagenes en local sin conexion, manteniendo prompts e imagenes en el dispositivo del usuario.

Es relevante ahora porque ejemplifica un patron creciente de distribucion de modelos: catalogos verificables y reproducibles que fijan revisiones concretas y validan integridad criptografica, en lugar de depender de descargas sin control de version. El repositorio tiene 0,0 GB y no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el catalogo agrupa checkpoints de difusion latente SDXL y SD 1.5; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible (los checkpoints listados se distribuyen en FP16; SD 1.5 como EMA only) |
| Idiomas soportados | no disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | model-specific; los checkpoints subyacentes usan Open RAIL++-M (RealVisXL V5.0, RealVisXL V5.0 Lightning, SDXL Base 1.0) y CreativeML Open RAIL-M (Stable Diffusion 1.5) |
| Formato de pesos | SafeTensors (cada entrada es un checkpoint completo con su propio decodificador de imagen) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica modelos propios: actua como capa de catalogo y verificacion sobre checkpoints de terceros. Los cuatro modelos referenciados pertenecen a la familia de difusion latente con arquitectura SDXL (RealVisXL V5.0, RealVisXL V5.0 Lightning y SDXL Base 1.0, todos a 1024 x 1024) y SD 1.5 (512 x 512). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, porque corresponden a las model cards de los publicadores originales.

La innovacion tecnica del repositorio es de infraestructura: Stillkite verifica la firma Ed25519 de `models.json`, comprueba cada archivo descargado contra su tamano esperado y su digest SHA-256, y fija una revision exacta de repositorio para cada checkpoint. La lista de checksums identifica ademas los nombres de archivo exactos para descargas manuales. La variante Lightning de RealVisXL V5.0 esta pensada para 5 pasos de muestreo frente a los 50 de la version regular, lo que reduce el coste de inferencia a cambio de menos pasos de refinamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen en local, sin conexion tras la descarga inicial.
- Cuatro perfiles de generacion diferenciados: pruebas rapidas de iluminacion y angulos de camara (RealVisXL V5.0 Lightning, 5 pasos), paisajes, arquitectura e ilustracion (SDXL Base 1.0, 24 pasos), retratos detallados y fotografia de estudio (RealVisXL V5.0, 50 pasos) y generacion en equipos modestos o CPU (SD 1.5, 24 pasos).
- Resolucion nativa de 1024 x 1024 en los tres checkpoints SDXL y de 512 x 512 en SD 1.5.
- Control de semilla para estudios comparativos de iluminacion y perspectiva.
- Verificacion de integridad criptografica de los pesos descargados (firma Ed25519 y SHA-256).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un pipeline de imagen.

## Casos de uso

- Estudios de iluminacion y perspectiva: con RealVisXL V5.0 Lightning y una semilla fija se pueden comparar variantes de un mismo prompt cambiando solo la direccion y dureza de la luz (por ejemplo, "soft window light from the left" frente a "hard sunlight from the right") en 5 pasos por imagen, lo que permite iterar rapido sobre sombras y reflejos.
- Fotografia de producto y bodegon: RealVisXL V5.0 a 50 pasos esta orientado a fotografia de estudio y retrato detallado, adecuado para generar bodegones con materiales y superficies controladas (ceramica, madera, yeso) a 1024 x 1024.
- Paisajes, arquitectura e ilustracion: SDXL Base 1.0 con 24 pasos cubre estos dominios con un equilibrio razonable entre calidad y coste computacional.
- Generacion en equipos sin GPU dedicada: Stable Diffusion 1.5 a 512 x 512 con 24 pasos es la opcion del catalogo para equipos con 5 GB de VRAM o ejecucion en CPU, util para prototipado y pruebas en portatiles.
- Flujos de trabajo con requisitos de privacidad: al ejecutarse en local y funcionar sin conexion tras la descarga, los prompts y las imagenes no salen del dispositivo, lo que encaja en entornos con datos sensibles o sin acceso a servicios en la nube.
- Distribucion reproducible de modelos en equipos: el catalogo firmado con revisiones fijadas y checksums SHA-256 permite a un equipo de desarrollo desplegar exactamente los mismos pesos en varias maquinas y detectar descargas corruptas o manipuladas.
- Evaluacion comparativa de checkpoints: disponer de las versiones Lightning y regular de RealVisXL V5.0 en el mismo catalogo facilita comparar calidad frente a coste (5 pasos frente a 50) con el mismo prompt y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad de imagen (FID, CLIP score, evaluaciones humanas) ni datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada segun la propia aplicacion: 9 GB de VRAM y 13 GB de RAM para los tres checkpoints SDXL (RealVisXL V5.0 Lightning, SDXL Base 1.0 y RealVisXL V5.0); 5 GB de VRAM y 10 GB de RAM para Stable Diffusion 1.5, con opcion de ejecucion en CPU.
- Tamano de descarga por checkpoint: 6,94 GB para cada uno de los tres SDXL y 4,27 GB para Stable Diffusion 1.5.
- GPU recomendadas: no se especifican modelos concretos; los requisitos de 9 GB de VRAM en SDXL implican GPUs de gama alta de consumo (por ejemplo, RTX 4080/4090) o profesionales (A100, H100) para mayor margen y velocidad. No se confirma compatibilidad con GPUs de 8 GB.
- Stable Diffusion 1.5 cabe en GPUs de consumo de gama media con 5 GB de VRAM y puede ejecutarse en CPU, aunque la propia documentacion advierte de que en CPU el calculo puede tardar considerablemente mas.
- Opciones de despliegue: la aplicacion Stillkite Studio (descarga desde "Stillkite Hub" dentro del generador de imagen local). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la documentacion indica que la velocidad y el uso de memoria reales dependen del hardware, el tamano de imagen y los ajustes.

## Comparativa con modelos similares

| Modelo del catalogo | Publicador | Formato y tamano | Resolucion | Pasos | Licencia |
|---|---|---|---|---|---|
| RealVisXL V5.0 Lightning | SG161222 | SafeTensors FP16, 6,94 GB | 1024 x 1024 | 5 | Open RAIL++-M |
| SDXL Base 1.0 | Stability AI | SafeTensors, 6,94 GB | 1024 x 1024 | 24 | Open RAIL++-M |
| RealVisXL V5.0 | SG161222 | SafeTensors FP16, 6,94 GB | 1024 x 1024 | 50 | Open RAIL++-M |
| Stable Diffusion 1.5 | Robin Rombach y Patrick Esser | SafeTensors EMA only, 4,27 GB | 512 x 512 | 24 | CreativeML Open RAIL-M |

Los dos RealVisXL V5.0 comparten tamano y arquitectura y se diferencian solo en el regimen de muestreo (5 frente a 50 pasos), por lo que funcionan de forma independiente en la aplicacion. Frente a SDXL Base 1.0, los RealVisXL estan orientados a fotografia y retrato, mientras que SDXL Base 1.0 se recomienda para paisajes, arquitectura e ilustracion. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un catalogo. Sin la aplicacion Stillkite Studio o una descarga manual guiada por los checksums, el repositorio por si solo no permite generar imagenes.
- Las licencias de los checkpoints subyacentes (Open RAIL++-M y CreativeML Open RAIL-M) incluyen restricciones de uso en la seccion 5 y el anexo A; es obligatorio revisarlas antes de cualquier uso comercial.
- La licencia del propio repositorio es "model-specific" con enlace a un archivo LICENSE propio, distinto de las licencias de cada checkpoint.
- Riesgo de sesgos y alucinacion visual: no se documentan en este repositorio; la propia model card remite a las model cards de los publicadores para usos previstos, limitaciones y sesgos potenciales.
- Los prompts de ejemplo estan en ingles y no se declaran idiomas soportados; no hay garantia de buen rendimiento con prompts en castellano.
- Los requisitos de 9 GB de VRAM en SDXL excluyen GPUs de consumo de 8 GB o menos, y la ejecucion en CPU de SD 1.5 puede ser muy lenta.
- El repositorio es reciente (creado y actualizado el 2026-12-27), con 0 descargas y 0 likes, por lo que no hay evidencia publica de uso en produccion.
- El campo de pipeline figura como no disponible y la model card marca `inference: false`: no hay inferencia alojada en Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mariojacob/stillkite-studio
- Catalogo firmado (models.json): https://huggingface.co/mariojacob/stillkite-studio/resolve/main/models.json
- Checksums SHA-256: https://huggingface.co/mariojacob/stillkite-studio/raw/main/SHA256SUMS
- Licencias de los modelos: https://huggingface.co/mariojacob/stillkite-studio/raw/main/LICENSE
- RealVisXL V5.0 Lightning: https://huggingface.co/SG161222/RealVisXL_V5.0_Lightning
- SDXL Base 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- RealVisXL V5.0: https://huggingface.co/SG161222/RealVisXL_V5.0
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
