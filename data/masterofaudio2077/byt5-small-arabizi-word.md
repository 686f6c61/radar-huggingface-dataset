# masterofaudio2077/byt5-small-arabizi-word

## Resumen

byt5-small-arabizi-word es un ajuste fino de google/byt5-small, un modelo encoder-decoder de tipo T5 que opera a nivel de byte, especializado en la transliteracion bidireccional entre arabizi (arabe escrito con caracteres latinos y digitos) y escritura arabe. Lo desarrolla el usuario masterofaudio2077 y se publica bajo licencia Apache 2.0. El modelo resuelve un problema concreto: convertir palabras sueltas entre ambas representaciones mediante un prefijo de tarea, cubriendo tanto arabizi a arabe como arabe a arabizi con un unico conjunto de pesos.

El modelo cuenta con 299.637.760 parametros (aproximadamente 300M) y se entrena sobre el dataset arbml/Arabizi_Transliteration, con 19.514 pares de palabras de estilo golfo y levantino. No es un modelo generativo de proposito general: su ambito esta deliberadamente restringido a palabras individuales de hasta 13 caracteres en arabizi y 12 en arabe. Es relevante para tareas de normalizacion de texto dialectal arabe en pipelines de preprocesado, busqueda o analisis de redes sociales, donde el arabizi es frecuente.

La arquitectura es un transformer encoder-decoder con tokenizacion a nivel de byte (vocabulario de 256 simbolos), lo que evita problemas de vocabulario fuera de dominio y permite tratar directamente caracteres latinos, digitos y arabe sin tokenizadores especificos. El contexto maximo practico esta limitado por el entrenamiento a palabras sueltas, no por la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, ByT5 byte-level) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con palabras de hasta 13 caracteres arabizi / 12 arabes; la arquitectura T5 admite entradas mas largas pero el modelo no fue entrenado para ellas) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ar (arabe, con convenciones de arabizi del golfo y levante) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1.2 GB, fp32) |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, un T5 con tokenizacion a nivel de byte: cada caracter de entrada se mapea a un token de un vocabulario de 256 bytes, sin normalizacion Unicode previa por parte del tokenizador. La tarea se codifica mediante prefijos textuales: `to arabic: ` para arabizi a arabe y `to arabizi: ` para la direccion inversa. La generacion usa busqueda por haz con 5 haces y un maximo de 40 bytes de salida, ajustes guardados en el repositorio.

El ajuste fino es completo (no LoRA ni adaptadores): 10.000 pasos con batch 128 en una GPU de Kaggle durante 6,9 horas, optimizador Adafactor con learning rate 1e-3, 200 pasos de warm-up y decaimiento lineal, label smoothing de 0,1 y precision fp32. Se publica el checkpoint del paso 2000, el mejor en validacion. Los datos son 17.514 pares de entrenamiento, 1.000 de validacion y 1.000 de test, divididos por componentes conexas de (palabra arabe, cadena arabizi) para evitar fugas entre splits; cada par se usa en ambas direcciones. La limpieza elimino 3 filas con fechas de Excel, 3 fuentes solo numericas, 1 fila sin letra latina y 1.978 pares duplicados; el arabizi se pasa a minusculas y se normaliza con NFKC, y el arabe se limpia de diacriticos y tatweel.

## Capacidades

- Transliteracion arabizi a arabe de palabras sueltas, con prefijo `to arabic: `.
- Transliteracion arabe a arabizi de palabras sueltas, con prefijo `to arabizi: `, con multiples candidatos validos por palabra (n=3 o n=5).
- Manejo directo de caracteres latinos, digitos y arabe gracias a la tokenizacion byte-level, sin vocabulario cerrado.
- Generacion de multiples hipotesis mediante beam search configurable.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta vision ni audio.
- No es un modelo conversacional ni de generacion de texto libre; su salida esta acotada a la transliteracion de la entrada.

## Casos de uso

- Normalizacion de texto en redes sociales: convertir palabras en arabizi a escritura arabe antes de indexar o buscar, de modo que terminos como "7abibi" y "حبيبي" se unifiquen en el mismo indice.
- Preprocesado para analisis de sentimiento en dialecto: los modelos de NLP arabe suelen entrenarse con escritura arabe; este modelo permite normalizar comentarios en arabizi del golfo y levante antes de pasarlos al clasificador.
- Enriquecimiento de diccionarios y lexicos: generar candidatos de escritura arabizi para entradas arabes existentes, usando la salida top-5 para cubrir las variantes ortograficas validas.
- Limpieza de datasets de chat: detectar y convertir palabras arabizi en corpus de conversaciones para producir versiones normalizadas y comparables entre dialectos.
- Sistemas de transliteracion en busqueda: ampliar consultas de usuario escritas en arabizi con su forma arabe para mejorar la recuperacion en motores de busqueda orientados a contenido arabe.
- Herramientas de anotacion linguistica: asistir a anotadores humanos proponiendo la forma arabe o arabizi de una palabra, con la tasa de acierto top-5 como referencia de calidad (89,2% y 63,7% respectivamente).
- Prototipado de pipelines de voz a texto con arabizi: normalizar transcripciones informales antes de alimentar etapas posteriores de NLP en arabe estandar.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 filas reservadas (988 palabras arabizi unicas y 689 arabes unicas); una prediccion cuenta como correcta si coincide con cualquier grafia conocida del dataset.

| Metrica | Arabizi a arabe | Arabe a arabizi |
|---|---|---|
| Exact match estricto | 65,8% | 38,2% |
| Exact match laxo (ا/أ/إ, ي/ى, ة/ه plegados) | 66,2% | 38,2% |
| Grafia conocida en top 3 | 86,1% | 56,2% |
| Grafia conocida en top 5 | 89,2% | 63,7% |
| Tasa de error de caracteres (CER) | 0,090 | 0,183 |
| CER laxo | 0,088 | 0,183 |
| Baseline de copia de la fuente (CER) | 1,160 | 1,004 |

Ida y vuelta (arabe a arabizi a arabe, laxo): 73,9%.

| Longitud de la fuente | Arabizi a arabe (exact match laxo) | Arabe a arabizi (exact match) |
|---|---|---|
| 1-4 caracteres | 76,3% (n=194) | 41,6% (n=233) |
| 5-6 caracteres | 62,8% (n=522) | 37,0% (n=368) |
| 7-8 caracteres | 65,4% (n=240) | 33,3% (n=84) |
| 9 o mas | 65,6% (n=32) | 50,0% (n=4) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son la evaluacion propia del autor sobre su split de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos, mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- Cuantizacion a int8 o fp16 reduce el uso a menos de 600 MB, aunque el autor no documenta configuraciones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para volumenes moderados.
- Despliegue: transformers con T5ForConditionalGeneration, text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta esa ruta.
- Latencia y throughput: no disponibles; el modelo es pequeno y la generacion esta limitada a 40 bytes de salida con 5 haces, por lo que la latencia esperada es baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byt5-small-arabizi-word | 299,6M | palabras sueltas | Transliteracion arabizi-arabe | Apache 2.0 | Hugging Face |
| google/byt5-small (base) | 299,6M | hasta 512 tokens (arquitectura) | Texto a texto generico | Apache 2.0 | Hugging Face |
| google/byt5-base | 582M | hasta 512 tokens (arquitectura) | Texto a texto generico | Apache 2.0 | Hugging Face |
| CAMeL Tools / herramientas de normalizacion arabe | no aplica | no aplica | Normalizacion y dialectologia arabe | variable | Repositorios de investigacion |

No se dispone de resultados de benchmarks comparativos directos con otros modelos de transliteracion arabizi en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa palabras sueltas: las fuentes de entrenamiento tenian como maximo 13 caracteres arabizi y 12 arabes; frases o textos largos quedan fuera de su dominio.
- Sigue las convenciones de sus datos (golfo y levante: 8 = ق, `9'` = ض, `$` = ش); otros dialectos o convenciones pueden convertirse mal.
- El dataset declara que no tiene licencia; aunque el modelo se publica como Apache 2.0, conviene verificar que el uso previsto de los datos de entrenamiento este permitido.
- El dataset no aporta procedencia, por lo que las convenciones dialectales se infieren inspeccionando los datos.
- La direccion arabe a arabizi tiene muchas grafias validas por palabra (exact match del 38,2%), por lo que el exact match subestima la calidad; debe leerse junto con la cifra top-5 (63,7%).
- Errores frecuentes: en arabizi a arabe, adicion o perdida de ا e ي, y confusiones ط/ت y س/ص; en arabe a arabizi, perdida o intercambio de las vocales a, e, i, o.
- El split de test es propio del autor, no un benchmark de la comunidad, por lo que las cifras no son directamente comparables con otros trabajos.
- Riesgo de alucinacion: el modelo puede generar una palabra valida en la lengua de destino que no corresponda a la entrada, especialmente en palabras fuera de las convenciones del dataset.
- No apto para generacion de texto libre, dialogo, codigo ni tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/byt5-small-arabizi-word
- Modelo base: https://huggingface.co/google/byt5-small
- Dataset: https://huggingface.co/datasets/arbml/Arabizi_Transliteration
- Paper de ByT5: https://arxiv.org/abs/2105.13626
