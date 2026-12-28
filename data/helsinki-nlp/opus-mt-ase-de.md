# Helsinki-NLP/opus-mt-ase-de

## Resumen

`Helsinki-NLP/opus-mt-ase-de` es un modelo de traducción automática neuronal unidireccional desarrollado por el grupo de investigación Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce del idioma `ase` (código ISO 639-3 correspondiente a la lengua de signos americana, American Sign Language) al alemán (`de`), y se publica como un modelo de la familia Marian con pesos en formato PyTorch y TensorFlow.

Se trata de un modelo compacto de arquitectura transformer de tipo encoder-decoder con atención ("transformer-align"), entrenado sobre el corpus paralelo OPUS. Su relevancia práctica reside en que ofrece una pieza reutilizable y de licencia permisiva (Apache 2.0) para integrar traducción `ase → de` en pipelines de transformers, con un requisito de cómputo muy reducido que permite ejecutarlo en CPU o en GPU de gama básica.

El modelo fue creado en marzo de 2022 y actualizado en diciembre de 2026; a fecha de la ficha acumula 100 descargas y 0 likes en Hugging Face. No hay datos publicados sobre el número de parámetros, la longitud de contexto ni los idiomas soportados más allá del par declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (modelo Marian, variante "transformer-align") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en FP32/FP16 de PyTorch y TensorFlow; el repo no documenta cuantizaciones GGUF) |
| Idiomas soportados | origen `ase`, destino `de` (par unidireccional) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (repositorio de 0,9 GB); pesos originales descargables en ZIP |
| Pipeline | `translation` |
| Libreria | `transformers` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian de traducción neuronal, concretamente la variante `transformer-align` que emplea atención alineada sobre encoder y decoder. El preprocesado combina normalización de texto y tokenización con SentencePiece. No se documenta en la información disponible el número de capas, dimensión oculta ni el número exacto de parámetros.

El entrenamiento se realizó sobre el corpus OPUS, con el par de idiomas `ase-de` y evaluado sobre el conjunto de test JW300. No hay información sobre el volumen de tokens, la composición detallada del dataset, ni sobre el uso de técnicas de alineación o ajuste posteriores (RLHF, DPO). El peso final publicado corresponde a la instantánea `opus-2020-01-20`.

## Capacidades

- Traducción automática unidireccional de `ase` a `de`.
- Generación de texto condicionada a la secuencia de entrada (pipeline `text2text-generation`).
- Preprocesado con normalización y tokenización SentencePiece integrada.
- Compatible con la librería `transformers` y con endpoints compatibles con el ecosistema Hugging Face.
- No dispone de capacidades documentadas de tool calling, uso de agentes, razonamiento multi-paso, visión, audio o modo de pensamiento.

## Casos de uso

- Traducción de subtítulos o transcripciones de lengua de signos: el modelo puede convertir secuencias glosadas o transcritas de `ase` al alemán para generar subtítulos accesibles, aprovechando el pipeline estándar de `translation`.
- Accesibilidad en entornos educativos: integración en plataformas de apoyo a estudiantes sordos que necesiten material escrito en alemán a partir de contenido en `ase`.
- Investigación en lingüística computacional de lenguas de signos: el modelo sirve como línea base reproducible para experimentos de traducción entre lenguas de signos y lenguas escritas, dada su licencia Apache 2.0 y su disponibilidad abierta.
- Pipelines de preprocesado en proyectos OPUS: encaja como componente en flujos de traducción multi-etapa donde `ase` sea el origen y otros modelos OPUS-MT cubran la traducción posterior desde `de`.
- Prototipos de bajo coste: al ser un modelo compacto, permite desplegar demostraciones en CPU o en una única GPU de consumo sin infraestructura dedicada.
- Generación de datos sintéticos: puede usarse para producir pares sintéticos `ase → de` que alimenten el entrenamiento de modelos más grandes o sistemas de evaluación.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.ase.de | 27,2 | 0,478 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K, etc.), dado que el modelo está orientado exclusivamente a traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB, por lo que la inferencia en FP32 debe caber sin problema en GPU con 2-4 GB de VRAM, y en muchos casos en CPU.
- GPU recomendadas: no se especifican; por tamaño del repositorio, es viable en GPUs de consumo como RTX 3060, RTX 4090, así como en A100/H100 sin aprovechar su capacidad.
- Cabeen consumer GPU: sí, con alta probabilidad en cualquier GPU moderna con al menos 2 GB de VRAM disponibles; también en CPU.
- Opciones de despliegue: `transformers` (PyTorch y TensorFlow), servidores de inferencia compatibles con Hugging Face Endpoints; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Par de idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ase-de | no disponible | no disponible | Apache 2.0 | `ase → de` | Hugging Face, transformadores |
| Helsinki-NLP/opus-mt-de-ase | no disponible | no disponible | Apache 2.0 | `de → ase` | Hugging Face (modelo inverso de la misma familia) |
| Otros modelos OPUS-MT `ase-*` | no disponible | no disponible | varía (Apache 2.0 en muchos casos) | `ase` a otras lenguas | Hugging Face |

No se dispone de datos comparativos de benchmarks contra modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; el entrenamiento con OPUS puede arrastrar sesgos propios de los corpus de origen, pero no se detallan.
- Riesgo de alucinación en traducción neuronal: como todo modelo de traducción, puede producir salidas plausibles pero incorrectas, especialmente con entradas atípicas o fuera de dominio.
- Limitación de idioma: es un modelo unidireccional `ase → de`; no traduce en sentido inverso ni a otras lenguas.
- No se documenta la longitud máxima de secuencia soportada, lo que obliga a validar empíricamente el truncamiento en entradas largas.
- La licencia Apache 2.0 permite uso comercial siempre que se respeten las condiciones de atribución y avisos correspondientes.
- El código de idioma `ase` puede referirse a lengua de signos americana; conviene confirmar en la documentación de OPUS que el corpus utilizado es efectivamente el esperado antes de usarlo en producción.
- El modelo es de 2020/2022 y no se documenta mantenimiento continuado; puede quedar por detrás de sistemas de traducción más recientes.

## Enlaces

- [Hugging Face: Helsinki-NLP/opus-mt-ase-de](https://huggingface.co/Helsinki-NLP/opus-mt-ase-de)
- [OPUS-MT-train README (ase-de)](https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ase-de/README.md)
- [Pesos originales (opus-2020-01-20.zip)](https://object.pouta.csc.fi/OPUS-MT-models/ase-de/opus-2020-01-20.zip)
- [Traducciones del conjunto de test](https://object.pouta.csc.fi/OPUS-MT-models/ase-de/opus-2020-01-20.test.txt)
- [Puntuaciones del conjunto de test](https://object.pouta.csc.fi/OPUS-MT-models/ase-de/opus-2020-01-20.eval.txt)
- [Paper: Democratizing neural machine translation with OPUS-MT](https://doi.org/10.1007/s10579-023-09704-w)
