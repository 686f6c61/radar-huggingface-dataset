# mradermacher/ProtScribe-CoT-GGUF

## Resumen

ProtScribe-CoT-GGUF es la distribucion en formato GGUF del modelo ProtScribe-CoT, un modelo de lenguaje especializado en proteinas desarrollado originalmente por el usuario Hanlard y convertido a cuantizaciones GGUF por mradermacher. Con 456 millones de parametros, se situa en la categoria de modelos pequenos (small language models) orientados a una tarea vertical concreta: el razonamiento encadenado (chain-of-thought) sobre secuencias de proteinas, presumiblemente para tareas de anotacion funcional, generacion de descripciones o razonamiento biologico estructurado.

La relevancia de esta publicacion es fundamentalmente practica: al ofrecer cuantizaciones estaticas en multiples niveles (desde Q2_K hasta Q8_0, pasando por IQ4_XS y f16), el modelo puede desplegarse en hardware modesto, incluyendo GPUs de consumo, algo poco habitual en modelos de dominio cientifico. El repositorio ocupa 1,5 GB e incluye 13 variantes de cuantizacion.

No obstante, la informacion publica es muy limitada: no se especifican licencia, idiomas, pipeline ni detalles de entrenamiento, y el modelo no registra descargas ni interacciones en el momento de la consulta. Esta ficha se limita a los datos verificables disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del formato safetensors y del pipeline de conversion hf); detalles no disponibles |
| Parametros totales | 456.010.480 (aproximadamente 456 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por el numero de parametros (456 M) y el formato de publicacion, se trata de un transformer denso de escala pequena, compatible con el pipeline de conversion de Hugging Face a GGUF (convert_type: hf). El nombre "ProtScribe-CoT" sugiere un entrenamiento orientado a razonamiento encadenado sobre proteinas, probablemente con datos de anotacion funcional y secuencias proteicas, pero no se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta publicacion es la propia cadena de cuantizacion: el autor aplica quantize_version 2 con cuantizacion de tensores de salida (output_tensor_quantised: 1), lo que permite preservar mejor la calidad en los niveles bajos de bits. Se ofrecen 13 variantes, incluyendo IQ4_XS (cuantizacion i-quant de 4 bits con mezcla de escalas), lo que facilita el despliegue en CPU y GPU de gama baja.

## Capacidades

- Generacion de texto y razonamiento encadenado (chain-of-thought) sobre contenido biologico, presumiblemente proteinas.
- Anotacion y descripcion de secuencias proteicas (deducido del nombre del modelo; no confirmado en la model card).
- Razonamiento multi-paso mediante etiquetas think (segun la convencion CoT del nombre, no verificado en la documentacion).
- Soporte de tool calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Anotacion funcional de proteinas: el modelo puede generar descripciones textuales de secuencias proteicas y su posible funcion, util en pipelines de curacion de bases de datos biologicas donde se requiere un primer filtro automatico antes de la revision experta.
- Razonamiento biologico asistido: gracias a su entrenamiento CoT, puede emplearse para generar cadenas de razonamiento que expliquen inferencias sobre estructura-funcion, como borrador para investigadores.
- Despliegue en entornos con recursos limitados: con cuantizaciones Q4_K_M o IQ4_XS, cabe en GPUs de consumo (8-12 GB) o incluso en CPU, lo que permite ejecutar el modelo en estaciones de trabajo de laboratorio sin infraestructura dedicada.
- Prototipado rapido en bioinformatica: integrable via llama.cpp u Ollama para experimentar con generacion de texto sobre proteinas antes de escalar a modelos mayores.
- Educacion y divulgacion: generacion de explicaciones simplificadas sobre secuencias proteicas para materiales docentes, siempre con supervision experta.
- Preprocesamiento en pipelines de datos: clasificacion o resumen de registros proteicos en lotes, aprovechando el bajo coste de inferencia de un modelo de 456 M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB en f16 (456 M parametros x 2 bytes), unos 0,5 GB en Q4_K_M, unos 0,3 GB en Q2_K.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI son compatibles con GGUF pero poco eficientes a esta escala.
- Latencia y throughput: no disponibles; por el tamano, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ProtScribe-CoT-GGUF | 456 M | no disponible | no disponible | GGUF en HF |
| Modelos especializados en proteinas (p. ej. ProtGPT2, ESM) | variable (35 M - 15 B) | variable | variable | HF / repositorios academicos |
| Small language models generalistas (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 0,3-0,5 B | 4k-32k | Apache 2.0 / MIT | HF, GGUF |

No se dispone de datos de rendimiento comparativo para ProtScribe-CoT; la comparacion se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; contactar con el autor antes de desplegar en produccion.
- Modelo de 456 M parametros: capacidad de razonamiento limitada frente a modelos mayores; riesgo elevado de alucinacion en tareas biologicas complejas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas de proteinas.
- Idiomas no declarados: se desconoce si soporta castellano u otros idiomas distintos del ingles.
- Contexto desconocido: no se puede planificar el uso con secuencias largas sin verificar la ventana real.
- Repositorio sin descargas ni likes: ecosistema de validacion practicamente nulo; usar con cautela en produccion.
- Contenido cientifico: cualquier salida sobre proteinas debe ser revisada por un experto; no apta para decisiones clinicas o experimentales sin validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProtScribe-CoT-GGUF
- Modelo base: https://huggingface.co/Hanlard/ProtScribe-CoT
