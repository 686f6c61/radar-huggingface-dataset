# Lazurite1/Qwen3.5-9B-Uncensored-Femboy

## Resumen

Lazurite1/Qwen3.5-9B-Uncensored-Femboy es un adaptador LoRA (formato PEFT) publicado por el usuario Lazurite1 sobre el modelo base Qwen/Qwen3.5-9B, a su vez derivado de la variante HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive. El adaptador se ha entrenado con el dataset RaspizdAI/femboy-10k y esta orientado a generacion de texto conversacional en ingles y ruso, con un enfoque declarado de "uncensored" (sin filtros de contenido) y de estilo tematico concreto.

El repositorio ocupa 35,4 GB e incluye artefactos en formato GGUF ademas de los pesos del adaptador LoRA, lo que sugiere que el autor ha empaquetado versiones cuantizadas del modelo fusionado para su uso en herramientas de inferencia local. La licencia declarada es Apache 2.0 y el modelo esta etiquetado como compatible con endpoints (endpoints_compatible), pensado para despliegue via API.

Su relevancia es limitada: se trata de un fine-tuning comunitario de nicho con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks ni documentacion tecnica detallada. Resulta util unicamente como ejemplo de adaptacion LoRA sobre la familia Qwen3.5 y para quienes busquen variantes sin censura de ese modelo base, siempre con las cautelas de licencia y calidad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir tamano a partir de el) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (versiones cuantizadas incluidas en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA (safetensors) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante la libreria PEFT sobre el modelo base Qwen/Qwen3.5-9B, que a su vez parte de la variante HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive. No se dispone de informacion sobre el rango del LoRA, las capas objetivo, la tasa de aprendizaje ni el numero de pasos de entrenamiento.

El unico dato de entrenamiento disponible es el dataset utilizado: RaspizdAI/femboy-10k, un conjunto de 10.000 ejemplos orientado a un estilo conversacional concreto. No consta si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineacion, ni el numero total de tokens de entrenamiento. La etiqueta "uncensored" indica que el proceso busca reducir los rechazos del modelo base ante contenido sensible, pero no hay documentacion tecnica que detalle como se logro.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Estilo tematico especifico derivado del dataset de entrenamiento (femboy-10k).
- Reduccion declarada de filtros de censura ("uncensored") respecto al modelo base.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de cuantizacion GGUF para ejecucion local.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Roleplay conversacional en ingles o ruso: el adaptador esta entrenado sobre un dataset de 10.000 ejemplos de estilo concreto, por lo que es adecuado para personajes o dialogos con esa estetica, siempre que el usuario acepte el contenido sin filtros.
- Experimentacion con LoRA sobre Qwen3.5: sirve como referencia practica para desarrolladores que quieran reproducir un fine-tuning PEFT sobre la familia Qwen3.5 y comparar hiperparametros.
- Inferencia local en equipos de consumo: al incluir pesos GGUF, puede cargarse con llama.cpp u Ollama en GPUs de gama media, aunque el tamano del repo (35,4 GB) indica que las versiones cuantizadas mas ligeras son las unicas viables en hardware modesto.
- Generacion de dialogo creativo sin restricciones: util para guiones o ficcion donde el modelo base rechazaria ciertos temas, con la advertencia de que no hay evaluacion de calidad ni de seguridad.
- Pruebas de robustez y red-teaming: investigadores que quieran medir como se comporta un modelo sin censura frente a prompts adversarios pueden usar esta variante como objeto de estudio.
- Base para nuevos adaptadores: al estar bajo Apache 2.0 y publicarse como PEFT, puede servir de punto de partida para otros fine-tunings comunitarios sobre Qwen3.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto estandar, y no hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parametros del repo no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el.
- El repositorio ocupa 35,4 GB, lo que sugiere que contiene varias cuantizaciones GGUF del modelo fusionado; las versiones Q4 o Q5 serian las unicas plausibles en GPUs de consumo, pero no se especifican.
- GPU recomendadas: no disponibles. Para un modelo de la familia 9B en cuantizacion 4 bits, cabria esperar GPUs de 8-12 GB (RTX 3060, RTX 4070), pero es una estimacion generica no confirmada por el autor.
- Opciones de despliegue: llama.cpp, Ollama u otros runners compatibles con GGUF; el adaptador PEFT puede cargarse con la libreria transformers y PEFT, o con vLLM si se fusiona previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lazurite1/Qwen3.5-9B-Uncensored-Femboy | No disponible (LoRA sobre 9B) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | ~9B (modelo base) | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.5-9B | ~9B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas. La diferencia principal entre los tres es el grado de ajuste: Qwen3.5-9B es el modelo oficial, HauhauCS es una variante sin censura y este repositorio anade un LoRA tematico sobre ella.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento (femboy-10k) introduce un sesgo de estilo y tematica muy marcado; el modelo puede desviarse hacia ese registro en conversaciones genericas.
- Riesgo de alucinacion: no hay evaluaciones publicadas; los fine-tunings LoRA sobre modelos conversacionales suelen degradar ligeramente el rendimiento en tareas de razonamiento y conocimiento factual.
- Limitaciones de contexto e idioma: solo se declaran ingles y ruso; el castellano no esta soportado oficialmente. La longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base Qwen3.5-9B ni de la variante HauhauCS, cuyas licencias no se detallan en la informacion disponible. Verificar antes de uso comercial.
- Contenido sin censura: el modelo esta disenado para reducir rechazos ante contenido sensible, lo que implica riesgos legales y reputacionales en produccion y la necesidad de moderacion externa.
- Madurez: cero descargas, cero likes, creado y actualizado el mismo dia (23 de diciembre de 2026) y sin model card tecnica; no es un artefacto validado para produccion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Lazurite1/Qwen3.5-9B-Uncensored-Femboy
- Dataset: https://huggingface.co/datasets/RaspizdAI/femboy-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante sin censura base: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
