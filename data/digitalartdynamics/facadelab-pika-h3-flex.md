# digitalartdynamics/facadelab-pika-h3-flex

## Resumen

`digitalartdynamics/facadelab-pika-h3-flex` es un espejo (mirror) no oficial del adaptador LoRA `pika_h3_flex_fl2va_comfy_bf16.safetensors`, extraido del repositorio `Pika-Labs/Pika-H3-Flex` en el commit `ca45d99f9b1d1859ffb9dc1cd6bfaaa994257f56`. El archivo es una copia byte a byte del original publicado por Pika Labs (Mellis, Inc.) y se distribuye para que FacadeLab Studio (Digital Art Dynamics) pueda descargarlo al activar la opcion "6 steps" sobre el modelo base MiniMax H3.

No se trata de un modelo fundacional ni de un LLM de texto: es un adaptador de tipo LoRA en formato safetensors y precision bf16, de aproximadamente 1,96 GB (1.956.172.176 bytes), pensado para ser cargado junto al modelo base MiniMax H3 en flujos de ComfyUI. Su relevancia es operativa: permite reproducir de forma verificable (con hashes SHA-256 publicados) el adaptador usado por una aplicacion concreta, sin modificar el archivo original.

La ficha se limita a lo que declara la model card del espejo; el autor no publica detalles de arquitectura, entrenamiento, benchmarks ni requisitos de hardware especificos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (FL2VA) sobre el modelo base MiniMax H3; arquitectura del adaptador no disponible |
| Parametros totales | No disponible (peso del archivo: 1.956.172.176 bytes, ~1,96 GB en bf16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (unico formato publicado en este espejo) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (`license: other`, `license_name: minimax-h3-community`) |
| Formato de pesos | safetensors (`comfy/loras/pika_h3_flex_fl2va_comfy_bf16.safetensors`) |

## Arquitectura y entrenamiento

El repositorio contiene unicamente un adaptador LoRA denominado FL2VA, distribuido con nombres compatibles con ComfyUI (`comfy/loras/...`). La model card no describe la arquitectura interna del adaptador ni la del modelo base MiniMax H3: solo indica que el adaptador es un "Model Derivative" de MiniMax H3, con copyright de Mellis, Inc. (2026), y que el aviso de modificacion viaja dentro de los metadatos del propio archivo safetensors.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. El espejo tampoco modifica el archivo: la integridad se garantiza mediante los SHA-256 publicados en la model card y los ficheros `upstream/SHA256SUMS` y `upstream/comfy/SHA256SUMS` incluidos en el repositorio.

## Capacidades

- Carga como LoRA en ComfyUI junto al modelo base MiniMax H3 (nombres de fichero y ruta compatibles con ComfyUI).
- Activacion de la opcion "6 steps" de FacadeLab Studio, segun declara el autor del espejo.
- Generacion de texto, razonamiento, codigo, matematicas, vision o audio: no disponible (la model card no describe capacidades del adaptador ni del modelo base).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Reproducibilidad de pipelines de ComfyUI: usar el espejo para fijar una version concreta del adaptador (commit `ca45d99f...`) y verificar su integridad con el SHA-256 `68783e6447696ec365d13c0554941e070bee4cfea13c37da52498ec4f9a53f89` antes de cargarlo en produccion.
- Despliegue en FacadeLab Studio: el autor declara que la aplicacion descarga este archivo para la opcion "6 steps" de MiniMax H3; el espejo sirve como origen controlado por Digital Art Dynamics.
- Auditoria de licencias: el repositorio incluye `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICES.md` con hashes propios, lo que facilita revisar el cumplimiento de la MiniMax H3 Community License antes de distribuir un pipeline.
- Archivado a largo plazo: al ser una copia byte a byte con sumas de verificacion publicadas, sirve como respaldo si el repositorio upstream `Pika-Labs/Pika-H3-Flex` cambia o desaparece.
- Integracion en entornos con espejos internos: equipos que replican artefactos de Hugging Face en infraestructura propia pueden usar este repo como fuente verificable del LoRA.
- Validacion de cadena de custodia: comparar los ficheros `upstream/SHA256SUMS` con los del repositorio original para confirmar que no hubo manipulacion durante la copia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El archivo del adaptador ocupa ~1,96 GB en bf16; el consumo total dependera del modelo base MiniMax H3, que no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base).
- Opciones de despliegue: ComfyUI (ruta `comfy/loras/`) y FacadeLab Studio; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `digitalartdynamics/facadelab-pika-h3-flex` (este repo) | Espejo de LoRA FL2VA | ~1,96 GB en bf16 | No disponible | MiniMax H3 Community License | Hugging Face (0 descargas, 0 likes) |
| `Pika-Labs/Pika-H3-Flex` (upstream) | Repositorio original del LoRA | No disponible | No disponible | MiniMax H3 Community License | Hugging Face (commit `ca45d99f...`) |
| MiniMax H3 (modelo base) | Modelo base | No disponible | No disponible | MiniMax H3 Community License | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Espejo no oficial: ni Pika (Mellis, Inc.) ni MiniMax respaldan esta copia; el autor lo indica explicitamente.
- Licencia restrictiva: se rige por la MiniMax H3 Community License Agreement, no por una licencia open source permisiva; hay que revisar `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICES.md` antes de cualquier uso comercial o redistribucion.
- Dependencia del modelo base: el adaptador no es autonomo; requiere MiniMax H3 y, segun la model card, esta pensado para la opcion "6 steps" de FacadeLab Studio.
- Sin datos tecnicos: no hay informacion sobre arquitectura, entrenamiento, idiomas, contexto ni benchmarks, lo que impide evaluar su calidad de forma independiente.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible.
- Fecha de creacion declarada: 2026-12-16, segun los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/digitalartdynamics/facadelab-pika-h3-flex
- Repositorio upstream del adaptador: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Commit upstream referenciado: `ca45d99f9b1d1859ffb9dc1cd6bfaaa994257f56`
- Ficheros de integridad incluidos: `upstream/SHA256SUMS`, `upstream/comfy/SHA256SUMS`, `LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md`
