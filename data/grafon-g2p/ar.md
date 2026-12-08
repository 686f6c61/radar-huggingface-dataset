# grafon-g2p/ar

## Resumen

El modelo `grafon-g2p/ar` es un sistema de conversión grafema-fonema (G2P, *grapheme-to-phoneme*) para árabe, desarrollado por el proyecto grafon-g2p. Su función es transformar texto árabe escrito en su representación fonémica en alfabeto fonético internacional (IPA), un paso intermedio habitual en pipelines de síntesis de voz (TTS) y en herramientas de análisis fonético. No es un modelo generativo de texto ni un TTS completo: es un componente especializado que resuelve el problema de la ambigüedad de la pronunciación del árabe, especialmente relevante por la ausencia de vocales cortas en la escritura estándar y la variación dialectal.

Técnicamente se trata de un ajuste fino (*fine-tuning*) del modelo de lenguaje enmascarado `UBC-NLP/MARBERTv2` sobre la librería `grafon`, con 197.685.540 parámetros y pesos en formato `safetensors`. La elección de un encoder tipo BERT permite al modelo aprovechar el contexto sintáctico y léxico de la frase completa para desambiguar la pronunciación, en lugar de aplicar reglas locales o diccionarios de excepciones.

Su relevancia actual radica en que el árabe es un idioma con pocos recursos G2P de calidad y con una gran variación entre árabe estándar moderno (MSA) y dialectos. Este modelo, publicado bajo licencia CC-BY-4.0, ofrece una base abierta para construir sistemas TTS, correctores de pronunciación o herramientas de accesibilidad en árabe sin depender de soluciones propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, base `UBC-NLP/MARBERTv2`) ajustado para clasificación de fonemas por token |
| Parametros totales | 197.685.540 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de MARBERTv2, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `UBC-NLP/MARBERTv2`, un encoder transformer enmascarado específico para árabe, y se ajusta con la librería `grafon` para la tarea de G2P contextual. La arquitectura subyacente es un transformer bidireccional que, para cada token de entrada, produce una etiqueta fonémica en IPA. Al procesar la frase completa, el modelo puede resolver ambigüedades que dependen del contexto (por ejemplo, la realización de la *ta marbuta* o la vocalización implícita de consonantes adyacentes).

El inventario fonémico declarado en la model card es `abdfhijklmnpqrstuvwxzðħɡɣʃʒʔʕθˈːˤ`, que incluye consonantes faríngeas y uvulares propias del árabe, así como los diacríticos de longitud (`ː`) y de énfasis (`ˤ`). Los caracteres fuera del conjunto `ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىيپچڤگـ` se dejan pasar tal cual, lo que facilita su integración en pipelines que mezclan texto árabe con signos de puntuación, cifras o texto latino. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea supervisada de etiquetado, estas técnicas no son habituales.

## Capacidades

- Conversión grafema-fonema contextual para árabe, con salida en IPA.
- Desambiguación de pronunciación basada en el contexto de la frase completa, gracias al encoder bidireccional.
- Manejo del inventario fonémico árabe ampliado, incluyendo consonantes enfáticas (`ˤ`), faríngeas (`ħ`, `ʕ`), uvulares (`ɣ`, `q`) y oclusivas glotales (`ʔ`).
- Preservación de caracteres no árabes (puntuación, cifras, latín) sin transformación.
- Integración sencilla mediante la API `Phonemizer.from_pretrained` de la librería `grafon`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; es un componente especializado de una sola tarea.
- Capacidad multilingüe limitada al árabe; no se documentan otros idiomas.

## Casos de uso

- Síntesis de voz en árabe: el modelo se sitúa como etapa intermedia entre el texto y el vocoder en un pipeline TTS, proporcionando la secuencia de fonemas IPA que el sintetizador acústico necesita para generar audio inteligible.
- Sistemas de lectura asistida y accesibilidad: para convertir texto árabe en una representación fonética que pueda ser leída por lectores de pantalla o herramientas de aprendizaje de pronunciación.
- Diccionarios de pronunciación automáticos: generación de transcripciones IPA para léxicos árabes a gran escala, útiles en lexicografía computacional y en la construcción de corpus fonéticos.
- Enseñanza de árabe como lengua extranjera: producción de transcripciones fonéticas para materiales didácticos, mostrando a los estudiantes la pronunciación esperada de cada palabra en contexto.
- Preprocesamiento para reconocimiento de voz: alinear transcripciones fonéticas con audio para entrenar o adaptar modelos ASR en árabe, especialmente en variedades con pocos recursos.
- Investigación en fonología árabe: análisis automatizado de realizaciones fonémicas en corpus para estudiar fenómenos como la asimilación, la vocalización o la variación dialectal.
- Normalización de texto para pipelines de voz: al dejar pasar caracteres no árabes sin cambios, puede integrarse en cadenas de preprocesamiento que mezclan texto, números y puntuación sin necesidad de limpieza previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,8 GB de pesos (197,7 M de parámetros × 4 bytes), más overhead de activaciones; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- En FP16/BF16: alrededor de 0,4 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). Para lotes grandes, se recomienda RTX 3090/4090 o superiores.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en CPU para uso interactivo.
- Opciones de despliegue: la librería `grafon` (API `Phonemizer`), y potencialmente exportación a ONNX o TorchScript para servir en producción; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo autoregresivo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por frase en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `grafon-g2p/ar` | 197,7 M | no disponible | G2P árabe (IPA) | CC-BY-4.0 | Hugging Face |
| `UBC-NLP/MARBERTv2` | ~163 M (base) | 512 tokens (típico en BERT) | Encoder de lenguaje árabe | CC-BY-4.0 (según model card original) | Hugging Face |
| Otros G2P árabes | no disponible | no disponible | G2P | variable | no disponible |

No se dispone de información sobre modelos G2P comparables específicos para árabe en la documentación proporcionada; la comparación con MARBERTv2 es relevante porque es su modelo base, pero no es un competidor directo en la tarea G2P.

## Limitaciones y advertencias

- El modelo solo cubre árabe; no se documenta soporte para dialectos específicos ni para otras lenguas.
- Al ser un ajuste sobre MARBERTv2, hereda los sesgos del corpus de entrenamiento original, cuya composición no se detalla.
- Riesgo de errores en palabras fuera de vocabulario, neologismos, nombres propios y texto sin vocalizar ambiguo; la salida debe validarse en dominios especializados.
- No se especifican la longitud máxima de entrada ni el comportamiento con secuencias largas; conviene truncar o dividir frases largas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar la autoría; no se documentan restricciones adicionales.
- El modelo no genera texto ni audio: es un componente de un pipeline, por lo que su calidad final depende del vocoder o del sistema TTS que lo acompañe.
- No se han publicado métricas de precisión fonémica (PER/WER a nivel de fonema) en la información disponible, lo que dificulta evaluar su fiabilidad antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grafon-g2p/ar
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
- Librería grafon (repositorio): https://github.com/thewh1teagle/grafon
