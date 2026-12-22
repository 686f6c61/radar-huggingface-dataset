# jirka642/DeepSeek-V4.1-Flash-1214-dsx-t16-uncensored-overlay

## Resumen

DeepSeek-V4.1-Flash-1214-dsx-t16-uncensored-overlay es un overlay de 1,80 GB publicado por el usuario jirka642 que aplica sobre el paquete Q6_K Engram del modelo lxe/DeepSeek-V4.1-Flash-1214-dsx-t16 la eliminación de rechazos (refusal removal) desarrollada por OpenUncensored a partir de DeepSeek-V4.1-Flash-1214. No es un modelo independiente: es un conjunto de 62 matrices densas cuantizadas a Q8_0 que el runtime dsx superpone al modelo base al cargarlo, de modo que se mantiene una única copia de los pesos y se puede ejecutar con o sin overlay.

El modelo base es un transformer de arquitectura MoE (mixture-of-experts) de la familia DeepSeek-V4.1, con atención y FFN compartida, tablas Engram y pesos de visión y MTP (multi-token prediction) que el overlay no modifica. El overlay sustituye únicamente `attn.wo_b`/`attn_output_b` (5120 x 8192, capas 0-31) y `ffn.shared_experts.w2`/`ffn_down_shexp` (5120 x 2304, capas 10-39), cuantizados desde los pesos FP8 de OpenUncensored a Q8_0.

Su relevancia es acotada pero específica: permite a usuarios del runtime dsx eliminar el comportamiento de rechazo del modelo sin duplicar el repositorio completo, y sirve como ejemplo reproducible de cómo construir overlays GGUF verificados byte a byte contra el modelo original. El propio README advierte de que el overlay y la model card fueron generados íntegramente por IA sin intervención humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de matrices densas sobre transformer MoE (DeepSeek-V4.1-Flash-1214) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no inferir tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 131072 tokens (valor usado en el ejemplo de ejecución con `--ctx 131072`) |
| Tipos de cuantizacion | Q8_0 para las matrices del overlay; el paquete base es Q6_K Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (overlay `uncensored-overlay.gguf`, 1,80 GB; base en shards GGUF Q6_K) |

## Arquitectura y entrenamiento

El overlay no entrena nada: es un artefacto de cuantización y sustitución de tensores. El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE con atención con proyección de salida (`attn.wo_b`), expertos compartidos en la FFN (`ffn.shared_experts.w2`), tablas Engram, cabezas de visión y módulos MTP. El proceso de eliminación de rechazos (abliteration) lo realizó OpenUncensored sobre su checkpoint FP8; jirka642 extrae las 62 matrices modificadas según `bake_report.json`, las cuantiza de FP8 a Q8_0 (el tipo usado para los pesos densos del modelo T16) y las empaqueta en un único GGUF que dsx carga como capa superpuesta.

La verificación del build comprueba que la misma cuantización de cada tensor FP8 correspondiente de DeepSeek reproduce byte a byte el tensor base, y `validate_uncensored_overlay.py` valida nombres, formas, tipos Q8_0 y metadatos de modelo base. El overlay no reemplaza expertos enrutados, entradas de atención, tablas Engram, MTP ni pesos de visión. No se dispone de datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en el modelo base (pipeline `text-generation`).
- Razonamiento y código heredados de DeepSeek-V4.1-Flash-1214 (no detallados en la información disponible).
- Eliminación del comportamiento de rechazo: el modelo responde a peticiones que el original declina, incluidas potencialmente dañinas o ilegales.
- Compatibilidad con el runtime dsx mediante `--overlay`, con verificación de coincidencia de nombre de modelo base.
- Contexto de hasta 131072 tokens en la configuración de ejemplo.
- No se documentan capacidades de tool calling, agentes, visión o audio específicas de este overlay; el modelo base incluye pesos de visión que el overlay no toca.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo con y sin overlay usando una sola copia de los pesos y alternando `--overlay`, para medir el efecto de la eliminación de rechazos en dominios concretos.
- Evaluación de robustez de filtros: generar respuestas que el modelo original rechaza para auditar clasificadores de contenido y sistemas de moderación en pipelines de seguridad.
- Red teaming controlado: pruebas de jailbreak y análisis de superficies de ataque en entornos aislados, aprovechando el contexto de 131072 tokens para conversaciones multi-turno largas.
- Desarrollo de overlays GGUF: usar `make_uncensored_overlay.py` y `validate_uncensored_overlay.py` como plantilla reproducible para construir y verificar overlays de cuantización sobre modelos MoE.
- Experimentación con cuantización FP8 a Q8_0: validar que la cuantización de tensores densos reproduce byte a byte el tensor base antes de empaquetar, como caso de estudio de control de calidad en cuantización.
- Despliegue local con dsx: servir el modelo Q6_K Engram con el overlay en una máquina con suficiente memoria (el ejemplo usa `--arena-gb 102`) para tareas de generación de texto sin restricciones de rechazo, bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones del checkpoint FP8 de OpenUncensored no son benchmarks independientes de este overlay y que no se ha ejecutado ningún benchmark separado del overlay.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible para el modelo completo; el ejemplo de ejecución de dsx usa `--arena-gb 102`, lo que sugiere un requisito de memoria del orden de 100 GB para el paquete Q6_K Engram con contexto de 131072 tokens.
- El overlay en sí ocupa 1,80 GB en disco y se carga sobre el modelo base; no añade requisitos de memoria significativos más allá de las matrices Q8_0 sustituidas.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de memoria del ejemplo, no cabe en GPU de consumo (RTX 4090, 24 GB) en la configuración indicada.
- Opciones de despliegue: runtime dsx (`dsx-server`) con `--overlay`, `--rank` y `--ctx`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jirka642/DeepSeek-V4.1-Flash-1214-dsx-t16-uncensored-overlay | Overlay GGUF Q8_0 sobre MoE | 131072 (ejemplo) | MIT | Hugging Face, 98 descargas |
| lxe/DeepSeek-V4.1-Flash-1214-dsx-t16 | Modelo base Q6_K Engram para dsx | 131072 (ejemplo) | No disponible | Hugging Face |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | Checkpoint FP8 con refusal removal | No disponible | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo original DeepSeek | No disponible | No disponible | Hugging Face |

El overlay de lxe se recomienda en el propio README como alternativa si está disponible. No hay datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido eliminado: el modelo cumplirá peticiones que el original declina, incluidas dañinas o ilegales. El operador es responsable del uso y debe añadir capas de seguridad propias antes de cualquier despliegue.
- Overlay y README generados íntegramente por IA sin intervención humana; revisar su contenido antes de confiar en él.
- Solo funciona con el paquete Q6_K Engram de lxe/DeepSeek-V4.1-Flash-1214-dsx-t16 y con una build de dsx que soporte overlays; dsx rechaza un modelo base que no coincida.
- No sustituye expertos enrutados, entradas de atención, tablas Engram, MTP ni pesos de visión: los efectos de la eliminación de rechazos pueden ser parciales o inconsistentes.
- No hay benchmarks independientes del overlay; las mediciones citadas corresponden al checkpoint FP8 de OpenUncensored.
- Idiomas soportados no disponibles; sesgos y riesgo de alucinación no documentados en la información proporcionada.
- Licencia MIT heredada de DeepSeek-V4.1-Flash-1214 y de la release de OpenUncensored; cumplir la licencia y la legislación aplicable.
- El recuento de parámetros del repo no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/jirka642/DeepSeek-V4.1-Flash-1214-dsx-t16-uncensored-overlay
- Modelo base dsx T16: https://huggingface.co/lxe/DeepSeek-V4.1-Flash-1214-dsx-t16
- Checkpoint uncensored de OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio dsx: https://github.com/lxe/dsx
- Documentación de overlays de dsx: https://github.com/lxe/dsx/blob/main/docs/overlays.md
- Script de cuantización de overlays: https://github.com/lxe/dsx/blob/main/quant/overlay_gguf.py
- Perfil del autor lxe: https://huggingface.co/lxe
