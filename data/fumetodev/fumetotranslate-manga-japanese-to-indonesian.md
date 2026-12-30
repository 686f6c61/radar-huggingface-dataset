# fumetodev/fumetotranslate-manga-japanese-to-indonesian

## Resumen

FumetoTranslate Manga Japanese → Indonesian es un modelo de traduccion automatica especializado en dialogo de manga, desarrollado por el usuario fumetodev y publicado en Hugging Face. Traduce texto japones a indonesio bloque a bloque, devolviendo una traduccion por cada bloque de texto de entrada, lo que permite reinsertar cada resultado en su bocadillo original. El modelo combina un codificador japones de 25 capas basado en ModernBERT-ja-310m con un decodificador Transformer de cuatro capas y un vocabulario indonesio de 16.000 piezas, sumando aproximadamente 391 millones de parametros.

Su relevancia practica reside en que esta disenado para ejecutarse en CPU mediante ONNX Runtime, con una version INT8 de 460 MB que rinde practicamente igual que la FP32 (54,40 frente a 54,43 chrF++ en la evaluacion del autor). Incluye dos modos de operacion: modo pagina, que aprovecha el dialogo circundante para resolver sujetos omitidos y ajustar el tono, y modo linea, que traduce cada bloque de forma independiente. Es el companero indonesio de FumetoTranslate para japones → ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: codificador Transformer de 25 capas (ModernBERT-ja-310m) + decodificador Transformer de 4 capas |
| Parametros totales | ~391 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de procesamiento de 256 tokens por pagina; 126 tokens maximos por bloque de entrada |
| Tipos de cuantizacion | INT8 y FP32 (exportaciones ONNX) |
| Idiomas soportados | Japones (ja) e indonesio (id) |
| Licencia | No disponible para el modelo; el aviso MIT del codificador original ModernBERT-ja-310m se incluye en el repositorio |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `encoder.onnx`, `decoder.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder. El codificador es un Transformer de 25 capas derivado de sbintuitions/modernbert-ja-310m, que procesa el texto japones empaquetado con tokens especiales (`<s>`, `<sep>`, `</s>` con IDs 1, 4 y 2). El decodificador es un Transformer de cuatro capas con atencion cruzada hacia las salidas del codificador y un vocabulario indonesio de 16.000 piezas entrenado con SentencePiece. La implementacion utiliza beam search (tamano de haz 4 por defecto) con haz independiente por linea y actualizacion de cache; cada ventana se codifica una sola vez y el decodificador traduce en paralelo las lineas objetivo.

Una innovacion destacable es el mecanismo de posicion relativa por linea: para cada haz activo se calcula `rel[s] = clip(line(s) - target_line, -5, 5) + 5`, de modo que el decodificador sabe a que linea del bloque corresponde cada token del codificador. El codificador expone ademas `mem_bias[1,1,1,S+2]` y cuatro pares de tensores de atencion cruzada (`cross_k{i}`, `cross_v{i}`) de forma `[1,12,S+2,64]`, con dos posiciones extra que son slots de memoria aprendidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Traduccion japones → indonesio de dialogo de manga, bloque a bloque, con una traduccion por bloque de entrada.
- Modo pagina: utiliza el dialogo circundante para inferir sujetos omitidos y elegir el tono adecuado.
- Modo linea: traduce cada bloque de forma independiente, util para bocadillos sueltos o fragmentos no relacionados.
- Procesamiento por ventanas para paginas de mas de 256 tokens y gestion de bloques de hasta 126 tokens de entrada.
- Ejecucion local en CPU con ONNX Runtime, sin necesidad de GPU.
- Interfaz de linea de comandos (`run.py`) y API de Python (`Translator`, `translate_page`, `translate`).
- No dispone de tool calling, soporte de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de manga por aficionados: el modo pagina permite traducir una pagina completa de dialogo japones en orden de lectura y reinsertar cada traduccion en su bocadillo, con un coste de 38 ms por pagina en INT8 sobre CPU de cuatro hilos.
- Escaneo y localizacion editorial: integrar el modelo en un pipeline OCR → ordenacion de bloques → traduccion → maquetacion para producir versiones en indonesio de forma semiautomatica, aprovechando que el modelo devuelve una traduccion alineada por bloque.
- Lectura asistida en tiempo real: al ejecutarse en CPU con 460 MB de descarga, puede desplegarse en portatiles sin GPU para traducir dialogos mientras se lee, usando `--beam 1` para reducir latencia.
- Traduccion de novelas ligeras y narrativa corta: el modo pagina y el procesamiento por ventanas permiten traducir narraciones divididas en parrafos, siempre que se respete el limite de 126 tokens por bloque.
- Herramientas de escritorio y extensiones: la API de Python (`Translator`, `translate_page`) facilita incrustar el modelo en aplicaciones de lectura o visores de manga sin depender de servicios en la nube.
- Evaluacion de calidad de traduccion en investigacion: el par japones-indonesio es poco cubierto por modelos generalistas; este modelo ofrece una linea base reproducible con metricas chrF++ publicadas (54,40 INT8, 54,43 FP32) para comparar alternativas.

## Benchmarks y rendimiento

| Exportacion ONNX | chrF++ modo pagina |
|---|---:|
| INT8 | 54,40 |
| FP32 | 54,43 |

Evaluacion sobre dialogo de manga reservado con beam size 4. El autor advierte que chrF++ puede penalizar alternativas naturales (por ejemplo, *Makasih!* frente a *Terima kasih!*) y no detectar errores sobre quien realiza la accion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta pensado para ejecucion en CPU con ONNX Runtime.
- Version INT8: 460 MB de descarga; version FP32: 1,64 GB.
- GPU recomendadas: no disponible; no se documenta uso en GPU.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 2,1 GB, pero solo es necesario descargar una carpeta (int8 o fp32).
- Opciones de despliegue: ONNX Runtime con el script `run.py` incluido, o mediante la API de Python (`Translator`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en CPU de cuatro hilos, el ejemplo de tres bloques tarda una mediana de 38 ms por pagina en INT8 y 68 ms en FP32 (11 ejecuciones en caliente, excluyendo carga y descarga). Respuestas mas largas requieren mas pasos de decodificacion. Se puede ajustar con `--threads` y `--beam 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FumetoTranslate Manga ja → id | ~391 M | 256 tokens/pagina | Traduccion manga ja → id en CPU (ONNX) | No disponible | Hugging Face (fumetodev) |
| FumetoTranslate Manga ja → en | No disponible | No disponible | Traduccion manga ja → en en CPU | No disponible | Hugging Face (fumetodev) |
| ModernBERT-ja-310m (modelo base) | ~310 M | No disponible | Codificador de lenguaje japones | MIT (segun aviso incluido) | Hugging Face (sbintuitions) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque y disponibilidad.

## Limitaciones y advertencias

- El modelo solo lee texto japones: no procesa imagenes ni detecta expresiones faciales, posiciones de hablantes u otras claves visuales; el OCR y la ordenacion de bloques en orden de lectura deben hacerse antes.
- Un orden de lectura incorrecto puede cambiar el significado de una respuesta.
- Conviene revisar nombres propios, honorificos, pronombres, onomatopeyas y dialogos con hablantes ambiguos.
- El ejecutor conserva solo los primeros 126 tokens de cada bloque; las narraciones muy largas deben dividirse en fronteras de frase.
- Las paginas de mas de 256 tokens se procesan por ventanas, de modo que lineas lejanas pueden quedar fuera del contexto actual.
- chrF++ puede penalizar traducciones naturales alternativas y no detecta errores de atribucion de acciones.
- La licencia del modelo no esta disponible; antes de un uso comercial debe verificarse con el autor. El aviso MIT cubre unicamente el codificador original ModernBERT-ja-310m.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al ser un modelo de traduccion pequeno y especializado, se recomienda supervision humana en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fumetodev/fumetotranslate-manga-japanese-to-indonesian
- Modelo companero japones → ingles: https://huggingface.co/fumetodev/fumetotranslate-manga-ja-translator
- Modelo base ModernBERT-ja-310m: https://huggingface.co/sbintuitions/modernbert-ja-310m
- ONNX Runtime: https://onnxruntime.ai/
