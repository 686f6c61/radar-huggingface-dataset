# Abdulmoiz123/codementor-llm-merged

## Resumen

CodeMentor-LLM MERGED es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario Abdulmoiz123 en Hugging Face. Se presenta como un "modelo de portfolio" orientado a tareas de codigo, entrenado mediante SFT con perdida solo en los turnos del asistente y posteriormente alineado con DPO sobre pares de preferencia verificados funcionalmente. El repositorio contiene los pesos fusionados en BF16 y el autor indica que el servicio se realiza con cuantizacion NF4.

El modelo parte de una arquitectura transformer decoder-only de 3.212.749.824 parametros (aproximadamente 3,2 mil millones), heredada de Llama 3.2 3B Instruct, por lo que conserva las capacidades generales del modelo base y anade un sesgo hacia la generacion de codigo y la depuracion de errores. Es relevante principalmente como ejemplo de pipeline de ajuste fino con evaluacion funcional, no como un modelo de produccion: el propio autor reconoce que el modelo ajustado no supera al baseline con solo prompting en la comparacion de HumanEval registrada.

La informacion disponible es limitada: no se detallan el dataset de entrenamiento, la licencia especifica del artefacto, los idiomas soportados ni la longitud de contexto configurada, aunque por herencia del modelo base cabria esperar un contexto de 128 000 tokens. Las cifras de rendimiento publicadas corresponden a una evaluacion propia con cuantizacion NF4 y muestras pequenas (30 problemas de HumanEval y 10 de depuracion), por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 (aproximadamente 3,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base soporta 128 000 tokens |
| Tipos de cuantizacion | BF16 (pesos fusionados publicados) y NF4 (usada en el servicio segun el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el artefacto; el autor remite a la licencia original de Llama |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,7 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct (revision fijada 0cb88a4f764b7a12671c53f0838cd831a0843b95) |
| Metodo de ajuste | SFT con perdida solo en turnos del asistente + DPO con pares verificados funcionalmente |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama 3.2, con 3,2 mil millones de parametros, sin mezcla de expertos. El autor no documenta cambios estructurales respecto al modelo base; el trabajo consiste en un ajuste fino supervisado (SFT) con perdida calculada unicamente sobre los turnos del asistente, seguido de una fase de DPO (Direct Preference Optimization) construida a partir de pares de preferencia "verificados funcionalmente", es decir, seleccionados segun si el codigo generado pasa o no las pruebas asociadas.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la mezcla de idiomas ni hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La publicacion consiste en los pesos fusionados en BF16, y el autor indica que el servicio se realiza con cuantizacion NF4, lo que reduce el uso de memoria a costa de una posible perdida de precision.

## Capacidades

- Generacion de codigo en Python, con resultados medidos en HumanEval (11/30 y 12/30 segun la variante de prompt).
- Depuracion de codigo: en la evaluacion propia alcanza 9/10 y 10/10 en el conjunto de depuracion.
- Traduccion de codigo a Python: 6/6 en el conjunto propio de traduccion.
- Generacion de codigo en JavaScript: 4/4 en el conjunto propio.
- Conversacion multi-turno y seguimiento de instrucciones, heredados del modelo base Llama 3.2 3B Instruct.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base lo soporta parcialmente, pero no hay verificacion para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente de depuracion en el IDE: el modelo muestra un rendimiento alto en el conjunto de depuracion de la evaluacion propia (9/10 y 10/10), por lo que puede emplearse para localizar y corregir errores en fragmentos de codigo Python de forma interactiva.
- Traduccion de fragmentos entre lenguajes: dado su resultado de 6/6 en traduccion a Python, puede usarse como ayuda para portar codigo de otros lenguajes a Python en tareas acotadas y con revision humana posterior.
- Generacion de tests unitarios y ejemplos: su sesgo hacia codigo permite pedirle funciones auxiliares y casos de prueba, siempre validando la salida con ejecucion real.
- Prototipado rapido en entornos con poca VRAM: al ser un modelo de 3,2 B en NF4, cabe en GPUs de consumo y permite iterar localmente sin depender de APIs externas.
- Educacion y mentorizacion de programacion: el nombre del proyecto (CodeMentor) sugiere su uso para explicar errores y proponer correcciones paso a paso en un entorno de aprendizaje.
- Evaluacion de pipelines de ajuste fino: sirve como referencia para estudiar el efecto de SFT + DPO con verificacion funcional sobre un modelo pequeno, comparando con el baseline de solo prompting.
- Generacion de codigo JavaScript en tareas simples: con 4/4 en el conjunto propio, puede emplearse para snippets acotados, aunque la muestra es muy reducida.

## Benchmarks y rendimiento

Resultados publicados por el autor con cuantizacion NF4 y prompts propios. Las muestras son pequenas (30 problemas de HumanEval y 10 de depuracion), por lo que la incertidumbre es alta.

| Conjunto | Variante de prompt | Total | Superados | Pass@1 | Tokens medianos |
|---|---|---|---|---|---|
| HumanEval | standard | 30 | 11 | 0,367 | 159,5 |
| HumanEval | optimized | 30 | 12 | 0,400 | 135,0 |
| HumanEval | generalized | 30 | 11 | 0,367 | 158,0 |
| Depuracion | standard | 10 | 9 | 0,900 | 29,0 |
| Depuracion | optimized | 10 | 10 | 1,000 | 29,0 |
| Depuracion | generalized | 10 | 10 | 1,000 | 29,0 |
| JavaScript | generalized | 4 | 4 | 1,000 | 50,0 |
| Traduccion a Python | generalized | 6 | 6 | 1,000 | 32,0 |

El autor senala explicitamente que el modelo ajustado no supera al baseline con solo prompting en la comparacion de HumanEval registrada. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en NF4: en torno a 2-3 GB para los pesos, mas memoria para el contexto y el runtime; cabe holgadamente en GPUs de consumo de 8 GB.
- VRAM estimada en BF16: aproximadamente 6,5 GB solo para pesos, mas overhead; requiere al menos 10-12 GB para inferencia comoda.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para BF16 con contexto largo; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando NF4 o GGUF.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con bitsandbytes (NF4). El autor no documenta configuracion concreta de serving.
- Latencia y throughput: no disponibles. Los tokens medianos por respuesta en la evaluacion (29-160) sugieren salidas cortas en las tareas medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeMentor-LLM MERGED | 3,2 B | no disponible (base: 128k) | HumanEval pass@1 0,367-0,400 (NF4, muestra propia) | no disponible (remite a Llama) | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 000 | Superior al ajuste segun el propio autor en HumanEval | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3,1 B | 32 768 (ampliable) | Buen rendimiento en generacion de codigo, ampliamente evaluado | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1,3 B | 16 384 | Rendimiento moderado en codigo, menor que modelos de 3B | DeepSeek License | Hugging Face |

La comparativa es orientativa: no hay datos publicados que permitan confrontar directamente CodeMentor-LLM con estos modelos bajo el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- El autor reconoce que el modelo ajustado no supera al baseline con solo prompting en HumanEval, lo que cuestiona la utilidad del ajuste frente al modelo base.
- Las evaluaciones usan muestras muy pequenas (30 problemas de HumanEval, 10 de depuracion, 4 de JavaScript, 6 de traduccion), por lo que los resultados tienen alta varianza y no son concluyentes.
- Los benchmarks se realizaron con cuantizacion NF4, no con los pesos BF16 publicados; el rendimiento en BF16 puede diferir.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion en codigo: como todo modelo generativo, puede producir APIs inexistentes o funciones que compilan pero no cumplen la especificacion; requiere ejecucion y tests.
- No se especifica la licencia del artefacto; el autor remite a la licencia original de Llama, que impone restricciones de uso comercial y requiere aceptar los terminos de Meta.
- No hay informacion sobre idiomas soportados, contexto configurado ni capacidades de tool calling verificadas para este ajuste.
- El repositorio tiene muy poca traccion (71 descargas, 0 likes) y no hay evidencia de validacion independiente.
- El nombre "merged" sugiere una fusion de pesos, pero no se documenta la receta de fusion ni los modelos intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdulmoiz123/codementor-llm-merged
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de Llama 3.2: https://github.com/meta-llama/llama-models
- Paper de Llama 3: https://arxiv.org/abs/2407.21783
- Paper de DPO: https://arxiv.org/abs/2305.18290
- HumanEval: https://github.com/openai/human-eval
