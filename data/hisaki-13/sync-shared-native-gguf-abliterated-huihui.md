# hisaki-13/Sync-shared-native-gguf-abliterated-huihui

## Resumen

Sync-shared native GGUF abliterated es una variante experimental del fichero compartido del sistema Sync-Strata, un framework de inferencia que separa un modelo base común de una serie de "expert packs" descargables. El repositorio, publicado por el usuario hisaki-13, no entrena un modelo nuevo: aplica el parche de abliteración v2 desarrollado por huihui-ai sobre el fichero `Qwen3.8-Flash-Next-Sync-common.gguf` del modelo base hiru2005/Sync-shared, actuando como reemplazo directo del original.

El modelo subyacente es un transformer híbrido con arquitectura MoE y capas de atención lineal (SSM), identificado en las etiquetas como "qwen3.8-flash-next", con 56.147.944.320 parámetros totales según los safetensors del modelo base. El fichero distribuido aquí pesa 32,7 GB y está en formato GGUF con cuantizaciones mixtas Q5_K y Q8_0. La abliteración elimina la dirección de rechazo de los pesos en 96 tensores concretos, reduciendo la tasa de negativas del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta un caso de modificación quirúrgica de pesos a nivel de tensor con verificación criptográfica (SHA-256) y herramientas de reversión; por otro, advierte de que se trata de un artefacto sin benchmarks formales, con licencia comunitaria de Qwen y con implicaciones de seguridad importantes derivadas de la eliminación de filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal (SSM) y atención completa; MoE en la parte de expertos |
| Parametros totales | 56.147.944.320 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K y Q8_0 en el fichero compartido (mezcla por tensor) |
| Idiomas soportados | ja, en |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF |
| Tamano del fichero | 32.692.038.016 bytes (32,7 GB) |
| SHA-256 | 4949ca15ea9c2f126e0172abb898b16348e8bbd4ee52ec668af1f23e0daa8334 |
| Tensores modificados | 96 (36 `ssm_out`, 48 `ffn_down_shexp`, 12 `attn_output`) |
| Modelo base | hiru2005/Sync-shared (revisión 5aabe39c) |

## Arquitectura y entrenamiento

El modelo base combina capas de atención lineal de tipo SSM (36 capas con tensor `ssm_out`) con capas de atención completa (12 capas con `attn_output`), más una estructura MoE cuyos expertos enrutados no forman parte de este repositorio: residen en los "expert packs" separados del ecosistema Sync-Strata (por ejemplo, Sync-M). El fichero compartido incluye además una capa de borrador MTP (`mtp-rt`) para decodificación especulativa, que en esta variante permanece intacta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La modificación aplicada es puramente de pesos: se sobrescriben 96 tensores con bytes de longitud idéntica procedentes del parche de huihui-ai, de modo que la cabecera, el tamaño y el resto de tensores quedan byte a byte idénticos al original. Para los 12 tensores `attn_output` en Q5_K, que el parche no incluía en ese tipo, se cuantizó la versión BF16 con ggml, con un error RMS relativo del 3,7-3,9 % frente al tensor BF16. Los expertos enrutados y la capa MTP no están abliterados.

## Capacidades

- Generación de texto conversacional en japonés e inglés, según los idiomas declarados.
- Razonamiento multi-turno dentro del ecosistema Sync-Strata, con el modelo compartido más un expert pack.
- Decodificación especulativa mediante la capa MTP incluida en el fichero compartido (aunque el borrador no está abliterado).
- Ejecución en GPU de consumo: la model card cita pruebas con Sync-M en una GPU de 6 GB.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Comportamiento con negativas reducidas: la abliteración elimina la mayor parte de los rechazos del modelo original.
- No hay evidencia de soporte de tool calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación sobre alineación y abliteración: comparar el comportamiento del mismo modelo con y sin la dirección de rechazo eliminada, usando la herramienta `tools/huihui_patch.py` para alternar entre estados (`on`/`off`) y medir diferencias de salida con KLD.
- Evaluación de robustez de filtros de seguridad: el par de ficheros (original y parcheado) permite A/B testing controlado sobre el mismo motor de inferencia y los mismos prompts.
- Despliegue local en hardware modesto: el formato GGUF y la estructura Sync-Strata permiten ejecutar el modelo compartido junto a un expert pack en GPUs de consumo, útil para prototipado offline.
- Pruebas de decodificación especulativa: la capa MTP intacta permite medir la tasa de aceptación del borrador cuando el modelo verificador ha sido modificado.
- Generación creativa sin restricciones en entornos controlados: escritura de ficción o guiones que el modelo original rechazaría, siempre con revisión humana.
- Docencia y demostraciones sobre seguridad de modelos: ilustrar cómo una sobrescritura de 96 tensores altera el comportamiento global sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye dos medidas propias:

| Medida | Valor |
|---|---|
| KL a la versión original (Sync-M, original) | 0,1642 (referencia de la model card de Sync-M) |
| KL a la versión original (Sync-M + este fichero) | no medido |
| KLD medio original vs. abliterado (greedy, thinking off) | 0,0224 |
| KLD mediana original vs. abliterado | 0,0053 |
| Acuerdo top-1 | 93,7 % |
| Posiciones evaluadas | 1.408 |
| Prueba A/B informal de rechazos | menos negativas con el fichero parcheado; sin benchmark |

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 32,7 GB, por lo que la inferencia con todos los tensores en memoria requiere al menos 33-36 GB de VRAM según el overhead del runtime; con offloading a RAM puede ejecutarse en menos.
- La model card cita pruebas con Sync-M en una GPU de 6 GB, lo que implica offloading parcial y velocidades reducidas.
- GPU recomendadas para carga completa: A100 40 GB, H100, RTX A6000 48 GB; en consumer, RTX 4090 24 GB requeriría offloading.
- Opciones de despliegue: el ecosistema Sync-Strata es el soporte nativo; al ser GGUF, es compatible con llama.cpp y derivados como Ollama, aunque la estructura multi-fichero (shared + expert packs + MTP) puede requerir el runtime original.
- Latencia y throughput: no disponibles; la tasa de aceptación del borrador MTP con el modelo abliterado no fue medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Sync-shared abliterated) | 56,1 B totales | no disponible | qwen-community-1.0 | GGUF | Solo fichero compartido; requiere expert pack |
| hiru2005/Sync-shared (original) | 56,1 B totales | no disponible | qwen-community-1.0 | GGUF | Sin abliterar; SHA-256 82a78508... |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo completo de huihui-ai; fuente del parche |
| sync-strata/Sync-M | no disponible | no disponible | no disponible | GGUF | Expert pack compatible; KL 0,1642 frente al original |

## Limitaciones y advertencias

- La abliteración elimina la mayor parte de los rechazos: las salidas pueden ser sensibles, controvertidas o inapropiadas, y el filtrado de seguridad es mucho más débil que en el original.
- No es apto para entornos públicos, menores ni aplicaciones que requieran alta seguridad; la propia model card recomienda limitarlo a investigación, pruebas o entornos controlados.
- No usar en producción ni en aplicaciones comerciales de cara al público sin revisión manual de las salidas.
- El SHA-256 difiere del que figura en la lista de modelos de la aplicación Sync-Strata; una verificación o re-descarga puede tratar el fichero como dañado y sustituirlo por el original (no probado).
- Con MTP activado, el borrador es el original; la salida sigue al modelo abliterado porque cada borrador se verifica, pero la tasa de aceptación puede bajar (no medida).
- Los expertos enrutados y la capa MTP no están abliterados, por lo que el comportamiento final depende del expert pack utilizado.
- Solo se declaran japonés e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados.
- Licencia qwen-community-1.0: revisar las condiciones de uso comercial antes de cualquier despliegue.
- El repositorio no incluye los expert packs, el tokenizador ni el `mmproj`; sin ellos el fichero no es autónomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hisaki-13/Sync-shared-native-gguf-abliterated-huihui
- Modelo base: https://huggingface.co/hiru2005/Sync-shared
- Parche de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Organización huihui-ai: https://huggingface.co/huihui-ai
- Expert pack Sync-M: https://huggingface.co/sync-strata/Sync-M
- Proyecto Sync-Strata: https://github.com/hiruhiru2005/sync-strata
