# cslemes/qweniskit-coder-1.5b-merged

## Resumen

Qweniskit-Coder-1.5B es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba, especializado en la generación de código para Qiskit, el framework de computación cuántica de IBM. Lo desarrolla cslemes como proyecto académico independiente, sin afiliación con IBM ni con Alibaba, y se distribuye en formato "merged" (adaptador LoRA fundido en los pesos base en bf16) para poder servirse directamente con vLLM, TGI o transformers sin necesidad de PEFT.

El modelo resuelve un nicho concreto: la escritura de circuitos y programas cuánticos en Python con Qiskit, un dominio donde los modelos generalistas suelen fallar por la escasez de datos de entrenamiento de calidad. Según la model card, alcanza 102 de 120 en los enunciados de validación de extremo a extremo en bf16, una métrica propia del proyecto de investigación asociado.

Con 1.543.714.304 parámetros y licencia Apache-2.0, es un modelo pequeño y ligero pensado para inferencia local o en una sola GPU. La información pública disponible es escasa: la model card remite al card del adaptador y al repositorio del proyecto para resultados, limitaciones y formato de prompts, y no detalla la arquitectura interna, los datos de entrenamiento ni los benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM y TGI |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros, y le aplica un ajuste fino supervisado orientado a la generacion de codigo Qiskit. El resultado se publica como modelo "merged": el adaptador (presumiblemente LoRA, dado que existe un repositorio separado `cslemes/qweniskit-coder-1.5b` con el adaptador) se ha fundido en los pesos base en precision bf16, de modo que el checkpoint resultante es autocontenido y no requiere la libreria PEFT para su uso.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales. La model card indica que los detalles metodologicos, resultados y limitaciones residen en el card del adaptador y en el repositorio del proyecto (github.com/cslemes/quantum_rag), no en este repositorio. El tag `quantum-rag` del proyecto sugiere el uso de recuperacion aumentada (RAG) sobre documentacion cuantica como parte del pipeline, aunque no se confirma en la informacion disponible.

## Capacidades

- Generacion de codigo Python para Qiskit: construccion de circuitos cuanticos, puertas, mediciones y ejecucion en backends.
- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Especializacion en dominio de computacion cuantica, con soporte de RAG segun el nombre del proyecto.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a portugues e ingles segun los metadatos.
- Capacidades de vision o audio: no disponibles (modelo puramente textual).

## Casos de uso

- Asistencia a desarrolladores de Qiskit: el modelo genera fragmentos de codigo para construir circuitos cuanticos, definir puertas y ejecutar trabajos en simuladores o backends, reduciendo la friccion de aprender la API de Qiskit.
- Generacion de codigo en notebooks educativos: util para producir ejemplos ejecutables de algoritmos cuanticos (Grover, QFT, teleportacion) en cursos y tutoriales, dado su ajuste especifico en el dominio.
- Integracion en pipelines de CI/CD para validacion de codigo cuantico: el modelo puede generar y comprobar fragmentos de codigo Qiskit antes de su ejecucion en hardware real, donde los errores son costosos.
- Chatbot de soporte tecnico en computacion cuantica: con contexto suficiente (el ejemplo de despliegue usa 16.384 tokens), puede mantener conversaciones multi-turno sobre dudas de Qiskit y depuracion de circuitos.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 1.500 millones de parametros, cabe en GPUs de consumo, lo que permite iteracion local sin depender de APIs externas.
- Generacion aumentada por recuperacion (RAG) sobre documentacion de Qiskit: el proyecto asociado (quantum_rag) sugiere su uso combinado con una base de conocimiento para responder consultas tecnicas con codigo verificado.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la del propio proyecto: 102 de 120 en los enunciados de validacion de extremo a extremo, en bf16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Enunciados de validacion del proyecto | 102/120 | Metrica propia, extremo a extremo, bf16 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB para contextos moderados.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 1,6 GB para pesos; con 4 bits, alrededor de 0,8 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060/4060, RTX 4090, A100, H100). Cabe en GPUs de consumo.
- Despliegue: vLLM (`vllm serve cslemes/qweniskit-coder-1.5b-merged --dtype bfloat16 --max-model-len 16384`), TGI y transformers. Compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Qweniskit-Coder-1.5B | 1.543.714.304 | no disponible | Qiskit / computacion cuantica | Apache-2.0 |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.500 millones aprox. | no disponible | Codigo general | Apache-2.0 |
| Qwen2.5-Coder-7B-Instruct | 7.000 millones aprox. | no disponible | Codigo general | Apache-2.0 |

La comparacion con el modelo base es directa: Qweniskit-Coder anade especializacion en Qiskit a costa de un ajuste fino sobre un unico dominio. Frente a variantes mayores como Qwen2.5-Coder-7B, sacrifica capacidad general a cambio de un tamano que cabe en GPUs de consumo. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino esta orientado a Qiskit; su rendimiento en tareas de codigo general puede degradarse respecto al modelo base.
- Idiomas limitados a portugues e ingles segun los metadatos; el castellano no esta declarado como soportado.
- Riesgo de alucinacion en APIs de Qiskit: como todo modelo de codigo, puede generar llamadas a funciones inexistentes o con firmas incorrectas; se recomienda validacion y ejecucion de pruebas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo base; el autor declara que es un proyecto academico independiente sin afiliacion con IBM ni Alibaba.
- El checkpoint "merged" no incluye el adaptador PEFT separado; para experimentacion con el adaptador debe usarse el repositorio `cslemes/qweniskit-coder-1.5b`.
- La model card esta redactada en portugues y remite a documentacion externa; la informacion tecnica publica es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cslemes/qweniskit-coder-1.5b-merged
- Adaptador: https://huggingface.co/cslemes/qweniskit-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del proyecto: https://github.com/cslemes/quantum_rag
