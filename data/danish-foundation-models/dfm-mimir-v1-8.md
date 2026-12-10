# danish-foundation-models/DFM-Mimir-v1.8

## Resumen

DFM-Mimir-v1.8 es un modelo de generacion de texto desarrollado por Danish Foundation Models, un colectivo centrado en modelos de lenguaje para lenguas nordicas. Se trata de la version XL del checkpoint continuado de la familia Mimir, exportada en el paso 3.800.000 de entrenamiento con 1.786.775.040 parametros totales en pesos BF16. El modelo emplea una arquitectura HRM-Text (hierarchical recurrent model) con objetivo PrefixLM, lo que lo aleja del transformer decoder convencional y exige runtimes especificos que soporten dicha arquitectura.

El modelo resuelve el problema de generacion de texto multilingue con enfasis en danes e ingles, e incorpora un tokenizador Gemma completo con vocabulario de 262.144 tokens y renderizado nativo de chat. Su contexto por defecto es de 4.096 tokens, ampliable a 8.192 mediante override explicito en la configuracion de servicio. La licencia Apache-2.0 sobre los pesos facilita su adopcion comercial, aunque las condiciones de los materiales de entrenamiento y del tokenizador upstream siguen siendo relevantes de forma independiente.

La relevancia actual del modelo reside en su combinacion de tamano moderado (1,8 mil millones de parametros) con resultados competitivos frente a modelos notablemente mayores en tareas de razonamiento y codigo, segun las evaluaciones publicadas por el autor. No obstante, su despliegue requiere un runtime HRM-aware y no es compatible con instalaciones estandar de Transformers o vLLM sin soporte especifico, lo que limita su adopcion inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM-Text (hierarchical recurrent model) con objetivo PrefixLM; H=2, L=3 |
| Parametros totales | 1.786.775.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por defecto; 8.192 mediante override en evaluacion |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | multilingue; evaluacion centrada en danes e ingles |
| Licencia | Apache-2.0 (pesos); tokenizador con terminos upstream propios |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en HRM-Text, una arquitectura de computacion recurrente jerarquica que se aparta del transformer decoder clasico. La configuracion registra H=2 y L=3, un vocabulario de 262.144 tokens procedente del tokenizador Gemma completo y un contexto por defecto de 4.096 tokens. El objetivo de entrenamiento es PrefixLM, lo que permite tratar prefijos como contexto bidireccional y el resto como generacion autoregresiva. El renderizado de chat es nativo y el modo thinking esta desactivado por defecto.

El entrenamiento utiliza la mezcla final DFM15 (MTC v1.8), que combina fuentes publicas con material respaldado por acuerdos de DBC y Lex.dk. El autor advierte que las descargas publicas por si solas no permiten reconstruir esa parte del corpus. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La implementacion del runtime y los detalles de arquitectura estan documentados en los repositorios HRM-Text y Mimir del laboratorio Schneiderkamp.

## Capacidades

- Generacion de texto multilingue con especial cobertura de danes e ingles.
- Razonamiento de sentido comun y comprension lectora (BoolQ, Winogrande, PIQA-da).
- Razonamiento matematico (GSM8K) y generacion de codigo (HumanEval).
- Correccion gramatical y tareas linguisticas especificas del danes (GEC-DaLA).
- Renderizado nativo de chat conversacional multi-turno mediante plantilla Jinja.
- Modo thinking desactivado por defecto; no se documenta activacion alternativa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de texto en danes para medios y editoriales: el modelo rinde de forma destacada en tareas de danes (71,19 en la evaluacion semantica-v1) y puede emplearse para redaccion asistida y resumen de documentos en esa lengua.
- Correccion gramatical automatizada en danes: con 88,57 de exactitud en GEC-DaLA, es adecuado para herramientas de revision ortografica y gramatical integradas en editores o plataformas de publicacion.
- Asistencia conversacional multilingue: su plantilla de chat nativa y su contexto de 4.096 a 8.192 tokens permiten gestionar dialogos multi-turno en aplicaciones de atencion al cliente para el mercado nordico.
- Generacion de codigo en pipelines de desarrollo: con 76,22 de tasa de paso en HumanEval, puede integrarse como asistente de autocompletado o generacion de tests en entornos con runtime HRM compatible.
- Razonamiento matematico en entornos educativos: los 89,08 de GSM8K lo hacen util para tutoria automatizada de problemas aritmeticos de nivel escolar.
- Clasificacion y respuesta a preguntas sobre documentos: los resultados en BoolQ (90,15) y Winogrande (80,90) lo respaldan para tareas de comprension lectora y QA extractivo en produccion.
- Investigacion en arquitecturas recurrentes: al ser un checkpoint abierto de HRM-Text, sirve como base para experimentacion academica sobre modelos no transformer con licencia permisiva.

## Benchmarks y rendimiento

Resultados por tarea (porcentajes; BoolQ, Winogrande, GSM8K y PIQA-da en exactitud, HumanEval en tasa de paso de tests, GEC-DaLA en exact match):

| Modelo y checkpoint | BoolQ | Winogrande | GSM8K | HumanEval | GEC-DaLA | PIQA-da |
|---|---:|---:|---:|---:|---:|---:|
| DFM-Mimir-v1.8 · 3.800.000 | 90,15 | 80,90 | 89,08 | 76,22 | 88,57 | 62,04 |
| Qwen 3.5 9B | 89,30 | 75,14 | 95,53 | 87,80 | 51,95 | 62,04 |
| Gemma 4 E4B | 85,24 | 63,97 | 91,96 | 84,76 | 49,41 | 71,30 |

Comparativa integrada en entrenamiento (evaluacion semantic-v1, porcentajes):

| Modelo | Global | Danes | Ingles | Matematicas/Codigo |
|---|---:|---:|---:|---:|
| DFM-Mimir-v1.8 · 3.800.000 | 69,90 | 71,19 | 77,58 | 75,78 |
| Qwen 3.5 9B · thinking desactivado | 70,60 | 67,56 | 77,29 | 61,08 |
| Gemma 4 E4B · thinking desactivado | 69,42 | 65,53 | 71,42 | 57,45 |

El autor advierte que los protocolos de prompting, numero de ejemplos y presupuestos de decodificacion pueden diferir entre ejecuciones y que la auditoria del corpus DFM15 detecto solapamiento de entrenamiento en varias tareas de evaluacion, por lo que las cifras deben interpretarse como comparaciones descriptivas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,6 GB solo para pesos (1,79 mil millones de parametros a 2 bytes), mas memoria para KV cache y activaciones segun contexto y concurrencia.
- GPU recomendadas: el autor no especifica modelos concretos; la configuracion de referencia usa tensor-parallel-size 1 y gpu-memory-utilization 0,95, lo que sugiere que cabe en una sola GPU de gama media-alta.
- Cabe en GPU de consumo: probablemente si, dado el tamano de pesos, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM 0.31.0 con soporte HRM especifico y Transformers 5.17.0; no se garantiza compatibilidad con instalaciones sin modificar. llama.cpp, Ollama y TGI no estan documentados como soportados.
- Latencia y throughput: no disponibles. La configuracion de referencia limita a max-num-seqs 64 y max-num-batched-tokens 8192 con enforce-eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global (semantic-v1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFM-Mimir-v1.8 | 1,79 B | 4.096 (8.192 con override) | 69,90 | Apache-2.0 | Hugging Face, runtime HRM requerido |
| Qwen 3.5 9B | 9 B (aprox.) | no disponible | 70,60 | no disponible | Hugging Face |
| Gemma 4 E4B | no disponible | no disponible | 69,42 | no disponible | Hugging Face |

DFM-Mimir-v1.8 logra un rendimiento global comparable a modelos de mayor tamano con una fraccion de los parametros, y supera a ambos en danes y en el agregado de matematicas y codigo. Sin embargo, Qwen 3.5 9B y Gemma 4 E4B lo superan en GSM8K y HumanEval, y su despliegue es mas sencillo al no requerir un runtime propietario.

## Limitaciones y advertencias

- Requiere un runtime HRM-aware con soporte PrefixLM; las instalaciones estandar de Transformers o vLLM pueden no cargarlo correctamente.
- El repositorio no incluye cargador automatico de codigo remoto, lo que complica el arranque.
- El autor reconoce que el modelo puede producir respuestas incorrectas o no respaldadas por evidencia.
- La cobertura de benchmarks no garantiza capacidad general en todas las tareas o idiomas.
- Se detecto solapamiento de entrenamiento con varias tareas de evaluacion en el corpus DFM15, lo que puede inflar las puntuaciones publicadas.
- El contexto por defecto es de 4.096 tokens; ampliarlo a 8.192 requiere override explicito y no cambia el valor exportado.
- El modo thinking esta desactivado y no se documenta una via para activarlo.
- La licencia Apache-2.0 cubre los pesos, pero los terminos del tokenizador upstream y de los materiales de entrenamiento (DBC, Lex.dk) aplican de forma independiente.
- No se han publicado datos sobre sesgos, cuantizaciones ni rendimiento en produccion.
- El tamano del repositorio (418,2 GB) incluye artefactos de evaluacion y checksums, no solo los pesos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8)
- [Repositorio HRM-Text](https://github.com/schneiderkamplab/HRM-Text)
- [Repositorio Mimir](https://github.com/schneiderkamplab/Mimir)
- [Resultados por checkpoint](checkpoint-evaluations/index.md)
- [CSV de resultados por checkpoint](checkpoint-evaluations/index.csv)
- [Resultados por tarea y fuentes](checkpoint-evaluations/comparison.csv)
- [Protocolos de referencia](https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5/blob/521b40b36a79918014544b970d4c2669ff1530eb/README.md#protocol-and-interpretation)
- [Metricas del paso 3.800.000](checkpoint-evaluations/step-3800000.json)
- [Revisiones y metricas de referencia semantic-v1](checkpoint-evaluations/semantic-v1-baselines.json)
