# cyttic/exp44-crnn-mishneh-pre-k2-f0

## Resumen

`exp44-crnn-mishneh-pre-k2-f0` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic en el marco del experimento exp44, orientado a la lectura automatica de manuscritos hebreos medievales. Concretamente, se trata de la ejecucion `a_f0_pre_s42`: una red neuronal convolucional recurrente (CRNN) con funcion de perdida CTC, entrenada desde cero con semilla 42 sobre el pliegue 0 de validacion cruzada.

El modelo se ha entrenado con 50.000 lineas sinteticas generadas localmente (conjunto `mt_glyph_a_f0_50k`) para transcribir el manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardi). Forma parte de una metodologia de "paginas sin etiquetar" que combina datos sinteticos con un pequeno conjunto de paginas de desarrollo.

Su relevancia es acotada pero real para la comunidad de humanidades digitales: demuestra un flujo completo de entrenamiento de un lector CTC para escritura hebrea historica, con 5,33 millones de parametros, pesos en safetensors y licencia MIT. No obstante, los resultados reportados por el autor son modestos (CER 0,2950 y WER 0,9229 sobre 152 lineas de desarrollo) y el repositorio no publica datos de entrenamiento ni imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura hebrea sefardi; el catalogo Hub no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con CTC, un diseno clasico en reconocimiento de texto en imagenes: una pila convolucional extrae rasgos de la imagen de linea y una capa recurrente modela la secuencia antes de una cabeza de clasificacion por caracter con perdida CTC. El modelo se entrena *from scratch*, sin inicializacion desde un backbone preentrenado, con semilla 42 y sobre el pliegue 0 de una validacion cruzada.

Los datos de entrenamiento son 50.000 lineas sinteticas del conjunto local `mt_glyph_a_f0_50k`, generadas para imitar la escritura sefardi del manuscrito *Mishneh Torah* (London, The British Library, Or. 10037, siglo XV). Las transcripciones de referencia proceden del grupo de hebreo de la HTR Winter School 2025 (liderado por Bianca Plattner, repositorio `HTR-School-Vienna/2025-hebrew`, licencia CC BY-SA 4.0), y las imagenes del proyecto "Ktiv" de la British Library y la National Library of Israel. El autor no detalla el numero de tokens, la composicion del dataset mas alla del recuento de lineas ni si se aplico ajuste fino posterior con DPO o RLHF; no se menciona ninguna innovacion tecnica destacable como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de lineas de texto manuscrito en escritura hebrea sefardi mediante decodificacion CTC.
- Reconocimiento a nivel de caracter y de palabra a partir de imagenes de linea.
- Modelo especializado en un unico dominio: el manuscrito *Mishneh Torah* (Or. 10037) y su estilo caligrafico.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas ni modo de pensamiento, audio o video.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos medievales: el modelo puede procesar imagenes de linea del *Mishneh Torah* (Or. 10037) y producir transcripciones candidatas que un paleografo revisa y corrige. Es adecuado porque esta entrenado especificamente sobre ese estilo caligrafico y ese tipo de linea.
- Generacion de transcripciones iniciales para proyectos de humanidades digitales: permite obtener un borrador automático de 152 lineas de desarrollo en minutos, reduciendo el coste de la transcripcion manual aunque el WER reportado (0,9229) exija revision intensiva.
- Linea base de investigacion en HTR: sirve como referencia reproducible (semilla 42, pliegue 0, arquitectura CRNN CTC) para comparar metodos de datos sinteticos frente a etiquetado real en el mismo corpus.
- Experimentos de aumento de datos sinteticos: el modelo valida si 50.000 lineas sinteticas de una fuente concreta (`mt_glyph_a_f0_50k`) son suficientes para aprender un alfabeto y estilo caligrafico nuevos.
- Docencia y formacion en HTR: por su tamano reducido (5,33 millones de parametros) y licencia MIT, es adecuado para ensenar el pipeline CRNN+CTC en un taller de reconocimiento de escritura historica.
- Reutilizacion como preentrenamiento para otras obras hebreas: los pesos MIT pueden servir de punto de partida para ajuste fino en manuscritos con alfabeto y ductus similares, aunque no hay resultados publicados que avalen la transferencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (character error rate) | 0,2950 | Paginas de desarrollo (2 paginas, 152 lineas, decodificacion greedy) |
| WER (word error rate) | 0,9229 | Paginas de desarrollo (2 paginas, 152 lineas, decodificacion greedy) |

No se han publicado mMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible; no aplican a un modelo HTR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,33 millones de parametros en precision completa el modelo ocupa del orden de decenas de megabytes, pero no se ha publicado una medicion.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos unos pocos gigabytes de memoria deberia ejecutar la inferencia.
- Cabe en GPU de consumo: si, por el recuento de parametros, aunque no hay confirmacion publicada de requisitos concretos.
- Opciones de despliegue: no disponible; al ser un CRNN con CTC fuera del catalogo de arquitecturas de transformers, no se garantiza soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-k2-f0 | 5.329.926 | no disponible | HTR hebreo (CRNN+CTC) | MIT | Hugging Face, pesos safetensors |
| Modelos HTR historicos basados en transformadores (Kraken, TrOCR, por ejemplo) | no disponible | no disponible | HTR generalista | variables | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparativa queda limitada a la tabla anterior.

## Limitaciones y advertencias

- El WER de 0,9229 sobre 152 lineas indica que la calidad de transcripcion a nivel de palabra es muy baja; no es apto para transcripcion automatica sin revision humana intensa.
- El CER de 0,2950 implica que cerca del 30 % de los caracteres se reconocen con error en el conjunto de desarrollo.
- La evaluacion se hizo sobre solo 2 paginas y 152 lineas en modo greedy, por lo que la precision estimada tiene alta incertidumbre y no incluye busqueda de haz.
- El modelo esta entrenado para un unico manuscrito y estilo caligrafico; no hay evidencia de generalizacion a otros textos hebreos.
- No se publican las imagenes ni los conjuntos sinteticos de entrenamiento, lo que dificulta reproducir el entrenamiento.
- Riesgo de sesgo y de alucinacion: no se han caracterizado; al ser un modelo CTC de reconocimiento, sus errores se manifiestan como sustituciones u omisiones de caracteres.
- Restricciones de licencia: la licencia del modelo es MIT y permite uso comercial, pero las transcripciones de origen son CC BY-SA 4.0 y las imagenes pertenecen a la British Library y la National Library of Israel, con sus propias condiciones que deben respetarse al uso.
- El repositorio aparece con 0 descargas y 0 likes, y el tamano declarado es de 0,0 GB, lo que sugiere que los archivospueden no estar subidos o no ser consistentes con los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0
- Repositorio de transcripciones de la HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes del manuscrito): no disponible como URL directa en la informacion proporcionada
