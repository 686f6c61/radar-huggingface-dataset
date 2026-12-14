# NasserAbdullh/NLP-Python-Coding-Agent

## Resumen

NLP-Python-Coding-Agent es un adaptador LoRA desarrollado por NasserAbdullh sobre el modelo base Qwen2.5-Coder-1.5B-Instruct, orientado a la generacion y correccion automatica de funciones Python a partir de descripciones en lenguaje natural. No se trata de un modelo completo, sino de un adapter PEFT que modifica unicamente las proyecciones de atencion `q_proj` y `v_proj` del transformer subyacente, por lo que hereda la arquitectura y el tokenizador del modelo Qwen2.5-Coder-1.5B-Instruct.

El proyecto nace como trabajo de curso de NLP y su interes tecnico no reside tanto en el adaptador en si (entrenado con solo 120 ejemplos de MBPP durante 30 pasos) como en el flujo de agente que lo envuelve: el modelo genera codigo, lo ejecuta en un sandbox Docker, recibe la salida de los tests y reintenta hasta dos veces. Los resultados publicados muestran que el fine-tuning por si solo no mejora la precision y degrada HumanEval, mientras que el bucle de auto-correccion eleva la tasa de exito de forma notable.

Es relevante ahora como ejemplo reproducible y de bajo coste de un patron de agente con auto-correccion sobre un modelo pequeno (1.5B parametros), ejecutable en una unica GPU de consumo como la Tesla T4, y como evidencia empirica de que el andamiaje de agente puede compensar las limitaciones de un fine-tuning minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.5 mil millones (modelo base); el adaptador LoRA anade un subconjunto no cuantificado en la ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento uso secuencias de 1024 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros especializado en codigo. El fine-tuning utiliza LoRA con rango 8, alpha 16 y modulos objetivo `q_proj` y `v_proj`, learning rate 1e-4, batch size 1 con acumulacion de gradientes de 8 pasos y longitud maxima de secuencia de 1024 tokens. El entrenamiento se ejecuto en una NVIDIA Tesla T4 durante aproximadamente 44 segundos, con 30 pasos totales y una perdida final de entrenamiento de 0.7417.

El dataset empleado es el split de entrenamiento saneado de MBPP (google-research-datasets/mbpp), reducido a 120 ejemplos y 2 epocas. No se documenta el uso de RLHF, DPO ni tecnicas adicionales de alineamiento. La innovacion principal no esta en el entrenamiento sino en el pipeline de agente: ejecucion de tests en un sandbox Docker, realimentacion de errores al modelo y hasta dos reintentos de correccion, lo que constituye una forma de decodificacion iterativa guiada por pruebas.

## Capacidades

- Generacion de funciones Python a partir de descripciones en lenguaje natural.
- Autocorreccion iterativa: el agente recibe la salida de los tests fallidos y regenera la solucion (hasta dos reintentos).
- Ejecucion de codigo en sandbox Docker para validar resultados.
- Generacion de texto conversacional (pipeline `text-generation`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: si, mediante el bucle generate-test-retry del proyecto, aunque no es un agente general sino especifico de tareas de codigo.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Generacion de funciones Python en tareas de evaluacion tipo MBPP: el modelo recibe un enunciado y produce una funcion; el agente la valida contra tests y reintenta si falla, lo que resulta adecuado para entornos docentes y de investigacion.
- Prototipado rapido en notebooks: dado su tamano (1.5B) y el uso de LoRA, puede cargarse en GPUs pequenas para generar snippets de codigo en sesiones interactivas.
- Investigacion sobre auto-correccion: sirve como banco de pruebas controlado para medir el impacto de bucles de reintento con feedback de tests frente a fine-tuning puro.
- Docencia de NLP aplicado: ejemplo completo y reproducible de fine-tuning con PEFT, evaluacion con HumanEval y orquestacion de agentes con Docker.
- Generacion asistida de tests unitarios basicos: el modelo puede producir codigo y el pipeline ejecutarlo, util para tareas de CI en proyectos pequenos.
- Evaluacion de estrategias de prompting y feedback: permite comparar generacion directa frente a generacion con reintentos en un entorno acotado y de bajo coste.

## Benchmarks y rendimiento

| Configuracion | Golden Test (100) | HumanEval (164) |
|---|---:|---:|
| Modelo base | 83.00% | 51.83% |
| Modelo fine-tuned | 83.00% | 39.63% |
| Agente fine-tuned con reintentos | 92.00% | 62.20% |

El fine-tuning por si solo no mejoro la precision en Golden Test y redujo HumanEval en 12.2 puntos porcentuales. El flujo de agente con hasta dos reintentos mejoro la tasa de exito en 9 puntos en Golden Test y 22.56 puntos en HumanEval respecto al modelo fine-tuned. La evaluacion en HumanEval emplea un protocolo adaptado de generacion de funcion completa, segun indica el autor.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.5B en FP16 ocupa aproximadamente 3 GB; en cuantizacion de 8 bits alrededor de 1.5-2 GB, y en 4 bits en torno a 1 GB, sin contar el overhead de contexto y del adaptador.
- GPU recomendadas: NVIDIA Tesla T4 (usada en el entrenamiento), RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador, vLLM, llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo aproximadamente 44 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLP-Python-Coding-Agent (agente) | 1.5B + LoRA | no disponible | 62.20% | no disponible | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | no disponible en la ficha | 51.83% | no disponible en la ficha | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en la ficha | no disponible | no disponible en la ficha | Hugging Face |

La comparativa con modelos de mayor tamano no puede completarse con los datos aportados; los valores de HumanEval del modelo base y del agente proceden de la evaluacion del propio autor con un protocolo adaptado, por lo que no son directamente comparables con cifras publicadas por terceros.

## Limitaciones y advertencias

- Dataset de fine-tuning muy pequeno (120 ejemplos, 30 pasos), lo que limita la generalizacion del adaptador.
- El fine-tuning aislado degrada HumanEval (de 51.83% a 39.63%); la mejora depende del bucle de agente con reintentos.
- Cobertura de tests limitada en algunas tareas del Golden Test.
- El codigo generado puede contener errores logicos no detectados por los tests disponibles.
- HumanEval se evalua con un protocolo adaptado de generacion de funcion completa, no con el protocolo estandar.
- El feedback de reintento utiliza los propios tests de evaluacion, lo que puede inflar la tasa de exito en entornos reales.
- No se habilito recuperacion de documentacion durante los experimentos reportados.
- El sandbox Docker no garantiza seguridad completa en la ejecucion de codigo.
- No apto para ejecucion no supervisada en produccion segun el propio autor.
- Idioma limitado al ingles.
- Licencia no especificada: verificar condiciones antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no documentado en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/NasserAbdullh/NLP-Python-Coding-Agent
- Repositorio del proyecto: https://github.com/Nasser1996SA/NLP-coding-agent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
