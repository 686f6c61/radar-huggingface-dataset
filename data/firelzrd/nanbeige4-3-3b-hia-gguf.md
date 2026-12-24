# firelzrd/Nanbeige4.3-3B-HIA-GGUF

## Resumen

Nanbeige4.3-3B-HIA-GGUF es la distribucion en formato GGUF del modelo Nanbeige4.3-3B, preparada por el usuario firelzrd para funcionar con HIA (Hierarchical Indexed Attention), un mecanismo de atencion dispersa (sparse attention) sin entrenamiento que acelera la inferencia en contextos largos. El modelo base lo desarrolla Nanbeige; esta variante solo cambia el empaquetado y la configuracion de ejecucion, no los pesos. El archivo `Nanbeige4.3-3B-Q8_0.gguf` es una copia exacta del publicado en el repositorio oficial Nanbeige/Nanbeige4.3-3B-GGUF (revision `fe50591`), por lo que el credito del modelo y de la cuantizacion corresponde a sus autores.

El interes practico esta en que HIA vive en el motor (una rama de llama.cpp llamada `hia-llama`), no en el modelo: permite procesar ventanas de hasta 262.144 tokens con atencion dispersa y un rendimiento medido en RTX 3090 de 46-50 tokens/s a 65k-131k de contexto, frente a 12,7-37,2 tokens/s con atencion completa en dos GPU. Los metadatos del Hub indican 4.169.800.704 parametros de pesos completos, 4.4 GB de tamano de repositorio, licencia Apache 2.0 e idiomas ingles y chino.

Es relevante ahora porque ofrece una via de bajo coste para experimentar con contextos de 256k en GPU de consumo (RTX 3090) sin reentrenar el modelo, algo especialmente util para evaluar atencion dispersa en pipelines de llama.cpp y para desplegar agentes con memoria larga en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); atencion dispersa HIA opcional en el motor de inferencia |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens con HIA en llama.cpp (`-c 262144`); el contexto nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | Q8_0 (archivo publicado); el motor admite `-ctk q8_0 -ctv q8_0` para cache KV |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Nanbeige4.3-3B, un transformer de aproximadamente 4,17 mil millones de parametros segun los metadatos del Hub. Esta ficha no dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no aparecen en la informacion proporcionada.

La innovacion tecnica de esta distribucion no esta en los pesos, que son identicos a los del repositorio oficial, sino en HIA (Hierarchical Indexed Attention), una atencion dispersa "training-free" implementada en la rama `hia-llama` de llama.cpp. HIA organiza el contexto en clusters y lee un numero configurable de ellos por cabeza de clave y token (`HIATTN_READ`), con parametros adicionales como `HIATTN_ALIKE`, `HIATTN_SUBS`, `HIATTN_PLANES` y `HIATTN_REST`. En una version de llama.cpp sin HIA, el mismo archivo GGUF funciona con atencion completa sin cambios. La evaluacion en AMD (HIP) solo se midio con Qwen2.5-7B-Instruct-1M, por lo que el soporte de HIA en esa plataforma no esta validado para este modelo.

## Capacidades

- Generacion de texto conversacional en ingles y chino (etiquetas del Hub: conversational, text-generation).
- Procesamiento de contextos largos: hasta 262.144 tokens con HIA activado en llama.cpp.
- Ejecucion con atencion dispersa jerarquica para reducir el coste computacional en ventanas largas.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue mediante llama-server.
- Funcionamiento en modo de atencion completa si el binario de llama.cpp no incorpora HIA.
- Razonamiento, codigo, matematicas, tool calling o capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto en una sola GPU RTX 3090, el modelo puede procesar libros, informes legales o expedientes completos sin segmentacion, manteniendo coherencia entre secciones.
- Agentes con memoria larga en hardware de consumo: el uso de HIA reduce la penalizacion de atencion a 65k-131k tokens (46-50 tokens/s medidos frente a 12,7-37,2 con atencion completa), lo que permite mantener historiales conversacionales extensos en una RTX 3090.
- Resumen y extraccion de informacion sobre corpus largos: la ventana de 256k permite resumir o responder preguntas sobre conjuntos de documentos en una sola pasada, evitando pipelines de retrieval complejos.
- Evaluacion de atencion dispersa: investigadores pueden comparar configuraciones de `HIATTN_READ` (64, 128, 256, 512, 1216) y `HIATTN_READ_GROUPS` sobre un modelo de 4,17B con pesos fijos, aislando el efecto del algoritmo.
- Asistencia bilingue ingles-chino: el modelo cubre ambos idiomas, adecuado para traduccion, atencion al cliente o soporte tecnico en esos mercados.
- Despliegue local con llama-server: la configuracion documentada (`-c 262144 -fa on -ctk q8_0 -ctv q8_0 -np 1`) permite levantar un servidor compatible con API en una maquina con GPU NVIDIA CUDA o AMD HIP.
- Prototipado de chat conversacional de bajo coste: con 4,17B de parametros y cuantizacion Q8_0, cabe en GPU de consumo y sirve como banco de pruebas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card solo publica mediciones de generacion (tokens/s) en RTX 3090 con HIA frente a atencion completa. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Configuracion | Hidden codes a 256k | 65k (tok/s) | 131k (tok/s) |
|---|---|---|---|
| HIA, `HIATTN_READ=256` | 159/160 | 49,2 | 46,1 |
| HIA, `HIATTN_READ=64` | 159/160 | 50,4 | 47,5 |
| HIA, `HIATTN_READ=128` | 159/160 | 50,0 | 46,7 |
| HIA, `HIATTN_READ=512` | 159/160 | 47,7 | 44,3 |
| HIA, `HIATTN_READ=1216` | 159/160 | 43,1 | 40,6 |
| HIA, `HIATTN_READ_GROUPS=6144,1216,512,512` | 159/160 | 38,8 | 37,0 |
| Atencion completa, f16, 2 GPU | no medido | 37,2 | 24,9 |
| Atencion completa, q8_0, 2 GPU | 160/160 | 22,7 | 12,7 |

Todas las filas con HIA usan `HIATTN_ALIKE=6 HIATTN_SUBS=32` y una sola GPU. La columna "Hidden codes" indica el numero de codigos ocultos recuperados sobre 160 en el ajuste de 256k.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 4.4 GB y el archivo Q8_0 ronda ese tamano; con cache KV cuantizada (`-ctk q8_0 -ctv q8_0`) y contexto de 262.144 tokens la VRAM adicional es significativa, aunque no se publica una cifra exacta en la informacion disponible.
- GPU recomendadas: RTX 3090 (medicion oficial con HIA); el modelo admite NVIDIA (CUDA) y AMD (HIP), aunque en AMD HIA solo se verifico con Qwen2.5-7B-Instruct-1M.
- GPU de consumo: si, cabe en una RTX 3090 con HIA; el autor destaca que HIA permite contexto largo en una sola GPU frente a la atencion completa que requirio dos GPU.
- Opciones de despliegue: llama.cpp en la rama `hia-llama` de hiattn, con `llama-server` y los flags `-c 262144 -fa on -ctk q8_0 -ctv q8_0 -np 1`; sin HIA funciona en cualquier llama.cpp estandar con atencion completa.
- Nota de configuracion: `-np 1` es obligatorio porque HIA necesita un unico texto en la cache.
- Latencia y throughput: 38,8-50,4 tokens/s a 65k y 37,0-47,5 tokens/s a 131k con HIA en una RTX 3090; 12,7-37,2 tokens/s con atencion completa en dos GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-HIA-GGUF | 4,17B | hasta 262.144 con HIA | 46-50 tok/s a 65k-131k (RTX 3090, HIA) | Apache 2.0 | Hugging Face (firelzrd) |
| Nanbeige4.3-3B (original) | 4,17B | no disponible | no disponible | Apache 2.0 | Hugging Face (Nanbeige) |
| Nanbeige4.3-3B-GGUF (Q8_0 oficial) | 4,17B | no disponible | no disponible | Apache 2.0 | Hugging Face (Nanbeige) |
| Qwen2.5-7B-Instruct-1M | 7B | 1M (segun nombre del modelo) | no disponible para comparar directamente | no disponible en esta ficha | usado solo para pruebas HIA en AMD |

La comparativa detallada con modelos de la misma categoria (3B-4B, contexto largo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no estan modificados: las mejoras de HIA dependen del binario de llama.cpp de la rama `hia-llama`; con un llama.cpp estandar se ejecuta con atencion completa y sin aceleracion.
- Requiere `-np 1` (un unico texto en la cache); no sirve para servir multiples peticiones concurrentes con HIA activado.
- La validacion en AMD (HIP) solo se realizo con Qwen2.5-7B-Instruct-1M, no con este modelo.
- Solo se documentan ingles y chino; no hay informacion sobre otros idiomas.
- En 256k con HIA se recuperan 159 de 160 codigos ocultos frente a 160/160 con atencion completa, por lo que existe una perdida de fidelidad en la recuperacion de contexto.
- No hay informacion sobre sesgos, tasa de alucinacion ni licencia de uso comercial mas alla de Apache 2.0.
- El repositorio tiene 527 descargas y 0 likes en el momento de la consulta, lo que indica adopcion limitada y poca validacion por la comunidad.
- Si se necesita soporte de tool calling, agentes o multimodalidad, esta ficha no aporta evidencia de que el modelo los incluya.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Nanbeige4.3-3B-HIA-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Repositorio hiattn: https://github.com/firelzrd/hiattn
- Rama hia-llama: https://github.com/firelzrd/hiattn/tree/hia-llama
- Documentacion de configuracion: https://github.com/firelzrd/hiattn/blob/hia-llama/docs/hiattn.md
- Paper (ingles): https://github.com/firelzrd/hiattn/releases/latest/download/hia_en.pdf
- Paper (japones): https://github.com/firelzrd/hiattn/releases/latest/download/hia_ja.pdf
