# brineylab/150M_quarter_checkpoint-165000

## Resumen

El modelo `brineylab/150M_quarter_checkpoint-165000` es un modelo de lenguaje de proteinas basado en la arquitectura ESM-2, desarrollado por el laboratorio brineylab (Briney Lab) en el contexto de un estudio sobre leyes de escalado de modelos de lenguaje de anticuerpos (AbLMs, *Antibody Language Models*). Concretamente, forma parte de una familia de 15 modelos entrenados en cinco tamanos (de 8M a 650M parametros) y tres escalas de datos emparejados de secuencias de anticuerpos, con el objetivo de determinar como escalan estos modelos y donde aparecen los rendimientos decrecientes.

Este checkpoint concreto tiene 148,3 millones de parametros (etiquetado como "150M" en la model card), 30 capas transformer, dimension oculta de 640 y 20 cabezas de atencion. Se entreno sobre el subconjunto "quarter" del dataset, compuesto por 412.182 secuencias de anticuerpos emparejadas de forma nativa (cadena pesada y cadena ligera), y corresponde al paso de entrenamiento 165.000. La tarea principal es *fill-mask* (masked language modeling) sobre secuencias de aminoacidos.

Su relevancia actual radica en que el estudio del que forma parte (publicado como preprint en bioRxiv) aborda de forma sistematica la cuestion de como balancear el tamano del modelo con la disponibilidad de datos biologicos, un problema central para la comunidad de modelos de proteinas. El modelo es de licencia MIT y esta disponible publicamente tanto en Hugging Face como en Zenodo junto con los datasets de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer encoder, masked language modeling) |
| Parametros totales | 148.346.714 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 320 tokens (padding/truncado usado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de aminoacidos, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2 (Meta AI), un transformer encoder entrenado con objetivo de masked language modeling. En este caso, la entrada es una secuencia de aminoacidos de anticuerpo con la cadena pesada y la cadena ligera separadas por dos tokens `<cls>`, y el modelo aprende a predecir posiciones enmascaradas. La configuracion especifica es de 30 capas, dimension oculta 640 y 20 cabezas de atencion, con 148M de parametros.

El entrenamiento se realizo sobre el subconjunto "quarter" del dataset del estudio, con 412.182 secuencias emparejadas nativamente (heavy + light chain). El estudio completo entrena 15 modelos cruzando cinco tamanos (8M-650M) con tres escalas de datos (~1,6M secuencias en total). Este checkpoint corresponde al paso 165.000. No se especifica en la informacion disponible si hubo fases de RLHF, DPO u otras tecnicas de alineacion (en modelos de proteinas no es habitual). La innovacion principal del trabajo no es arquitectonica sino metodologica: caracterizar las leyes de escalado para AbLMs y mostrar que escalar el modelo sin datos suficientes produce rendimientos decrecientes.

## Capacidades

- Prediccion de tokens enmascarados (*fill-mask*) sobre secuencias de aminoacidos de anticuerpos.
- Modelado de secuencias emparejadas heavy-chain / light-chain de forma nativa.
- Generacion de representaciones (embeddings) de secuencias de anticuerpos utiles para tareas posteriores.
- *Fine-tuning* para clasificacion de secuencias (por ejemplo, especificidad o clasificacion de pares) mediante `EsmForSequenceClassification`.
- Capacidad de congelar el modelo base y entrenar solo la cabeza de clasificacion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- No tiene capacidades multilingues en el sentido de lenguaje natural; opera sobre el alfabeto de aminoacidos.
- No dispone de modo *thinking*, vision ni audio.

## Casos de uso

- Anotacion de repertorios de anticuerpos: usar el modelo en modo *fill-mask* para imputar o puntuar residuos enmascarados en secuencias de anticuerpos y detectar posiciones anomalas o de alta probabilidad, util en el analisis de repertorios inmunes.
- Clasificacion de especificidad de anticuerpos: hacer *fine-tuning* con `EsmForSequenceClassification` con la base congelada para predecir si un anticuerpo es especifico frente a un antigeno, siguiendo el protocolo del paper.
- Clasificacion de pares heavy/light: aprovechar el formato de entrada con separador `<cls><cls>` para tareas que requieren modelar conjuntamente ambas cadenas (emparejamiento correcto, compatibilidad de pares).
- Filtrado en pipelines de descubrimiento terapeutico: puntuar secuencias candidatas generadas por otros metodos y priorizar las de mayor verosimilitud bajo el modelo antes de sintesis o ensayos.
- Extraccion de embeddings para modelos downstream: usar las representaciones internas como features en clasificadores ligeros (regresion, clustering de repertorios, busqueda de similitud).
- Estudio de leyes de escalado y ablaciones: al ser parte de una familia controlada de 15 modelos, sirve como punto de comparacion para investigar el efecto del tamano y de los datos en tareas de proteinas.
- Prototipado rapido en investigacion: con 148M de parametros y pesos safetensors, se puede cargar en una sola GPU de consumo para experimentos exploratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv y a la Tabla S1 del paper para los detalles de entrenamiento, pero no incluye cifras de rendimiento en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos (148M x 4 bytes), mas activaciones; en la practica cabe holgadamente en cualquier GPU moderna.
- En fp16/bf16: alrededor de 0,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. En CPU tambien es viable para inferencia puntual.
- Cabe en GPU de consumo sin dificultad (RTX 2060 en adelante, e incluso GPUs integradas para lotes pequenos).
- Opciones de despliegue: transformers (libreria nativa), y potencialmente exportacion a ONNX; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLMs de texto, no a ESM).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en milisegundos por secuencia en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/150M_quarter_checkpoint-165000 | 148M | 320 tokens | fill-mask (anticuerpos) | MIT | Hugging Face, Zenodo |
| ESM-2 150M (Meta) | ~150M | 1024 tokens | fill-mask (proteinas generales) | MIT | Hugging Face |
| Otros AbLMs de la misma familia (8M-650M) | 8M-650M | 320 tokens | fill-mask (anticuerpos) | MIT | Hugging Face (coleccion AbLMs Scaling Laws) |

La comparacion cuantitativa de rendimiento frente a ESM-2 original u otros AbLMs no esta disponible en la informacion proporcionada; el paper referencia la Tabla S1 para detalles, pero no se incluyen cifras en esta ficha.

## Limitaciones y advertencias

- Modelo especializado en secuencias de anticuerpos; no es un LLM de texto y no debe usarse para tareas de lenguaje natural.
- Entrenado exclusivamente sobre secuencias emparejadas heavy/light; puede degradarse en secuencias no emparejadas o de otras familias de proteinas.
- Ventana de contexto limitada a 320 tokens (padding/truncado en entrenamiento); secuencias mas largas se truncan.
- Riesgo de sesgo hacia la distribucion del dataset "quarter" (412.182 secuencias), que puede no representar toda la diversidad de repertorios de anticuerpos.
- Posible sobreajuste a patrones del dataset de entrenamiento; validar siempre en datos externos antes de uso en produccion.
- No se documentan evaluaciones de calibracion ni de robustez frente a mutaciones.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del dataset original en Zenodo para usos derivados.
- No hay garantia de que el checkpoint del paso 165.000 sea el optimo para todas las tareas; el paper sugiere seleccionar segun la tarea.
- No se dispone de informacion sobre sesgos especificos ni sobre tasas de alucinacion (concepto no aplicable en el mismo sentido que en LLMs, pero si en terminos de predicciones de baja confianza).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/150M_quarter_checkpoint-165000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper ESM-2 (referencia arquitectonica): https://www.science.org/doi/10.1126/science.ade2574
