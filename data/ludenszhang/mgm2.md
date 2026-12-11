# LudensZhang/MGM2

## Resumen

MGM2 (Microbial General Model 2) es un modelo fundacional multimodal orientado a la representación de comunidades microbianas, desarrollado por el grupo HUST-NingKang-Lab (con LudensZhang como autor del bundle en Hugging Face). No es un modelo de lenguaje: su objetivo es transformar tablas de abundancia de OTUs/ASVs y sus secuencias asociadas en representaciones vectoriales de comunidad que capturen estado y respuesta a intervenciones. Se distribuye como un paquete de cuatro encoders de escala creciente (Small, Medium, Large y XLarge) junto con bancos de embeddings de secuencia y taxonomía y un autoencoder disperso (SAE) de 4.096 características.

El modelo se preentrenó sobre un corpus de 1,82 millones de microbiomas y combina identidad de secuencia, abundancia cuantitativa y semántica de comunidad. La versión v2.0 entrena representaciones de comunidad mediante reconstrucción de abundancia condicionada por CLS y alineamiento semántico; el bundle publicado corresponde a la revisión v2.1.1, que solo estandariza comentarios y docstrings del código sin modificar pesos. Los encoders van desde 4,07 M hasta 32,84 M de parámetros, con dimensión oculta de 224 a 512.

Su relevancia actual reside en que ofrece una alternativa ligera y específica de dominio a los modelos genómicos generales (tipo NTv3) para tareas de ecología microbiana, con un agente de interpretación asociado y un atlas de características publicado. El repositorio ocupa 2,0 GB e incluye pesos en safetensors, configuración y recursos de embeddings.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo microformer (encoder de comunidad con CLS), cuatro escalas |
| Parámetros totales | 4.076.352 (Small), 8.096.640 (Medium), 15.083.520 (Large), 32.838.656 (XLarge) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo usa CLS + 3 OTUs; el límite no se documenta) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original) |
| Idiomas soportados | Inglés (metadatos y documentación) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors + config.json por checkpoint) |

## Arquitectura y entrenamiento

MGM2 emplea un encoder transformer con token CLS que agrega la información de la comunidad. Cada muestra se construye a partir de OTUs/ASVs con su identidad de secuencia (resuelta contra un banco de embeddings, por defecto generado con NTv3_650M_pre) y su abundancia cuantitativa. La salida incluye el vector CLS (representación de comunidad), los estados contextuales por token, el pooling medio de estados de OTU y una proyección semántica de 4.096 dimensiones. El bundle incorpora además las cabeceras de preentrenamiento y los bancos de embeddings de secuencia y taxonomía.

El preentrenamiento se realizó sobre 1,82 millones de microbiomas con un objetivo doble: reconstrucción de abundancia condicionada por CLS y alineamiento semántico de la representación de comunidad. Cada checkpoint se selecciona por la pérdida de validación completa del preentrenamiento, y la configuración registra arquitectura, época de selección y SHA256 del checkpoint origen. Sobre MGM2-XLarge se entrena un SAE (`sae/otu_l10_k64`) que mapea los estados de OTU de la capa 10 a 4.096 características dispersas para interpretabilidad. No se documentan en la información disponible detalles sobre volumen de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de representaciones de comunidad microbiana (vector CLS) a partir de tablas de abundancia y secuencias.
- Embedding de tablas de abundancia completas mediante la CLI `mgm2-embed`, con recuentos de resolución de secuencia y taxonomía por muestra.
- Codificación de secuencias representativas OTU/ASV en bancos de embeddings mediante `mgm2-encode-fasta` (basado en NTv3_650M_pre).
- Proyección semántica de 4.096 dimensiones para análisis comparativos entre comunidades.
- Extracción de características dispersas interpretables mediante el SAE de 4.096 características sobre la capa 10 de XLarge.
- Soporte de un agente de interpretación (`mgm2-sae-agent`) para analizar las características del SAE.
- No soporta generación de texto, tool calling, agentes multi-step generales ni visión/audio.

## Casos de uso

- Estudios de estado de comunidad: embedding de cohortes de microbiomas (intestino, suelo, agua) para comparar estados y detectar agrupaciones mediante el vector CLS de XLarge.
- Análisis de respuesta a intervención: representar muestras pre y post tratamiento (antibióticos, probióticos, dieta) y medir desplazamientos en el espacio latente para cuantificar la respuesta de la comunidad.
- Búsqueda de similitud entre muestras: indexar embeddings de comunidad y recuperar microbiomas análogos por similitud coseno, útil en epidemiología y ecología comparada.
- Interpretación biológica con SAE: activar el SAE sobre la capa 10 de XLarge para identificar características dispersas asociadas a taxones o funciones concretas y contrastarlas con el atlas de características.
- Integración en pipelines bioinformáticos: usar `mgm2-embed` dentro de flujos existentes (Qiime2, DADA2) para generar features de comunidad que alimenten modelos predictivos posteriores (clasificación de fenotipos, regresión de metadatos).
- Enriquecimiento de secuencias propias: codificar FASTA de ASVs representativos con `mgm2-encode-fasta` cuando no se dispone de un banco precalculado, y reutilizar el banco resultante en `mgm2-embed`.
- Docencia y prototipado: el modelo Small (4,07 M de parámetros) permite ejecutar el tutorial en CPU y experimentar con el pipeline sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los encoders son muy pequeños (4-33 M de parámetros); la inferencia cabe holgadamente en CPU. No se documenta VRAM específica.
- GPU recomendadas: cualquier GPU con suficiente memoria para el banco de embeddings y el codificador de secuencias NTv3_650M_pre (usado solo en `mgm2-encode-fasta`); una RTX 4090 o A100 acelera el proceso pero no es imprescindible.
- Cabe en GPU de consumo: sí, todas las escalas del encoder; el cuello de botella es NTv3_650M_pre si se codifican secuencias nuevas.
- Despliegue: paquete `microformer-mgm2` desde PyPI (extras `[tables,hub]`, `[ntv3]`, `[notebook]`), PyTorch 2.2+, Python 3.10+.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MGM2-XLarge | 32,84 M | No disponible | Representación de comunidades microbianas | No disponible | Hugging Face + PyPI |
| NTv3_650M_pre (InstaDeepAI) | 650 M | No disponible en la información | Embedding de secuencias nucleotídicas | No disponible en la información | Hugging Face |
| Modelos genómicos generales tipo DNABERT-2 | No disponible en la información | No disponible | Embedding de secuencias | No disponible | Hugging Face |

MGM2 se diferencia de los encoders de secuencia puros en que opera a nivel de comunidad (abundancia + taxonomía + secuencia) y no solo sobre una secuencia aislada. La información disponible no permite comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; verificar antes de cualquier uso comercial.
- El modelo está entrenado sobre microbiomas y no es un modelo de lenguaje: no genera texto ni responde a prompts.
- La ventana de contexto (número máximo de OTUs por muestra) no está documentada.
- Los sesgos del corpus de 1,82 millones de microbiomas (posible sobrerrepresentación de entornos humanos y de estudios concretos) no se detallan.
- Riesgo de que las representaciones no generalicen a dominios microbianos poco representados (p. ej. ambientes extremos).
- El SAE solo está disponible para la capa 10 de XLarge; las otras escalas no tienen SAE asociado en el bundle.
- La CLI `mgm2-encode-fasta` depende de NTv3_650M_pre con `--trust-remote-code`, lo que implica ejecutar código remoto.
- El repositorio pesa 2,0 GB y no incluye cuantizaciones; el despliegue en entornos con poca memoria debe planificarse con cuidado.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/LudensZhang/MGM2
- Bundle v2.1.1: https://huggingface.co/LudensZhang/MGM2/tree/v2.1.1
- Código: https://github.com/HUST-NingKang-Lab/MGM2
- Release v2.1.1: https://github.com/HUST-NingKang-Lab/MGM2/releases/tag/v2.1.1
- Tutorial: https://github.com/HUST-NingKang-Lab/MGM2/blob/main/notebooks/01_getting_started.ipynb
- Notebook de secuencias: https://github.com/HUST-NingKang-Lab/MGM2/blob/v2.1.1/notebooks/02_sequence_encoding.ipynb
- Guía de instalación: https://github.com/HUST-NingKang-Lab/MGM2/blob/main/docs/INSTALLATION.md
- Guía de secuencias: https://github.com/HUST-NingKang-Lab/MGM2/blob/v2.1.1/docs/SEQUENCES.md
- Preprint bioRxiv: https://doi.org/10.64898/2026.07.20.739063
- Atlas de características: https://www.mgm2atlas.com/
- Agente de interpretación: https://github.com/LudensZhang/mgm2-sae-agent
- Paquete PyPI: https://pypi.org/project/microformer-mgm2/
- NTv3_650M_pre: https://huggingface.co/InstaDeepAI/NTv3_650M_pre
