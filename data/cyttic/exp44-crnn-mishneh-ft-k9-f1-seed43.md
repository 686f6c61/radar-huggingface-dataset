# cyttic/exp44-crnn-mishneh-ft-k9-f1-seed43

## Resumen

`exp44-crnn-mishneh-ft-k9-f1-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una arquitectura CRNN con cabeza CTC, publicado por el usuario `cyttic`. Se trata de un ajuste fino (*fine-tuning*) del modelo `cyttic/exp44-crnn-mishneh-pre-k9-f1-seed43` (seed 43, fold 1) sobre 684 lineas transcritas de 9 paginas de un segundo manuscrito, dentro del experimento denominado `exp44` y del metodo de "paginas sin etiquetar" (*unlabelled-pages method*).

El modelo esta especializado en la lectura de escritura hebrea sefardi del siglo XV: concretamente un manuscrito del *Mishneh Torah* conservado en la British Library (Or. 10037). El autor reporta sobre el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion voraz/*greedy*) un CER de 0,0243 y un WER de 0,1100. Es relevante para la comunidad de humanidades digitales y HTR porque documenta un flujo de trabajo reproducible de ajuste fino con pocos datos etiquetados (~684 lineas) y evalua su transferencia a un segundo manuscrito.

El repositorio tiene un tamano de 0,0 GB, 5.329.926 parametros segun los metadatos del Hub, licencia MIT y pesos en formato safetensors. No se proporcionan idiomas declarados ni pipeline en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre texto hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con perdida CTC para el reconocimiento de lineas manuscritas: una pila de capas convolucionales extrae caracteristicas de la imagen de la linea y una parte recurrente modela la secuencia antes de la decodificacion CTC. Se trata de un ajuste fino desde el checkpoint `exp44-crnn-mishneh-pre-k9-f1-seed43`, ejecutado con seed 43 sobre el *fold* 1.

Los datos de entrenamiento son 684 lineas transcritas de 9 paginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardi). Las transcripciones proceden del HTR Winter School 2025, grupo de hebreo (liderado por Bianca Plattner) bajo licencia CC BY-SA 4.0, y las imagenes del proyecto "Ktiv" de la British Library y la National Library of Israel. El modelo forma parte de un experimento sobre el metodo de paginas sin etiquetar (`exp44`), aplicado como prueba en un segundo manuscrito. No se reportan datos sobre RLHF/DPO ni sobre el numero total de tokens o pasos de entrenamiento; las imagenes de lineas y los conjuntos sinteticos no se publican en el repositorio.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre escritura hebrea sefardi.
- Transcripcion de texto hebreo historico con perdida CTC y decodificacion voraz.
- Evaluacion cuantitativa limitada: CER 0,0243 y WER 0,1100 en el conjunto de desarrollo (2 paginas, 152 lineas).
- Ajuste fino reproducible mediante semilla y *fold* documentados (seed 43, fold 1).
- No se documentan capacidades de generacion libre, tool calling, agentes, razonamiento multistep, vision general ni audio.

## Casos de uso

- Digitalizacion masiva de manuscritos hebreos historicos: el modelo transcribe lineas individuales a texto, adecuado por su baja tasa de error de caracteres (CER ~0,024) en manuscritos de escritura sefardi similar.
- Procesos de HTR en bibliotecas y archivos: integrable como lector de lineas en pipelines de digitalizacion que segmentan paginas y alimentan imagenes de linea al modelo.
- Investigacion filologica y critica textual: permite obtener transcripciones preliminares con coste manual reducido antes de la revision humana.
- Entrenamiento con pocos datos: sirve como referencia metodologica para ajustar un lector CRNN-CTC sobre un corpus pequeno (684 lineas) y evaluar la transferencia a paginas nuevas.
- Generacion de datos de entrenamiento: las transcripciones producidas pueden servir como pseudoetiquetas en esquemas de aprendizaje semi-supervisado (metodo de paginas sin etiquetar).
- Reproducibilidad cientifica: el checkpoint documenta semilla y fold concretos, util para replicar experimentos de comparacion entre configuraciones.
- Educacion y formacion en HTR: ejemplo practico de fine-tuning de un lector CRNN-CTC para el colectivo del HTR Winter School.

## Benchmarks y rendimiento

El autor reporta evaluacion sobre el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion *greedy*):

| Conjunto | Metrica | Valor |
|---|---|---|
| Desarrollo (2 paginas, 152 lineas) | CER | 0,0243 |
| Desarrollo (2 paginas, 152 lineas) | WER | 0,1100 |

No se han publicado resultados comparativos adicionales (por ejemplo frente a otros modelos o en conjuntos de test independientes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 5.329.926 parametros los pesos ocupan aproximadamente 21 MB en fp32 (unos 11 MB en fp16/bf16), de modo que el modelo cabe en CPU y en cualquier GPU moderna.
- GPU recomendadas: no se especifican; el tamano permite ejecucion en GPU consumer como RTX 3060/4060/4090 e incluso en CPU.
- Cabe en GPU consumer: si, por el tamano de pesos (del orden de megabytes), aunque el coste real lo domina el preprocesado de las imagenes de linea.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no son aplicables a un CRNN-CTC de vision; el despliegue tipico seria mediante PyTorch y safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp44-crnn-mishneh-ft-k9-f1-seed43` | 5.329.926 | no disponible | CER 0,0243 / WER 0,1100 (dev) | MIT | repositorio Hugging Face |
| `cyttic/exp44-crnn-mishneh-pre-k9-f1-seed43` | no disponible | no disponible | no disponible | MIT (checkpoint previo del mismo experimento) | Hugging Face |
| Otros modelos HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables en la informacion proporcionada; el unico pariente conocido es el checkpoint de partida del mismo experimento.

## Limitaciones y advertencias

- Modelo especializado unicamente en escritura hebrea sefardi de un manuscrito concreto (*Mishneh Torah*, Or. 10037); no se garantiza su rendimiento en otros manuscritos, generos ni escrituras.
- Las evaluaciones reportadas se limitan al conjunto de desarrollo (2 paginas, 152 lineas); no hay resultados en test independiente ni validacion cruzada completa en la informacion disponible.
- Sesgos desconocidos; no se documentan analisis de sesgo.
- Riesgo de alucinacion ligado a la decodificacion CTC: palabras plausibles pero incorrectas son posibles, especialmente con cambios de escritura o degradaciones de imagen.
- No se publican idiomas declarados ni pipeline; la integracion debe hacerse por inferencia directa del checkpoint.
- Licencia MIT del modelo, pero las transcripciones usadas para el entrenamiento proceden de un recurso con licencia CC BY-SA 4.0 (HTR Winter School 2025, grupo de hebreo) y las imagenes pertenecen a la British Library / National Library of Israel; revisar obligaciones de atribucion y comparticion derivadas de los datos antes de uso comercial.
- Las imagenes de lineas y los conjuntos sinteticos no se publican, lo que limita la reproducibilidad completa de los resultados.
- Repositorio sin descargas ni likes registrados; no hay evidencia de uso en produccion ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f1-seed43
- Checkpoint previo (fine-tuning): https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f1-seed43
- Transcripciones HTR Winter School 2025, grupo de hebreo: https://github.com/HTR-School-Vienna/2025-hebrew
- Manuscrito: *Mishneh Torah*, London, The British Library, Or. 10037 (proyecto "Ktiv", British Library / National Library of Israel)
