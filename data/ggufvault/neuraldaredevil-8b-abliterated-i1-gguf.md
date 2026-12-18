# ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF

## Resumen

NeuralDaredevil-8B-abliterated i1-GGUF es la version cuantizada en formato GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, un modelo de 8.030 millones de parametros derivado de la familia Llama 3 y publicado por el usuario ggufvault. El modelo original es un fine-tuning de tipo DPO sobre la base abliterada Daredevil-8B, entrenado con el dataset mlabonne/orpo-dpo-mix-40k, orientado a generacion de texto conversacional y a eliminar los rechazos tipicos de los modelos alineados.

Esta ficha cubre especificamente la variante cuantizada i1-GGUF, que aplica cuantizacion no lineal con iMatrix (perfiles IQ4_NL e IQ4_XS) y proteccion de tensores de salida y embeddings en Q8_0. El objetivo es ofrecer un modelo de 8B ejecutable en GPU de consumo y CPU con llama.cpp, Ollama, LM Studio o Jan, con una ventana de contexto de 8.192 tokens y licencia Llama 3.

La relevancia actual reside en que permite desplegar localmente un modelo conversacional de 8B con buen equilibrio entre calidad y huella de memoria (4,89-5,10 GB en disco, ~6 GB de VRAM/RAM), sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw); iMatrix con proteccion Q8_0 en salida/embeddings |
| Idiomas soportados | no disponible (la model card no especifica lista de idiomas) |
| Licencia | llama3 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3 con 8,03B de parametros, arquitectura LlamaForCausalLM y ventana de contexto maxima de 8.192 tokens. El modelo base mlabonne/NeuralDaredevil-8B-abliterated procede de mlabonne/Daredevil-8B-abliterated, un modelo al que se le ha aplicado la tecnica de abliteracion para reducir los mecanismos de rechazo, y sobre el que se ha realizado un ajuste adicional con DPO/ORPO usando el dataset mlabonne/orpo-dpo-mix-40k.

La cuantizacion i1-GGUF se ha generado con llama.cpp aplicando iMatrix (cuantizacion no lineal de precision mixta) con proteccion de tensores de salida y embeddings en Q8_0, calibrada sobre el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo; ~20.480 tokens de calibracion con --chunks 40 y --chunk 512). La plantilla de chat es la de Llama 3, copiada del modelo base, con tokens de parada `<|eot_id|>` y `<|eom_id|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Llama 3.
- Razonamiento y matematicas basicas (el modelo base reporta GSM8k de 71,8 en 5-shot).
- Generacion de codigo, reforzada por la inclusion de codigo Python en el corpus de calibracion de la cuantizacion.
- Soporte de tool calling / function calling segun la model card (el corpus de calibracion incluye ejemplos de herramientas).
- Comportamiento "abliterated": menor tendencia a rechazar peticiones que los modelos alineados de forma estandar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con hasta 8.192 tokens de contexto, adecuado para uso personal en escritorio con Ollama o LM Studio sin conexion a la nube.
- Generacion de codigo asistida en local: el corpus de calibracion incluye codigo Python y la plantilla admite tool calling, por lo que puede integrarse como backend en editores o agentes locales.
- Prototipado de agentes con function calling: la model card indica soporte de tool calling, lo que permite construir flujos de varias llamadas a herramientas en entornos de pruebas con llama.cpp.
- Chat de atencion al cliente en entornos con requisitos de privacidad: al ejecutarse en local y no enviar datos a APIs externas, es adecuado para dominios con datos sensibles.
- Educacion y tutoria: el rendimiento en GSM8k (71,8) y ARC (69,28) permite usarlo como asistente de ejercicios y explicaciones en un entorno controlado.
- Evaluacion de modelos abliterated: sirve como referencia para investigar el efecto de la abliteracion y del ajuste DPO sobre el comportamiento del modelo frente a Llama 3 original.
- Despliegue en hardware modesto: con IQ4_XS (4,89 GB) puede ejecutarse en GPU de consumo de 8 GB de VRAM o en CPU con llama.cpp para tareas de generacion por lotes.

## Benchmarks y rendimiento

Resultados reportados por el modelo base mlabonne/NeuralDaredevil-8B-abliterated (copiados en la model card de la cuantizacion):

| Benchmark | Puntuacion |
|---|---:|
| AI2 Reasoning Challenge (25-shot, accuracy normalizada) | 69,28 |
| HellaSwag (10-shot, accuracy normalizada) | 85,05 |
| MMLU (5-shot, accuracy) | 69,1 |
| TruthfulQA (0-shot, mc2) | 60 |
| Winogrande (5-shot, accuracy) | 78,69 |
| GSM8k (5-shot, accuracy) | 71,8 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ4_NL e IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada: ~6,0 GB para IQ4_XS (4,89 GB en disco) y ~6,2 GB para IQ4_NL (5,10 GB en disco), segun la model card.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en GPUs de datacenter como A100 o H100 el modelo queda sobredimensionado en memoria pero funciona sin problema.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con IQ4_XS; con IQ4_NL conviene 8 GB o mas para margen de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints y plantilla --jinja.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralDaredevil-8B-abliterated i1-GGUF (este) | 8,03B | 8.192 | llama3 | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix con proteccion Q8_0 |
| ggufvault/NeuralDaredevil-8B-abliterated-GGUF | 8,03B | 8.192 | llama3 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estandar del mismo autor |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | safetensors | Modelo base sin cuantizar |
| mlabonne/Daredevil-8B-abliterated | no disponible | no disponible | no disponible | safetensors | Linea upstream de la abliteracion |

## Limitaciones y advertencias

- La abliteracion reduce los rechazos del modelo, lo que puede incrementar la probabilidad de generar contenido inapropiado o no seguro; requiere filtros o politicas adicionales en produccion.
- Riesgo de alucinacion propio de un modelo de 8B: los benchmarks de TruthfulQA (60) indican margen de mejora en veracidad.
- Ventana de contexto limitada a 8.192 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue solido fuera del ingles.
- La licencia llama3 impone restricciones de uso comercial y de redistribucion que deben revisarse antes de desplegar en produccion.
- Las cuantizaciones de 4 bits introducen perdida de calidad frente al modelo en safetensors; no hay benchmarks publicados de la version cuantizada para cuantificar esa perdida.
- El repositorio tiene pocas descargas (462) y ningun like en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linea upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- K-quants estandar del mismo autor: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de ajuste: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
