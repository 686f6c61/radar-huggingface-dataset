# ITLL/Mamba-Codestral-7B-v0.1

## Resumen

Mamba-Codestral-7B-v0.1 es un modelo de generacion de codigo desarrollado por Mistral AI, publicado originalmente bajo el identificador `mistralai/Mamba-Codestral-7B-v0.1` y reempaquetado en este repositorio por el usuario ITLL. Se trata de un modelo de 7.285 millones de parametros construido sobre la arquitectura Mamba2 (modelo de espacio de estados, SSM) en lugar del transformer clasico, lo que le permite competir con modelos de codigo basados en transformer de tamano similar.

El modelo esta disenado especificamente para tareas de generacion y comprension de codigo, con soporte para instrucciones mediante un modo chat. Segun la model card, rinde al nivel de los mejores modelos de codigo basados en transformer de su categoria, y destaca especialmente en HumanEval (75,0%), superando a CodeGemma 1.1 7B, CodeLlama 7B y DeepSeek v1.5 7B.

Su relevancia radica en que demuestra que la arquitectura Mamba2 puede igualar o superar a transformers en tareas de codigo con un coste computacional de inferencia potencialmente menor en secuencias largas, al evitar la atencion cuadratica. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (modelo de espacio de estados, SSM) |
| Parametros totales | 7.285.403.648 (7,29 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (orientado a codigo, lenguajes de programacion multiples) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (consolidated.safetensors), tokenizer.model.v3 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Mamba2, un modelo de espacio de estados selectivo que sustituye el mecanismo de atencion por recurrencias con parametros dependientes de la entrada. Esto le permite escalar linealmente con la longitud de secuencia en lugar de cuadraticamente, lo que resulta ventajoso para contextos largos y generacion de codigo extenso. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La integracion con el ecosistema Mistral se realiza a traves de `mistral-inference` (version >= 1) junto con los paquetes `mamba-ssm` y `causal-conv1d`, o directamente con el paquete original `mamba`. El tokenizer es `tokenizer.model.v3`, compatible con el formato `mistral-common`. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal hibrida.

## Capacidades

- Generacion de codigo en multiples lenguajes: Python, C++, Java, JavaScript y Bash (evaluados en la model card).
- Razonamiento sobre codigo y resolucion de problemas de programacion (HumanEval, MBPP, Spider, CruxE).
- Generacion de consultas SQL (benchmark Spider, 58,8%).
- Modo instructivo/chat mediante el flag `--instruct` en `mistral-chat`.
- Capacidad multilingue de lenguajes de programacion, aunque no se especifican idiomas naturales soportados.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo puede integrarse en editores para sugerir lineas y bloques de codigo en Python, Java, JavaScript y C++, aprovechando su alto rendimiento en HumanEval (75,0%).
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba, util en pipelines de CI/CD para aumentar cobertura.
- Traduccion entre lenguajes de programacion: sus resultados en HumanEval C++ (59,8%), Java (57,0%) y JS (61,5%) lo hacen adecuado para migraciones parciales de codigo.
- Generacion de consultas SQL: con un 58,8% en Spider, puede asistir en la construccion de queries a partir de descripciones en lenguaje natural.
- Asistente de documentacion tecnica: generar docstrings y comentarios explicativos a partir de funciones existentes.
- Scripting y automatizacion en Bash: aunque su rendimiento en HumanEval Bash es mas modesto (31,1%), puede apoyar la generacion de scripts de shell sencillos.
- Educacion y revision de codigo: explicar fragmentos de codigo o detectar errores en entornos de aprendizaje, gracias al modo instructivo.

## Benchmarks y rendimiento

| Modelo | HumanEval | MBPP | Spider | CruxE | HumanEval C++ | HumanEval Java | HumanEval JS | HumanEval Bash |
|---|---|---|---|---|---|---|---|---|
| CodeGemma 1.1 7B | 61,0% | 67,7% | 46,3% | 50,4% | 49,1% | 41,8% | 52,2% | 9,4% |
| CodeLlama 7B | 31,1% | 48,2% | 29,3% | 50,1% | 31,7% | 29,7% | 31,7% | 11,4% |
| DeepSeek v1.5 7B | 65,9% | 70,8% | 61,2% | 55,5% | 59,0% | 62,7% | 60,9% | 33,5% |
| **Codestral Mamba (7B)** | **75,0%** | 68,5% | 58,8% | **57,8%** | **59,8%** | 57,0% | **61,5%** | 31,1% |
| Codestral (22B) | 81,1% | 78,2% | 63,5% | 51,3% | 65,2% | 63,3% | no disponible | 42,4% |
| CodeLlama 34B | 43,3% | 75,1% | 50,8% | 55,2% | 51,6% | 57,0% | 59,0% | 29,7% |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 14,6 GB solo para pesos, mas overhead de activaciones y cache.
- En cuantizacion de 8 bits: alrededor de 7,3 GB; en 4 bits: alrededor de 3,7 GB (estimaciones teoricas, no confirmadas en la model card).
- GPU recomendadas: A100 40GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para precision completa.
- Cabe en GPU de consumo con 16 GB o mas en BF16; en 8 bits o 4 bits puede ejecutarse en GPUs de 8-12 GB.
- Opciones de despliegue: `mistral-inference` (recomendado), paquete `mamba` original, y vLLM (el repositorio esta etiquetado con `library_name: vllm`, aunque la model card no detalla la configuracion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mamba-Codestral-7B | 7,29 B | Mamba2 | 75,0% | 68,5% | Apache 2.0 | Hugging Face |
| CodeGemma 1.1 7B | 7 B | Transformer | 61,0% | 67,7% | Gemma license | Hugging Face |
| CodeLlama 7B | 7 B | Transformer | 31,1% | 48,2% | Llama 2 license | Hugging Face |
| DeepSeek v1.5 7B | 7 B | Transformer | 65,9% | 70,8% | DeepSeek license | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre codigo, puede reproducir sesgos presentes en repositorios publicos.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes, funciones inventadas o logica incorrecta que compile pero falle en tiempo de ejecucion.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar su uso en repositorios grandes.
- Idiomas naturales: no se detallan los idiomas soportados; el enfoque es claramente el codigo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el repositorio ITLL es un reempaquetado de un modelo de Mistral AI, por lo que conviene verificar la procedencia y los terminos originales.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; se recomienda usar el repositorio oficial `mistralai/Mamba-Codestral-7B-v0.1` para garantizar integridad y soporte.
- Requiere dependencias especificas (`mamba-ssm`, `causal-conv1d`) que pueden complicar el despliegue en comparacion con transformers estandar.

## Enlaces

- Repositorio Hugging Face (ITLL): https://huggingface.co/ITLL/Mamba-Codestral-7B-v0.1
- Repositorio oficial (Mistral AI): https://huggingface.co/mistralai/Mamba-Codestral-7B-v0.1
- Blog oficial: https://mistral.ai/news/codestral-mamba/
- Repositorio mistral-inference: https://github.com/mistralai/mistral-inference
- Repositorio mamba original: https://github.com/state-spaces/mamba
- Politica de privacidad de Mistral: https://mistral.ai/terms/
