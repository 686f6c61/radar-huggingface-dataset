# galinilin/esm2-35M-onnx

## Resumen

ESM-2 35M en ONNX es una exportación del modelo de lenguaje de proteínas ESM-2 de Meta AI (Lin et al., *Science* 2023) al formato ONNX, preparada por el usuario galinilin para su ejecución con onnxruntime y onnxruntime-web. El modelo original, de 35 millones de parámetros y 12 capas, aprende representaciones de secuencias de aminoácidos mediante enmascaramiento de residuos, una tarea análoga al modelado de lenguaje enmascarado de BERT pero aplicada al alfabeto de 20 aminoácidos más tokens especiales.

La relevancia de esta ficha no está en el modelo base, ampliamente conocido en bioinformática estructural, sino en el empaquetado: el autor ofrece tres precisiones (fp32 de 128 MB, int8 de 33 MB e int4 de 21 MB) con métricas de paridad frente a PyTorch, lo que permite ejecutar inferencia de proteínas directamente en el navegador vía WebAssembly. Esto abre la puerta a herramientas interactivas de análisis de secuencias sin backend ni GPU.

El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el propio autor indica que la demo web para la que fue construido aún no está publicada. Se trata, por tanto, de un artefacto técnico de nicho orientado a experimentación con cuantización de modelos biológicos en el edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like) con atención multi-cabeza, 12 capas |
| Parametros totales | 35 millones (aproximado, según nomenclatura ESM-2 35M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (ESM-2 soporta hasta 1024 residuos en el modelo base) |
| Tipos de cuantizacion | fp32, int8 dinámico (MatMulInteger), int4 weight-only simétrico en bloques de 32 (MatMulNBits) |
| Idiomas soportados | no aplica (modelo de secuencias de proteínas, vocabulario de 33 tokens) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp32.onnx, int8.onnx, int4.onnx) |

## Arquitectura y entrenamiento

El modelo base es ESM-2 (Evolutionary Scale Modeling 2), un transformer encoder de tipo BERT entrenado con modelado de lenguaje enmascarado sobre secuencias de proteínas del repositorio UniRef. La variante de 35M corresponde a 12 capas con dimensión oculta de 480 y 20 cabezas de atención, según se deduce de las formas de salida declaradas en la model card: `hidden_states` con forma (13, L+2, 480) —13 estados incluyendo el embedding inicial— y `attentions` con forma (12, 20, L+2, L+2).

La exportación a ONNX mantiene tres salidas: `logits` para predicción de residuos enmascarados, `hidden_states` para extracción de embeddings y `attentions` para visualización de mapas de atención, además de una salida `contacts` que produce un mapa de contacto residuo-residuo de forma (L, L). La cabeza de contactos se mantiene siempre en fp32 en los tres ficheros, lo que explica que la cuantización afecte más a esta salida que a las predicciones de tokens. El autor no documenta el proceso de exportación ni la herramienta utilizada (probablemente `optimum` o `torch.onnx.export`), ni si hubo calibración para la cuantización int8 más allá de la dinámica estándar.

## Capacidades

- Extracción de embeddings de proteínas por residuo y por secuencia completa (representaciones contextuales de 480 dimensiones).
- Predicción de residuos enmascarados: dado un token de máscara en la secuencia, devuelve una distribución sobre los 33 tokens del vocabulario ESM-2.
- Generación de mapas de atención por capa y cabeza (12 × 20 matrices de L+2 × L+2), útiles para interpretabilidad.
- Predicción de mapas de contacto residuo-residuo a partir de las representaciones internas.
- Ejecución en navegador mediante onnxruntime-web (WebAssembly), sin necesidad de backend.
- Conmutación en caliente entre precisiones fp32, int8 e int4 en la misma sesión de inferencia.
- No soporta tool calling, agentes, generación autoregresiva, visión, audio ni capacidades multilingües: es un encoder de proteínas, no un modelo generativo de texto.

## Casos de uso

- Análisis interactivo de proteínas en el navegador: una herramienta web puede cargar el fichero int8 (33 MB) y calcular embeddings y mapas de atención de una secuencia de hasta unos cientos de residuos sin enviar datos a un servidor, lo que es relevante para secuencias propietarias o sensibles.
- Educación y divulgación en bioinformática: la demo del autor dibuja mapas de atención y predicciones de residuos enmascarados, lo que permite explicar visualmente cómo un transformer procesa secuencias biológicas con conmutación de precisión en vivo.
- Detección de residuos conservados o funcionalmente críticos: enmascarando posiciones individuales y observando la distribución de `logits`, se pueden identificar posiciones donde el modelo tiene alta confianza, como aproximación rápida a estudios de mutagénesis in silico.
- Predicción de contactos para plegamiento aproximado: la salida `contacts` permite generar un mapa de contactos que puede alimentar herramientas de predicción de estructura o servir como filtro previo antes de métodos más costosos como AlphaFold.
- Preprocesado ligero en pipelines de ML: los embeddings de 480 dimensiones pueden usarse como features congeladas para tareas downstream (predicción de estabilidad, solubilidad, temperatura de fusión), tal como el autor valida en el experimento con FLIP Meltome.
- Prototipado rápido de aplicaciones biotech en el edge: al caber en 21 MB en int4, el modelo puede desplegarse en dispositivos con recursos limitados o en entornos de navegador para demos de producto sin infraestructura GPU.
- Filtrado de secuencias en bases de datos: calcular embeddings de muchas secuencias cortas para agrupar o detectar duplicados aproximados en un navegador o en un servicio sin GPU.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, etc., que no aplican a este dominio), pero sí métricas de paridad frente a PyTorch sobre tres proteínas (ubiquitina, 76 residuos; lisozima, 129; mioglobina, 154):

| Precision | Similitud coseno de hidden states | Acuerdo top-1 de token | Contactos L/5 compartidos con fp32 |
|---|---|---|---|
| fp32 | 1.000 / 1.000 / 1.000 | 100% | 100% |
| int8 | 0.998 / 0.997 / 0.999 | 99–100% | 88–93% |
| int4 | 0.989 / 0.983 / 0.992 | 98–100% | 60–93% |

Adicionalmente, el autor reporta un experimento downstream con embeddings congelados sobre FLIP Meltome (predicción de temperatura de fusión) usando cuantización simulada en PyTorch, no los ficheros ONNX: 8 bits no supone coste apreciable y 4 bits pierde como máximo 0,01 de correlación de Spearman en el rango ESM-2 8M–150M. No se proporcionan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el fichero fp32 ocupa 128 MB en disco; en memoria, la sesión ONNX más los tensores intermedios para una secuencia de 500 residuos requiere del orden de varios cientos de MB. int8 (33 MB) e int4 (21 MB) reducen el peso pero los estados intermedios siguen en fp32.
- GPU: no requiere GPU. Puede ejecutarse en CPU sin problema dado el tamaño del modelo.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU de portátil; la variante int4 está pensada para WebAssembly en navegador.
- Opciones de despliegue: onnxruntime (Python, C++, C#), onnxruntime-web (WASM), onnxruntime-genai no aplica; también puede cargarse con herramientas que acepten ONNX como Netron para inspección.
- Latencia y throughput: no disponibles en la información proporcionada. Para un modelo de 35M en CPU, se espera inferencia en decenas o pocos cientos de milisegundos por secuencia corta, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| galinilin/esm2-35M-onnx | 35M | no disponible | ONNX (fp32/int8/int4) | MIT | Hugging Face, 0 descargas |
| facebook/esm2_t12_35M_UR50D | 35M | 1024 residuos (modelo base) | PyTorch (safetensors/bin) | MIT | Hugging Face, ampliamente usado |
| facebook/esm2_t30_150M_UR50D | 150M | 1024 residuos | PyTorch | MIT | Hugging Face |
| biohub/esm2_t12_35M_UR50D | 35M | 1024 residuos | PyTorch | MIT | Hugging Face (referenciado como base en los tags) |

La comparativa relevante es contra el modelo original en PyTorch: misma arquitectura y licencia, pero el ONNX añade portabilidad a navegador y cuantización empaquetada a costa de una pérdida medible en el mapa de contactos con int4. Frente a ESM-2 150M, el 35M es más rápido y ligero pero con menor calidad de representación, algo relevante en tareas downstream sensibles.

## Limitaciones y advertencias

- La cuantización int4 degrada notablemente el mapa de contactos: solo comparte entre el 60% y el 93% de los contactos L/5 más fuertes con fp32, según la proteína. Para aplicaciones que dependan de la estructura, usar fp32 o int8.
- El modelo es un encoder de proteínas, no un modelo de lenguaje natural: no genera texto, no responde preguntas y no soporta instrucciones.
- La ventana de contexto del modelo base es de 1024 residuos; secuencias más largas requieren truncamiento o segmentación, y la información proporcionada no detalla el comportamiento en el límite.
- El repositorio tiene 0 descargas y 1 like, y la demo web para la que fue construido no está publicada: es un artefacto sin validación comunitaria amplia.
- El autor no documenta el pipeline de exportación ni la calibración de la cuantización, lo que dificulta reproducir o auditar los ficheros.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base (también MIT según la model card) y las condiciones de los datos de entrenamiento originales de ESM-2.
- No hay información sobre sesgos: en proteínas, el sesgo relevante es la sobrerrepresentación de familias proteicas en UniRef, que puede infrarepresentar proteínas raras o de organismos poco secuenciados.
- Riesgo de alucinación en el sentido de predicciones de alta confianza incorrectas en residuos enmascarados, especialmente en posiciones poco conservadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/galinilin/esm2-35M-onnx
- Modelo base en Hugging Face: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Modelo base referenciado en los tags: https://huggingface.co/biohub/esm2_t12_35M_UR50D
- Paper ESM-2 (Lin et al., Science 2023): no disponible en la información proporcionada
- Repositorio oficial ESM de Meta: no disponible en la información proporcionada
- Documentación de onnxruntime-web: no disponible en la información proporcionada
