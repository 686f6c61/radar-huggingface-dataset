# jasonjimnz/BOE-SHEL-minicpm5-18-merged-v2

## Resumen

BOE-SHEL-minicpm5-18-merged-v2 es un ajuste fino (fine-tune) con LoRA fusionada sobre la línea `minicpm5` de la familia BOE-SHEL, orientado a generación de texto en el dominio legal en español. Lo publica el usuario jasonjimnz dentro de un bucle automatizado de entrenamiento en cadena (`train/chain.py`), en el que cada iteración se entrena sobre los pesos fusionados de la anterior.

Se trata de un checkpoint de pesos completos (base más adaptador LoRA fusionado mediante `merge_and_unload` de PEFT en CPU) derivado de `jasonjimnz/BOE-SHEL-minicpm5-18-merged-v1`. El repositorio ocupa 3,2 GB en formato safetensors y se distribuye bajo licencia MIT con la librería `transformers`, lo que lo hace directamente cargable con `AutoModelForCausalLM`.

Su relevancia es acotada: es una iteración experimental intermedia de una cadena de entrenamiento, sin datos de evaluación publicados ni dataset de entrenamiento accesible, por lo que debe tratarse como un artefacto en desarrollo más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `llama` en los tags del repo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card (los pesos publicados están en safetensors sin cuantizar) |
| Idiomas soportados | español (`es` en los tags); no se detallan otros |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos base + LoRA fusionada) |

## Arquitectura y entrenamiento

La model card indica que el modelo pertenece a la línea `minicpm5` y que se ha obtenido mediante un ajuste fino con LoRA ejecutado en la infraestructura "Nan (dedicated GPUs)" usando datos en formato JSONL con esquema `messages`. Posteriormente se aplicó `merge_and_unload` con PEFT en CPU para generar safetensors completos, un proceso que el autor separa de la inferencia con vLLM para no consumir VRAM de la GPU GB10.

La iteración corresponde al checkpoint `ckpt-minicpm5-18-it2` (iteración 3 de la serie, temática `18`), entrenado sobre el modelo fusionado de la iteración anterior. El dataset de entrenamiento es privado (sub-dataset generado del tema y almacenado en RustFS) y no se publica; el autor remite a un ledger `BOE-SHEL` del bucle de entrenamiento. No se documentan innovaciones técnicas específicas (atención lineal, decodificación especulativa, RLHF/DPO u otras) ni detalles de composición del dataset o número de tokens utilizados.

## Capacidades

- Generación de texto en español con orientación legal, según los tags `text-generation`, `instruct`, `legal` y `es`.
- Uso como modelo instructivo: el entrenamiento se realizó con datos en esquema `messages`, lo que implica un formato de conversación chat.
- Compatible con Transformers (`AutoModelForCausalLM`, `AutoTokenizer`) y con Text Generation Inference / endpoints compatibles, según los tags del repositorio.
- Capacidades adicionales no disponibles: no hay información sobre tool calling, razonamiento multi-paso, agentes, visión, audio, modo reflexivo o multilingüismo más allá del español.

## Casos de uso

- Extracción de campos y estructuras de documentos legales en español: el modelo puede recibir fragmentos legales en formato conversacional y devolver resúmenes o campos estructurados, dado su ajuste en dominio legal y su formato instructivo.
- Clasificación temática de textos legales o administrativos: como generador instructivo, puede etiquetar fragmentos según categorías definidas en el prompt en un pipeline de procesamiento por lotes.
- Asistente de consulta interna sobre normativa: desplegado con TGI o vLLM, puede atender preguntas sobre documentos introducidos en el contexto, siempre con verificación humana dado que no hay evals publicadas.
- Generación de borradores de resúmenes o explicaciones de cláusulas para revisión jurídica: el modelo sirve como primer borrador que un profesional revisa; su licencia MIT facilita integrarlo en herramientas internas.
- Prototipado de chatbots legales en español sin coste de licencia: al ser MIT y de tamaño mediano (repo de 3,2 GB), puede instalarse en infraestructura propia para experimentos de I+D.
- Formación y experimentación en bucles de fine-tune en cadena: es un artefacto útil para investigadores que quieran reproducir el enfoque de iteraciones sobre pesos fusionados (`merge_and_unload` + safetensors) documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica expresamente "sin eval registrado todavía".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta, ya que se desconoce el número de parámetros. Con un repositorio de 3,2 GB en safetensors (probablemente pesos en bf16/fp16), la huella en memoria en media precisión rondaría aproximadamente los 3-4 GB de pesos, a los que habría que sumar KV cache y overhead del runtime.
- GPU recomendadas: no se documentan; el autor menciona uso de "Nan dedicated GPUs" y una GPU GB10 para inferencia con vLLM, lo que apunta a despliegue en hardware de gama profesional/sobremesa de gama alta.
- GPU de consumo: por el tamaño del repositorio, es plausible que quepa en GPU de consumo con 8-12 GB de VRAM en precisión reducida, pero no hay mediciones confirmadas.
- Opciones de despliegue: `transformers` (librería nativa), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`) y vLLM (mencionado en la model card del autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-18-merged-v2 | no disponible | no disponible | sin evals | MIT | Hugging Face (0 descargas, 0 likes) |
| jasonjimnz/BOE-SHEL-minicpm5-18-merged-v1 | no disponible | no disponible | sin evals | MIT | Hugging Face (modelo base de esta iteración) |
| Alternativas legales en español | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para identificar modelos comparables de la misma familia o del mismo dominio legal en español.

## Limitaciones y advertencias

- Riesgo de alucinación alto y no cuantificado: no existe ninguna evaluación publicada (MMLU, HumanEval, benchmarks jurídicos ni similares).
- Sesgos desconocidos: el dataset de entrenamiento es privado y no se describe su composición, por lo que no puede evaluarse la representatividad ni los sesgos.
- Contexto e idiomas: se desconocen la longitud de contexto y el grado real de soporte multilingüe; el modelo está etiquetado solo como `es`.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución y sin garantías; el autor no documenta restricciones adicionales.
- Caveat para producción: se trata de la tercera iteración de una cadena experimental con 0 descargas y sin evals; no es aconsejable desplegarlo en producción sin una batería de evaluación propia en el dominio legal objetivo.
- La cadena de entrenamiento sobre pesos fusionados puede acumular deriva entre iteraciones; no hay comparación documentada entre v1 y v2.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-18-merged-v2
- Modelo base: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-18-merged-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información proporcionada.
