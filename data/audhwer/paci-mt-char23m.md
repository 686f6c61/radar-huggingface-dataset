# Audhwer/paci-mt-char23m

## Resumen

PacìMT Char23-D es un modelo de traducción automática de tipo encoder-decoder (BART) desarrollado por Audhwer (Edoardo Signoroni), diseñado específicamente para traducir entre el lombardo oriental (variedades bergamasca y bresciana) y el italiano o el inglés. Con 22,8 millones de parámetros, es un modelo deliberadamente pequeño que prioriza la eficiencia: puede ejecutarse en CPU y consume aproximadamente 1,1 J de energía GPU por frase con decodificación greedy.

El modelo se entrenó desde pesos aleatorios mediante destilación de conocimiento: un LLM (Kimi K3.1 Pro) tradujo 200.000 frases de Wikipedia italiana al lombardo oriental, y el modelo aprendió de esas traducciones junto con una pequeña cantidad de datos humanos. Utiliza un tokenizador a nivel de carácter con vocabulario SentencePiece de 354 símbolos, lo que le permite manejar la gran variabilidad ortográfica del lombardo sin depender de subpalabras.

Es relevante porque aborda un par de lenguas de bajos recursos (lombardo oriental) con un modelo extremadamente compacto y reproducible, publicando tanto los pesos como los datos sintéticos de entrenamiento. La arquitectura es un `BartForConditionalGeneration` con 6 capas de encoder y 3 de decoder, tamaño de modelo 512 y feed-forward de 1.024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (encoder-decoder transformer), 6 capas encoder / 3 capas decoder, d_model=512, FFN=1.024 |
| Parametros totales | 22.793.064 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite de decodificacion: 384 caracteres) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; tamano del repo 0,1 GB) |
| Idiomas soportados | lmo (lombardo oriental), it (italiano), en (ingles) |
| Licencia | CC BY-SA 4.0 (pesos); codigo Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo BART con 6 capas en el encoder y 3 en el decoder, dimension de modelo 512 y capas feed-forward de 1.024. El tokenizador es una clase personalizada a nivel de carácter con vocabulario SentencePiece de 354 simbolos; la entrada comienza con una etiqueta de idioma destino (`<2lmo>`, `<2ita>` o `<2eng>`), seguida de un espacio y la frase. La decodificacion usa beam 5, penalizacion por repeticion 1,1 y un maximo de 384 caracteres.

El entrenamiento partio de pesos aleatorios y combino tres fuentes: pares dorados de origen humano (diccionarios, refranes y una traduccion del Evangelio, con pares repetidos 4 veces); traducciones de Kimi de 25.209 frases autenticas en lombardo oriental (retrotraduccion); y traducciones al lombardo oriental de 199.888 frases de Wikipedia italiana generadas por Kimi. El lado ingles de los pares sinteticos se tradujo automaticamente del italiano con Opus-MT (`Helsinki-NLP/opus-mt-it-en`). La arquitectura y la tasa de aprendizaje se seleccionaron mediante una busqueda de tamano sobre el conjunto de desarrollo. Se aplico dropout 0,1, word dropout 0,05, label smoothing 0,1, tasa de aprendizaje 7,6e-4, batch 64, y el checkpoint se eligio por chrF++ sobre FLORES+ dev.

## Capacidades

- Traduccion de texto en cuatro direcciones: italiano → lombardo oriental, lombardo oriental → italiano, ingles → lombardo oriental y lombardo oriental → ingles.
- Manejo de variabilidad ortografica del lombardo gracias al tokenizador a nivel de caracter (sin dependencia de subpalabras).
- Generacion de texto condicionada por etiqueta de idioma destino.
- Ejecucion en CPU, sin necesidad de GPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a los tres idiomas declarados (lmo, it, en).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Traduccion de documentacion administrativa local: el modelo puede traducir avisos municipales o textos institucionales del italiano al bergamasco o bresciano para comunicacion ciudadana, con 58,4 chrF++ en italiano → lombardo oriental, suficiente para borradores que un hablante revise.
- Preservacion linguistica y digitalizacion: traduccion de refranes, textos del Evangelio y material dialectal del lombardo oriental al italiano para archivos y estudios linguisticos, aprovechando que el modelo se entreno con pares humanos de diccionarios y refranes.
- Subtitulado y localizacion de contenido audiovisual: traduccion de subtitulos italianos a lombardo oriental para producciones locales, con un coste energetico de aproximadamente 1,1 J por frase en decodificacion greedy, lo que permite procesar grandes volumenes en CPU.
- Herramienta de asistencia a traductores: generacion de una primera version que el traductor humano corrige, adecuada porque el modelo produce salidas fluidas pero puede equivocarse, y su licencia CC BY-SA 4.0 permite integrarlo en flujos compartidos bajo la misma licencia.
- Investigacion en traduccion de lenguas de bajos recursos: reproduccion del pipeline de destilacion (LLM grande genera datos sinteticos, modelo pequeno aprende) para otras variedades linguisticas, con datos sinteticos publicados en `Audhwer/paci-mt-data`.
- Aplicaciones educativas offline: integracion en herramientas de aprendizaje del lombardo oriental que funcionen sin conexion ni GPU, dado que el modelo cabe en 0,1 GB y se ejecuta en CPU.
- Normalizacion de texto dialectal: uso del modelo lombardo → italiano (70,7 chrF++, 48,6 BLEU) para convertir texto dialectal en italiano estandar antes de procesarlo con otras herramientas de PLN.

## Benchmarks y rendimiento

FLORES+ Eastern Lombard devtest (1.012 frases), beam 5:

| Direccion | chrF++ | BLEU | COMET (wmt22-da) |
|---|---:|---:|---:|
| Italiano → lombardo oriental | 58,4 | 29,5 | 0,668 |
| Lombardo oriental → italiano | 70,7 | 48,6 | 0,722 |
| Ingles → lombardo oriental | 32,6 | 7,5 | 0,536 |
| Lombardo oriental → ingles | 39,7 | 11,4 | 0,558 |

Comparacion indicada por el autor: Kimi K3.1 Pro, con el prompt que genero los datos de entrenamiento, obtiene 57,3 chrF++ en italiano → lombardo oriental. El modelo alcanza 58,0 chrF++ con decodificacion greedy (1,1 J por frase) y 58,4 con beam 5 (13 J por frase). El autor advierte que las puntuaciones lombardo → italiano estan infladas porque el lado lombardo del benchmark se tradujo del italiano, y que COMET no se entreno con lombardo, por lo que debe tratarse como una senal aproximada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (22,8 M de parametros, repo de 0,1 GB); no requiere GPU.
- GPU recomendadas: ninguna imprescindible; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: `transformers` con el script `translate.py` incluido (no usar `AutoTokenizer` por el tokenizador personalizado); requiere `torch`, `transformers` y `sentencepiece`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; el autor reporta un consumo de aproximadamente 1,1 J por frase con decodificacion greedy y 13 J con beam 5 en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PacìMT Char23-D | 22,8 M | no disponible (384 caracteres de salida) | BART caracter-level, destilacion de LLM | CC BY-SA 4.0 | Hugging Face |
| PacìMT BYT5 | no disponible | no disponible | BYT5 (byte-level) | no disponible | Hugging Face (`Audhwer/paci-mt-byt5`) |
| Kimi K3.1 Pro | no disponible | no disponible | LLM generalista usado para generar datos | no disponible | no disponible |
| Opus-MT (Helsinki-NLP/opus-mt-it-en) | no disponible | no disponible | Transformer de traduccion it-en | no disponible | Hugging Face |

El autor solo proporciona comparacion directa con Kimi K3.1 Pro (57,3 chrF++ frente a 58,4 del modelo en italiano → lombardo oriental). No se ofrecen datos comparativos adicionales con otros sistemas de traduccion para lombardo oriental.

## Limitaciones y advertencias

- El modelo escribe una sola ortografia de una variedad del lombardo oriental (las convenciones de las referencias FLORES+ y de la tarjeta gramatical usada para promptear a Kimi); los hablantes escriben el lombardo de muchas formas y la salida no constituye un estandar.
- Las direcciones con ingles son debiles: todo el texto ingles de entrenamiento es traduccion automatica.
- El texto de entrenamiento contiene algo de emiliano y otras variedades vecinas que los filtros linguisticos no detectaron (aproximadamente el 5 % de los pares de retrotraduccion estan marcados por su clasificador).
- El modelo se entreno una sola vez; diferencias pequenas de puntuacion frente a otros sistemas pueden estar dentro de la variacion entre ejecuciones.
- Como cualquier sistema de traduccion automatica, puede producir traducciones fluidas pero incorrectas; no debe usarse en contextos donde los errores importan sin revision de un hablante.
- Licencia CC BY-SA 4.0 para los pesos: los modelos derivados deben compartirse bajo la misma licencia; el codigo (`translate.py`) es Apache-2.0. Los datos de entrenamiento tienen su propia licencia (ver tarjeta del dataset).
- No se documentan sesgos especificos mas alla de los derivados de los datos sinteticos y de la variedad linguistica cubierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Audhwer/paci-mt-char23m
- Dataset de entrenamiento: https://huggingface.co/datasets/Audhwer/paci-mt-data
- Modelo alternativo BYT5: https://huggingface.co/Audhwer/paci-mt-byt5
- Codigo y release (GitHub): https://github.com/edoardosignoroni/paci-mt
- Opus-MT it-en (usado para el lado ingles): https://huggingface.co/Helsinki-NLP/opus-mt-it-en
- Paper: pendiente de publicacion segun la model card (no disponible)
