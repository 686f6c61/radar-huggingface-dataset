# asterbraid/sedweave-0.5b-synthetic

## Resumen

Sedweave 0.5B Synthetic es un modelo de lenguaje especializado en la traducción de peticiones de procesamiento de texto en inglés a comandos `sed` ejecutables. Lo desarrolla Asterbraid como un fine-tune LoRA de Qwen2.5-Coder-0.5B-Instruct, fusionado en pesos estándar de Transformers para permitir inferencia local y offline sin dependencia de APIs externas. El modelo resuelve un problema muy concreto: generar una única línea de comando `sed`, sin nombre de fichero, sin tuberías, sin Markdown y sin explicaciones, a partir de una descripción en lenguaje natural y una muestra representativa de la entrada.

Con 494.032.768 parámetros (aproximadamente 0,5B) y una ventana de contexto de 1024 tokens, se posiciona como una herramienta ligera y determinista para tareas de transformación de texto en entornos de línea de comandos. Su relevancia radica en que demuestra que un modelo de tamaño reducido, entrenado con datos sintéticos verificados por ejecución, puede superar a su modelo base en una tarea acotada: pasa de un 0% de comandos válidos y correctos a un 100% en el split de test sintético.

La ficha refleja un modelo de nicho, con licencia Apache-2.0, publicado en diciembre de 2026, con cero descargas y cero likes en el momento de la consulta. No debe confundirse con un modelo de propósito general: su alcance está deliberadamente restringido a la generación de comandos `sed` sobre una única entrada de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado de Qwen2.5-Coder-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | FP32 (optimización), BF16 (exportación), GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (pesos y código); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parámetros. Sobre esa base se aplicó un fine-tune LoRA de rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones de atención y MLP; el adaptador se fusionó posteriormente en los pesos ordinarios de Transformers. El entrenamiento usó 30.600 filas del dataset asterbraid/sedweave-data (con 1.700 filas de validación), una sola época, decaimiento coseno, learning rate 5e-05, batch efectivo de 64, longitud máxima de secuencia de 1024, precisión FP32 para estabilidad numérica, exportación en BF16, AdamW no fusionado y norma máxima de gradiente de 0,5.

La innovación técnica principal no está en la arquitectura, sino en el proceso de verificación por ejecución: cada comando de referencia del dataset fue ejecutado con GNU sed sobre dos entradas distintas, de modo que el modelo aprende a producir comandos que no solo son sintácticamente válidos, sino que reproducen exactamente la salida esperada. El split de test contiene 1.700 filas generadas por gramática a partir de las mismas 34 familias de tareas que el entrenamiento, con registros aleatorios distintos pero posibles pares petición/comando repetidos con nuevas entradas; por tanto, mide comportamiento en distribución y no competencia general en el mundo real.

## Capacidades

- Traducción de texto a comando `sed`: convierte una petición en inglés más una entrada representativa en un único comando `sed` desnudo, sin nombre de fichero, sin tubería, sin Markdown y sin explicación.
- Generación determinista: el autor reporta resultados con generación greedy, una predicción por fila.
- Verificación por ejecución: los comandos generados se validan ejecutándolos con GNU sed sobre la entrada primaria y una segunda entrada.
- Soporte de cuantización GGUF: builds Q4_K_M y Q8_0 listos para llama.cpp y Ollama.
- Integración CLI: el repositorio incluye una herramienta de línea de comandos con opción `--run` para ejecutar el comando con una guarda de seguridad.
- Capacidad conversacional: heredada del modelo base, aunque el contrato de salida del fine-tune está restringido a un único comando.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Automatización de transformaciones de texto en scripts de shell: el modelo genera el comando `sed` exacto para reemplazos, inserciones o borrados descritos en lenguaje natural, lo que permite a pipelines de CI/CD construir transformaciones sin escribir la sintaxis a mano.
- Asistente para administradores de sistemas: dado un fichero de configuración y una petición como "sustituye todas las apariciones de amber por delta", el modelo produce el comando listo para revisar y ejecutar, reduciendo errores de sintaxis en expresiones regulares.
- Generación de comandos en herramientas de edición por lotes: integrado en un editor o IDE, traduce la intención del usuario a un comando `sed` que se aplica sobre el buffer o el fichero seleccionado con la guarda de seguridad incluida.
- Enseñanza de `sed` y expresiones regulares: el modelo sirve como ejemplo de correspondencia entre lenguaje natural y comandos verificados, útil en material didáctico o en entornos de formación.
- Procesamiento de logs y datos tabulares en local: con la cuantización Q4_K_M y llama.cpp, se puede desplegar en una máquina sin GPU para transformar ficheros de texto de forma offline, sin enviar datos a servicios externos.
- Pruebas de robustez de modelos pequeños: el contraste entre el 0% del modelo base y el 100% del fine-tune sobre el mismo split sintético lo convierte en un caso de estudio para evaluar el efecto de datos verificados por ejecución en tareas acotadas.
- Generación de comandos en asistentes de terminal: integrado vía API local (por ejemplo, llama-server en 127.0.0.1:8080), un asistente puede sugerir el comando `sed` adecuado y delegar la ejecución en la guarda `sedweave.execution.run_sed`.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son sobre el split de test sintético de 1.700 filas, con generación greedy y una predicción por fila. "Válido" significa que `sed` ejecuta el comando sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y en la segunda.

| Modelo | Test válido | Test correcto |
|---|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,0% (0/1700) | 0,0% (0/1700) |
| Sedweave 0.5B Synthetic (BF16) | 100,0% (1700/1700) | 100,0% (1700/1700) |
| Sedweave 0.5B Synthetic Q4_K_M (llama.cpp) | 100,0% (1700/1700) | 100,0% (1700/1700) |

El autor indica que el modelo base cercaba cada predicción en Markdown y normalmente emitía una tubería de shell en lugar de un comando desnudo. La cuantización Q8_0 se proporciona para quienes prefieren mayor precisión, pero su exactitud no se evaluó por separado. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes) más overhead de activaciones y caché KV; en Q4_K_M, del orden de 300-400 MB; en Q8_0, alrededor de 500-600 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una RTX 3060, RTX 4060, RTX 4090 o superior. En A100 o H100 se puede ejecutar con batch grande o múltiples instancias.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (Python 3.10+), llama.cpp (`llama-server -m sedweave-0.5b-synthetic.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create sedweave-0.5b-synthetic -f Modelfile`), text-generation-inference (tag `text-generation-inference` en el repo) y la CLI incluida en el repositorio.
- Latencia y throughput estimados: no disponibles de forma numérica en la información proporcionada; el autor solo confirma que el build Q4_K_M pasó una comprobación real de generación con llama.cpp en el commit `0a59041a37667478c8dd35f5b37ed264455372ef`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 0.5B Synthetic | 494M | 1024 | Texto a comando `sed` verificado por ejecución | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494M | 32.768 (según modelo base) | Generación de código general | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.500M aprox. | 32.768 (según modelo base) | Generación de código general | Apache-2.0 | Hugging Face |
| Modelos de texto a shell genéricos | variable | variable | Texto a comandos de shell | variable | variable |

La comparación directa con alternativas especializadas en texto a `sed` no está disponible en la información proporcionada. Frente a su modelo base, la diferencia clave es el contrato de salida y la verificación por ejecución: el base genera código general con formato Markdown y tuberías, mientras que Sedweave produce un único comando desnudo y alcanza el 100% en el split sintético. Frente a modelos de código más grandes, Sedweave sacrifica generalidad y contexto (1024 tokens) a cambio de precisión en una tarea muy acotada y de un coste de inferencia mínimo.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés.
- Solo `sed` de entrada única: no admite nombres de fichero, edición in-place, comandos de fichero, tuberías externas ni ejecución de shell.
- El test es sintético y en distribución: el 100% no establece precisión general en el mundo real; las entradas son disjuntas, pero pueden repetirse pares petición/comando con nuevas entradas.
- Sensibilidad a la formulación: la salida puede variar según cómo se exprese la petición; el autor recomienda operaciones y patrones explícitos.
- Riesgo de comando válido pero incorrecto: un comando puede ejecutarse sin error y, sin embargo, implementar una petición distinta a la deseada; hay que revisar los comandos antes de usarlos.
- Contexto limitado a 1024 tokens, lo que restringe la longitud de la entrada representativa y de la petición.
- La guarda de seguridad `sedweave.execution.run_sed` solo acepta `sed` sobre stdin/stdout y aplica límites de CPU, memoria, tamaño de fichero y tiempo de reloj, pero no sustituye la revisión humana.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen2.5-Coder, puede heredar sesgos del modelo base.
- Licencia: pesos y código Apache-2.0 permiten uso comercial; los datos de entrenamiento son CC-BY-4.0 y requieren atribución a Asterbraid al redistribuirlos.
- Sin tracción comunitaria: cero descargas y cero likes en el momento de la consulta, lo que limita la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-0.5b-synthetic
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/sedweave-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Repositorio del modelo (incluye CLI, `OLLAMA.md`, `Modelfile`, `training_config.json` y carpeta `evaluation/`): https://huggingface.co/asterbraid/sedweave-0.5b-synthetic
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
