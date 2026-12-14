# Boehringer-Ingelheim/seismiq_pretrained

## Resumen

SEISMiQ es un modelo generativo desarrollado por Boehringer Ingelheim para la elucidación estructural *de novo* de moléculas pequeñas a partir de datos de espectrometría de masas en tándem (MS/MS). A diferencia de los enfoques tradicionales que puntúan y ordenan candidatos de una base de datos preexistente, SEISMiQ genera directamente estructuras candidatas en forma de SMILES condicionadas por un espectro MS/MS y una fórmula molecular suma. El modelo se centra en la identificación de impurezas desconocidas formadas durante la síntesis de principios activos farmacéuticos.

Arquitectónicamente es un Transformer encoder-decoder autorregresivo de aproximadamente 493 millones de parámetros, con 16 capas en encoder y decoder, 16 cabezas de atención, dimensión oculta de 1.024 y dimensión feed-forward de 4.096. El encoder procesa representaciones numéricas de picos y pérdidas neutras, mientras que el decoder genera tokens SMILES recibiendo información de átomos restantes derivada de la fórmula molecular aportada. Opcionalmente admite un prefijo SMILES para condicionar la generación a una subestructura conocida.

El modelo se publicó en *Digital Discovery* en 2025 y se distribuye con licencia CC BY 4.0. Es una herramienta especializada de química analítica y descubrimiento de fármacos, no un modelo de propósito general: sus predicciones son hipótesis que requieren revisión química y analítica independiente. El repositorio de Hugging Face ocupa 5,9 GB e incluye código de inferencia y un checkpoint, pero no el harness de entrenamiento ni los datasets originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder autorregresivo |
| Parametros totales | Aproximadamente 493 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo cientifico, salida en SMILES) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Checkpoint PyTorch (weights/seismiq.ckpt); adaptador AutoModel de Transformers |

## Arquitectura y entrenamiento

SEISMiQ emplea una arquitectura Transformer encoder-decoder. El encoder recibe representaciones numéricas de los picos del espectro y de las pérdidas neutras; el decoder autoregresivo genera tokens SMILES y recibe información de los átomos restantes derivada de la fórmula molecular suma aportada como entrada. La configuración concreta es de 16 capas de encoder, 16 capas de decoder, 16 cabezas de atención, dimensión oculta de 1.024 y dimensión feed-forward de 4.096, con un vocabulario de checkpoint de 305 tokens de salida. La decodificación se realiza mediante búsqueda por haz (beam search).

El modelo está diseñado para transferencia de aprendizaje entre espectros simulados y experimentales, según se indica en las aplicaciones de investigación de la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio de Hugging Face incluye únicamente el código de inferencia y un checkpoint; el harness de entrenamiento basado en Lightning y los datasets no se distribuyen en el Hub, sino que se referencian en el release de Zenodo.

## Capacidades

- Generación de estructuras moleculares candidatas en formato SMILES a partir de un espectro MS/MS y una fórmula molecular suma.
- Condicionamiento opcional mediante prefijo SMILES para incorporar subestructuras conocidas (generación condicionada a fragmentos).
- Soporte de ajuste del desplazamiento de aducto (`adduct_shift`) para espectros con aductos distintos del valor por defecto.
- Cálculo de similitud de Tanimoto frente a una estructura de referencia (`true_smiles`) para evaluación.
- Puntuación de generación mediante perplejidad (no calibrada como probabilidad) y recuento de generaciones de la estructura canónica.
- Búsqueda por haz configurable (`--num-beams`) y control del número máximo de tokens generados.
- Robustez ante ruido en la posición de los picos (`--peak-mz-noise`).
- Capacidad de adaptación a dominios químicos relacionados mediante transferencia de aprendizaje.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso de propósito general.

## Casos de uso

- Identificación de impurezas farmacéuticas desconocidas: el modelo genera estructuras candidatas a partir del espectro MS/MS de una impureza y su fórmula molecular, sirviendo como punto de partida para la revisión por expertos en control de calidad.
- Elucidación estructural en metabolómica computacional: para compuestos desconocidos en muestras biológicas, SEISMiQ propone estructuras candidatas sin depender de una base de datos de referencia, lo que resulta útil cuando el metabolito no está catalogado.
- Generación condicionada a fragmentos conocidos: cuando se dispone de información parcial de la estructura (por ejemplo, un grupo funcional identificado), el prefijo SMILES permite restringir el espacio de búsqueda y refinar las propuestas.
- Investigación en aprendizaje espectro-a-estructura: el modelo sirve como base para estudiar la transferencia entre espectros simulados y experimentales en entornos académicos.
- Exploración de adaptación a dominios químicos relacionados: mediante fine-tuning sobre nuevos conjuntos de espectros, el modelo puede adaptarse a familias de compuestos específicas.
- Apoyo a la priorización en pipelines analíticos: las estructuras generadas, con su perplejidad y recuento de generación, permiten ordenar hipótesis antes de la confirmación experimental por síntesis o RMN.
- Docencia y formación en química analítica: como herramienta de demostración de generación molecular condicionada a datos espectrométricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index de la model card declara la entrada SEISMiQ con una lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 493 millones de parámetros en precisión de 32 bits, el checkpoint requeriría aproximadamente 2 GB solo para los pesos, más memoria para activaciones y búsqueda por haz; en 16 bits, alrededor de 1 GB para los pesos.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es compatible con GPU de consumo, aunque no se confirma en la documentación disponible.
- Cabe en GPU de consumo: probablemente sí por tamaño de parámetros, pero no confirmado en la información disponible.
- Opciones de despliegue: el repositorio proporciona un CLI (`predict.py`) y un adaptador `AutoModel` de Transformers, con dependencias fijadas mediante Poetry. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (elucidación estructural a partir de MS/MS) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Las predicciones son hipótesis, no identificaciones experimentales; requieren revisión química y analítica independiente.
- El modelo no está diseñado para secuenciación de proteínas o péptidos, biomoléculas grandes, asignación estereoquímica directa, predicción de actividad biológica o toxicidad, predicción de resultados de reacción ni determinación cuantitativa de impurezas.
- No es un sistema autónomo para decisiones reguladas de control de calidad o seguridad.
- El flujo de trabajo liberado se desarrolló principalmente para espectros en ionización positiva.
- El prefijo SMILES debe usar tokens disponibles en el vocabulario del checkpoint (305 tokens de salida).
- La perplejidad devuelta no es una probabilidad calibrada.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el modelo se distribuye sin garantías y sin los datasets de entrenamiento.
- No se dispone de información sobre sesgos, riesgo de alucinación química o limitaciones idiomáticas más allá de las indicadas.
- El repositorio de Hugging Face no incluye el harness de entrenamiento ni los datos, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Boehringer-Ingelheim/seismiq_pretrained
- Publicación (Digital Discovery, 2025): https://doi.org/10.1039/D5DD00115C
- Código de entrenamiento y fine-tuning: https://github.com/Boehringer-Ingelheim/seismiq
- Release en Zenodo (checkpoints, tokenizer, datos y resultados suplementarios): https://doi.org/10.5281/zenodo.15790300
