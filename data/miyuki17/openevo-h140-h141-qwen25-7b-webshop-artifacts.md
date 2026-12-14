# miyuki17/openevo-h140-h141-qwen25-7b-webshop-artifacts

## Resumen

`miyuki17/openevo-h140-h141-qwen25-7b-webshop-artifacts` es un archivo de artefactos cientificos, no un modelo independiente. Contiene 24 adaptadores PEFT de tipo SD-LoRA (48 ficheros safetensors en total) generados en los experimentos H1.40 y H1.41 del proyecto OpenEvo, todos ellos sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. El repositorio ocupa 3,0 GB y se publica con el objetivo declarado de reproducibilidad byte a byte y auditoria posterior.

El autor (miyuki17) documenta explicitamente que estos pesos no deben interpretarse como una demostracion de eficacia de OpenEvo: la reconciliacion formal de H1.41 marca el selector como `MEASUREMENT_INVALID`, y las afirmaciones de adquisicion, retencion, preservacion, T2 y multigeneracion de H1.40 quedaron sin evaluar. El propio repositorio se clasifica como `LEGACY_UNRESOLVED` y no redistribuye los pesos base de Qwen, las trayectorias originales, los JSONL de replay, el estado del optimizador/RNG ni los datasets.

Su relevancia es, por tanto, forense y metodologica: sirve para auditar un experimento concreto de adaptacion sobre Qwen2.5-7B en el entorno WebShop, no para desplegar un asistente o un agente en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores SD-LoRA/PEFT sobre transformer Qwen2.5-7B-Instruct (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | No disponible (el base Qwen2.5-7B-Instruct tiene 7,6B; el repositorio solo contiene adaptadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible; los artefactos son safetensors en precision de entrenamiento |
| Idiomas soportados | zh, en (segun tags de la model card; el campo `language` de HF solo lista en) |
| Licencia | other (el base Qwen2.5-7B-Instruct se identifica como Apache-2.0; el archivo usa `other` por ser un registro cientifico mixto) |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors` y `openevo_sd_lora_state.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: publica estados de adaptadores SD-LoRA (PEFT) aplicados sobre `Qwen/Qwen2.5-7B-Instruct`, con identidad de contenido base registrada como `0c32faf81d8f2f83cf79860d2a48111f166348d6dd38cd348576d8b3a0141c1e`. Se distribuyen 24 directorios de adaptador: 8 estados secuenciales G2 de la ejecucion `phase-h140-g2-r2-20260820` (procedentes de `formal-g2-training-retry12`), 8 estados `C0_exact_h140` y 8 estados `C1_reset_magnitude` de la ejecucion `phase-h141-magnitude-screen-20260821`.

Cada directorio de adaptador incluye `adapter_config.json`, `adapter_model.safetensors`, `openevo_sd_lora_state.json` y `openevo_sd_lora_state.safetensors`. El manifiesto de nivel superior (`provenance/publication-manifest.json`) registra ruta relativa original, tamano, SHA256 y comprobacion estructural de cabecera safetensors de cada fichero. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. H1.41 se describe como una criba de magnitud del mecanismo actualizador, no como una prueba de transferencia a tareas nuevas, y su selector quedo marcado como `MEASUREMENT_INVALID`.

## Capacidades

- No es un modelo autonomo: las capacidades efectivas dependen del modelo base `Qwen/Qwen2.5-7B-Instruct` sobre el que se cargue el adaptador.
- Los adaptadores estan asociados al entorno WebShop y a tareas de artefactos historicos (`historical-artifact`), segun los tags del repositorio.
- Soporte de tool calling, function calling y agentes: no disponible como capacidad verificada en la informacion proporcionada; depende del base y no hay evaluacion publicada aqui.
- Capacidades multilingues: tags zh y en; el campo `language` de Hugging Face solo declara en.
- Modo thinking, vision o audio: no disponible.
- Carga mediante PEFT contra el base fijado por hash; el estado historico exacto se determina por la ruta del adaptador elegida y los hashes del manifiesto.

## Casos de uso

- Auditoria de reproducibilidad cientifica: cargar cada adaptador contra el base fijado por el hash `0c32faf8...` y verificar que los SHA256 del manifiesto coinciden, para reconstruir el estado exacto de H1.40 y H1.41 en una revision posterior.
- Analisis forense de experimentos fallidos: inspeccionar los estados `C0_exact_h140` y `C1_reset_magnitude` para estudiar por que el selector de H1.41 se marco como `MEASUREMENT_INVALID`, comparando magnitudes de actualizacion entre ambos brazos.
- Estudio de tecnicas SD-LoRA: usar los 24 estados como corpus de referencia para medir como evolucionan los deltas de adaptador a lo largo de 8 pasos secuenciales de entrenamiento G2.
- Comparacion de metodos de actualizacion: contrastar el brazo de reinicio de magnitud frente al brazo exacto sobre el mismo base y el mismo entorno WebShop, con el manifiesto como control de integridad.
- Docencia e investigacion en adaptacion eficiente: emplear el archivo como ejemplo documentado de publicacion de artefactos con procedimiento de verificacion (lectura de vuelta desde Hugging Face y recalculo de SHA256 antes de aceptar la publicacion).
- Trazabilidad de linaje de modelos: enlazar cada adaptador con su ejecucion de origen (`phase-h140-g2-r2-20260820`, `phase-h141-magnitude-screen-20260821`) y con la gobernanza `mykcs/openevo-experiment@bb57c88...` para reconstruir la cadena de custodia.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes desplegados ni ninguna aplicacion de cara al usuario: el propio autor advierte de que no es un modelo independiente ni una prueba de eficacia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las afirmaciones de adquisicion, retencion, preservacion, T2 y multigeneracion de H1.40 quedaron sin evaluar, y que la reconciliacion de H1.41 marca el selector como `MEASUREMENT_INVALID`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores en si; al cargar sobre el base Qwen2.5-7B-Instruct en BF16 se situa en torno a 15-16 GB de pesos, mas overhead de contexto y KV cache (estimacion orientativa, no publicada en la informacion proporcionada).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, cabria en A100 40GB, H100 80GB y, con cuantizacion, en RTX 4090 24GB.
- Cabe en GPU de consumo: si, con el base cuantizado (por ejemplo, 4 bits) en tarjetas de 24 GB; los adaptadores anaden una fraccion minima de memoria.
- Opciones de despliegue: carga de adaptadores mediante PEFT contra el base fijado; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este archivo (OpenEVO H1.40/H1.41) | Qwen2.5-7B-Instruct (base) | Otros archivos de adaptadores PEFT |
|---|---|---|---|
| Tipo | Archivo de 24 adaptadores SD-LoRA | Modelo completo instruct | Adaptadores LoRA genericos |
| Parametros | No disponible (solo adaptadores) | 7,6B | Variable |
| Contexto | Heredado del base (no disponible aqui) | No disponible en la informacion proporcionada | Depende del base |
| Rendimiento | Sin evaluacion valida (`MEASUREMENT_INVALID`) | Publicado por el autor del base | Habitualmente sin evaluacion |
| Licencia | other | Apache-2.0 | Variable |
| Disponibilidad | Publico en Hugging Face, 0 descargas, 0 likes | Publico en Hugging Face | Variable |

## Limitaciones y advertencias

- No es un modelo independiente: requiere descargar por separado `Qwen/Qwen2.5-7B-Instruct` y verificar el hash de contenido base `0c32faf81d8f2f83cf79860d2a48111f166348d6dd38cd348576d8b3a0141c1e`.
- Los resultados cientificos no son validos como evidencia de eficacia: H1.41 esta marcado como `MEASUREMENT_INVALID` y H1.40 dejo sin evaluar adquisicion, retencion, preservacion, T2 y multigeneracion.
- Clasificacion del propio autor: `LEGACY_UNRESOLVED`, con retencion `PRESERVE_PENDING_RESOLUTION`; el estado canonico es `unresolved`.
- Licencia `other`: es un registro cientifico mixto y no infiere licencia para el codigo fuente de OpenEvo, que no se redistribuye. Revisar los terminos antes de cualquier uso comercial.
- El campo `language` de Hugging Face solo declara en, mientras que los tags incluyen zh; la cobertura real de idiomas no esta verificada.
- No se publican trayectorias originales, JSONL de replay, estado de optimizador/RNG, W&B ni datasets, por lo que no es posible reproducir el entrenamiento completo solo con este repositorio.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al depender del base Qwen2.5-7B-Instruct, hereda los sesgos y limitaciones de este.
- Los bytes publicados no se reemplazan bajo la misma ruta; las correcciones se anaden en commits posteriores, lo que exige fijar revisiones concretas para auditoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/miyuki17/openevo-h140-h141-qwen25-7b-webshop-artifacts
- Coleccion OpenEvo WebShop: https://huggingface.co/collections/miyuki17/openevo-webshop-6a91a3b9f4b19ace3f777e30
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Gobernanza del experimento: `mykcs/openevo-experiment@bb57c88eb5de3036dee3ea9b095bc550dd6882c8`
- Estandar de lenguaje: `mykcs/openevo-experiment@a1994980f16a922374f25442a599031825b2cf03`
