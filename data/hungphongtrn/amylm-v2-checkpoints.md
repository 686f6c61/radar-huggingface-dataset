# hungphongtrn/amylm-v2-checkpoints

## Resumen

`amylm-v2-checkpoints` es un repositorio de Hugging Face gestionado por el usuario `hungphongtrn` que, segun su propia model card, funciona como copia de seguridad privada de checkpoints, salidas de entrenamiento y artefactos de diagnostico del proyecto `amylm-v2`. No es un modelo publicado para uso general: contiene 685 ficheros regulares (mas dos ficheros de metadatos) que suman aproximadamente 30,65 GB, distribuidos entre `outputs/**` (499 ficheros, 28,16 GiB) y `diagnostics/out/**` (186 ficheros, 400,3 MiB).

El artefacto principal documentado es el checkpoint Wave 4 `outputs/encoder_free_v4/qwen3_4b_lora_svd_5k_seed42/best.pt`, de 971.095.417 bytes, con hash SHA-256 `913623f8498b84675ee6bfec4feffb7080f91d41d8de7f8327adbc9cddb76cac`. El nombre del directorio y la dependencia declarada indican que se trata de un adaptador LoRA (con SVD aplicado) sobre el backbone `Qwen/Qwen3-4B-Instruct-2507`, fijado al commit `cdbee75f17c01a7cc42f958dc650907174af0554`.

Su relevancia es limitada fuera del proyecto: no hay pipeline declarado, ni licencia, ni idiomas, ni model card funcional con instrucciones de inferencia. Es un repositorio de respaldo tecnico, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (con SVD) sobre backbone transformer `Qwen/Qwen3-4B-Instruct-2507` (deducido del nombre del checkpoint y de la dependencia declarada; no se detalla en la model card) |
| Parametros totales | No disponible (el checkpoint `best.pt` ocupa 971.095.417 bytes; el backbone base tiene 4B segun su nombre) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), mas ficheros JSON de configuracion, metricas y evaluacion; no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo mas alla de lo inferible del nombre del checkpoint: `encoder_free_v4/qwen3_4b_lora_svd_5k_seed42`. Esto sugiere un entrenamiento LoRA de 5.000 pasos con semilla 42 sobre el backbone `Qwen/Qwen3-4B-Instruct-2507`, con una etapa o variante denominada "encoder_free" y una transformacion SVD documentada en `diagnostics/out/encoder_free_v4/svd_audit.json`. No se especifican hiperparametros, rango de LoRA, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

El repositorio incluye artefactos de evaluacion y auditoria: `diagnostics/out/encoder_free_v4/qwen3_4b_base_anchor.json` (linea base del backbone), `diagnostics/out/encoder_free_v4/svd_audit.json`, `diagnostics/out/encoder_free_v4/eval_05b/eval.json` y `diagnostics/out/encoder_free_v3/eval_ce01_xspk/eval.json`. Existe un script de restauracion en el repositorio GitHub `hungphongtrn/amylm-v2` (`scripts/restore_for_wave4_eval.sh`) que descarga los ficheros necesarios desde este repo y desde `hungphongtrn/amylm-v2-data`, verifica 13.922 entradas SHA-256 del fichero `data/wave4_eval_bundle/checksums.sha256` e imprime los comandos de evaluacion. El entorno de evaluacion esta congelado en `requirements-eval-freeze.txt`.

## Capacidades

- No se documentan capacidades funcionales del modelo en la informacion disponible.
- El backbone declarado (`Qwen3-4B-Instruct-2507`) es un modelo de instrucciones, pero esta ficha no puede atribuirle capacidades verificadas al adaptador `amylm-v2`.
- No hay informacion sobre tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No hay informacion sobre capacidades multilingues, vision, audio ni otras modalidades.
- Lo unico verificable es la existencia de artefactos de evaluacion y auditoria (JSON) y de un script de restauracion reproducible con verificacion de checksums.

## Casos de uso

- Reproduccion de evaluaciones internas: el script `scripts/restore_for_wave4_eval.sh` descarga los ficheros necesarios con `hf download --include`, verifica los 13.922 checksums SHA-256 y ejecuta los comandos de evaluacion, lo que permite reproducir la linea base Wave 4 en una maquina con acceso autenticado como `hungphongtrn`.
- Auditoria de la transformacion SVD: el fichero `diagnostics/out/encoder_free_v4/svd_audit.json` permite revisar el efecto de la descomposicion SVD aplicada al adaptador LoRA frente al checkpoint original.
- Comparacion contra el backbone base: `diagnostics/out/encoder_free_v4/qwen3_4b_base_anchor.json` sirve como referencia para medir la ganancia o perdida del adaptador respecto a `Qwen3-4B-Instruct-2507` sin ajuste.
- Trazabilidad de experimentos: los 499 ficheros de `outputs/**` (28,16 GiB) conservan checkpoints, configuraciones y metricas de las distintas iteraciones, utiles para reconstruir la evolucion del proyecto.
- Archivado y recuperacion ante desastre: al preservar las rutas relativas del arbol de trabajo local `amylm-v2`, el repositorio permite restaurar un entorno de entrenamiento completo sin reescribir rutas.
- Integracion en pipelines de evaluacion automatizada: los JSON de evaluacion (`eval_05b/eval.json`, `eval_ce01_xspk/eval.json`) pueden consumirse como entrada de un sistema de seguimiento de experimentos que compare versiones v3 y v4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene ficheros de evaluacion (`eval.json`, `qwen3_4b_base_anchor.json`), pero sus valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint `best.pt` ocupa 971.095.417 bytes (aproximadamente 0,9 GiB), lo que corresponde a un adaptador y no al modelo completo; el backbone `Qwen3-4B-Instruct-2507` debe cargarse aparte.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del backbone (4B), seria esperable que cupiera en GPU de consumo con cuantizacion, pero no hay datos verificados en la model card.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El unico flujo descrito es la restauracion y evaluacion mediante el script del repositorio GitHub y el entorno congelado `requirements-eval-freeze.txt`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones completas que permitan comparar `amylm-v2` con alternativas. Como referencia estructural, el unico punto de comparacion identificable es el backbone declarado:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `amylm-v2` (adaptador LoRA sobre Qwen3-4B) | No disponible (checkpoint de 971.095.417 bytes) | No disponible | No disponible | Repositorio de checkpoints privado, 0 descargas |
| `Qwen/Qwen3-4B-Instruct-2507` (backbone declarado) | 4B segun su denominacion | No disponible en esta ficha | No disponible en esta ficha | Publico en Hugging Face, commit `cdbee75f17c01a7cc42f958dc650907174af0554` |

## Limitaciones y advertencias

- El repositorio se declara explicitamente como "private backup": no es un modelo publicado para uso general y no incluye pipeline, licencia ni idiomas declarados.
- No hay model card funcional: no se documenta como cargar el adaptador, que formato de pesos espera el backbone ni que tokenizer utilizar.
- La licencia no esta disponible, por lo que no puede asumirse ningun permiso de uso comercial.
- El adaptador depende de un commit concreto de `Qwen/Qwen3-4B-Instruct-2507` (`cdbee75f17c01a7cc42f958dc650907174af0554`); cambios en el repositorio del backbone pueden romper la reproducibilidad.
- El script de restauracion exige autenticacion con `hf auth whoami` reportando `user=hungphongtrn`, lo que restringe el acceso a la cuenta del autor.
- Se omiten tres alias de symlink, inventariados en `SYMLINKS.json`; es posible que algunas rutas del arbol original no se restauren.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- El repositorio pesa unos 30,65 GB, lo que implica un coste de almacenamiento y descarga considerable para una evaluacion.
- No se incluyen secretos segun la model card, pero el contenido es material de entrenamiento sin revisar; no debe tratarse como modelo listo para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hungphongtrn/amylm-v2-checkpoints
- Repositorio GitHub del proyecto: https://github.com/hungphongtrn/amylm-v2
- Repositorio de datos: https://huggingface.co/hungphongtrn/amylm-v2-data
- Backbone declarado: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c01a7cc42f958dc650907174af0554`)
- Script de restauracion: `scripts/restore_for_wave4_eval.sh` en el repositorio GitHub del proyecto
- Entorno de evaluacion congelado: `requirements-eval-freeze.txt` en el repositorio GitHub del proyecto
