# missiekahsay/gpt-oss-20b-testwriter

## Resumen

gpt-oss-20b-testwriter es un ajuste fino de openai/gpt-oss-20b, el modelo abierto de 20.900 millones de parametros publicado por OpenAI. Lo desarrolla el usuario missiekahsay y esta especializado en una tarea muy concreta: generar casos de prueba unitarios en Python a partir de la firma de una funcion y su contrato descrito en lenguaje natural. El modelo produce como maximo 8 casos de prueba en formato JSON, disenados para que cada caso sea correcto frente a cualquier implementacion valida y, a la vez, permita discriminar implementaciones defectuosas.

El ajuste se realizo en dos etapas sobre una unica GPU B200, con LoRA de rango 64 y alpha 128 (fusionado en un checkpoint BF16 tras cada etapa, semilla 42): primero un SFT sobre las propias respuestas del modelo que obtuvieron puntuacion 1.0, y despues un GRPO offline sobre grupos de respuestas recompensadas por su puntuacion estricta. El modelo se creo para la White Circle Halo Competition (pista ft-gpt-oss) y se entreno con la herramienta Halo 1.3.0.

Es relevante porque ejemplifica el patron de especializacion de un modelo abierto grande mediante RL sobre recompensas verificables, aplicado a un dominio donde la correccion es medible (generacion de tests). La licencia Apache-2.0 heredada del modelo base facilita su uso comercial, aunque su alcance esta deliberadamente acotado a la generacion de tests unitarios en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gpt-oss, modelo base openai/gpt-oss-20b); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 20.914.757.184 (20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en safetensors; el modelo base admite cuantizacion, pero no se detalla en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 41,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, concretamente de los pesos BF16 de unsloth/gpt-oss-20b-BF16. El ajuste fino se realizo con LoRA de rango 64 y alpha 128, fusionado en un checkpoint BF16 tras cada etapa, con semilla 42, sobre una GPU B200. El entrenamiento consta de dos etapas: una primera de SFT sobre las respuestas del propio modelo que alcanzaron puntuacion 1.0 en la tarea, y una segunda de GRPO offline sobre grupos de respuestas generadas por el modelo y recompensadas segun su puntuacion estricta. Los datos de entrenamiento estan en el dataset missiekahsay/testwriter-train, con configuraciones separadas para SFT y GRPO.

La innovacion tecnica principal no esta en la arquitectura (heredada del modelo base) sino en el procedimiento de alineacion: el uso de recompensas verificables sobre la calidad de los tests generados, combinando SFT sobre ejemplos perfectos y GRPO sobre grupos autogenerados. El modelo se entreno y midio con una plantilla de chat propia (chat_template.jinja) y con esfuerzo de razonamiento medio.

## Capacidades

- Generacion de tests unitarios en Python: dado el signature de una funcion y su contrato en palabras, produce hasta 8 casos de prueba en JSON.
- Razonamiento sobre contratos funcionales: interpreta la descripcion en lenguaje natural para derivar casos validos.
- Discriminacion de bugs: los tests generados buscan distinguir implementaciones correctas de defectuosas.
- Salida estructurada en JSON, apta para consumo programatico.
- Hereda del modelo base las capacidades generales de gpt-oss-20b (generacion de texto, razonamiento, codigo), aunque el ajuste esta orientado a la tarea de tests.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada para este ajuste.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think): el modelo base lo incorpora; en este ajuste se sirve con esfuerzo de razonamiento medio segun la model card.

## Casos de uso

- Generacion automatizada de tests en pipelines de CI: el modelo recibe la firma y el contrato de una funcion y devuelve un conjunto JSON de casos que se pueden inyectar en el pipeline de pruebas para detectar regresiones.
- Auditoria de cobertura frente a implementaciones defectuosas: los tests se disenan para separar implementaciones correctas de las que no lo son, lo que resulta util en revisiones de codigo y en la evaluacion de candidatos generados por otros modelos.
- Docencia y formacion: a partir de un contrato escrito, el modelo produce ejemplos de casos de prueba que sirven como material didactico sobre testing basado en especificaciones.
- Evaluacion de modelos generadores de codigo: los tests generados pueden usarse como banco de pruebas para medir si una implementacion sintetizada cumple su contrato.
- Prototipado rapido de suites de pruebas: para funciones nuevas sin tests, el modelo ofrece un punto de partida que el desarrollador revisa y completa.
- Integracion en herramientas de desarrollo: al devolver JSON estructurado, se puede conectar a editores o bots de revision que propongan tests en pull requests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la tarea y el metodo de entrenamiento, pero no incluye tablas con metricas numericas (MMLU, HumanEval, GSM8K ni metricas propias de la tarea de tests).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,9 mil millones de parametros en BF16 el checkpoint ocupa aproximadamente 41,9 GB, por lo que la inferencia en BF16 requiere al menos esa cantidad de memoria mas overhead.
- GPU recomendadas: el entrenamiento se realizo en una B200; para inferencia en BF16 se necesitan GPU de clase A100 80 GB o H100. No se detalla una recomendacion oficial de inferencia.
- Cabe en GPU de consumo: no disponible; con cuantizacion a 4 bits podria caber en GPUs de 24 GB, pero la informacion no lo confirma.
- Opciones de despliegue: la model card indica servir el modelo como se sirve gpt-oss-20b, con vLLM y la plantilla de chat de Halo (chat_template.jinja) y esfuerzo de razonamiento medio. Otras opciones (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-testwriter | 20,9 mil millones | no disponible | Tests unitarios Python | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9 mil millones | no disponible en esta ficha | Proposito general | Apache-2.0 | Hugging Face |
| missiekahsay/gpt-oss-20b-testwriter-sft | 20,9 mil millones | no disponible | Tests unitarios Python (etapa SFT) | Apache-2.0 | Hugging Face |

La comparacion con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: el modelo esta ajustado para generar tests unitarios en Python a partir de firmas y contratos; su rendimiento fuera de esa tarea no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir casos de prueba que no respeten el contrato o que asuman comportamientos no especificados.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idioma: los idiomas soportados no estan declarados; la tarea de entrenamiento esta en ingles segun los ejemplos de la model card.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base openai/gpt-oss-20b.
- Produccion: la model card no incluye evaluaciones de robustez, latencia ni throughput; conviene validar el modelo en el dominio propio antes de desplegarlo.
- Madurez: el repositorio tiene 26 descargas y 0 likes, lo que sugiere un uso limitado y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/missiekahsay/gpt-oss-20b-testwriter
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos BF16 de partida: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Checkpoint de la etapa SFT: https://huggingface.co/missiekahsay/gpt-oss-20b-testwriter-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/missiekahsay/testwriter-train
- Codigo (carpeta testwriter, rama work): https://github.com/MissieKahsay/halo/tree/work/testwriter
- Writeup: https://huggingface.co/spaces/missiekahsay/testwriter
