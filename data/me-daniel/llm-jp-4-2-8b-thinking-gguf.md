# Me-Daniel/llm-jp-4.2-8b-thinking-GGUF

## Resumen
Me-Daniel/llm-jp-4.2-8b-thinking-GGUF es una cuantizacion en formato GGUF para llama.cpp del modelo llm-jp-4.2-8b-thinking, desarrollado por el National Institute of Informatics (NII) de Japon. El modelo original es un LLM de 8.590.200.832 parametros (~8,6 B) entrenado para razonamiento con modo de pensamiento y uso de herramientas, orientado a japones e ingles. Esta cuantizacion ofrece dos variantes (5,5 GB y 4,4 GB) con menor deriva respecto al original que las opciones oficiales Q4_K_M y Q3_K_M.

La relevancia practica de esta publicacion radica en dos correcciones tecnicas: por un lado, mantiene los caracteres de salto de linea y tabulador en llama.cpp 1.2.0, que los trataba como "unknown" con el archivo oficial; por otro, reduce la divergencia de salida medida como KL divergencia en un 48% (variante de 5,5 GB frente a Q4_K_M) y un 52% (variante de 4,4 GB frente a un Q3_K_M de construccion propia). El modelo base esta bajo licencia Apache 2.0 y soporta flujos conversacionales con etiquetas think para el razonamiento previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer del modelo base llm-jp/llm-jp-4.2-8b-thinking) |
| Parametros totales | 8.590.200.832 (~8,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens segun configuracion de llama-server (`-c 32768`); 16.384 en configuraciones recomendadas para 8 GB y Mac |
| Tipos de cuantizacion | GGUF cuantizado con mezcla por capas: variante 5,5 GB (predominio de 4 bits con ajuste por importancia) y variante 4,4 GB (mayoritariamente 4 bits con pesos 3 bits en la matriz gate y primeras cuatro capas) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base llm-jp-4.2-8b-thinking es un LLM abierto japones e ingles del National Institute of Informatics, con modo de razonamiento previo (etiquetas think) y soporte de tool calling. La informacion disponible no detalla la arquitectura interna (tipo exacto de transformer, atencion, datos de entrenamiento, tokens de preentrenamiento, ni si se aplico RLHF o DPO). Lo conocido es que el modelo original ocupa 17,2 GB en precision original (probablemente BF16/FP16) y que el vocabulario no contiene tokens propios para saltos de linea ni tabuladores, lo que obligo a una correccion especifica en la cuantizacion.

El proceso de cuantizacion aplica cuatro pasos: (1) reasignacion de tres tokens no usados del vocabulario a los caracteres de salto de linea y tabulador, copiando los embeddings correspondientes del original, para que llama.cpp 1.2.0 los lea correctamente; (2) asignacion no uniforme de bits por capa medida con datos de importancia (imatrix): en el archivo de 5,5 GB, atencion y parte de la feed-forward reciben mas bits que en el Q4_K_M oficial; en el de 4,4 GB, la mayoria de pesos de 3 bits se concentran en la matriz gate de la feed-forward y en las primeras cuatro capas, con 4 bits en el resto; (3) sin token BOS adicional, igual que el tokenizer original; (4) en la variante de 4,4 GB, un ajuste corto de los factores de escala de los bloques comprimidos y de los pesos de normalizacion para acercar las salidas al original, sin cambiar tamano ni formato. La deriva se midio como KL divergencia sobre 96 respuestas generadas por el original (54 prompts en japones, 42 en ingles, incluyendo matematicas, codigo y tool calls), obteniendo intervalos de confianza al 95% de 46-50% menos deriva y 50-53% menos deriva respectivamente.

## Capacidades
- Generacion de texto conversacional en japones e ingles con razonamiento previo mediante etiquetas think.
- Soporte de tool calling y function calling (evaluado con BFCL).
- Razonamiento matematico (evaluado con GSM8K).
- Seguimiento de instrucciones exactas en japones (evaluado con M-IFEval).
- Ajuste de esfuerzo de razonamiento mediante `--reasoning-effort high|medium|low` (por defecto medium).
- Compatible con endpoints de llama.cpp (`endpoints_compatible`), cableado multi-turno con contexto configurable.
- Manejo correcto de prompts con saltos de linea y tabuladores, incluyendo codigo pegado.

## Casos de uso
- Atencion al cliente automatizada en japones: el modelo gestiona conversaciones multi-turno con contexto configurable hasta 16.384-32.768 tokens y mantiene el razonamiento previo; su soporte de tool calling permite consultar APIs de pedidos o stocks durante la charla.
- Generacion de codigo con prompts multilinea: la correccion de saltos de linea y tabuladores evita la lectura defectuosa de fragmentos de codigo, algo relevante en prompts con cuatro o mas saltos de linea.
- Asistentes con invocacion de herramientas (BFCL ~87% en la variante de 5,5 GB): integrable en agentes que deciden que funcion llamar y ejecutan la llamada en un bucle multi-paso.
- Evaluacion de razonamiento matematico en japones: con 95% en GSM8K y esfuerzo alto (`--reasoning-effort high`), util para tutoria o resolucion de problemas paso a paso.
- Despliegue local en GPU de 8 GB: la variante de 4,4 GB con `-c 16384` consume aproximadamente 6,3 GB, adecuada para asistentes de escritorio o prototipos sin servidor conectado.
- Servidor conversacional en estacion de trabajo con 12 GB o mas: la variante de 5,5 GB con `-c 32768` (unos 9,4 GB de memoria) soporta contexto largo para documentos o conversaciones extensas.
- Aplicaciones en Mac con 16 GB o mas: la variante de 5,5 GB con `-c 16384` usa unos 7,3 GB, funcionando en Apple Silicon (medicion en M5 Pro: 42,3 tokens/s de escritura frente a 46,5 del Q4_K_M oficial).
- Cumplimiento de instrucciones complejas en japones para pipelines internos (M-IFEval 81% en 5,5 GB), por ejemplo generacion de respuestas siguiendo plantillas exactas.

## Benchmarks y rendimiento

Datos publicados en la model card del cuantizador:

| Test | Preguntas | 5,5 GB | 4,4 GB | Original (17,2 GB) |
|---|---:|---:|---:|---:|
| Tool calls (BFCL) | 200 | 87,0% | 86,5% | 87,5% |
| Matematicas (GSM8K) | 100 | 95% | 94% | 93% |
| Instrucciones exactas en japones (M-IFEval) | 100 | 81% | 80% | 82% |

| Deriva (menor es mejor) | Este archivo | Archivo comparado | Diferencia |
|---|---:|---:|---:|
| 5,5 GB frente a Q4_K_M oficial (5,50 GB) | 0,0069 | 0,0133 | 48% menos |
| 4,4 GB frente a Q3_K_M propio (4,37 GB) | 0,0229 | 0,0474 | 52% menos |

- Deriva por idioma en el archivo 5,5 GB: japones 0,0079 frente a 0,0149 del Q4_K_M; ingles 0,0059 frente a 0,0118.
- Deriva por idioma en el archivo 4,4 GB: japones 0,0258 frente a 0,0538 del Q3_K_M; ingles 0,0203 frente a 0,0412.
- Sobre 400 preguntas, cada archivo quedo atrapado en repeticiones 6 veces frente a 4 veces del original.
- Rendimiento en M5 Pro: 5,5 GB escribe 42,3 tokens/s (un 9% mas lento que 46,5 tokens/s del Q4_K_M); 4,4 GB escribe 50,9 tokens/s (un 9% mas rapido que 46,8 del Q3_K_M).
- No hay resultados publicados del modelo original en MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware
- Variante 5,5 GB: GPU de 12 GB o mas con `-c 32768` (unos 9,4 GB de memoria por conversacion) o GPU de 8 GB con `-c 8192` (unos 6,2 GB).
- Variante 4,4 GB: GPU de 8 GB con `-c 16384` (unos 6,3 GB).
- Mac con 16 GB o mas: variante 5,5 GB con `-c 16384` (unos 7,3 GB).
- Cabe en GPU de consumo desde 8 GB (variante 4,4 GB) y 12 GB (variante 5,5 GB con contexto amplio); no se proporcionan datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: llama.cpp (llama-server), version 1.2.0 o superior (build b13464 o posterior recomendada por la correccion de saltos de linea); Ollama, vLLM y TGI no aparecen en la informacion disponible.
- Throughput medido en Apple M5 Pro: 42,3 tokens/s (5,5 GB) y 50,9 tokens/s (4,4 GB); no se informan latencias ni velocidad de lectura concreta en GPU.
- Tamano total del repositorio: 9,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---:|---|---|---|
| Me-Daniel/llm-jp-4.2-8b-thinking-GGUF (5,5 GB) | ~8,6 B | 32.768 configurable | BFCL 87,0%, GSM8K 95%, M-IFEval 81% | Apache 2.0 | GGUF |
| llm-jp-4.2-8b-thinking (original) | ~8,6 B | no disponible | BFCL 87,5%, GSM8K 93%, M-IFEval 82% | Apache 2.0 | 17,2 GB, formato no especificado |
| Q4_K_M oficial (5,50 GB) | ~8,6 B | no disponible | no disponible | Apache 2.0 | GGUF |
| Q3_K_M propio (4,37 GB) | ~8,6 B | no disponible | no disponible | Apache 2.0 | GGUF |

No hay modelos comparables de terceros publicados en la informacion disponible.

## Limitaciones y advertencias
- El vocabulario original carece de tokens para saltos de linea y tabuladores; en builds de llama.cpp anteriores a b13464 se pierden, por lo que se exige version 1.2.0 o superior.
- llama.cpp 1.2.0 aun pierde caracteres ausentes del vocabulario.
- Los tres tests tienen tamanos de muestra reducidos (100-200 preguntas); la model card advierte que las diferencias pequenas pueden deberse al azar.
- Riesgo de bucles de repeticion: sobre 400 preguntas, cada archivo se atasco 6 veces frente a 4 del original.
- Solo japones e ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- La variante 5,5 GB escribe un 9% mas lento que el Q4_K_M oficial en M5 Pro; la 4,4 GB es un 9% mas rapida que el Q3_K_M propio.
- La deriva no nula implica que las respuestas no son identicas al modelo original; los numeros KL (0,0069-0,0229) cuantifican esa divergencia.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos, datos de entrenamiento ni implicaciones de uso derivadas del modelo base.
- El repositorio no registra descargas ni validacion comunitaria (0 descargas, 1 like al momento de la consulta).

## Enlaces
- https://huggingface.co/Me-Daniel/llm-jp-4.2-8b-thinking-GGUF
- https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- https://github.com/ggml-org/llama.cpp/releases
