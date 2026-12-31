# hletrd/hydra-1-flash-Uncensored-NVFP4

## Resumen

hydra-1-flash-Uncensored-NVFP4 es una version cuantizada y "abliterada" (sin las capas de rechazo alineadas) del modelo multimodal perplexity-ai/hydra-1-flash, publicada por el usuario hletrd en Hugging Face. El modelo original es un modelo de image-text-to-text (procesa imagenes y texto y genera texto) basado en la arquitectura glm5_next, segun los tags de la ficha, y esta orientado a tareas conversacionales.

Se trata de una cuantizacion NVFP4 (formato de 4 bits de NVIDIA) generada con ModelOpt, lo que reduce el peso del modelo respecto al checkpoint original para facilitar su despliegue en GPU con soporte de tensor cores cuanticos. El autor tambien aplica una modificacion "uncensored/abliterated" que elimina o atenua las negativas del modelo a responder ciertas peticiones.

Es relevante para desarrolladores porque ofrece una alternativa cuantizada a 4 bits de un modelo multimodal de Perplexity, con licencia MIT y formato safetensors compatible con transformers, aunque el acceso esta restringido (gated) y el repo pesa 204,5 GB. El numero de descargas (193) y los likes (0) indican una adopcion todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next (segun tags); multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), cuantizado con ModelOpt; etiquetado como 8-bit en los tags |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Segun los metadatos de la ficha, el modelo deriva de perplexity-ai/hydra-1-flash, cuya arquitectura se identifica con el tag glm5_next. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas conjuntas de imagen y texto. No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si el modelo original utilizo RLHF, DPO u otras tecnicas de alineacion.

La modificacion "uncensored/abliterated" implica, en la practica habitual de este tipo de checkpoints, la supresion o el debilitamiento de las direcciones de activacion asociadas al rechazo de peticiones. La cuantizacion NVFP4 se ha realizado con ModelOpt, el toolkit de cuantizacion de NVIDIA, lo que permite pesos de 4 bits con escalas por bloque pensados para su ejecucion en GPUs Blackwell con tensor cores FP4. No se detalla el esquema exacto de calibracion ni los metodos de cuantizacion de activaciones (si los hay), por lo que no es posible verificar la degradacion de calidad respecto al modelo base.

## Capacidades

- Generacion de texto conversacional de varios turnos.
- Procesamiento multimodal de entrada: imagen y texto combinados (pipeline image-text-to-text).
- Funcionamiento como modelo base conversacional, segun el tag conversational.
- Respuestas sin las restricciones de rechazo habituales tras la ablacion (uncensored).
- Compatibilidad con endpoints compatibles segun el tag endpoints_compatible.
- Soporte de tool calling, agentes, modo thinking o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional multimodal en produccion: el modelo puede recibir una imagen junto con una pregunta y mantener la conversacion en turnos sucesivos, integrándose en un backend de transformers o en un endpoint compatible.
- Descripcion y analisis de imagenes en flujos internos: por ejemplo, generacion automatica de pies de foto o extraccion de informacion de capturas para catalogos internos, aprovechando la entrada image-text-to-text.
- Evaluacion de modelos sin censura en investigacion: util para estudios sobre comportamiento de modelos abliterados, comparando respuestas con el checkpoint original perplexity-ai/hydra-1-flash.
- Prototipado de agentes conversacionales con contexto visual: combinando el modelo con un orquestador que pase imagenes y texto, en entornos donde la licencia MIT facilita la integracion.
- Despliegue cuantizado en GPU con soporte NVFP4: el formato de 4 bits permite reducir el espacio de pesos respecto al checkpoint original y ejecutar inferencia en hardware con tensor cores FP4, como las GPU Blackwell.
- Banco de pruebas de cuantizacion: comparar la calidad de la version NVFP4 frente al modelo base para decidir si la perdida de precision es aceptable en una aplicacion concreta.
- Generacion de contenido creativo sin filtros: el ajuste uncensored reduce los rechazos en tareas de escritura creativa o roleplay, aunque con los riesgos de seguridad asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 204,5 GB, pero la ficha advierte explicitamente de que el recuento de parametros no esta verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada. Al tratarse de NVFP4 (ModelOpt), lo previsible es que requiera GPUs con soporte de tensor cores FP4 (familia Blackwell) o, en su defecto, kernels que descompriman el formato, pero esto no se confirma en la ficha.
- Compatibilidad con GPU de consumo: no disponible; no se puede afirmar que quepa en RTX 4090 u otras consumer GPU sin conocer el tamaño real del modelo.
- Opciones de despliegue: transformers (biblioteca declarada); vLLM, llama.cpp, Ollama o TGI: no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| hletrd/hydra-1-flash-Uncensored-NVFP4 | no disponible | no disponible | NVFP4 (ModelOpt) | MIT | Gated |
| perplexity-ai/hydra-1-flash (base) | no disponible | no disponible | Original (no cuantizado) | no disponible | no disponible |
| Otros modelos glm5_next | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de especificaciones de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- El ajuste uncensored/abliterated elimina parte de los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, peligroso o ilegal en produccion. No deberia exponerse sin filtros adicionales.
- La cuantizacion NVFP4 a 4 bits puede degradar la calidad frente al modelo base; no se proporcionan evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion: no se documentan tasas ni evaluaciones de fidelidad factual.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento fuera del dominio conversacional multimodal.
- El recuento de parametros no esta verificado y el tamaño de 204,5 GB del repo no permite estimar con fiabilidad los requisitos de VRAM.
- La licencia MIT aplica a este checkpoint derivado segun los metadatos, pero conviene verificar tambien la licencia del modelo base perplexity-ai/hydra-1-flash antes de uso comercial.
- El numero reducido de descargas y la ausencia de likes sugieren que el checkpoint es reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la busqueda web.
