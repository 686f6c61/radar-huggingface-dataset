# Harsha001/Qwen4-35B-A3B-ROCmFPX

## Resumen

Qwen4-35B-A3B-ROCmFPX es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un mixture-of-experts (MoE) abierto de Qwen (Alibaba) con 56.376 millones de parámetros totales, 256 expertos de los cuales 8 están activos por token (unos 3B de parámetros activos). El modelo original incorpora modos de razonamiento (thinking), entrada de visión y una ventana de contexto de hasta 1 millón de tokens. Esta versión concreta la publica el usuario Harsha001 (repositorio de GitHub HarshaVardhan3002/ROCmFPX) y está pensada para el fork de llama.cpp denominado ROCmFPX, que añade tipos de peso de baja precisión orientados a GPUs AMD (Vulkan y HIP/ROCm), con especial atención a equipos Strix Halo.

La relevancia de esta ficha es doble: por un lado documenta una cuantización no oficial que permite ejecutar un MoE de 35B en máquinas de 32 a 128 GB de memoria; por otro, advierte de que los ficheros solo se han validado en CPU y de que las nuevas operaciones de Qwen4 pueden no funcionar todavía en Vulkan o HIP. No es un release oficial de Qwen y requiere una rama específica del fork (`qwen4`), por lo que no carga en llama.cpp estándar, LM Studio ni Ollama.

El repositorio ocupa 51,6 GB e incluye cinco ficheros: cuatro cuantizaciones del modelo (Q8, Q6, Q4 e IQ2_XXS) y un proyector de visión F16 de 0,90 GB. La licencia es Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con atención lineal, hyper-connections e indexer; incluye torre de visión y capa MTP |
| Parametros totales | 56.376.722.171 (56,4B) |
| Parametros activos | Aproximadamente 3B por token (8 de 256 expertos activos) |
| Longitud de contexto | 1.000.000 de tokens (según la model card del modelo base) |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX, Q4_0_ROCMFP4, IQ2_XXS_ROCMIQ (tipos propios del fork); tensores no experto en Q8_0, Q6_K, Q4_K, Q5_K; proyector de visión F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ficheros `.gguf` + `mmproj` F16 para visión) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos y 8 activos por token, lo que da unos 3B de parámetros efectivos por paso de inferencia sobre un total de 56,4B. La model card del autor de la cuantización menciona además atención lineal, hyper-connections, un indexer y una capa MTP (multi-token prediction), así como una torre de visión que se carga aparte mediante `--mmproj`. El contexto declarado es de 1M de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO en la información proporcionada.

El proceso de cuantización sí está documentado: se convirtió primero el checkpoint a BF16 GGUF y el proyector de visión a F16 con `convert_hf_to_gguf.py` de la rama `qwen4` (revisión `849378c8`); se generó una importance matrix con 64 fragmentos de 2048 tokens de conversaciones agénticas y de tool calling renderizadas con la plantilla del modelo; y se cuantizó con `llama-quantize` desde el BF16. Todos los ficheros usan `LLAMA_ROCMFPX_TENSOR_SCALE=1` (escala potencia de dos por tensor de pesos, aplicada en tiempo de ejecución). El tipo `ROCMIQ2_XXS` es propio del fork: 2,06 bits por peso con una palabra de escala más fina que el `IQ2_XXS` estándar. Los tensores no experto se mantienen en tipos estándar porque las escalas por tensor del fork aún no cubren los nuevos tensores de Qwen4.

## Capacidades

- Generación de texto y razonamiento con modo thinking (por defecto, esfuerzo de razonamiento `high` vía plantilla de chat con `--jinja`).
- Modo no-thinking configurable mediante parámetros de muestreo distintos (temperatura 0,7, top_p 0,8, top_k 20, presence_penalty 1,5).
- Entrada de imagen: la torre de visión se carga con `--mmproj mmproj-Qwen4-35B-A3B-F16.gguf`; se validó la descripción correcta de formas, colores, posiciones y texto en una imagen de prueba.
- Tool calling y function calling: la importance matrix se construyó con conversaciones agénticas y de tool calling, lo que sugiere soporte de este tipo de interacciones (no se detalla el formato exacto en la información disponible).
- Razonamiento multi-paso y uso como agente, según el enfoque de la matriz de importancia empleada.
- Capacidades multilingües: no disponible.
- Generación de código: validada con una función Python `merge_sorted(a, b)` y un one-liner de bash para contar líneas de ficheros `.py`.

## Casos de uso

- Despliegue local en equipos de 128 GB (Strix Halo, DGX Spark) con el fichero Q6 o Q8: permite ejecutar un MoE de 35B con contexto largo y visión en hardware de consumo o estaciones compactas, sin depender de GPUs de datacenter.
- Estaciones de 32 GB con IQ2_XXS_ROCMIQ: escenario de baja memoria donde se prioriza poder cargar el modelo frente a la fidelidad respecto a BF16 (KL 0,373, 76,5% de mismo token top); útil para prototipado y pruebas de concepto.
- Asistente de código en local: el modelo genera funciones y scripts correctos en las comprobaciones realizadas (Python y bash), y el soporte de tool calling permite integrarlo en flujos de edición y ejecución de comandos.
- Análisis de imágenes con texto: con el proyector F16 se pueden describir diagramas, capturas o carteles (se validó la lectura de texto "OPEN 24H" y la localización de formas), útil para accesibilidad o extracción de información de capturas.
- Procesamiento de documentos largos: el contexto de 1M de tokens del modelo base permite resumir o consultar corpus extensos en una sola pasada, siempre que la memoria del equipo lo permita.
- Experimentación con cuantización en AMD: el repositorio sirve como banco de pruebas para los tipos ROCmFPX y ROCMIQ del fork, comparando KL divergence y perplejidad frente a BF16 y a cuantizaciones estándar de llama.cpp.
- Razonamiento agéntico multi-paso: con el modo thinking activado por defecto y esfuerzo `high`, encaja en pipelines que requieren planificación y llamadas a herramientas encadenadas.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por el autor (40 fragmentos de 512 tokens de WikiText-2, comparadas contra el GGUF BF16, medidas en CPU; perplejidad BF16 = 6,51):

| Fichero | Tamano | Equipos | KL divergence vs BF16 | Mismo token top que BF16 | Perplejidad |
|---|---:|---|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 96-128 GB | 0,028 | 93,4% | 6,49 |
| Q6_K_ROCMFPX | 51,6 GB | 64-128 GB | 0,033 | 93,1% | 6,48 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 48-64 GB | 0,070 | 89,9% | 6,51 |
| IQ2_XXS_ROCMIQ | 26,3 GB | 32 GB | 0,373 | 76,5% | 7,26 |
| mmproj F16 (visión) | 0,90 GB | - | - | - | - |

Referencia de cuantizaciones estándar de llama.cpp con la misma importance matrix (no subidas): `Q8_0` 60,0 GB, KL 0,029 (93,7%); `Q4_K_M` 36,1 GB, KL 0,108 (87,0%). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada según fichero: 26,3 GB (IQ2_XXS), 37,0 GB (Q4), 51,6 GB (Q6), 59,0 GB (Q8), más 0,90 GB del proyector de visión si se usa imagen.
- Equipos objetivo declarados: 32 GB para IQ2_XXS; 48-64 GB para Q4; 64-128 GB para Q6; 96-128 GB para Q8 (Strix Halo, DGX Spark).
- GPUs AMD: el fork soporta Vulkan e HIP/ROCm; se citan `gfx1151` (Strix Halo) y `gfx1100` (RX 7900) como ejemplos de compilación. No se ha probado en GPUs AMD todavía según el autor.
- Cabe en GPU de consumo solo en el caso de iGPUs con memoria unificada grande (Strix Halo) o GPUs con 32 GB o más para el fichero IQ2_XXS; el resto requiere 48 GB o más de memoria.
- Opciones de despliegue: exclusivamente el fork ROCmFPX rama `qwen4` con `llama-cli`, `llama-server` o `llama-mtmd-cli`. No carga en llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: no disponible (las pruebas se hicieron en CPU y no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 56,4B totales / ~3B activos | 1M | Apache-2.0 | Hugging Face (oficial) | Referencia de calidad; perplejidad 6,51 |
| Qwen4-35B-A3B-ROCmFPX (esta ficha) | 56,4B totales / ~3B activos | 1M | Apache-2.0 | Hugging Face (no oficial) | Cuantizado para fork ROCmFPX; solo validado en CPU |
| Qwen4-35B-A3B cuantizado estándar llama.cpp | 56,4B totales / ~3B activos | 1M | Apache-2.0 | No publicado en este repo | `Q4_K_M` 36,1 GB con KL 0,108; peor fidelidad que el Q4 ROCmFP4 (0,070) |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Cuantización no oficial: no es un release de Qwen; todos los méritos del modelo corresponden al equipo de Qwen.
- Compatibilidad restringida: requiere la rama `qwen4` del fork ROCmFPX; no funciona en llama.cpp estándar, LM Studio ni Ollama.
- Validación incompleta: los ficheros solo se han comprobado en CPU; no se han probado en GPUs AMD y las nuevas operaciones de Qwen4 pueden no ejecutarse en Vulkan o HIP.
- El fichero Q6 usa pesos de experto `Q6_0_ROCMFPX`, no `Q6_K` estándar, aunque el nombre emplee `Q6_K` para que el panel de hardware del Hub liste el fichero.
- El fichero IQ2_XXS_ROCMIQ se aleja notablemente de BF16 (KL 0,373, 76,5% de mismo token top); no es recomendable para producción sensible a la fidelidad.
- Gran parte del tamaño (unos 41 GB en BF16) corresponde a la tabla de embeddings n-gram (`per_layer_token_embd`), que ocupa espacio en todos los ficheros aunque solo se lean unas pocas filas por token.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del fork y de los tipos de cuantización debe verificarse por separado.
- Para producción: verificar primero el funcionamiento en el hardware objetivo (especialmente AMD) y validar la calidad con el caso de uso concreto antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork ROCmFPX (rama `qwen4`): https://github.com/HarshaVardhan3002/ROCmFPX/tree/qwen4
- Repositorio ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- PR de soporte Qwen4 en llama.cpp upstream (PR #33626): no disponible como enlace directo en la información proporcionada
