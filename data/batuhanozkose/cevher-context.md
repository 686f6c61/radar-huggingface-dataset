# batuhanozkose/cevher-context

## Resumen
Cevher Context es un modelo de traducción automática inglés → turco desarrollado por el usuario de Hugging Face batuhanozkose. Se trata de un fine-tuning del modelo Marian Helsinki-NLP/opus-mt-tc-big-en-tr, orientado específicamente a la traducción de documentos largos y corpus técnicos (prosa web, artículos enciclopédicos, manuales de matemáticas, Markdown y LaTeX) sin romper la estructura del documento ni perder la coherencia entre fragmentos.

El modelo parte de una arquitectura transformer encoder-decoder de tipo Marian con 234,8 millones de parámetros, muy por debajo de los 600 millones de los modelos multilingües de referencia como NLLB-200-distilled-600M. Su propuesta diferencial es el mecanismo de anclaje de contexto: cada fragmento se traduce condicionado por la cabecera del documento y por los últimos 96 tokens de la traducción turca previa generada por el propio modelo.

Es relevante porque demuestra que un modelo compacto, especializado y con un esquema de contexto acotado puede superar en calidad a modelos multilingües mucho mayores en un par de idiomas concreto, con un tamaño en disco de 233,5 MB en CTranslate2 INT8 y un rendimiento de unos 104,5 tokens por segundo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (seq2seq) |
| Parametros totales | 234.843.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ventanas de entrenamiento de 768 / 1024) |
| Tipos de cuantizacion | INT8 mediante CTranslate2 (233,5 MB); pesos originales en safetensors (bfloat16 / float32) |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) y CTranslate2 INT8 |
| Modelo base | Helsinki-NLP/opus-mt-tc-big-en-tr |
| Tamano del repositorio | 0,7 GB |
| Pipeline | translation (text2text-generation) |

## Arquitectura y entrenamiento
El modelo es un transformer encoder-decoder de la familia Marian, heredado del checkpoint Helsinki-NLP/opus-mt-tc-big-en-tr y afinado por el autor. La innovación principal es la factorización de documentos anclada en contexto: en lugar de alimentar una ventana ilimitada, cada fragmento xᵢ se traduce condicionado por dos anclas acotadas, la cabecera del documento h y los últimos 96 tokens de la traducción turca previa ỹᵢ₋₁. El prompt se construye con las etiquetas `<head>`, `<ctx>` y `<translate>`.

El entrenamiento combina la entropía cruzada estándar con un término de riesgo mínimo de primer orden destinado a evitar truncamientos prematuros en fragmentos largos, con λ = 0,25 y c = 2,0, aplicado sobre filas cortas o divergentes (agreement inferior a 0,8). Se emplea micro-batching homogéneo de documentos y frases con doc_ratio = 0,35 sobre ventanas de 768 y 1024 tokens. La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades
- Traducción de texto inglés → turco a nivel de frase con decodificación por beams.
- Traducción de documentos largos por fragmentos con coherencia entre bloques mediante las anclas `<head>` y `<ctx>`.
- Preservación de estructura en documentos técnicos: Markdown, LaTeX, prosa web y artículos enciclopédicos.
- Traducción de corpus de preentrenamiento y textos matemáticos.
- Inferencia rápida en CPU mediante CTranslate2 INT8 (unos 104,5 tok/s).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento, visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par inglés-turco.

## Casos de uso
- Traducción de documentación técnica a turco: el modelo procesa fragmentos con la cabecera del documento como ancla, lo que mantiene la terminología coherente a lo largo de manuales extensos de software o hardware.
- Localización de artículos enciclopédicos y prensa: la ventana de 1024 tokens y el contexto de 96 tokens previos permiten traducir secciones completas sin perder referencias internas entre párrafos.
- Preparación de corpus de preentrenamiento en turco: su rendimiento en CPU (104,5 tok/s) y su tamaño de 233,5 MB lo hacen adecuado para traducir grandes volúmenes de texto web en infraestructura sin GPU.
- Traducción de material educativo de matemáticas: el esquema de anclaje ayuda a conservar notación y estructura en textos con fórmulas y LaTeX.
- Pipelines de CI/CD para localización continua: al ser un modelo pequeño con licencia Apache 2.0, puede integrarse en flujos automatizados que traduzcan cambios de documentación en cada commit.
- Servicios de traducción de bajo coste en producción: desplegado con CTranslate2 INT8 en CPU, permite atender peticiones con latencia reducida sin depender de GPU.
- Traducción de contenido Markdown para blogs y wikis: el formato de prompt con etiquetas facilita segmentar por bloques y mantener la estructura del documento original.

## Benchmarks y rendimiento

| Modelo | Parametros | Disco (INT8) | docs chrF++ (Nemotron) | wmt24pp chrF++ (humano) | wmt17 chrF++ (humano) | docs len_ratio | Velocidad CPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| NLLB-200-distilled-600M (baseline) | 615M | ~615 MB | 24,07 | 43,49 | 46,08 | 0,53 | no disponible |
| NLLB-200-distilled-600M (balanced) | 615M | ~615 MB | 36,73 | 43,66 | no disponible | 1,10 | no disponible |
| Cevher Context | 237M | 233,5 MB | 41,93 | 51,80 | 49,14 | 0,82 | 104,5 tok/s |

La evaluación de wmt24pp (200 filas) y wmt17 (200 filas) se realiza contra referencias humanas en turco. El conjunto docs (39 fragmentos de documentos Nemotron no vistos) se decodifica de forma secuencial usando la salida previa del propio modelo como `<ctx>` y se puntúa contra una referencia generada por Qwen3-32B. La velocidad en CPU se mide sobre wmt24pp con beam_size=2 y el checkpoint ct2-int8.

## Requisitos de hardware
- Inferencia en CPU viable: el checkpoint CTranslate2 INT8 ocupa 233,5 MB y alcanza unos 104,5 tok/s, por lo que funciona en servidores sin GPU.
- VRAM estimada en GPU: inferior a 2 GB en bfloat16 para los pesos (234,8 M de parámetros), con margen adicional para el KV cache según la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o una RTX 3060 cubren holgadamente la inferencia. Para alto throughput en servidor, A100 o H100 no son necesarias pero permiten mayor paralelismo.
- Cabe en cualquier GPU consumer, incluidas GTX 1650 o superiores con al menos 4 GB de VRAM.
- Opciones de despliegue: Transformers con `AutoModelForSeq2SeqLM`, CTranslate2 (INT8) para producción en CPU, y potencialmente servidores compatibles con el pipeline de traducción de Hugging Face (endpoints_compatible).
- Latencia y throughput: 104,5 tok/s en CPU con beam_size=2 y cuantización INT8 según la model card; el throughput en GPU no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en en-tr | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Cevher Context | 237M | 1024 tokens | wmt24pp 51,80 chrF++; wmt17 49,14 chrF++ | Apache 2.0 | Hugging Face, CTranslate2 |
| NLLB-200-distilled-600M | 615M | 1024 tokens (estándar NLLB) | wmt24pp 43,66 chrF++; wmt17 46,08 chrF++ | CC-BY-NC 4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-tr | no disponible en la informacion | no disponible | no disponible | CC-BY 4.0 (habitual en OPUS-MT) | Hugging Face |

Cevher Context supera a NLLB-200-distilled-600M en las tres métricas reportadas pese a tener un 61,5 % menos de parámetros y un 62 % menos de tamaño en disco. Frente a su modelo base, la model card no ofrece una comparación directa de calidad.

## Limitaciones y advertencias
- Solo cubre el par inglés → turco; no traduce en sentido inverso ni a otros idiomas.
- El contexto efectivo está acotado a 1024 tokens y a los 96 tokens previos de traducción; documentos muy largos dependen de la calidad de la segmentación.
- Riesgo de alucinación y de deriva en fragmentos ambiguos o con terminología muy especializada no vista en entrenamiento.
- La evaluación del conjunto docs se realiza contra una referencia generada por un modelo (Qwen3-32B), no contra traducción humana, lo que limita la interpretación de esos números.
- No se detallan los sesgos del corpus de entrenamiento ni la composición del dataset.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Helsinki-NLP/opus-mt-tc-big-en-tr tiene su propia licencia que conviene verificar antes de desplegar en producción.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, por lo que su validación por la comunidad es todavía muy limitada.
- No dispone de soporte para tool calling, agentes ni razonamiento multi-paso.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/batuhanozkose/cevher-context)
- [Modelo base Helsinki-NLP/opus-mt-tc-big-en-tr](https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr)
- [NLLB-200-distilled-600M](https://huggingface.co/facebook/nllb-200-distilled-600M)
- [CTranslate2](https://github.com/OpenNMT/CTranslate2)
- [Documentación de Transformers para Marian](https://huggingface.co/docs/transformers/model_doc/marian)
