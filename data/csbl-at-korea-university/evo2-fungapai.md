# CSBL-at-Korea-University/evo2-fungapAI

## Resumen

Evo2-fungapAI es un modelo publicado en Hugging Face por el grupo CSBL (Computational Systems Biology Lab) de la Korea University, distribuido bajo licencia Apache 2.0. Por el nombre del repositorio, se trata de una adaptacion o variante del modelo genomic Evo2 (desarrollado originalmente por el Arc Institute y NVIDIA) orientada al analisis de genomas de hongos, presumiblemente en el contexto del proyecto FungapAI. El modelo se publico el 14 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones.

La model card publicada es practicamente vacia: solo incluye la etiqueta de licencia, sin descripcion, sin especificaciones tecnicas, sin datos de entrenamiento ni resultados de evaluacion. Esto impide confirmar la arquitectura exacta, el numero de parametros, la longitud de contexto o los idiomas soportados. Cualquier dato de este tipo que aparezca en esta ficha debe tratarse como inferencia basada en el linaje Evo2 y no como informacion verificada del autor.

Por tanto, esta ficha se limita a documentar lo que se puede afirmar con certeza (autor, licencia, fecha, region) y a senalar explicitamente los campos no disponibles, advirtiendo de que el modelo no es apto para evaluacion seria hasta que el autor publique una model card completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, se presume variante de Evo2, basada en StripedHyena 2, sin confirmar por el autor) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (Evo2 base maneja ventanas de hasta 1M tokens de ADN, pero no se confirma en esta variante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No hay informacion publicada por el autor sobre la arquitectura, los datos de entrenamiento ni el procedimiento de ajuste. El identificador "evo2-fungapAI" sugiere una adaptacion del modelo genomico Evo2, que emplea una arquitectura hibrida de convoluciones y atencion lineal (StripedHyena 2) disenada para modelar secuencias de ADN largas, pero esta afirmacion no puede verificarse con la model card disponible.

Tampoco se documenta si el modelo fue entrenado desde cero, afinado sobre el checkpoint Evo2 original o destilado, ni que corpus de genomas fungicos se utilizo, ni si hubo etapas de ajuste supervisado o preferencias. La ausencia de esta informacion impide reproducir el entrenamiento o auditar la procedencia de los datos.

## Capacidades

- No hay capacidades documentadas por el autor.
- Por el linaje presumible (Evo2), cabria esperar modelado de secuencias genomicas, prediccion de efectos de variantes y generacion de secuencias de ADN, pero no hay evidencia publicada en este repositorio.
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso.
- No se confirma capacidad multilingue ni de lenguaje natural.
- No se documenta modo de razonamiento explicito ni ninguna capacidad especial adicional.

## Casos de uso

Dado que no hay model card ni evaluacion, los casos de uso son hipoteticos y deben validarse antes de cualquier adopcion:

- Anotacion de genomas fungicos: si el modelo conserva las capacidades de Evo2, podria emplearse para predecir regiones funcionales en ensamblados de hongos, aunque no hay evidencia publicada de ello.
- Prediccion de efectos de variantes: uso potencial en estudios de genetica de hongos filamentosos o levaduras, pendiente de validacion.
- Generacion de secuencias sinteticas: posible aplicacion en diseno de secuencias, sin datos que respalden la calidad de las generaciones.
- Clasificacion de secuencias genomicas: uso potencial como extractor de caracteristicas, condicionado a que el autor publique los pesos y la tokenizacion.
- Investigacion academica en bioinformatica: el modelo podria servir como punto de partida para experimentos en el laboratorio CSBL, pero no como componente de produccion.
- Integracion en pipelines de biologia computacional: solo recomendable tras una evaluacion independiente del checkpoint y de la estabilidad de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el numero de parametros.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se confirma formato GGUF, safetensors ni compatibilidad con vLLM, llama.cpp u Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Evo2-fungapAI | no disponible | no disponible | Apache 2.0 | Repositorio sin descargas ni documentacion |
| Evo2 (Arc Institute / NVIDIA) | 7B y 40B (variantes publicas) | hasta 1M tokens | Apache 2.0 en variantes abiertas | Pesos y model card publicos |
| Nucleotide Transformer (InstaDeep) | 50M a 2.5B | 1k a 12k tokens | licencia abierta con condiciones | Pesos publicos y benchmarks |
| DNABERT-2 | ~117M | ~10k tokens | Apache 2.0 | Pesos publicos y evaluacion |

La comparativa se ofrece solo como referencia de categoria; no hay datos de este modelo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card vacia: no hay descripcion, arquitectura, datos de entrenamiento ni evaluacion, lo que impide cualquier uso responsable.
- Riesgo de alucinacion y de salidas no verificadas: sin benchmarks no se puede estimar la fiabilidad de las predicciones genomicas.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se pueden evaluar sesgos de representacion de especies o linajes fungicos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion hace desaconsejable su adopcion en produccion sin auditoria previa.
- Cero descargas y cero likes: no hay senal de validacion por parte de la comunidad.
- Fecha de publicacion futura respecto a la mayoria de referencias: conviene confirmar que el repositorio es estable y no un artefacto de prueba.
- No apto como sustituto de herramientas bioinformaticas validadas (BLAST, HMMER, AlphaFold) sin evaluacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CSBL-at-Korea-University/evo2-fungapAI
- Modelo Evo2 original (referencia de linaje, no confirmado): https://huggingface.co/arcinstitute/evo2_7b
- Paper de Evo2 (referencia): https://www.biorxiv.org/content/10.1101/2025.02.18.638918v1
- Repositorio de Evo2 en GitHub (referencia): https://github.com/ArcInstitute/evo2
