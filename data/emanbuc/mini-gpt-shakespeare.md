# emanbuc/mini-gpt-shakespeare

## Resumen

mini GPT · Shakespeare es una familia de dos modelos de lenguaje a nivel de caracter (character-level) desarrollada por emanbuc como material didactico del curso "Capire i Transformer: come un'IA impara a scrivere, da Shakespeare a Dante". El objetivo no es producir texto util, sino ilustrar de forma observable como un Transformer aprende la estructura estadistica de un corpus a partir de ejemplos: vocabulario de caracteres, patrones de dialogo teatral, nombres de personajes y saltos de linea.

El corpus de entrenamiento es Tiny Shakespeare, aproximadamente 1,1 millones de caracteres de las obras de Shakespeare, con un 90% reservado para entrenamiento y un 10% para validacion. Se publican dos variantes: una reducida (embedding 384, 6 cabezas, 6 bloques, dropout 0,2, unos 10,8 millones de parametros) y una completa (embedding 768, 12 cabezas, 10 bloques, dropout 0,1, unos 71 millones de parametros). Ambas comparten una ventana de contexto de 256 caracteres.

La relevancia del modelo es exclusivamente pedagogica: ofrece pesos reales con historial de entrenamiento reproducible (pasos, curva de validacion, punto de mejor checkpoint) en un tamano que cabe en cualquier GPU consumer o incluso en CPU. No compite con modelos de proposito general y no esta pensado para inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT, tokenizacion a nivel de caracter |
| Parametros totales | 10,8 M (variante ridotta) / 71 M (variante completa) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible (pesos en punto flotante dentro de ficheros .pt) |
| Idiomas soportados | ingles (corpus Shakespeare) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint con configuracion, vocabulario, historial de perdida y muestras) |

## Arquitectura y entrenamiento

Transformer decoder-only con atencion multi-cabeza causal, normalizacion y bloques residuales, en la linea del GPT minimo de nanoGPT. La entrada se tokeniza a nivel de caracter, por lo que el vocabulario es el conjunto de caracteres presentes en Tiny Shakespeare (letras, signos de puntuacion, espacios y saltos de linea). La variante ridotta usa embedding de 384 dimensiones, 6 cabezas de atencion y 6 bloques con dropout 0,2; la completa escala a 768 dimensiones, 12 cabezas y 10 bloques con dropout 0,1.

El entrenamiento se ejecuto en Google Colab sobre GPU L4, con batch de 64 y optimizador AdamW (learning rate 0,001 para la ridotta y 0,0004 para la completa). La ridotta se entreno durante 2.000 pasos (5 minutos), alcanzando su mejor perdida de validacion de 1,48 en el paso 1.500. La completa se detuvo por early stopping tras 2.250 pasos (23 minutos), con mejor perdida de validacion de 1,54 en el paso 1.250 y 1,81 en la ultima medicion. El propio autor documenta que la version completa sobreajusta antes y memoriza el corpus, sin superar a la ridotta en calidad de validacion. No se aplico RLHF ni DPO; el entrenamiento es puramente de modelado de lenguaje autoregresivo con entropia cruzada.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, imitando la forma del texto teatral shakesperiano (nombres de personajes en mayusculas, indicaciones de escena, dialogos y saltos de linea).
- Modelado de lenguaje autoregresivo basico: predice el siguiente caracter dada una secuencia de hasta 256 caracteres.
- Reproduccion de patrones superficiales del corpus: palabras frecuentes, estructura de versos y puntuacion.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues: el vocabulario y la distribucion aprendida estan limitados al corpus en ingles.
- No incluye modo de razonamiento explicito, vision ni audio.
- Capacidad didactica: permite inspeccionar pesos, vocabulario, historial de perdida y muestras generadas para estudiar el comportamiento de un Transformer.

## Casos de uso

- Docencia de arquitecturas Transformer: el modelo sirve para que estudiantes carguen los pesos, inspeccionen la configuracion y observen como cambia la muestra generada segun el checkpoint, con una curva de validacion documentada que ilustra el sobreajuste.
- Experimentos de tokenizacion a nivel de caracter: comparar el vocabulario de caracteres con esquemas BPE o WordPiece para discutir el impacto en el tamano del embedding y en la longitud efectiva de contexto.
- Demostracion de early stopping y seleccion de checkpoint: la diferencia entre la perdida de validacion en el paso 1.250 (1,54) y en el paso 2.250 (1,81) en la variante completa permite explicar en clase por que se conserva el mejor punto y no el ultimo.
- Reproduccion de un pipeline de entrenamiento completo: el notebook L11-L13 permite reentrenar desde cero en una GPU L4 en menos de 30 minutos, util para practicas de laboratorio sobre optimizadores, learning rate y dropout.
- Analisis de sobreajuste en corpus pequenos: con 1,1 millones de caracteres y 71 millones de parametros, la variante completa es un caso de estudio controlado de memorizacion frente a generalizacion.
- Generacion de muestras de texto con fines ilustrativos en articulos o presentaciones sobre historia de la IA, siempre etiquetadas como salida de un modelo didactico y no como texto con significado.
- Pruebas de infraestructura de inferencia en CPU: el checkpoint de 44 MB de la variante ridotta permite validar scripts de carga (`torch.load` con `weights_only=False`) y generacion en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las perdidas de validacion del entrenamiento:

| Variante | GPU | Pasos | Duracion | Mejor paso | Perdida validacion (mejor) | Perdida validacion (ultima) |
|---|---|---|---|---|---|---|
| ridotta (10,8 M) | L4 | 2.000 | 5 min | 1.500 | 1,48 | 1,50 |
| completa (71 M) | L4 | 2.250 (early stopping) | 23 min | 1.250 | 1,54 | 1,81 |

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en ambos casos; la variante ridotta ocupa unos 44 MB en disco y la completa unos 285 MB, por lo que la huella en memoria es minima incluso en precision completa.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizo en una NVIDIA L4. Una RTX 4090, A100 o H100 es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, etc.) y tambien en CPU para inferencia interactiva.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=False`, dado que el fichero incluye configuracion, vocabulario e historial). No hay pesos en formato safetensors ni GGUF publicados, por lo que no es compatible de forma nativa con llama.cpp, Ollama, vLLM ni TGI sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada; con contexto de 256 caracteres y 10,8 M de parametros, la generacion en CPU es viable para demostraciones interactivas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Proposito |
|---|---|---|---|---|---|
| emanbuc/mini-gpt-shakespeare (ridotta) | 10,8 M | 256 caracteres | caracter | Apache 2.0 | didactico |
| emanbuc/mini-gpt-shakespeare (completa) | 71 M | 256 caracteres | caracter | Apache 2.0 | didactico |
| nanoGPT (Karpathy, referencia) | ~10-124 M segun config | variable | caracter o BPE | MIT | didactico |
| GPT-2 small | 124 M | 1.024 tokens | BPE | MIT | proposito general (legado) |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo aprende la forma del texto teatral (nombres de personajes, estructura de dialogos, palabras frecuentes), no el significado; las muestras carecen de coherencia semantica.
- Con un corpus de aproximadamente 1,1 millones de caracteres, el sobreajuste es severo, especialmente en la variante completa de 71 millones de parametros, que memoriza fragmentos del texto de entrenamiento.
- No es adecuado para ningun uso en produccion, atencion al cliente, generacion de codigo ni tareas que requieran comprension del lenguaje.
- El vocabulario esta limitado a caracteres del corpus en ingles; no procesa texto en castellano ni otros idiomas de forma significativa.
- La ventana de contexto de 256 caracteres impide mantener coherencia mas alla de unas pocas frases.
- Riesgo de alucinacion irrelevante en el sentido habitual, pero alta probabilidad de generar texto gramaticalmente plausible y semanticamente vacio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece ninguna utilidad practica fuera de la docencia y la investigacion metodologica.
- Los ficheros `.pt` requieren `torch.load(..., weights_only=False)`, lo que implica ejecucion de codigo al cargarlos; deben descargarse unicamente del repositorio oficial.
- No hay pesos en formatos estandar de inferencia (safetensors, GGUF), lo que limita su integracion en stacks de despliegue habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emanbuc/mini-gpt-shakespeare
- Repositorio del curso (codigo, notebooks y material): https://github.com/emanbuc/capire-i-transformer
- Notebook de entrenamiento L11-L13: https://github.com/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb
- Notebook de modelo preentrenado L12 en Colab: https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L12-modello-pre-addestrato.ipynb
