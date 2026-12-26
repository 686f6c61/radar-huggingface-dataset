# multimolecule/esm2-8m

## Resumen

ESM-2 (8 millones de parametros) es una implementacion no oficial del modelo de lenguaje de proteinas ESM-2, publicada en Hugging Face por el equipo de MultiMolecule bajo el identificador `multimolecule/esm2-8m`. Se trata de un encoder transformer preentrenado con objetivo de modelado de lenguaje enmascarado (MLM) sobre secuencias de aminoacidos, disenado para aprender representaciones de proteinas a partir de contexto secuencial.

La variante de 8M es la mas pequena de la familia ESM-2, que tambien incluye versiones de 35M, 150M, 650M, 3B y 15B parametros. Su reducido tamano la hace adecuada para experimentacion rapida, extraccion de embeddings en entornos con recursos limitados y prototipado en bioinformatica. El pipeline declarado es `fill-mask`, por lo que puede usarse para predecir tokens de aminoacidos enmascarados en una secuencia.

Es relevante ahora porque permite a desarrolladores e investigadores trabajar con representaciones de proteinas sin necesidad de GPUs de gran capacidad, aunque conviene senalar que la propia model card advierte de que el equipo de MultiMolecule no puede confirmar que las representaciones intermedias coincidan con las de la implementacion original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ESM-2) |
| Parametros totales | 7.513.766 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no aplica: secuencias de proteinas (alfabeto de aminoacidos) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

ESM-2 es un modelo de lenguaje de proteinas encoder-only basado en transformer. Se preentrena de forma auto-supervisada sobre millones de secuencias de proteinas mediante un objetivo de modelado de lenguaje enmascarado (MLM): el modelo predice tokens de aminoacidos ocultos a partir del contexto de la secuencia. La model card indica que la variante de 8M es la mas pequena de la familia, con 8 millones de parametros, 6 capas, tamano oculto de 320, 20 cabezas de atencion y tamano intermedio de 1280.

El dataset de entrenamiento declarado en los metadatos es `multimolecule/uniref`, correspondiente a secuencias de UniRef. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF o DPO (procedimientos poco habituales en modelos MLM de proteinas). Tampoco se detallan innovaciones tecnicas especificas en esta ficha.

Cabe destacar que esta es una implementacion no oficial: la model card advierte de que el equipo de MultiMolecule no puede confirmar que las representaciones intermedias producidas coincidan con las del repositorio oficial de Meta (`facebookresearch/esm`).

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) sobre secuencias de proteinas: dado un residuo oculto (`<mask>`), el modelo devuelve una distribucion sobre aminoacidos.
- Extraccion de representaciones de secuencias de proteinas (embeddings) para tareas posteriores de bioinformatica.
- Tipologia de tokens orientada a aminoacidos, incluyendo caracteres poco comunes como `J` (leucina/isoleucina) que aparecen en los ejemplos de la model card.
- Uso como modelo base para fine-tuning en tareas de clasificacion de proteinas, prediccion de propiedades o anotacion funcional.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de lenguaje de proteinas, no un asistente conversacional.
- No tiene capacidades multilingues ni de vision/audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Prototipado de modelos de proteinas en entornos con pocos recursos: con 8M de parametros, el modelo cabe en cualquier GPU consumer, lo que permite experimentar con embeddings y fine-tuning en estaciones de trabajo o incluso CPU.
- Prediccion de residuos mutados o faltantes: dado un alineamiento con posiciones enmascaradas, el modelo devuelve los aminoacidos mas probables, util como apoyo en analisis de variantes.
- Extraccion de embeddings para clasificacion de proteinas: las representaciones del encoder pueden alimentar clasificadores de familias o funciones en conjuntos etiquetados.
- Filtrado rapido de secuencias en pipelines bioinformaticos: el modelo puede puntuar secuencias candidatas para priorizar analisis costosos (por ejemplo, antes de prediccion estructural con modelos mayores).
- Comparacion y benchmarking de implementaciones: al ser una implementacion no oficial de MultiMolecule, sirve para validar el comportamiento y las representaciones frente a otras variantes de la familia ESM-2.
- Docencia e investigacion academica: su tamano reducido facilita entender el preentrenamiento MLM sobre proteinas y ejecutar demostraciones en aula sin infraestructura especializada.
- Base para fine-tuning ligero (por ejemplo, adapters) en tareas especificas de biologia de proteina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, aproximadamente 0,1-0,3 GB en FP32/FP16, ya que el modelo pesa 7,5M de parametros (el repo ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU moderna; funciona sobradamente en RTX 3060, RTX 4090, A100 o H100, aunque no necesita ninguna de estas.
- Cabe en GPU consumer y tambien en CPU, incluso en equipos modestos y en dispositivos edge.
- Opciones de despliegue: inferencia directa con la libreria `multimolecule` (py torch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo (orientado a proteinas, no a texto generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esm2-8m | 7,5M | no disponible | MLM de proteinas | agpl-3.0 | Hugging Face |
| multimolecule/esm2-35m | 35M | no disponible | MLM de proteinas | agpl-3.0 | Hugging Face |
| multimolecule/esm2-150m | 150M | no disponible | MLM de proteinas | agpl-3.0 | Hugging Face |
| ESM-2 oficial (facebookresearch/esm) | de 8M a 15B | no disponible | MLM de proteinas | la del repositorio oficial (no disponible en la informacion) | GitHub/Hugging Face |

La variante de 8M ocupa el extremo inferior de la familia ESM-2 en tamano, por delante de las versiones de 35M, 150M, 650M, 3B y 15B. Frente a todas ellas ofrece menor capacidad representacional pero menor coste computacional. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo de MultiMolecule advierte de que no puede confirmar que las representaciones intermedias coincidan con las de la implementacion original de Meta.
- La model card no fue escrita por el equipo que libero ESM-2 originalmente, sino por MultiMolecule.
- Licencia AGPL-3.0: implica obligaciones copyleft fuertes para uso en red y distribucion; conviene revisar implicaciones antes de integrarlo en productos comerciales.
- Riesgo de alucinacion / predicciones incorrectas: al ser un modelo MLM, la prediccion de residuos es probabilistica y puede no ser biologicamente valida; no debe usarse como unica fuente para decisiones clinicas o experimentales.
- Capacidad limitada por el tamano: con 7,5M de parametros, la calidad de las representaciones sera inferior a la de las variantes grandes (150M-15B) en tareas complejas.
- Longitud de contexto no documentada en la informacion disponible; sequences muy largas pueden requerir verificacion de los limites reales del modelo.
- No soporta texto natural, tool calling ni agentes; no es un modelo generativo conversacional.
- Los metadatos indican 0 descargas y 0 likes; no hay evidencia de adopcion o validacion comunitaria en el momento de la ficha.
- Sin benchmarks publicados en la informacion disponible, lo que impide comparar objetivamente su rendimiento frente a otras variantes.

## Enlaces

- Hugging Face: https://huggingface.co/multimolecule/esm2-8m
- Repositorio oficial de ESM-2 en GitHub: https://github.com/facebookresearch/esm
- Paper de referencia (Science): https://doi.org/10.1126/science.ade2574
- Variante de 15B: https://huggingface.co/multimolecule/esm2-15b
- Variante de 3B: https://huggingface.co/multimolecule/esm2-3b
- Variante de 650M: https://huggingface.co/multimolecule/esm2-650m
- Variante de 150M: https://huggingface.co/multimolecule/esm2-150m
- Variante de 35M: https://huggingface.co/multimolecule/esm2-35m
