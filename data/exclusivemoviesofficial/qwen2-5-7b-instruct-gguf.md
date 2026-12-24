# ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct-GGUF

## Resumen

`ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct-GGUF` es una recodificación en formato GGUF, cuantizada a Q4_K_M, de una copia publicada por el mismo autor de `Qwen/Qwen2.5-7B-Instruct`, el modelo instructivo de 7,6 mil millones de parámetros de la familia Qwen2.5 de Alibaba. El repositorio no introduce ningún entrenamiento ni ajuste propio: es una conversión mecánica de los pesos safetensors originales a un único fichero GGUF de 4,68 GB (4,9132 bits por peso) generada por el usuario `ExclusiveMoviesOfficial`.

La relevancia de este espejo es logística más que algorítmica: documenta de forma inusualmente detallada el proceso de conversión y cuantización ejecutado en una máquina con 1 vCPU, 1.993 MB de RAM y sin swap, incluyendo los parches necesarios (`--use-temp-file`, `gguf.LazyChunkedTensor` y `--max-buffer-size 256`) para no agotar la memoria. El autor advierte explícitamente de que el fichero cuantizado **no se ha llegado a ejecutar**, por lo que no hay evidencia empírica de que la inferencia funcione correctamente.

Al tratarse de una derivación directa de Qwen2.5-7B-Instruct, sus capacidades, contexto y rendimiento son los del modelo base: transformer denso de 7,6 B parámetros con ventana de contexto de 128 K tokens en la versión instructiva original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (4,9132 BPW); el F16 intermedio no se publica |
| Idiomas soportados | en (segun metadatos del repo; el modelo base es multilingue) |
| Licencia | apache-2.0 (upstream); el autor reclama licencia propietaria sobre sus propios artefactos |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: fichero `qwen2.5-7b-instruct-q4_k_m.gguf` de 4.683.073.632 bytes, sha256 `a22af76b3d0e3689d7e975f69f8ab6c2df67efcb1627d5a8ad4dc2cb16b6a7ed`; tamaño total del repo 19,9 GB; 1.413 descargas y 0 likes en el momento de la consulta; creado el 2026-12-07 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a la del modelo base Qwen2.5-7B-Instruct: un transformer decoder-only denso de 7.615.616.512 parámetros, con embeddings de tokens de aproximadamente 545 M parámetros (`token_embd`), según se deduce de la model card del espejo. No hay información en la documentación proporcionada sobre el número de capas, dimensiones ocultas, cabezas de atención, vocabulario o detalles de entrenamiento (tokens vistos, composición del dataset, uso de RLHF o DPO). Tampoco se documentan innovaciones técnicas propias de este repositorio: la model card describe únicamente el proceso de conversión y cuantización, no cambios arquitectónicos.

El proceso de conversión se realizó con `convert_hf_to_gguf.py` del commit `307ffd87481d64aea413003ac9e798669f06d4ce` de llama.cpp, partiendo de cuatro ficheros safetensors que suman 15.231.271.888 bytes, para producir un F16 intermedio de 15.237.853.280 bytes y 339 tensores. La cuantización a Q4_K_M se hizo con `llama-quantize --max-buffer-size 256`, tardó 820.800 ms y terminó con código 0. El parche `gguf.LazyChunkedTensor` se validó convirtiendo phi-2 F16 con y sin parche y comparando byte a byte el resultado.

## Capacidades

Las capacidades que se listan a continuación corresponden al modelo base Qwen2.5-7B-Instruct; la model card de este espejo no aporta verificaciones propias.

- Generación de texto conversacional en inglés, con plantilla de chat instructiva.
- Razonamiento y resolución de problemas de varios pasos.
- Generación y explicación de código en múltiples lenguajes.
- Matemáticas y cálculo simbólico o numérico de complejidad media.
- Soporte de tool calling y function calling en el modelo base.
- Capacidades de agente y razonamiento multi-paso.
- Multilingüismo en el modelo base (los metadatos del repo solo declaran `en`).
- No dispone de visión, audio ni modo de razonamiento extendido dedicado.

## Casos de uso

- Asistente conversacional local en inglés: el fichero Q4_K_M de 4,68 GB cabe en GPU de consumo y permite desplegar un chatbot instructivo sin conexión a servicios externos, ideal para prototipos y entornos aislados.
- Generación de código en equipos con recursos limitados: mediante llama.cpp u Ollama se puede ejecutar en un portátil con 8 GB de VRAM o incluso en CPU con cuantización Q4_K_M, para autocompletado y explicación de fragmentos.
- Automatización de tareas de texto en pipelines de CI: integrado con llama.cpp como dependencia ligera, puede generar resúmenes de diffs, changelogs o documentación técnica en inglés sin depender de APIs de terceros.
- Procesamiento por lotes en servidores sin GPU: al ser un GGUF, puede ejecutarse en CPU con `llama-server` o `llama-cli` para clasificación y extracción de información sobre volúmenes moderados.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la pérdida de calidad de Q4_K_M frente al modelo original, siempre que el usuario lo ejecute antes (el autor advierte de que no se ha probado).
- Educación y experimentación con modelos abiertos: el repositorio documenta de forma detallada el flujo de conversión y cuantización en hardware muy restringido, lo que lo convierte en material didáctico para reproducir el proceso en máquinas de 2 GB de RAM.
- Integración con herramientas compatibles con la API de OpenAI: el tag `endpoints_compatible` indica que puede conectarse a clientes que hablan el protocolo de endpoints, útil para sustituir APIs en pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del espejo no incluye ninguna medición y advierte explícitamente de que el fichero cuantizado no se ha ejecutado nunca, por lo que ni siquiera hay evidencia empírica de que produzca salidas coherentes. Los benchmarks públicos de Qwen2.5-7B-Instruct (MMLU, HumanEval, GSM8K, etc.) corresponden al modelo base original y no se reproducen aquí porque la información proporcionada no los recoge.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 4,7 GB para los pesos más overhead de contexto (unos 5-6 GB con 4-8 K tokens de contexto).
- VRAM para el F16 intermedio (no publicado): unos 15,2 GB de pesos, más overhead; requiere GPU de 24 GB o más.
- GPU recomendadas: cualquier GPU con 8 GB o más para Q4_K_M (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); A100/H100 solo tienen sentido para despliegues concurrentes o el F16.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con Q4_K_M; en 6 GB con cuantizaciones más agresivas no documentadas aquí.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), llama-server con API compatible, y servidores derivados de llama.cpp como LM Studio. vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponible. No hay mediciones publicadas ni ejecución verificada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct-GGUF` | 7,6 B | no disponible en el repo | apache-2.0 upstream + reclamo propietario del autor | HF, 1.413 descargas |
| `Qwen/Qwen2.5-7B-Instruct` (original) | 7,6 B | 128 K tokens | apache-2.0 | HF oficial, ampliamente usado |
| `Qwen/Qwen2.5-7B-Instruct-GGUF` (oficial) | 7,6 B | 128 K tokens | apache-2.0 | HF oficial, cuantizaciones verificadas |
| `bartowski/Qwen2.5-7B-Instruct-GGUF` (comunidad) | 7,6 B | 128 K tokens | apache-2.0 | HF, múltiples cuantizaciones (Q2 a Q8) |

La diferencia práctica entre este espejo y las alternativas oficiales o de la comunidad es la ausencia de verificación: el autor no ha ejecutado el fichero y recomienda al usuario hacerlo antes de confiar en él. El modelo base, el contexto y la licencia upstream son idénticos.

## Limitaciones y advertencias

- El fichero cuantizado no se ha ejecutado: no existe evidencia de que la inferencia produzca salidas correctas. El propio autor recomienda probarlo antes de cualquier uso.
- Riesgo de alucinación estándar de un modelo de 7 B sin verificación adicional; la cuantización Q4_K_M puede degradar ligeramente la calidad frente al original.
- Sesgos: no documentados en la información proporcionada; heredados del entrenamiento del Qwen2.5-7B-Instruct original.
- Idioma: los metadatos del repo solo declaran inglés (`en`), aunque el modelo base es multilingüe; el soporte multilingüe no está verificado en este espejo.
- Licencia: existe una contradicción en la model card. El campo `license` del Hub y la sección "Licence and source" indican apache-2.0 (upstream), mientras que la sección "Licence" final afirma que los pesos son propietarios de EXCLUSIVE MOVIES LTD y que "no se reclama licencia upstream sobre los ficheros de este repositorio". Un uso comercial debe aclarar este punto antes de adoptar el repositorio; en la práctica los pesos derivan de Qwen/Qwen2.5-7B-Instruct bajo Apache-2.0, que exige reproducir el aviso de licencia y la atribución.
- El espejo se basa en una copia intermedia `ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct` (revisión `815622673b84b636d2b7222240a56815ef6864cc`) en lugar de directamente en el repositorio oficial `Qwen/Qwen2.5-7B-Instruct`; no hay verificación de que esa copia intermedia sea bit a bit idéntica al original.
- El proceso de conversión usó parches personalizados en el convertidor de llama.cpp; aunque se validó con phi-2, no hay prueba de que el GGUF resultante coincida con una conversión estándar del modelo original.
- `--max-buffer-size 256` es una limitación de la máquina que produjo el fichero, no del modelo; en máquinas con 16 GB o más ese flag no es necesario y ralentiza la cuantización.
- Tamaño del repositorio: 19,9 GB, muy superior al fichero principal de 4,68 GB, probablemente por la inclusión de otros artefactos no listados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct-GGUF
- Modelo base en el Hub (copia del autor): https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia Apache-2.0 del original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- llama.cpp (conversor y cuantizador): https://github.com/ggml-org/llama.cpp
