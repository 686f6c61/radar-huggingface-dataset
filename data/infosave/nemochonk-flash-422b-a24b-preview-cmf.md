# infosave/NemoChonk-Flash-422B-A24B-Preview-cmf

## Resumen

NemoChonk-Flash-422B-A24B-Preview-cmf es un repositorio de pesos preconvertidos en formato CMF v2 (Cortiq Model Format) para el modelo NemoChonk-Flash-422B-A24B-Preview de Mistral AI, junto con su sidecar de vision Pixtral. Lo publica el usuario infosave bajo la libreria `cortiq`, y tambien incluye variantes del modelo hermano NemoChonk-Nano-95B-A7B-Preview. La arquitectura subyacente se identifica como `mistral_large5`, descrita en la model card como combinacion de Wide Residual, Gated Delta Product, DSA Sparse MQA, Shortcut Latent MoE y un encoder de vision Pixtral ViT.

El modelo es un Mixture-of-Experts (MoE) de 422.000 millones de parametros totales con 24.000 millones activos, lo que lo situa en la categoria de modelos frontier de Mistral. El repositorio no contiene pesos en safetensors ni GGUF, sino artefactos `.cmf` cuantizados en `q4tp` (212,74 GiB) y `q2tp-v2` (159,56 GiB), mas un sidecar de vision en F16 de 3,16 GiB. El tamano total del repositorio es de 498,4 GB.

Su relevancia practica es acotada: se trata de una conversion de terceros para un runtime especifico (`cortiq`), no de la publicacion oficial del modelo base. Es util para quien quiera ejecutar NemoChonk-Flash en ese runtime con cuantizacion agresiva y soporte de vision, pero no aporta informacion sobre entrenamiento, benchmarks ni licencia detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral_large5`: Wide Residual + Gated Delta Product + DSA Sparse MQA + Shortcut Latent MoE + Pixtral ViT (vision) |
| Parametros totales | 422B (variante Flash); 95B (variante Nano incluida en el repo) |
| Parametros activos | 24B (Flash); 7B (Nano) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4tp`, `q2tp-v2`; sidecar de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | CMF v2 (`.cmf`), con checksums SHA-256 y archivos `.sha256` |

Artefactos incluidos en el repositorio:

| Archivo | Variante | Tamano (GiB) |
|---|---|---:|
| `NemoChonk-Flash-422B-A24B-Preview-q4tp.cmf` | Flash 422B-A24B (`q4tp`) | 212,74 |
| `NemoChonk-Flash-422B-A24B-Preview-q2tp-v2.cmf` | Flash 422B-A24B (`q2tp-v2`) | 159,56 |
| `NemoChonk-Flash-422B-A24B-Preview.vision.cmf` | Flash 422B Vision Sidecar (F16) | 3,16 |
| `NemoChonk-Nano-95B-A7B-Preview-q4tp.cmf` | Nano 95B-A7B (`q4tp`) | 48,78 |
| `NemoChonk-Nano-95B-A7B-Preview-q2tp-v2.cmf` | Nano 95B-A7B (`q2tp-v2`) | 36,80 |
| `NemoChonk-Nano-95B-A7B-Preview.vision.cmf` | Nano 95B Vision Sidecar (F16) | 3,11 |

## Arquitectura y entrenamiento

La model card describe la arquitectura como `mistral_large5`, integrando componentes heterogeneos: Wide Residual (bloques residuales anchos), Gated Delta Product (mecanismo de estado recurrente con compuertas), DSA Sparse MQA (atencion multi-query dispersa), Shortcut Latent MoE (mezcla de expertos con conexiones de atajo en espacio latente) y un encoder de vision Pixtral ViT servido como sidecar independiente. La combinacion de atencion dispersa y componentes recurrentes sugiere un diseno orientado a reducir coste computacional en contextos largos, aunque la model card no detalla el mecanismo exacto ni la longitud de contexto resultante.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se documenta el proceso de cuantizacion de `q4tp` y `q2tp-v2` mas alla de los nombres de los esquemas. La unica innovacion tecnica verificable en el repositorio es el propio formato CMF v2 y la separacion del encoder de vision en un sidecar F16 que se carga junto al modelo base.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 422B totales con 24B activos.
- Capacidades de vision a traves del sidecar Pixtral ViT (`*.vision.cmf`), que permite pasar imagenes con `--image` en el runtime `cortiq`.
- Soporte de cuantizacion agresiva (`q4tp` y `q2tp-v2`) para reducir huella de memoria frente a pesos en precision completa.
- Carga multi-GPU con reparto de capas (`CMF_NC_SPREAD=all`) y seleccion de dispositivos CUDA (`CMF_CUDA_DEVICES`).
- Verificacion de integridad mediante checksums SHA-256 incluidos por artefacto.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en local con el runtime `cortiq`: cargando `NemoChonk-Flash-422B-A24B-Preview-q4tp.cmf` junto a su sidecar `vision.cmf`, se pueden enviar imagenes y prompts de texto en una sola llamada (`cortiq run ... --image photo.png -p "..."`), lo que sirve para tareas de descripcion, extraccion de informacion o VQA sin depender de APIs externas.
- Despliegue en cluster multi-GPU: el reparto de capas con `CMF_NC_SPREAD=all` y la seleccion explicita de dispositivos permiten distribuir un modelo de 212,74 GiB entre varias GPU, por ejemplo 4x Tesla V100 con NVLink como indica la propia model card.
- Evaluacion de cuantizacion extrema: comparar `q4tp` (212,74 GiB) frente a `q2tp-v2` (159,56 GiB) sobre el mismo modelo base permite medir la perdida de calidad de una cuantizacion de 2 bits en un MoE de 422B, un caso de estudio util para investigadores.
- Prototipado con la variante Nano: `NemoChonk-Nano-95B-A7B-Preview-q4tp.cmf` ocupa 48,78 GiB, lo que hace viable probar la familia NemoChonk en un nodo con menos memoria antes de escalar a la variante Flash de 422B.
- Integracion en pipelines de vision por computador: el sidecar Pixtral ViT en F16 (3,16 GiB) se puede acoplar a un servidor `cortiq` para clasificacion o descripcion de imagenes en lotes, manteniendo el encoder de vision en precision completa mientras el LLM va cuantizado.
- Auditoria de artefactos en produccion: los archivos `.sha256` permiten verificar la integridad de cada `.cmf` antes de cargarlo, un paso recomendable en despliegues automatizados donde los pesos se descargan de terceros.
- Reproduccion de experimentos con modelos Mistral de gran escala: al estar los pesos preconvertidos, se elimina el paso de conversion y se facilita la comparacion entre variantes Flash y Nano bajo el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 212,74 GiB para Flash en `q4tp`, 159,56 GiB para Flash en `q2tp-v2`, 48,78 GiB para Nano en `q4tp` y 36,80 GiB para Nano en `q2tp-v2`, mas 3,16 GiB (Flash) o 3,11 GiB (Nano) del sidecar de vision en F16.
- GPU recomendadas: la model card cita como ejemplo 4x Tesla V100 con NVLink para la variante Nano en `q4tp`; para Flash en `q4tp` se necesita un nodo con al menos 213 GiB de VRAM agregada, lo que apunta a configuraciones de 4x A100 80GB, 4x H100 80GB o 8x GPU de 40GB.
- Cabe en consumer GPU: no para la variante Flash; la variante Nano en `q2tp-v2` (36,80 GiB) tampoco cabe en una RTX 4090 de 24 GB y requiere al menos dos GPU consumer de 24 GB o una GPU profesional de 48 GB.
- Opciones de despliegue: el unico runtime documentado es `cortiq` (repositorio `github.com/infosave2007/cmfpublic`), con variables `CMF_GPU`, `CMF_CUDA_DEVICES` y `CMF_NC_SPREAD`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (CMF) | 422B / 24B | no disponible | CMF v2 | other | Repo de terceros en HF |
| NemoChonk-Nano-95B-A7B-Preview (CMF) | 95B / 7B | no disponible | CMF v2 | other | Incluido en el mismo repo |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | no disponible | no disponible | Modelo base oficial referenciado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | no disponible | no disponible | Modelo base oficial referenciado |

La comparativa se limita a las variantes de la misma familia, ya que no hay datos de benchmarks ni de contexto que permitan contrastar con modelos de otros proveedores.

## Limitaciones y advertencias

- Repositorio de terceros: el autor es `infosave`, no Mistral AI; la conversion a CMF v2 no esta respaldada por el desarrollador original del modelo.
- Licencia `other`: no se especifican los terminos, por lo que el uso comercial queda sujeto a la licencia del modelo base, que no se detalla en la informacion disponible.
- Runtime unico: los pesos `.cmf` solo son utilizables con `cortiq`; no hay conversion documentada a GGUF, safetensors ni otros formatos, lo que limita la portabilidad.
- Cuantizacion agresiva: `q2tp-v2` reduce el peso a 159,56 GiB pero puede degradar la calidad; no se publican evaluaciones comparativas frente a `q4tp`.
- Sin datos de contexto ni de idiomas: no se puede planificar el uso en tareas que dependan de ventanas largas o de cobertura multilingue.
- Sin benchmarks: no hay evidencia publicada del rendimiento del modelo base ni de las versiones cuantizadas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de gran escala sin documentacion de alineamiento, deben asumirse los riesgos habituales.
- Requisitos de memoria muy altos: la variante Flash exige mas de 200 GiB de VRAM agregada, lo que descarta su uso en estaciones de trabajo convencionales.
- Descargas y likes a cero en el momento de la consulta: el repositorio es reciente (creado el 2026-12-17) y no tiene validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/NemoChonk-Flash-422B-A24B-Preview-cmf
- Runtime `cortiq` / formato CMF: https://github.com/infosave2007/cmfpublic
- Modelo base Flash: mistralai/NemoChonk-Flash-422B-A24B-Preview (referenciado en la model card, sin URL directa proporcionada)
- Modelo base Nano: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card, sin URL directa proporcionada)
