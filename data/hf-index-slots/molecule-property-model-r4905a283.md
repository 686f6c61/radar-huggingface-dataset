# hf-index-slots/molecule-property-model-r4905a283

## Resumen

Molecule property model es un regresor de propiedades moleculares basado en ChemBERTa, un modelo RoBERTa a nivel de caracter con tokenizador SMILES de 581 tokens. Lo publica el usuario hf-index-slots y deriva mediante fine-tuning de `Derify/ChemBERTa_augmented_pubchem_13m`, un modelo preentrenado con enmascaramiento de lenguaje (MLM) sobre aproximadamente 13 millones de SMILES de moléculas tipo fármaco. El modelo recibe una cadena SMILES y devuelve un único valor escalar que representa una propiedad de ensayo químico (assay).

El modelo tiene 43,96 millones de parámetros, una arquitectura de 6 capas con dimensión oculta 768 y una cabeza de regresión que mapea el token de inicio `<s>` a una salida numérica. Se ha entrenado sobre 9.004 pares molécula/ensayo. Su relevancia radica en que permite puntuar moléculas candidatas de forma rápida y local, sin necesidad de código remoto (`trust_remote_code` no es necesario), y su licencia MIT facilita su integración en pipelines de descubrimiento de fármacos y química computacional.

La información disponible no especifica qué propiedad química concreta predice el modelo ni las unidades de salida; el propio autor advierte de que el valor devuelto es una salida del modelo, no una medición experimental, y que su calidad de ordenación se degrada para esqueletos moleculares alejados de la serie de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer) a nivel de caracter, `RobertaForSequenceClassification`, `num_labels=1` |
| Parametros totales | 43.961.857 (~43,96 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | `model_max_length` = 128 tokens; todas las moléculas de entrenamiento tienen <= 78 caracteres |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (dominio químico: cadenas SMILES) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (sin código remoto, sin `auto_map`, sin archivos `.py`) |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa de 6 capas y 768 dimensiones ocultas con un tokenizador de caracteres específico para SMILES (581 tokens). Sobre la representación del token `<s>` se añade una cabeza de regresión con la secuencia dense(768, 768) -> tanh -> linear -> 1. El modelo base fue preentrenado mediante MLM sobre aproximadamente 13 millones de SMILES de moléculas tipo fármaco.

El fine-tuning se realizó sobre 9.004 pares molécula/ensayo de `hf-index-slots/fx-molecule-property-model`. La función de pérdida combina MSE sobre el ensayo estandarizado más 0,1 veces el MSE de 211 descriptores RDKit predichos desde la misma representación agrupada, como regularizador multi-tarea que fomenta características transferibles e independientes del esqueleto; la cabeza de descriptores se elimina en la exportación y solo se distribuye la cabeza de regresión. Se empleó AdamW con lr 2e-4 (cabeza) y 4e-5 (encoder), schedule coseno con 6 % de warmup, batch 64, 15 épocas, grad clip 1.0 y EMA de pesos con decay 0,995 para la exportación. La validación se hizo con moléculas cuyos esqueletos de Bemis-Murcko no estaban a menos de 0,4 de Tanimoto (Morgan r=2, 2048 bits) de ningún esqueleto de entrenamiento.

## Capacidades

- Regresión de una propiedad molecular a partir de una cadena SMILES: devuelve un único escalar con forma `(len(smiles), 1)`.
- Procesamiento por lotes de moléculas (`padding=True, truncation=True, max_length=128`).
- Entrada de hasta 128 tokens; en entrenamiento se cubrieron moléculas de hasta 78 caracteres.
- Uso sin código remoto: solo requiere `AutoTokenizer` y `AutoModelForSequenceClassification`.
- No dispone de cabeza de descriptores en la exportación (211 descriptores RDKit se usaron solo durante el entrenamiento).
- No dispone de capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de pensamiento (etiquetas think no mencionadas).

## Casos de uso

- Filtrado preliminar de librerías de compuestos: el modelo puntúa cada SMILES en escala local y permite ordenar miles de candidatos antes de pasar a ensayos experimentales o simulaciones más costosas, gracias a su bajo coste de inferencia (43,96 M de parámetros).
- Integración en pipelines de química computacional: al no necesitar `trust_remote_code` ni archivos `.py`, puede cargarse directamente en flujos de Transformers y ejecutarse en CPU o GPU sin dependencias adicionales.
- Enriquecimiento de bases de datos de SMILES: los lotes de hasta 128 tokens por molécula permiten anotar propiedades numéricas de forma vectorizada sobre conjuntos de datos de entrenamiento y validación.
- Selección de candidatos en optimización molecular iterativa: usarlo como función objetivo sustituta para ordenar mutaciones especulativas de un compuesto, siempre con la cautela de que la ordenación pierde calidad lejos de la serie de entrenamiento.
- Validación de modelos generativos de moléculas: puntuar las salidas de generadores de SMILES para descartar moleculas con puntuación atípica antes de su evaluación experimental.
- Reproducción de experimentos de regresión de propiedades: con licencia MIT y pesos `safetensors`, puede usarse como punto de partida o línea base en estudios comparativos de regresores de propiedades moleculares.
- Prototipos sanitarios internos: la licencia MIT no restringe el uso comercial, lo que permite desplegarlo en entornos privados de I+D sin obligaciones de atribución complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión FP32: aproximadamente 0,18 GB de pesos más los tensores de activación del tokenizador y de los lotes; en FP16 unas 0,09 GB de pesos.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes moderados; no requiere GPU de datacenter.
- Opciones de despliegue: Transformers (`AutoModelForSequenceClassification`) y, al exportarse en `safetensors`, resultaría compatible con convertidores a ONNX u otras herramientas, aunque la model card no documenta despliegues alternativos.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 0,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cabeza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molecule property model (este) | ~43,96 M | 128 tokens | Regresión (1 salida) + regularizador RDKit durante entrenamiento | MIT | Hugging Face |
| Derify/ChemBERTa_augmented_pubchem_13m | No disponible | No disponible | MLM (modelo base, sin regresión) | No disponible | Hugging Face |
| Modelos ChemBERTa de código abierto (Familia general) | No disponible | No disponible | Diversas | No disponible | Hugging Face |

La información proporcionada no incluye tablas comparativas de rendimiento frente a alternativas, por lo que no se pueden presentar comparaciones cuantitativas.

## Limitaciones y advertencias

- La salida numérica es una predicción del modelo, no una medición experimental; solo es comparable con salidas de este mismo modelo y no debe interpretarse como valor físico absoluto sin calibración.
- La calidad de ordenación se degrada para esqueletos moleculares alejados de la serie de entrenamiento (criterio de validación: scaffolds fuera de 0,4 de Tanimoto respecto a los de entrenamiento).
- No se especifica qué propiedad concreta se predice ni sus unidades; el uso en producción requiere verificar la relevancia del assay frente al caso de estudio.
- Longitud máxima de 128 tokens y moléculas de entrenamiento de hasta 78 caracteres: moléculas más grandes pueden truncarse y perder información.
- Solo hay una cabeza de regresión en el artefacto final; las 211 predicciones de descriptores RDKit empleadas como regularizador no están disponibles en inferencia.
- Riesgo de sesgo derivado de la distribución de datos de entrenamiento (9.004 pares molécula/ensayo de una fuente concreta, ChemBERTa preentrenado sobre ~13 M SMILES de PubChem), no representativa de todos los espacios químicos.
- No se documentan idiomas ni capacidades de texto natural: no está diseñado para tareas de lenguaje general.
- La licencia MIT permite uso comercial sin restricciones explícitas, pero no se documentan advertencias adicionales sobre responsabilidad en aplicaciones reguladas (por ejemplo, farmacéuticas).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/molecule-property-model-r4905a283
- Modelo base: https://huggingface.co/Derify/ChemBERTa_augmented_pubchem_13m
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-index-slots/fx-molecule-property-model (referenciado en la model card)
