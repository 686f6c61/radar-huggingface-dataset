# batistado/MESI-KV

## Resumen

MESI-KV es un marco de coherencia de caché KV (key-value) para modelos de lenguaje, desarrollado por Mohammed Kamran Syed y colaboradores y publicado como preprint en IEEE TPDS. No es un modelo de lenguaje nuevo, sino una arquitectura "plug-and-play" que se aplica sobre modelos `CausalLM` existentes (Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct y Qwen2.5-Coder-14B-Instruct) sin reentrenamiento, para resolver un problema concreto: la incoherencia del caché KV cuando el estado externo (ficheros, configuraciones, filas de base de datos) muta a mitad de una trayectoria de agente.

El problema que aborda es técnico y relevante para despliegues de agentes en producción. Cuando un agente LLM reutiliza caché KV y el workspace cambia, las soluciones existentes fallan de forma silenciosa: o bien conservan vectores Value obsoletos (Leyline, PatchKV), o bien invalidan el 100% de los bloques KV posteriores (Concord), destruyendo el ahorro de cómputo. MESI-KV introduce un directorio de leases de cuatro estados (S, M, T, I) que rastrea granularmente símbolos AST de Python, claves de configuración y versiones de fila de SQLite, y recompone de forma quirúrgica solo los bloques mutados y contaminados.

La relevancia actual reside en que los agentes con tool calling y ejecución de código necesitan cachés persistentes para ser económicamente viables, pero la corrección semántica de esas cachés no estaba resuelta. MESI-KV propone invalidación acotada por "attention taint" calibrado por estadísticos de orden, rotación de bloques limpios mediante desplazamientos RoPE relativos en forma cerrada SO(2), y acumulación en FP32 de fragmentos pre-escalados. El repositorio de Hugging Face tiene 0 GB, lo que sugiere que no aloja pesos de modelo, sino documentación, artefactos y enlaces al código fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marco de coherencia de caché KV sobre transformers `CausalLM` (no es un modelo propio); directorio de leases de 4 estados (S, M, T, I) |
| Parametros totales | No aplica (depende del modelo base: 3B, 7B o 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo de 0 GB no contiene pesos; los pesos provienen de los modelos base Qwen2.5) |

## Arquitectura y entrenamiento

MESI-KV no entrena un modelo nuevo: es una capa de gestión de caché que se instala sobre modelos Qwen2.5-Instruct ya existentes. Su innovación es el directorio de leases de cuatro estados (S, M, T, I, análogo al protocolo de coherencia MESI de las CPU) que rastrea la granularidad de mutación en tres tipos de recurso: símbolos del AST de Python, claves de configuración y versiones de fila de SQLite. Cuando se detecta una mutación, el sistema acumula "Attention Taint" calibrado por estadísticos de orden en fragmentos pre-escalados en FP32, y recalcula quirúrgicamente solo los bloques KV descendientes mutados y contaminados.

La segunda pieza técnica es la rotación de bloques limpios del sufijo mediante desplazamientos RoPE relativos en forma cerrada sobre SO(2), denotados $R_\Delta$. Esto permite reutilizar bloques KV no afectados sin recomputarlos, manteniendo la coherencia posicional tras la invalidación parcial. El resultado es un ahorro de KV frente a un flush completo, a la vez que se evita el fallo silencioso de las aproximaciones que retienen vectores Value obsoletos. El trabajo se acompaña de un dataset de evaluación propio, CoherenceBench-Agent, y de un espacio interactivo de exploración.

## Capacidades

- Coherencia de caché KV ante mutaciones de ficheros, configuraciones y filas de base de datos durante trayectorias de agente.
- Invalidación quirúrgica selectiva de bloques KV mutados y contaminados, en lugar de flush completo.
- Rotación de bloques limpios del sufijo mediante desplazamientos RoPE relativos $R_\Delta$ en forma cerrada.
- Seguimiento granular a nivel de símbolo AST de Python, clave de configuración y versión de fila SQLite.
- Acumulación de Attention Taint calibrado por estadísticos de orden en FP32.
- Integración con `vLLM` y `LMCache` según las etiquetas del repositorio.
- Instalación "plug-and-play" sobre modelos `CausalLM` sin reentrenamiento.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Modelos base soportados: Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct y Qwen2.5-Coder-14B-Instruct.

## Casos de uso

- Agentes de codificación con workspace mutable: el agente edita ficheros Python a lo largo de una sesión y MESI-KV invalida solo los bloques KV asociados a los símbolos AST modificados, preservando el resto del contexto y evitando respuestas basadas en código obsoleto.
- Asistentes con tool calling sobre bases de datos: cuando una fila SQLite cambia entre pasos del agente, el rastreo de versión de fila permite recomputar únicamente los bloques afectados, manteniendo coherencia entre la caché y el estado real de la base de datos.
- Despliegues de agentes con caché persistente en `vLLM` + `LMCache`: MESI-KV actúa como capa de coherencia sobre pools KV desagregados, reduciendo el coste de invalidación completa en sesiones largas multi-turno.
- Sistemas de configuración dinámica: agentes que leen y modifican ficheros de configuración (YAML, JSON) pueden reutilizar caché entre pasos sin riesgo de conservar valores de configuración ya cambiados.
- Evaluación de coherencia de agentes: el dataset CoherenceBench-Agent permite medir la corrección de cachés KV en escenarios de mutación, útil para equipos que investigan fiabilidad de agentes.
- Investigación en sistemas de LLM: el preprint y el código permiten reproducir y extender técnicas de invalidación selectiva de caché, rotación RoPE relativa y coherencia de directorios aplicada a transformers.
- Integración en pipelines de CI/CD para agentes de código: al reutilizar caché entre ejecuciones sobre un repositorio que cambia, se reduce cómputo sin introducir respuestas basadas en versiones anteriores del código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una figura ("Accuracy and KV Savings" y ablaciones) y un dataset propio (CoherenceBench-Agent), pero no incluye cifras numéricas de MMLU, HumanEval, GSM8K ni métricas de ahorro de KV en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base (Qwen2.5-3B-Instruct, 7B-Instruct o Coder-14B-Instruct) y de su cuantización.
- GPU recomendadas: no disponibles en la información proporcionada; los modelos base Qwen2.5 de 3B y 7B caben en GPUs consumer (por ejemplo, RTX 4090) en cuantizaciones de 4-8 bits, mientras que el 14B requiere más VRAM o cuantización agresiva.
- Cabe en GPU consumer: probable para los modelos base de 3B y 7B en cuantización; no confirmado para el 14B.
- Opciones de despliegue: `vLLM`, `LMCache` (según etiquetas), y por herencia de los modelos base, `transformers`, `llama.cpp`, `Ollama` o `TGI` para los pesos Qwen2.5.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Sistema | Enfoque | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| MESI-KV | Directorio de leases 4 estados + invalidación por attention taint + rotación RoPE relativa | Qwen2.5-3B/7B/Coder-14B | Apache 2.0 | Hugging Face + GitHub |
| Leyline / PatchKV | Retención de vectores Value memoizados (fallo silencioso ante mutación) | No especificado | No disponible | No disponible |
| Concord | Flush del 100% de bloques KV descendientes | No especificado | No disponible | No disponible |

La comparativa se limita a las aproximaciones citadas en la propia model card; no se dispone de datos de rendimiento numérico para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene 0 GB: no contiene pesos de modelo, solo documentación y artefactos; los pesos deben obtenerse de los modelos base Qwen2.5.
- Es un preprint (IEEE TPDS, 2026) según la model card; no se indica revisión por pares confirmada ni replicación independiente.
- 0 descargas y 0 likes en Hugging Face: sin validación comunitaria ni adopción observable.
- La coherencia depende de que las mutaciones se detecten a través de los tres granos soportados (AST de Python, claves de configuración, versiones de fila SQLite); mutaciones fuera de esos granos podrían no rastrearse.
- No se especifican idiomas soportados ni limitaciones de contexto; dependen del modelo base Qwen2.5.
- Riesgo de alucinación: no evaluado en la información disponible; heredado del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la corrección del sistema en producción no está avalada por benchmarks publicados en la información disponible.
- La instalación se realiza vía `pip install git+https://github.com/batistado/mesikv.git`, lo que implica dependencia de un repositorio Git externo y de su mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/batistado/MESI-KV
- Dataset de benchmark: https://huggingface.co/datasets/batistado/CoherenceBench-Agent
- Espacio interactivo: https://huggingface.co/spaces/batistado/MESI-KV-Explorer
- Código fuente y pruebas: https://github.com/batistado/mesikv
- Preprint: `MESI-KV_IEEE_TPDS_Preprint.pdf` (referenciado en la model card)
- Modelos base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct, https://huggingface.co/Qwen/Qwen2.5-7B-Instruct, https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
