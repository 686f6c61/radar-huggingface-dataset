# BojanaBas/Mistral-7B-Instruct-v0.2-pqa-10

## Resumen

BojanaBas/Mistral-7B-Instruct-v0.2-pqa-10 es un adaptador LoRA (PEFT) publicado por el usuario BojanaBas sobre el modelo base Mistral-7B-Instruct-v0.2, afinado para responder preguntas sobre articulos cientificos en el contexto del dataset PQAref (PubMed Question Answering). El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, y se distribuye bajo licencia AGPL-3.0.

El modelo resuelve el problema de responder preguntas de investigacion biomedica en ingles a partir de articulos cientificos, una tarea tipica de question answering sobre literatura. Su relevancia es limitada: se trata de un ajuste experimental de bajo perfil (13 descargas, 0 likes) asociado a un articulo del workshop BioNLP 2024 (ACL Anthology 2024.bionlp-1.44), por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

Al estar construido sobre Mistral-7B-Instruct-v0.2, hereda la arquitectura transformer densa de 7.000 millones de parametros y la ventana de contexto de 32.768 tokens del modelo base, aunque el entrenamiento se realizo con cuantizacion 4-bit de bitsandbytes y LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-Instruct-v0.2) con adaptador LoRA (PEFT) |
| Parametros totales | 7,24 mil millones en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Mistral-7B-Instruct-v0.2) |
| Tipos de cuantizacion | Entrenamiento con bitsandbytes 4-bit (fp4, compute dtype bfloat16); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptador PEFT (safetensors); requiere cargar el modelo base Mistral-7B-Instruct-v0.2 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la libreria PEFT 0.5.0 sobre Mistral-7B-Instruct-v0.2, un transformer decoder-only denso con atencion por ventanas deslizantes y atencion completa alternada, 32 capas y ventana de contexto de 32.768 tokens. El entrenamiento se realizo con cuantizacion de 4 bits de bitsandbytes (tipo fp4, doble cuantizacion desactivada, dtype de computo bfloat16, almacenamiento uint8), lo que indica un esquema QLoRA para reducir requisitos de memoria.

El dataset de ajuste es BojanaBas/PQAref, orientado a question answering sobre articulos cientificos (PubMed). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros del LoRA (rango, alpha, modulos objetivo) ni si se aplicaron tecnicas de RLHF o DPO. La model card enlaza el articulo https://aclanthology.org/2024.bionlp-1.44/ como referencia del trabajo.

## Capacidades

- Generacion de texto y respuesta a preguntas en ingles sobre literatura cientifica y biomedica (dominio PQAref/PubMed).
- Razonamiento basico y comprension lectora heredados del modelo base Mistral-7B-Instruct-v0.2.
- Soporte de conversaciones multi-turno en formato instruccion, heredado del modelo base.
- Capacidad de procesar contextos largos (hasta 32.768 tokens) para incluir articulos completos en el prompt.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Question answering sobre articulos biomedicos: el adaptador responde preguntas concretas cuyo contexto es un articulo de PubMed incluido en el prompt, aprovechando la ventana de 32.768 tokens del modelo base para incluir el texto completo.
- Extraccion de informacion de literatura cientifica: dado un abstract o articulo, el modelo puede generar respuestas estructuradas sobre metodos, resultados o conclusiones, util en revisiones sistematicas.
- Prototipado de asistentes de busqueda bibliografica: integrado en un pipeline RAG donde el recuperador obtiene articulos de PubMed y el adaptador genera la respuesta final.
- Investigacion academica en NLP biomedico: como punto de partida reproducible para experimentos de QLoRA sobre Mistral-7B con el dataset PQAref.
- Evaluacion comparativa de adaptadores LoRA: util como baseline en experimentos que comparen tecnicas de ajuste eficiente en tareas de QA cientifico.
- Generacion de resumenes de respuestas en dominios cientificos: el modelo puede condensar informacion de varios fragmentos de un articulo en una respuesta coherente en ingles.
- Filtrado y clasificacion de preguntas: puede usarse para reformular o clasificar preguntas de investigacion antes de pasarlas a un sistema de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Mistral-7B-Instruct-v0.2. En fp16, aproximadamente 14-16 GB de VRAM; en cuantizacion 4-bit (GPTQ/AWQ/bitsandbytes), aproximadamente 4-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 o inferiores con cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en fp16 y en GPUs de 8 GB con cuantizacion 4-bit.
- Opciones de despliegue: vLLM y TGI para el modelo base fusionado con el adaptador (merge_and_unload); llama.cpp/Ollama tras convertir a GGUF; el adaptador PEFT se puede cargar directamente con transformers + peft.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BojanaBas/Mistral-7B-Instruct-v0.2-pqa-10 | 7,24 B (base) + LoRA | 32.768 | QA cientifico (PQAref) | AGPL-3.0 | Hugging Face (13 descargas) |
| Mistral-7B-Instruct-v0.2 (base) | 7,24 B | 32.768 | Instrucciones generales | Apache-2.0 | Hugging Face |
| BioMistral-7B | 7,24 B | 2.048 (base Mistral v0.1) | Dominio biomedico | Apache-2.0 | Hugging Face |
| Meditron-7B | 7 B | 4.096 | Dominio medico | Llama 2 (uso restringido) | Hugging Face |

El adaptador se diferencia de los modelos biomedicos anteriores por su foco especifico en question answering sobre articulos (PQAref) y por su licencia AGPL-3.0, mas restrictiva que la Apache-2.0 de Mistral-7B-Instruct-v0.2 o BioMistral-7B.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de servicios derivados; revisar antes de integrar en produccion.
- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar Mistral-7B-Instruct-v0.2, con sus propios terminos.
- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en respuestas sobre literatura cientifica: el modelo puede generar citas, cifras o conclusiones no presentes en el articulo fuente.
- No se han publicado benchmarks ni evaluaciones cuantitativas en la informacion disponible, por lo que su calidad real es desconocida.
- Perfil experimental de investigacion (13 descargas, 0 likes, sin pipeline declarado); no hay evidencia de uso en produccion ni mantenimiento activo.
- No se documentan sesgos conocidos, pero hereda los del modelo base y los del dataset PQAref, no analizados en la model card.
- La cuantizacion 4-bit usada en entrenamiento puede introducir degradacion respecto al modelo base en fp16.

## Enlaces

- Hugging Face: https://huggingface.co/BojanaBas/Mistral-7B-Instruct-v0.2-pqa-10
- Dataset: https://huggingface.co/datasets/BojanaBas/PQAref
- Articulo (ACL Anthology): https://aclanthology.org/2024.bionlp-1.44/
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Libreria PEFT: https://github.com/huggingface/peft
