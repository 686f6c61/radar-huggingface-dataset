# creslinux/DeepSeek-V4.1-Flash-1214-ControlBank-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 Control Bank es un banco de control de proyección ortogonal en tiempo de ejecución de 21 KB (21.088 bytes) empaquetado en formato GGUF `controlvector` de Tundra (`--control-bank`), distribuido por el usuario `creslinux`. No es un modelo de lenguaje completo, sino un adaptador ligero que se pasa junto a cualquier cuantización estándar de DeepSeek-V4.1-Flash-1214 (`IQ1_M`, `IQ2_XXS`, `IQ2_XS`, `Q2_K`, `Q4`, `BF16`) para reducir los rechazos excesivos del modelo sin descargar una segunda cuantización completa de entre 140 y 250 GB.

El artefacto contiene un único tensor `directions` en F32 con forma `[5120, 1, 1]` y normalización unitaria, extraído de la dirección de rechazo de rango 1 (`lora_b`, `per_layer = false`) del adaptador abliterado de `AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF`. Su metadatos (`maya.ablate.scope = shared`, `maya.ablate.site = writes`, `maya.ablate.scale = 1.0`) indican que la ablación se aplica sobre la escritura compartida con escala 1.0.

Su relevancia radica en que permite activar y desactivar el efecto de control por petición (`cvec=1` / `cvec=0`) sin recargar el modelo en memoria, lo que facilita probar el comportamiento abliterado frente al stock en un mismo servidor. La ficha registra cero descargas y cero likes en el momento del análisis, y el modelo base no cuenta con información pública consultada aquí sobre arquitectura, parámetros o contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador de controlvector (proyección ortogonal en tiempo de ejecución); tensor `directions` F32 de forma `[5120, 1, 1]`; modelo base: transformer (no disponible en detalle) |
| Parametros totales | 5.120 valores F32 en el banco de control (21.088 bytes de archivo); parámetros del modelo base no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el banco se distribuye en F32 sin cuantizar; admite cualquier cuantización GGUF del base: IQ1_M, IQ2_XXS, IQ2_XS, Q2_K, Q4, BF16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (`general.architecture = controlvector`) |
| Tamano de archivo | 21.088 bytes (~20,6 KB); SHA-256 `c4e6b2de75dd5135db6604b76a1de82bcbfb4008fbf2706a39666999898a5d45` |
| Relacion con el base | adapter sobre `deepseek-ai/DeepSeek-V4.1-Flash-1214` |

## Arquitectura y entrenamiento

El artefacto no entrena pesos nuevos: es un banco de control de una sola dirección de rango 1 extraída de un adaptador abliterado (`lora_b`, con `per_layer = false`) del modelo `AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF`. El tensor `directions` está normalizado a norma unitaria y tiene 5.120 valores, dimensión que sugiere el tamaño de una representación interna del modelo base, aunque el modelo card no lo afirma explícitamente.

En inferencia, el runtime Tundra (`tundra-dsv41`) aplica una proyección ortogonal sobre la dirección almacenada en el punto de escritura compartido (`maya.ablate.scope = shared`, `maya.ablate.site = writes`) con escala `maya.ablate.scale = 1.0`. En modo `--serve`, el banco está activo por defecto (`cvec=1`) y puede desactivarse por petición con `cvec=0`. No se dispone de datos sobre datos de entrenamiento, composición del dataset, número de tokens, RLHF/DPO ni innovaciones del modelo base.

## Capacidades

- Reducción selectiva de rechazos (abliteración de la dirección de rechazo) sobre DeepSeek-V4.1-Flash-1214, aplicada por petición sin recargar el modelo.
- Conmutación en tiempo de ejecución entre comportamiento stock y comportamiento controlado mediante `cvec=1` / `cvec=0`.
- Compatibilidad con cualquier cuantización GGUF del modelo base, desde IQ1_M hasta BF16, sin descargar una segunda cuantización completa.
- Requiere el runtime Tundra (`tundra-dsv41`) con soporte de `--control-bank`; no es un archivo autónomo de inferencia.
- Capacidades de generación, razonamiento, código, matemáticas, tool calling, agentes, visión o multilingüismo no están documentadas en la información proporcionada y dependen íntegramente del modelo base.
- No dispone de modo de razonamiento (thinking mode) propio ni de capacidades de visión o audio propias; cualquier capacidad de ese tipo pertenece al base.

## Casos de uso

- Evaluación comparativa A/B de rechazos: servir el mismo checkpoint DeepSeek-V4.1-Flash-1214 con `cvec=1` y `cvec=0` sobre un conjunto de prompts de evaluación, midiendo la tasa de negativas antes y después sin levantar dos instancias del modelo.
- Auditoría de seguridad de modelo abliterado: verificar cuánto cambia el comportamiento en peticiones sensibles al activar y desactivar el banco, manteniendo idéntica la cuantización y la memoria en GPU.
- Despliegue con memoria restringida: en un nodo donde no cabe una segunda cuantización de 140-250 GB, el banco de 21 KB permite disponer de una variante menos restrictiva pagando solo 20,6 KB adicionales de disco.
- Investigación sobre direcciones de rechazo: usar la dirección unitaria de 5.120 elementos como referencia para reproducir ablaciones de rango 1 y estudiar su efecto en capas compartidas.
- Servicios de chat con control por usuario: exposer `cvec` como parámetro por petición en una API propia para que distintos clientes elijan el modo stock o el controlado.
- Validación de pipelines GGUF personalizados: probar la carga de metadatos `maya.ablate.*` y el tensor `directions` en builds de Tundra antes de distribuir otros bancos de control.
- Pruebas de regresión de calidad: comparar salidas con la misma cuantización IQ2_XXS o Q4_K con y sin banco para detectar degradaciones de calidad atribuibles a la proyección ortogonal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El banco de control ocupa 21.088 bytes en disco y 5.120 valores F32 en memoria (unos 20 KB), por lo que no determina los requisitos de VRAM.
- La VRAM de inferencia la marca la cuantización del modelo base: los archivos citados oscilan entre 140 y 250 GB según cuantización, pero no se dispone de datos verificados de tamaño ni de VRAM por cuantización.
- GPU recomendadas: no disponibles en la información proporcionada; no se puede confirmar si alguna cuantización cabe en GPU de consumo como RTX 4090.
- Opciones de despliegue: exclusivamente el runtime Tundra (`tundra-dsv41`) con `--control-bank` y `--engram`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Comando de referencia: `tundra-dsv41 --model DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-00001-of-00005.gguf --engram DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL.gguf --control-bank DeepSeek-V4.1-Flash-1214-Uncensored-ControlBank.gguf --serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Control Bank (este) | Banco de control GGUF (controlvector) | 5.120 valores F32 (~20,6 KB) | no disponible | sin benchmarks | MIT | Hugging Face, 0 descargas |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | Cuantización GGUF del base con abliteración integrada | no disponible | no disponible | no disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | no disponible | no disponible | no disponible | MIT | Hugging Face |
| llama.cpp --control-vector clásico | Banco de vectores de control per-layer (formato distinto) | no disponible | no disponible | no disponible | MIT (llama.cpp) | GitHub |

## Limitaciones y advertencias

- El banco modifica el comportamiento del modelo al reducir rechazos; puede hacer aflorar contenido que el modelo base evitaría. Es responsabilidad de quien despliega aplicar filtros adicionales si el caso de uso lo exige.
- La ablación se aplica con escala 1.0 sobre el sitio de escritura compartido; no hay datos sobre el impacto en calidad, coherencia o factualidad.
- Depende del runtime Tundra (`tundra-dsv41`) y de su opción `--control-bank`; no funciona con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- La compatibilidad está ligada a la dimensión de 5.120 de la dirección extraída: usar el banco con otro modelo o checkpoint puede producir errores de forma o resultados no válidos.
- El modelo base no tiene arquitectura, parámetros, contexto ni idiomas documentados en la información consultada; no se pueden inferir requisitos de hardware a partir de este archivo.
- El artefacto registra 0 descargas y 0 likes, y fue creado el 30 de diciembre de 2026: no hay validación comunitaria ni evidencia pública de calidad.
- Las etiquetas incluyen `tundra` y referencias a `engram`, lo que implica dependencias adicionales del ecosistema Tundra no documentadas fuera de este archivo.
- La licencia MIT del banco deriva del adaptador de AtomicChat y del base, ambos MIT; no se identifican restricciones comerciales adicionales, pero conviene revisar el archivo `LICENSE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/creslinux/DeepSeek-V4.1-Flash-1214-ControlBank-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización de origen (adaptador abliterado): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
