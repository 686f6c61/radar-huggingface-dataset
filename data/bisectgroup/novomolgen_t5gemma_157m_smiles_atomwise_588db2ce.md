# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_588db2ce

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado por bisectgroup, construido sobre la arquitectura t5gemma (un encoder-decoder de la familia T5Gemma de Google) y especializado en generación de moléculas representadas como cadenas SMILES. Con 156 millones de parámetros, está diseñado para tareas de diseño molecular y química generativa, un nicho donde los modelos de propósito general rinden peor por la sintaxis estricta de SMILES y la necesidad de respetar reglas de validez química.

El checkpoint concreto es la variante `157m_smiles_atomwise_588db2ce`, entrenada bajo parametrización muP (maximal-update parameterization) con ancho base `d_base = 384`. Esta decisión de entrenamiento es relevante porque obliga a aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / d_model = 0.5` para `d_model = 768`) durante la inferencia; ignorarlo altera la temperatura efectiva del muestreo y degrada la calidad de las moléculas generadas.

Su relevancia radica en que ofrece un modelo pequeño (156 M de parámetros), con licencia Apache 2.0 y pesos en safetensors, lo que facilita su despliegue en hardware modesto y su integración en pipelines de descubrimiento de fármacos o materiales, siempre que se respete el procedimiento de carga específico del ecosistema NovoMolGen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parámetros totales | 156.052.992 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrada/salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma text-to-text de T5. El checkpoint pertenece a la serie NovoMolGen y se ha entrenado con parametrización muP (maximal-update parameterization) usando un ancho base de 384. Bajo muP, la escala de los logits debe ajustarse según el ancho real del modelo: para este checkpoint con `d_model = 768`, el multiplicador es `384 / 768 = 0.5`. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits sería incorrecta.

La variante `smiles_atomwise` sugiere un entrenamiento orientado a la generación de SMILES a nivel de átomo (tokenización atomwise), aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de moléculas en formato SMILES mediante pipeline text2text-generation.
- Modelado de lenguaje químico especializado (pretrained checkpoint NovoMolGen).
- Compatible con la librería `transformers` y con endpoints compatibles.
- Carga mediante la utilidad `load_novomolgen`, que instala automáticamente el hook de escalado muP en la lectura de logits.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (la salida es SMILES, no lenguaje natural).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de candidatos moleculares en descubrimiento de fármacos: el modelo produce cadenas SMILES válidas que pueden filtrarse posteriormente con RDKit para propiedades fisicoquímicas (logP, TPSA, reglas de Lipinski), acelerando la exploración del espacio químico.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas que amplíen datasets de entrenamiento de modelos QSAR o de predicción de actividad.
- Diseño de librerías combinatorias: muestrear múltiples SMILES condicionados a un prefijo o plantilla para construir librerías virtuales que después se criban con docking molecular.
- Prototipado en entornos con recursos limitados: al tener 156 M de parámetros, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 4090) para experimentos exploratorios de química generativa sin infraestructura de gran escala.
- Integración en pipelines de optimización molecular: usar el modelo como generador dentro de bucles de optimización (por ejemplo, algoritmos genéticos o Bayesian optimization) donde se propongan nuevas estructuras y se evalúen con un oráculo.
- Investigación en parametrización muP: el checkpoint sirve como caso de estudio reproducible para validar técnicas de escalado de logits en modelos encoder-decoder aplicados a dominios científicos.
- Generación de SMILES a nivel de átomo para estudios de tokenización: útil para comparar estrategias atomwise frente a tokenizaciones basadas en subestructuras en tareas de generación molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo de 156 M de parámetros en fp32 ocupa aproximadamente 0,6 GB de pesos; en fp16/bf16, alrededor de 0,3 GB; en cuantización de 8 bits, en torno a 0,15 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es viable en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabida en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libres, aunque no hay confirmación oficial.
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` desde el repositorio `src.utils.runtime`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 157m (este) | 156 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generación molecular (por ejemplo, modelos SMILES basados en GPT o T5) | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han incluido cifras de rendimiento ni de contexto de terceros para evitar datos no verificados.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador `logit_mult = 384 / d_model = 0.5` produce logits con temperatura efectiva incorrecta y degrada la calidad de la generación. Es imprescindible cargar con `load_novomolgen`.
- **Validez química no garantizada**: la model card no documenta tasas de validez de SMILES generados; en producción conviene validar cada salida con herramientas como RDKit.
- **Sesgos conocidos**: no disponibles.
- **Riesgo de alucinación**: no evaluado en la información proporcionada; en modelos de lenguaje químico, el riesgo se manifiesta como SMILES sintácticamente inválidos o estructuras químicamente inestables.
- **Limitaciones de contexto e idioma**: no disponibles; el modelo no está orientado a lenguaje natural multilingüe.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- **Caveat de producción**: la carga depende de utilidades del repositorio `src.utils.runtime`, no empaquetadas en la librería `transformers` estándar; esto añade una dependencia externa al pipeline de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_588db2ce
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
