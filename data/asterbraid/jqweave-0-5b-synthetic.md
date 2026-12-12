# asterbraid/jqweave-0.5b-synthetic

## Resumen

Jqweave 0.5B Synthetic es un modelo de generación de texto especializado en traducir peticiones en inglés de procesamiento de JSON a comandos `jq`. Lo desarrolla Asterbraid como un fine-tune LoRA de Qwen2.5-Coder-0.5B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para inferencia local sin conexión ni claves de API. El modelo resuelve un problema muy acotado: dada una instrucción en lenguaje natural y un JSON representativo, emitir un único comando `jq` desnudo, sin nombre de fichero, pipeline de shell, Markdown ni explicación.

La relevancia del modelo está en su enfoque de verificación por ejecución: cada comando de referencia del conjunto de datos se ejecutó sobre dos entradas con jq 1.6, y la evaluación exige que el comando sea válido y que su salida coincida exactamente en ambas entradas. Con 494.032.768 parámetros, se posiciona como una alternativa ligera y desplegable en CPU o GPU de consumo para tareas de transformación de JSON en pipelines automatizados.

La arquitectura subyacente es la de Qwen2.5-Coder-0.5B-Instruct (transformer denso), sin innovaciones arquitectónicas propias: el valor añadido está en el ajuste fino y en el contrato de salida estricto. El contexto máximo de entrenamiento fue de 1024 tokens y el modelo solo soporta inglés y una única entrada, lo que delimita con claridad su ámbito de aplicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder-0.5B-Instruct) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia en entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantización | Q4_K_M y Q8_0 en GGUF; pesos safetensors en BF16 |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 (pesos y código); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer denso de 0,5 mil millones de parámetros, y se ajusta mediante LoRA de rango 32, alpha 64 y dropout 0,05, aplicado a las proyecciones de atención y MLP. Tras el entrenamiento, el adaptador se fusiona en pesos ordinarios de Transformers. El entrenamiento usó 31.200 filas del dataset Jqweave Data (con 3.900 filas de validación), una época, decaimiento coseno, tasa de aprendizaje 5e-05, tamaño de lote efectivo 64 y longitud máxima de secuencia 1024. La optimización se hizo en FP32 por estabilidad numérica, con exportación en BF16, AdamW no fusionado y norma máxima de gradiente 0,5.

La innovación principal no es arquitectónica sino metodológica: cada comando de referencia del dataset fue ejecutado sobre dos entradas con jq 1.6, de modo que el objetivo de entrenamiento está verificado por ejecución. El contrato de salida exige un único comando `jq` sin adornos, lo que reduce la ambigüedad del formato y facilita la integración en pipelines. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y un JSON de ejemplo.
- Salida con contrato estricto: un comando `jq` desnudo, sin nombre de fichero, pipeline, Markdown ni explicación.
- Conversión de texto a código (text-to-code) en el dominio específico de procesamiento de JSON.
- Verificación por ejecución: los comandos generados están pensados para ejecutarse directamente con jq sobre la entrada.
- Inferencia local y sin conexión, sin necesidad de clave de API.
- Despliegue en CPU y GPU de consumo mediante GGUF (Q4_K_M, Q8_0), llama.cpp y Ollama.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking (no mencionados en la información disponible).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transformación de JSON en pipelines de datos: el modelo genera el comando `jq` adecuado para extraer, filtrar o remodelar campos, y el comando se ejecuta sobre la entrada con la garantía de que fue verificado en entrenamiento.
- Automatización de tareas de extracción de campos: dada una petición como "extrae el valor del campo name", el modelo emite `jq '.name'`, adecuado para scripts de ETL que procesan registros JSON.
- Asistente integrado en CLI: el repositorio incluye una CLI (`jqweave`) que recibe la petición por entrada estándar y, con `--run`, ejecuta el comando con una guarda de seguridad, útil para operadores que trabajan con JSON en terminal.
- Generación de comandos para usuarios no expertos en jq: el modelo traduce lenguaje natural a sintaxis jq, reduciendo la curva de aprendizaje en equipos que manipulan JSON de forma ocasional.
- Filtrado y selección en flujos de datos locales: al ejecutarse en CPU con GGUF Q4_K_M, puede integrarse en entornos sin GPU para preprocesar JSON antes de otras etapas.
- Prototipado rápido de transformaciones JSON: sirve para generar comandos candidatos que luego se revisan y ajustan manualmente antes de incorporarlos a producción.
- Servicio local vía llama.cpp: con `llama-server` sobre el GGUF Q4_K_M se puede exponer un endpoint HTTP local para generar comandos jq dentro de una red interna.

## Benchmarks y rendimiento

Evaluación con generación greedy, una predicción por fila. "Válido" significa que jq ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y en la segunda. Solo se eliminan tokens especiales finales; no se repara Markdown.

| Modelo | Test válido | Test correcto |
|---|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,0 % (0/3900) | 0,0 % (0/3900) |
| Jqweave 0.5B Synthetic | 100,0 % (3900/3900) | 100,0 % (3900/3900) |
| Jqweave 0.5B Synthetic (GGUF Q4_K_M, llama.cpp) | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

El conjunto de test contiene 3900 filas generadas por gramática de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribución, no competencia general en el mundo real. El build Q8_0 no fue evaluado por separado.

## Requisitos de hardware

- VRAM estimada: con 494 millones de parámetros, los pesos en BF16 ocupan aproximadamente 1 GB; en Q8_0 alrededor de 0,5 GB y en Q4_K_M en torno a 0,3 GB, más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server`), Ollama (`ollama create` con el Modelfile incluido), text-generation-inference (según tags del repo) y la CLI propia del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño reducido sugiere inferencia rápida en CPU y GPU, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 0.5B Synthetic | 494 M | 1024 (entrenamiento) | Generación de comandos jq verificados por ejecución | Apache-2.0 | Hugging Face, GGUF, Ollama, CLI |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | no disponible en la información | Modelo base generalista de código | Apache-2.0 | Hugging Face |
| Alternativas especializadas en jq | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más relevante: en el test sintético, el base obtiene 0,0 % de comandos válidos y correctos, mientras que Jqweave alcanza el 100,0 %. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo inglés: no soporta peticiones en otros idiomas.
- Solo una entrada: no admite nombres de fichero, módulos, acceso a entorno ni entradas adicionales.
- El conjunto de test es sintético y en distribución; no establece precisión general en el mundo real.
- Los resultados pueden ser sensibles a la formulación de la petición; se recomienda usar operaciones, campos y valores explícitos.
- Un comando válido puede implementar la petición equivocada; es necesario revisar los comandos generados antes de usarlos.
- Riesgo de alucinación en peticiones fuera de las 39 familias de tareas de entrenamiento.
- La ejecución opcional con `--run` aplica límites de CPU, memoria, tamaño de fichero y tiempo, y rechaza ficheros, opciones adicionales, módulos y acceso a entorno, pero no sustituye la revisión humana.
- Licencia Apache-2.0 para pesos y código, con permiso de uso comercial; los datos de entrenamiento son CC-BY-4.0 y requieren atribución a Asterbraid al redistribuirlos.
- No se han publicado datos sobre sesgos; al ser un modelo especializado en jq, el riesgo de sesgo social es bajo pero no evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-0.5b-synthetic
- Dataset: https://huggingface.co/datasets/asterbraid/jqweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-synthetic-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
