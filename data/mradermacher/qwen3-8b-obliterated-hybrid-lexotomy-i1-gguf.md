# mradermacher/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-i1-GGUF

## Resumen

Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-i1-GGUF es una cuantizacion en formato GGUF del modelo 0xkaiken/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy, un derivado experimental de Qwen3-8B. El modelo base aplica tecnicas de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones), "obliteratus" y "lexotomy" (cirugia de vocabulario sobre el tokenizer). El resultado es un modelo de 8.190.735.360 parametros orientado a investigacion sobre alineamiento y comportamiento, no a produccion convencional.

Esta ficha concreta corresponde al repositorio de cuantizaciones publicado por mradermacher, un prolifico cuantizador de la comunidad, que ofrece variantes weighted/imatrix en el rango de 2,2 GB (i1-IQ1_S) hasta 5,8 GB (i1-Q5_K_S) y superiores, ademas de cuantizaciones estaticas en un repositorio hermano. El repo ocupa 96,4 GB en total por la acumulacion de todas las variantes.

La relevancia del modelo es doble: por un lado, demuestra el estado del arte en cuantizacion con imatrix para modelos de 8B, permitiendo ejecutar un transformer denso de ~8,2B en hardware de consumo; por otro, sirve como caso de estudio de las tecnicas de modificacion de comportamiento (abliteration) y de la fragilidad del tokenizer ante cirugia de vocabulario. No es un modelo recomendado para uso comercial directo sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (weighted/imatrix); estaticas en repo hermano |
| Idiomas soportados | en, zh, tr, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un derivado de Qwen3-8B, un transformer denso de la familia Qwen3. Sobre esa base, el autor 0xkaiken aplica tres intervenciones: abliteration (proyeccion de las activaciones para eliminar la direccion asociada al rechazo), obliteratus (variante de la misma familia de tecnicas) y lexotomy (modificacion del vocabulario del tokenizer, presumiblemente para eliminar o fusionar tokens). La combinacion "Hybrid" sugiere que se aplican varias tecnicas en secuencia. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3-8B en esta ficha, ni sobre si hubo RLHF/DPO adicional tras la modificacion.

Las cuantizaciones de este repositorio son de tipo i1 (imatrix), generadas con un fichero imatrix propio de 0,1 GB que pondera la importancia de cada tensor durante la cuantizacion. Esto produce, segun el autor, cuantizaciones de mayor calidad que las estaticas a igual tamano. La cuantizacion Q4_K_M (5,1 GB) es la recomendada por el autor como equilibrio velocidad/calidad; IQ4_XS (4,7 GB) se sugiere como alternativa de tamano similar con mejor calidad percibida.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas de Qwen3-8B.
- Modo de razonamiento con etiquetas think (segun los tags del modelo base, "reasoning").
- Capacidades multilingues: ingles, chino, turco y otros idiomas (tag "multilingual").
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este derivado; Qwen3-8B original lo soporta, pero la cirugia de vocabulario puede degradarlo.
- Capacidades de agente y razonamiento multi-paso: no confirmado para este derivado.
- Capacidad especial: comportamiento "abliterated", es decir, rechazo reducido ante peticiones que el modelo original rechazaria. Es el proposito principal del modelo.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento de rechazo tras abliteration, comparando respuestas con el Qwen3-8B original en un mismo prompt. Adecuado porque el efecto de la intervencion es precisamente el objeto de estudio.
- Analisis de robustez del tokenizer: la cirugia de vocabulario (lexotomy) permite evaluar como afecta la eliminacion o fusion de tokens a la perplejidad y a la generacion en distintos idiomas. Util para investigadores de tokenizers.
- Evaluacion de cuantizacion imatrix: comparar las variantes i1-IQ2_M, i1-Q4_K_M e i1-Q5_K_M sobre el mismo modelo base permite medir la degradacion por cuantizacion en un modelo ya modificado.
- Experimentos de red teaming controlados: el modelo sirve como sujeto de prueba para estudiar la eficacia de las tecnicas de abliteration frente a clasificadores de seguridad externos.
- Generacion de texto en turco y chino: los tags indican soporte para estos idiomas, util para probar si la cirugia de vocabulario degrada el rendimiento en idiomas de bajos recursos.
- Despliegue en hardware de consumo para demos: la variante i1-Q4_K_M (5,1 GB) cabe en GPUs de 8 GB de VRAM, permitiendo ejecutar un 8B modificado en un portatil con GPU consumer.
- Estudio de la relacion entre cuantizacion y comportamiento: comparar si la abliteration se mantiene tras cuantizar a 2-3 bits es un experimento relevante sobre la localizacion de las direcciones de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto. i1-IQ1_S (2,2 GB) requiere ~3 GB; i1-Q4_K_M (5,1 GB) requiere ~6-7 GB con contexto moderado; i1-Q5_K_M requiere ~7-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para consumer; A100/H100 para despliegue multi-usuario.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores. Las variantes IQ1/IQ2 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa para un 8B denso en Q4_K_M, se espera un throughput de decenas de tokens por segundo en una RTX 4090, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-i1 (este) | 8,19B | no disponible | apache-2.0 | GGUF | Derivado abliterated con cirugia de vocabulario |
| Qwen3-8B (original) | 8,19B | no disponible | apache-2.0 | safetensors, GGUF | Base sin modificaciones, comportamiento alineado |
| Qwen3-8B-OBLITERATED-Hybrid-Lexotomy (base) | 8,19B | no disponible | apache-2.0 | safetensors | Modelo sin cuantizar del que deriva este repo |
| Qwen3-8B-GGUF (cuantizaciones oficiales/comunitarias) | 8,19B | no disponible | apache-2.0 | GGUF | Alternativa sin modificaciones de comportamiento |

## Limitaciones y advertencias

- Modelo experimental de investigacion: los tags incluyen "research"; no esta pensado para produccion sin evaluacion exhaustiva.
- La abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido danino o no filtrado. Requiere moderacion externa en cualquier despliegue publico.
- La cirugia de vocabulario (lexotomy) puede degradar la tokenizacion en idiomas distintos del ingles y el chino, con riesgo de peor perplejidad y generacion en turco u otros idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los derivados abliterated no suelen mejorar la factualidad.
- Las cuantizaciones de 1-2 bits (i1-IQ1_S, i1-IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate".
- Licencia apache-2.0 heredada de Qwen3-8B, pero la modificacion del modelo puede tener implicaciones legales y eticas segun la jurisdiccion; revisar los terminos de Qwen antes de uso comercial.
- Sin datos de benchmarks: no se puede afirmar que el modelo mantenga el rendimiento de Qwen3-8B en tareas estandar.
- El repo ocupa 96,4 GB por acumular todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face de este modelo: https://huggingface.co/mradermacher/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/0xkaiken/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-i1-GGUF
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia de Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
