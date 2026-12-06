# brineylab/35M_half_checkpoint-430000

## Resumen

El modelo `brineylab/35M_half_checkpoint-430000` es un modelo de lenguaje de proteinas (protein language model) basado en la arquitectura ESM-2, desarrollado por el laboratorio Briney Lab y especializado en secuencias de anticuerpos. Forma parte de un estudio sobre leyes de escalado (scaling laws) de modelos de lenguaje de anticuerpos (AbLMs), en el que se entrenaron 15 variantes de cinco tamanos distintos (8M a 650M parametros) sobre tres escalas de datos emparejados de secuencias de anticuerpos. Esta variante concreta tiene 33,6 millones de parametros y fue entrenada sobre el conjunto de datos "half" (824.363 secuencias pareadas de cadena pesada y ligera).

El modelo resuelve la tarea de fill-mask (masked language modeling) sobre secuencias de aminoacidos, y su objetivo principal es servir como base para el analisis del repertorio immune y el descubrimiento terapeutico de anticuerpos. Al estar entrenado sobre secuencias nativamente pareadas de cadena pesada y ligera, captura dependencias inter-cadena que los modelos ESM-2 genericos no modelan explicitamente.

Es relevante ahora porque acompana a un preprint en bioRxiv sobre como escalar modelos de anticuerpos de forma eficiente, y porque pone a disposicion de la comunidad checkpoints intermedios y finales junto con los datasets y el codigo, algo poco habitual en este nicho. La licencia MIT facilita su reutilizacion comercial y academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ESM-2 (masked language model) |
| Parametros totales | 33.656.098 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de entrenamiento; padding/truncado a 320) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de aminoacidos) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

Detalles adicionales: 12 capas transformer, hidden size 480, 20 cabezas de atencion. Checkpoint del paso de entrenamiento 430.000. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2, un transformer encoder entrenado con objetivo de masked language modeling sobre secuencias de proteinas. En este caso, la entrada no es una unica secuencia, sino un par de secuencias de anticuerpo: la cadena pesada, dos tokens `<cls>` como separador y la cadena ligera. Durante el entrenamiento las entradas se rellenaron o truncaron a 320 tokens. El tokenizador es el ESM-2 estandar (`EsmTokenizer`).

El entrenamiento se realizo sobre el conjunto de datos "half" con 824.363 secuencias pareadas de anticuerpos, dentro de un estudio que compara cinco tamanos de modelo (8M a 650M) y tres escalas de datos (aproximadamente 1,6 millones de secuencias en total). El estudio concluye que el escalado efectivo de AbLMs requiere equilibrar el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes. No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento (no aplica habitualmente en modelos de proteinas). El checkpoint publicado corresponde al paso 430.000, tal como se recoge en la Tabla S1 del preprint.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre secuencias de aminoacidos de anticuerpos.
- Representacion conjunta de cadenas pesada y ligera mediante el separador de dos tokens `<cls>`, capturando interacciones inter-cadena.
- Generacion de embeddings de secuencia utilizables para tareas downstream (clasificacion, prediccion de propiedades).
- Fine-tuning para clasificacion de secuencias mediante `EsmForSequenceClassification`, incluyendo tareas de especificidad y clasificacion de pares descritas en el paper.
- Capacidad de congelar el modelo base (`base_model.parameters().requires_grad = False`) para fine-tuning eficiente de la cabeza de clasificacion.
- No soporta tool calling, function calling, agentes, vision, audio ni modos de razonamiento explicito; es un modelo especializado en proteinas.
- No es multilingue en el sentido convencional: opera sobre el alfabeto de aminoacidos.

## Casos de uso

- Prediccion de residuos enmascarados en secuencias de anticuerpos: dado un par pesada-ligera con posiciones ocultas, el modelo rellena los aminoacidos mas probables, util para completar secuencias parciales o disenar variantes.
- Clasificacion de especificidad de anticuerpos: fine-tuning con `EsmForSequenceClassification` para predecir si un anticuerpo se une a un antigeno concreto, aprovechando las representaciones preentrenadas sobre secuencias pareadas.
- Clasificacion de pares pesada-ligera: el modelo fue entrenado explicitamente con ambos dominios, por lo que es adecuado para tareas que requieren evaluar la compatibilidad o coherencia del par.
- Analisis de repertorios inmunes: generar embeddings de secuencias de repertorio para clustering, busqueda de similitud o deteccion de anticuerpos con propiedades funcionales similares.
- Filtrado previo en pipelines de descubrimiento de anticuerpos: usar el modelo como extractor de caracteristicas barato (33M parametros, 0,1 GB) para priorizar candidatos antes de ensayos experimentales costosos.
- Base para estudios de scaling laws: al ser uno de los 15 checkpoints de la coleccion, permite reproducir y extender los experimentos del preprint comparando tamanos y escalas de datos.
- Fine-tuning con recursos limitados: su reducido tamano permite entrenar cabezas de clasificacion en una unica GPU de consumo, congelando el encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El preprint referenciado (bioRxiv) contiene los resultados del estudio de scaling laws, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (33,6M parametros, ~135 MB en fp32); en fp16 aproximadamente 70 MB.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1650 o superior; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos con poca memoria.
- Opciones de despliegue: transformers (libreria nativa), con posibilidad de exportacion a ONNX; no se documentan integraciones especificas con vLLM, llama.cpp o Ollama (no disponibles en la informacion).
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera inferencia en milisegundos por secuencia en GPU y decenas de milisegundos en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/35M_half_checkpoint-430000 | 33,6M | 320 tokens | Fill-mask en anticuerpos pareados | MIT | Hugging Face |
| ESM-2 (8M) | ~8M | ~1024 tokens | Fill-mask en proteinas genericas | MIT | Hugging Face (facebook/esm2_t6_8M_UR50D) |
| ESM-2 (650M) | ~650M | ~1024 tokens | Fill-mask en proteinas genericas | MIT | Hugging Face (facebook/esm2_t33_650M_UR50D) |
| AbLMs 650M (misma coleccion) | ~650M | 320 tokens | Fill-mask en anticuerpos pareados | MIT | Hugging Face (coleccion AbLMs Scaling Laws) |

La diferencia clave frente a ESM-2 generico es el entrenamiento sobre secuencias pareadas de anticuerpos con separador `<cls><cls>`, lo que modela explicitamente la interaccion pesada-ligera. Frente a las variantes mayores de la misma coleccion, este checkpoint ofrece un coste computacional mucho menor a cambio de menor capacidad representacional.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en secuencias de anticuerpos; no es util para texto natural, codigo ni otras modalidades.
- Ventana de contexto limitada a 320 tokens, suficiente para muchos anticuerpos pero insuficiente para cadenas muy largas o constructos multimodulares.
- Al ser un modelo de 35M parametros, su capacidad representacional es inferior a la de las variantes de 650M de la misma coleccion; puede tener rendimiento inferior en tareas downstream complejas.
- Riesgo de sobreajuste a la distribucion del dataset de entrenamiento (824.363 secuencias pareadas); el rendimiento fuera de esa distribucion (anticuerpos no humanos, disenos sinteticos atipicos) no esta caracterizado en la informacion disponible.
- No se documentan sesgos especificos, pero al entrenarse sobre repertorios biologicos puede heredar sesgos de composicion del dataset.
- Riesgo de alucinacion en el sentido de generar secuencias plausibles pero no funcionales; las predicciones deben validarse experimentalmente.
- Licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de los datasets originales alojados en Zenodo si redistribuye datos derivados.
- No se especifican limitaciones de idioma porque el modelo no opera sobre lenguaje natural.
- El checkpoint corresponde al paso 430.000; no se indica si es el checkpoint final ni su rendimiento relativo frente a otros pasos de la misma ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/35M_half_checkpoint-430000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Paper ESM-2 (Science): https://www.science.org/doi/10.1126/science.ade2574
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
