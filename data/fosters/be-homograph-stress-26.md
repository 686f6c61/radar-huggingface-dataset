# fosters/be-homograph-stress-26

## Resumen

be-homograph-stress-26 es un modelo de clasificación de tokens (token classification) especializado en la desambiguación de la posición del acento en 26 homógrafos frecuentes del bielorruso. Lo desarrolla el usuario de Hugging Face `fosters` y se construye mediante fine-tuning del modelo base `alphaedge-ai/mmBERT-base-bel-32768`, un encoder ModernBERT adaptado al bielorruso con ventana de 32.768 tokens. El problema que resuelve es concreto: en bielorruso la ortografía no marca el acento y muchas palabras comparten grafía pero difieren en significado según dónde recaiga la sílaba tónica, lo que rompe la síntesis de voz, los lectores de pantalla y la anotación de corpus.

El modelo no acentúa texto libre, sino que resuelve únicamente los 26 homógrafos (52 lecturas) que un diccionario no puede desambiguar por sí solo. Se plantea como un componente dentro de un sistema mayor de colocación de acentos: el diccionario se encarga de las palabras no ambiguas y este modelo resuelve los casos que dependen del contexto de la frase. Con 135.499.008 parámetros y un repositorio de 0,5 GB, es un modelo compacto pensado para integrarse en pipelines de TTS y herramientas de lectura.

La relevancia actual radica en su enfoque quirúrgico: en lugar de entrenar un modelo generativo grande para una tarea lingüística acotada, se especializa un encoder pequeño en una tarea de clasificación binaria por palabra, con salida de probabilidad que permite gestionar el fallback. La licencia MIT y el formato safetensors facilitan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning de `alphaedge-ai/mmBERT-base-bel-32768` |
| Parametros totales | 135.499.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; en la practica las frases se truncan a 192 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | bielorruso (be) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tamano del repositorio | 0,5 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, una arquitectura de encoder transformer que incorpora atención lineal y mejoras de eficiencia frente a BERT clásico. El punto de partida es `alphaedge-ai/mmBERT-base-bel-32768`, un modelo bielorruso con contexto extendido de 32.768 tokens. Sobre esa base se aplica un fine-tuning para una tarea de clasificación de tokens orientada a decidir, para cada homógrafo detectado, cuál de sus dos lecturas acentuadas corresponde al contexto de la frase.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. La innovación técnica destacable es el diseño de inferencia: los homógrafos se localizan mediante coincidencia de palabra completa insensible a mayúsculas, cada uno se clasifica dentro de su propia frase (el texto se divide por `.`, `!`, `?`, `…` y saltos de línea) y las frases largas se truncan a 192 tokens. El modelo devuelve una probabilidad por lectura, lo que permite umbrales de confianza (por debajo de 0,75 se recomienda revisión o lectura por defecto).

## Capacidades

- Desambiguación de la posición del acento en 26 homógrafos del bielorruso (52 lecturas), con contexto de frase.
- Salida de texto acentuado mediante el método `accentuate`, que inserta el acento combinable U+0301 tras la vocal tónica y preserva las mayúsculas del original.
- Salida estructurada mediante `predict`, con palabra, offsets de carácter, lectura acentuada y probabilidad.
- Localización de homógrafos sin ejecutar el modelo mediante `find`.
- Procesamiento por lotes desde línea de comandos (una línea de entrada, una de salida) y modo `--json` con probabilidades.
- No es un modelo generativo: no produce texto libre, no razona, no escribe código ni hace matemáticas.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad monolingüe: solo bielorruso.

## Casos de uso

- Síntesis de voz (TTS) en bielorruso: el modelo se integra como etapa previa al sintetizador para asignar el acento correcto a los homógrafos, evitando pronunciaciones erróneas como *ду́шу* frente a *душу́*.
- Lectores de pantalla y ayudas a la lectura: inserta marcas de acento en texto bielorruso para usuarios con dificultades de lectura, manteniendo intactas las palabras no ambiguas.
- Anotación de corpus lingüísticos: genera etiquetas de acentuación con probabilidad asociada, lo que permite filtrar por confianza y revisar manualmente los casos dudosos.
- Diccionarios y materiales didácticos: acentúa automáticamente ejemplos y entradas donde el contexto determina la lectura correcta.
- Preprocesado de pipelines de NLP: normaliza la acentuación antes de tareas posteriores de análisis morfológico o síntesis.
- Control de calidad en edición: detecta y corrige lecturas ambiguas en textos publicados, con umbral de probabilidad para derivar a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 135 millones de parámetros en safetensors, la inferencia en fp32 ronda los 0,5-0,6 GB y en fp16 aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU y en Apple Silicon (MPS).
- Opciones de despliegue: transformers con el script `stress26.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia por frase, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de desambiguación de acentos en bielorruso en la documentación proporcionada. Como referencia estructural, el modelo se apoya en `alphaedge-ai/mmBERT-base-bel-32768` (encoder bielorruso de 32.768 tokens de contexto), pero no se han publicado comparativas de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| be-homograph-stress-26 | 135.499.008 | 32.768 (base); 192 en inferencia | Desambiguación de acento en 26 homógrafos | MIT |
| alphaedge-ai/mmBERT-base-bel-32768 | no disponible | 32.768 | Encoder bielorruso general | no disponible |
| Alternativas especificas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura acotada: solo resuelve 26 homógrafos concretos; el resto de palabras debe acentuarse con un diccionario u otro componente.
- Dependencia del contexto de frase: el texto se divide en frases y las frases largas se truncan a 192 tokens, lo que puede perder contexto en oraciones muy extensas.
- Umbral de confianza: por debajo de 0,75 la probabilidad indica mayor riesgo de error; se recomienda revisión o lectura por defecto en producción.
- Riesgo de error en contextos ambiguos o atípicos no representados en el entrenamiento; no se documentan sesgos específicos.
- Monolingüe: no procesa otros idiomas ni variantes distintas del bielorruso.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o código.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar la licencia del modelo base.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de despliegue de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fosters/be-homograph-stress-26
- Modelo base: https://huggingface.co/alphaedge-ai/mmBERT-base-bel-32768
