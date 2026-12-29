# cyttic/exp44-crnn-mishneh-pre-unlab-f1

## Resumen

`exp44-crnn-mishneh-pre-unlab-f1` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con una arquitectura CRNN con decodificación CTC. Lo publica el usuario cyttic en Hugging Face y corresponde al experimento `exp44` (método de páginas sin etiquetar), run `c_f1_pre_s42`, fold 1, con preentrenamiento desde cero y semilla 42.

El modelo está especializado en escritura manuscrita hebrea sefardí: se ha entrenado sobre 50.000 líneas sintéticas del conjunto local `mt_glyph_c_f1_50k` y se evalúa sobre el manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV). No es un modelo de lenguaje generativo ni tiene capacidades de razonamiento, tool calling o conversación: su única función es transcribir imágenes de líneas manuscritas a texto.

Es relevante en el ámbito de las humanidades digitales y la preservación documental, donde los corpus hebreos manuscritos están poco cubiertos por los HTR comerciales. El modelo tiene 5.329.926 parámetros de pesos y se distribuye en formato safetensors bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para lineas de texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura manuscrita hebrea) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificacion CTC, un esquema clasico en HTR: capas convolucionales que extraen caracteristicas de la imagen de la linea, seguidas de capas recurrentes que modelan la secuencia y una cabeza CTC que emite la transcripcion sin necesidad de alineamiento caracter a caracter. El numero de parametros es bajo (unos 5,3 millones), coherente con un modelo ligero entrenable desde cero en un unico equipo.

El entrenamiento parte de pesos aleatorios ("pretrain from scratch") y utiliza 50.000 lineas sinteticas generadas localmente (`mt_glyph_c_f1_50k`). El run corresponde a la variante `c_f1_pre_s42` del experimento `exp44`, que investiga el metodo de paginas sin etiquetar; se trata del fold 1 con semilla 42. Las imagenes de linea originales y los conjuntos sinteticos no se publican en el repositorio. Las transcripciones de referencia proceden del HTR Winter School 2025, grupo de hebreo (liderado por Bianca Plattner), y las imagenes del proyecto "Ktiv" de la British Library y la National Library of Israel. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de lineas, mediante transcripcion secuencial con CTC.
- Especializacion en escritura hebrea sefardi de epoca medieval (manuscrito *Mishneh Torah*, siglo XV).
- Entrenamiento sobre datos sinteticos de glifos (`mt_glyph_c_f1_50k`), lo que permite generar lineas de entrenamiento sin anotacion manual.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling, function calling ni uso como agente.
- No es multilingue: no hay datos que indiquen soporte de otros idiomas o alfabetos.
- No presenta modo "thinking" ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de manuscritos hebreos medievales: el modelo transcribe imagenes de lineas de codices sefardies a texto, reduciendo el trabajo manual de paleografos en proyectos de catalogacion.
- Investigacion en humanidades digitales: permite procesar corpus hebreos no transcritos para analisis linguistico, busqueda de textos y estudios comparativos entre manuscritos.
- Asistencia a la transcripcion humana: al generar una primera hipotesis de transcripcion, el revisor humano corrige en lugar de transcribir desde cero, acelerando el flujo de trabajo en proyectos tipo HTR Winter School.
- Experimentacion con metodos de aprendizaje con paginas sin etiquetar: el run `exp44` sirve de referencia reproducible para investigar tecnicas de preentrenamiento sintetico y evaluacion por folds.
- Preservacion y acceso en bibliotecas: instituciones como la British Library o la National Library of Israel pueden integrarlo en pipelines de digitalizacion masiva de fondos hebreos.
- Benchmarking de HTR hebreo: al fijar semilla, fold y conjunto sintetico, el modelo actua como linea base para comparar futuras variantes de arquitectura CRNN o tecnicas de aumento de datos en este dominio.
- Aplicaciones docentes: sirve como ejemplo didactico de un pipeline CRNN-CTC completo con generacion de datos sinteticos para alfabetos y escrituras poco representadas.

## Benchmarks y rendimiento

El unico dato de evaluacion publicado en la model card es el rendimiento en el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0.2365 |
| WER (word error rate) | 0.8649 |

No se han publicado otros resultados de benchmarks en la informacion disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,3 millones de parametros, la huella en memoria es minima (del orden de decenas de MB en precisión completa), aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; no se requiere A100, H100 ni aceleradores de datacenter.
- Cabe en GPU consumer (y en CPU) sin problemas; no disponible la estimacion especifica por modelo.
- Opciones de despliegue: no disponible. El repo solo publica pesos safetensors; no consta integracion con vLLM, llama.cpp, Ollama, TGI ni pipelines de Hugging Face, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se enumeran modelos alternativos de HTR hebreo ni se ofrecen datos comparativos.

## Limitaciones y advertencias

- Calidad de transcripcion limitada: un CER de 0.2365 y un WER de 0.8649 sobre desarrollo indican un error alto; el modelo no produce transcripciones directamente publicables sin revision humana.
- Evaluacion reducida: los resultados provienen de solo 2 paginas y 152 lineas con decodificacion greedy, por lo que la variabilidad es alta y la generalizacion a otros manuscritos es incierta.
- Dominio estrecho: entrenado con un unico conjunto sintetico y evaluado en un unico manuscrito; no hay evidencia de rendimiento en otras manos, epocas o alfabetos.
- Datos no publicados: ni las imagenes de linea ni los conjuntos sinteticos estan disponibles, lo que dificulta la reproducibilidad completa de los resultados.
- Riesgo de sesgo de dominio: el sesgo hacia la escritura sefardi del ejemplar evaluado puede degradar el rendimiento fuera de ese estilo caligrafico.
- Licencia MIT en el modelo, pero las transcripciones de referencia tienen licencia CC BY-SA 4.0 y las imagenes pertenecen a la British Library / National Library of Israel; el uso comercial de derivados debe respetar esas condiciones.
- No apto para usos fuera de HTR (no es un modelo generativo ni conversacional).
- Sin informacion sobre idiomas, cuantizaciones o metodos de despliegue: cualquier integracion en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f1
- Repositorio de transcripciones HTR Winter School 2025 (grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto "Ktiv" (British Library / National Library of Israel): no se proporciona URL directa en la informacion disponible.
