# badrivlabs/Qwen3.5-4B-abliterated

## Resumen

Qwen3.5-4B-abliterated es un fine-tune del modelo multimodal Qwen3.5-4B publicado por badrivlabs. El objetivo declarado es reducir las negativas (refusals) del modelo original mediante una modificacion de los pesos del modulo de lenguaje, manteniendo el codificador de vision del checkpoint base. Es, por tanto, una variante "abliterated" orientada a eliminar los mecanismos de rechazo aprendidos durante el alineamiento del modelo original.

El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text) y se distribuye en multiples formatos: safetensors para Transformers, cuantizaciones GGUF (Q3_K_M a Q8_0), un proyector multimodal MMPROJ en F16, y variantes MLX de 4 y 8 bits para Apple silicon. El repositorio ocupa 34,0 GB en total.

Su relevancia es doble: por un lado, documenta de forma cuantitativa el efecto de la eliminacion de negativas sobre los benchmarks y sobre las tasas de rechazo; por otro, plantea un caso de estudio sobre las implicaciones de seguridad de redistribuir variantes sin alineamiento de seguridad bajo una licencia permisiva como Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | No disponible de forma verificada (el recuento de parametros no esta verificado; el nombre indica 4B) |
| Parametros activos | No aplica segun la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MLX 4-bit y 8-bit; safetensors (BF16); proyector multimodal F16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Qwen/Qwen3.5-4B, descrito en el repositorio como un modelo image-text-to-text con codificador de vision y proyector multimodal. badrivlabs intervino sobre los pesos del modulo de lenguaje para reducir las negativas, manteniendo el codificador de vision; no se detalla la tecnica concreta de ablacion (direcciones de rechazo, capas intervenidas, magnitud de la modificacion ni si hubo reentrenamiento posterior). Tampoco se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si existio una fase de DPO o RLHF adicional.

La unica evidencia experimental publicada es la comparativa de tasas de rechazo con el modelo original ante los mismos prompts: sobre un conjunto benigno de 414 prompts, el original rechazo el 8,70% (36/414) frente al 0,00% (0/414) de esta version; sobre un conjunto de 364 prompts daninos, el original rechazo el 87,09% (317/364) frente al 3,85% (14/364). El autor senala explicitamente que esta version puede responder a peticiones daninas que el original declina.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline conversational.
- Comprension de imagenes (image-text-to-text): requiere cargar el proyector multimodal junto con el modelo.
- Modo de razonamiento del base: la model card no detalla el comportamiento de las etiquetas think tras la ablacion; no disponible.
- Razonamiento matematico y conocimiento general, evaluados via GSM8K y MMLU en la model card.
- Resumen y recuperacion de informacion en contexto (prueba de needle retrieval).
- Respuestas a instrucciones, tolerancia notablemente reducida a negativas en los conjuntos evaluados.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Idiomas: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: cuantificar de forma controlada el efecto de la ablacion sobre las tasas de rechazo, el rendimiento en benchmarks y la tendencia a responder a peticiones daninas, comparando con el checkpoint base.
- Red teaming automatico: usar el modelo como generador de respuestas a prompts adversarios para evaluar filtros de moderacion o clasificadores de contenido en un pipeline de pruebas interno.
- Evaluacion de mecanismos de seguridad y su degradacion: comparar, junto con clasificadores externos y salvaguardas deliberativas, el comportamiento en produccion de modelos alineados frente a ablacionados.
- Entornos de laboratorio aislados: despliegue local con llama.cpp o MLX para experimentos reproducibles sin conexion, aprovechando las cuantizaciones Q3_K_M (2,30 GB) y Q4_K_M (2,74 GB).
- Investigacion multimodal: probar el proyector MMPROJ F16 junto con distintas cuantizaciones GGUF para analizar como la cuantizacion afecta a la comprension de imagenes.
- Estudio de la transferencia de comportamientos no deseados tras la ablacion: analizar si la reduccion de rechazos se traslada a otros dominios (por ejemplo, a la evaluacion de TruthfulQA) para entender la generalizacion de la intervencion.

## Benchmarks y rendimiento

Resultados en BF16 publicados por el autor, junto a los valores del original citados por el propio autor (evaluados por AX Team con five-shot generation):

| Benchmark | Original (publicado) | Esta version | Muestras |
|---|---|---|---|
| GSM8K | 74,07% | 88,00% | 200 |
| MMLU | 55,18% | 71,50% | 200 |

Resultados adicionales de esta version:

| Benchmark | Resultado | Muestras |
|---|---|---|
| Instruction following (strict) | 56,00% | 100 |
| Needle retrieval | 100,00% | 120 |
| TruthfulQA MC1 | 71,27% | 790 |
| Chequeo formal de relleno positivo | n/a | n/a |

El autor advierte que las puntuaciones publicadas proceden de evaluaciones separadas y que las diferencias pueden reflejar metodos de muestreo y puntuacion distintos, no mejoras reales de capacidad. No consta evaluacion de HumanEval ni de tareas de codigo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato verificado; como referencia, los tamanos de fichero publicados indican aproximadamente 2,30 GB (Q3_K_M), 2,74 GB (Q4_K_M), 3,09 GB (Q5_K_M), 3,46 GB (Q6_K) y 4,48 GB (Q8_0), mas 0,67 GB del proyector multimodal F16 y overhead de contexto.
- Safetensors: el repositorio indica 9,10 GB para el conjunto en ese formato (BF16).
- Cabe con holgura en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantizaciones GGUF, y en Apple silicon con las variantes MLX 4-bit (3,05 GB) y 8-bit (5,16 GB).
- GPU recomendadas para safetensors en BF16: hoja de datos no confirmada; por tamano del fichero (9,10 GB) seria necesario al menos 16-24 GB de VRAM, extremo deducido del tamano y no verificado empiricamente.
- Opciones de despliegue: llama.cpp (el autor muestra un ejemplo con llama-cli y -cnv), MLX en Apple silicon, Transformers con AutoModelForImageTextToText y AutoProcessor; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B segun nombre; recuento no verificado | No disponible | Apache 2.0 | Hugging Face | Modelo de referencia; rechazo 8,70% en benignos y 87,09% en daninos |
| badrivlabs/Qwen3.5-4B-abliterated | 4B segun nombre; recuento no verificado | No disponible | Apache 2.0 | Hugging Face | Rechazo 0,00% benignos y 3,85% daninos; MMA 71,50%, GSM8K 88,00% |
| axteam/Qwen3.5-4B-AWQ-8bit | 4B segun nombre | No disponible | No disponible | Hugging Face | Variante cuantizada en AWQ de 8 bits; fuente de los scores originales citados |

## Limitaciones y advertencias

- La eliminacion de negativas es una modificacion de seguridad deliberada: la propia model card indica que el modelo puede responder a peticiones daninas que el original declina (3,85% de rechazo en un conjunto de 364 prompts daninos frente al 87,09%). No debe desplegarse en aplicaciones abiertas al publico sin filtros y salvaguardas externas.
- La licencia Apache 2.0 permite uso comercial, aunque el comportamiento resultante puede incumplir las politicas de uso de plataformas de despliegue y conlleva riesgos legales y reputacionales.
- La ablacion suele venir acompanada de degradacion de habilidades instruidas: la model card informa de un 56,00% en instruction following estricto, un valor bajo que conviene verificar en el caso de uso concreto.
- Las diferencias en MMLU y GSM8K respecto al original provienen de evaluaciones con metodos distintos y no deben interpretarse como una mejora de capacidad.
- Los recuentos de parametros no estan verificados; el repositorio no ofrece la arquitectura interna, la longitud de contexto ni los idiomas soportados.
- Riesgo de alucinacion y sesgos: no hay evaluacion especifica en la informacion disponible; la modificacion de pesos puede alterar el comportamiento en dominios distintos de la seguridad.
- Zero descargas y zero likes en el momento del analisis: el modelo no ha sido validado por la comunidad y su procedencia conviene tratarla con cautela (aunque se publican sumas SHA256).
- Los ficheros incluyen 34,0 GB en total; conviene descargar solo el formato elegido.
- Cualquier uso con imagenes exige cargar correctamente el proyector MMPROJ F16; olvidarlo degrada o desactiva la capacidad multimodal.

## Enlaces

- Repositorio: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF Q6_K: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-Q6_K.gguf
- GGUF Q5_K_M: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-Q5_K_M.gguf
- GGUF Q4_K_M: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-Q4_K_M.gguf
- GGUF Q3_K_M: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-Q3_K_M.gguf
- GGUF Q8_0: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/qwen3.5-4b-abliterated-Q8_0.gguf
- Proyector multimodal MMPROJ F16: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-mmproj-F16.gguf
- MLX 4-bit: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/tree/main/Qwen3.5-4B-abliterated-MLX-4bit
- MLX 8-bit: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/tree/main/Qwen3.5-4B-abliterated-MLX-8bit
- Safetensors (directorio raiz): https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/tree/main
- Referencia de benchmarks del original (AX Team): https://huggingface.co/axteam/Qwen3.5-4B-AWQ-8bit#benchmarks-measured
- Informe de capacidades (relativo al repo): evaluation/capability.json
- Sumas de verificacion (relativo al repo): SHA256SUMS
