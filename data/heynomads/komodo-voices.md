# heynomads/komodo-voices

## Resumen

Komodo voices es un conjunto de seis voces sinteticas en ingles para sintesis de voz (text-to-speech) orientado a la narracion de audiolibros, desarrollado por heynomads. Cada voz parte de un ajuste fino sobre el modelo base StyleTTS2-LibriTTS de yl4579 y se distribuye como un modelo de 107 millones de parametros y unos 216 MB por voz, con salida a 24 kHz. El repo completo ocupa 1,3 GB y se publica bajo el ecosistema de la libreria `komodo-tts`.

El problema que resuelve es la clonacion de estilo de narradores reales con un coste de computo muy bajo: las seis voces (willow, heron, granite, basalt, timber y maple) se entrenaron a partir de grabaciones de voluntarios que leen libros de dominio publico, y el modelo aprende a imitar su estilo de lectura sin necesitar grandes presupuestos de entrenamiento ni GPUs de datacenter. Se ofrecen tres estilos de lectura (lively, steady y calm) sobre una misma voz y un mismo texto.

Su relevancia actual radica en la combinacion de tamano reducido, despliegue en local ("on-device") y un modelo de licencia dual que separa las condiciones del modelo base StyleTTS2 de las del conjunto de datos de entrenamiento. La model card incluye muestras de audio comparativas entre cada narrador real y la voz generada por Komodo para las mismas frases, lo que permite evaluar la fidelidad de la imitacion de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (ajuste fino de yl4579/StyleTTS2-LibriTTS) |
| Parametros totales | 107 millones por voz |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS; no se especifica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | `other` / `styletts2-terms-and-cc-by-4.0-data` (terminos de StyleTTS2 y CC BY 4.0 para los datos) |
| Formato de pesos | safetensors (repo de 1,3 GB; ~216 MB por voz) |
| Frecuencia de muestreo de salida | 24 kHz |
| Numero de voces | 6 (willow, heron, granite, basalt, timber, maple) |
| Estilos de lectura | 3 (lively por defecto, steady, calm) |
| Libreria de inferencia | `komodo-tts` |

## Arquitectura y entrenamiento

Komodo voices se basa en StyleTTS2, un sistema de sintesis de voz de extremo a extremo que combina codificacion de estilo con un sintetizador neuronal para generar habla natural con control sobre el estilo de locucion. Sobre el checkpoint original de StyleTTS2-LibriTTS (entrenado con el corpus LibriTTS en ingles), heynomads realiza ajustes finos para cada una de las seis voces, utilizando como fuente de datos el conjunto MikhailT/hifi-tts, compuesto por grabaciones de lectores voluntarios de libros de dominio publico.

La model card detalla que el modelo aprendio a partir de las grabaciones de cada narrador y que las frases utilizadas en las demos comparativas (narrador real frente a Komodo) no se vieron durante el entrenamiento, lo que sirve como evidencia de generalizacion. No se especifican en la informacion disponible el numero exacto de tokens de audio de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO, lo que resulta esperable en un sistema de TTS donde esas tecnicas no son habituales. Tampoco se documentan innovaciones tecnicas adicionales al ajuste fino del modelo base.

## Capacidades

- Sintesis de voz en ingles a 24 kHz con seis voces diferenciadas: tres voces britanicas (willow, heron, granite y basalt —dos mujeres y dos hombres—) y dos voces americanas (timber, hombre; maple, mujer).
- Control del estilo de lectura: `lively` (por defecto), `steady` y `calm`, aplicable a cualquier voz y texto.
- Orientado a narracion de audiolibros: la model card lo presenta explicitamente como voces que "leen como narradores de audiolibros".
- Ejecucion en local: el tamano de 216 MB por voz y 107M de parametros permite inferencia en CPU o GPUs de consumo.
- Inferencia por linea de comandos: la libreria `komodo-tts` expone el comando `komodo say "texto" -v <voz>`.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso, dado que es un modelo puramente de TTS.

## Casos de uso

- Narracion de audiolibros en local: el modelo esta disenado precisamente para producir voz de narrador; con 216 MB por voz se puede generar capitulos completos en portatiles sin conexion a servicios en la nube.
- Prototipado de contenido editorial: un entorno de publicacion puede generar versiones de audio de articulos o boletines en ingles eligiendo entre las seis voces segun el tono (willow, ligeramente viva, frente a timber, mas lenta y grave).
- Accesibilidad web: un sitio en ingles puede integrar sintesis en el servidor o en el navegador para convertir articulos en audio mediante `komodo-tts`.
- Aplicaciones de lectura en dispositivo: lectores de EPUB en escritorio pueden incorporar las voces como voces opcionales, gracias al tamano reducido y a la ausencia de dependencia de la nube.
- Generacion de audio para contenidos educativos o blogs: se pueden producir pistas de audio con estilo `steady` o `calm` para tutoriales o resumenes hablados en ingles.
- Experimentacion academicica con TTS estilistico: al partir de StyleTTS2 y publicar la receta de entrenamiento en GitHub, sirve como punto de partida para estudios de clonacion de estilo de locucion con corpus pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unica y exclusivamente muestras de audio (comparativa entre narrador real y Komodo para la misma frase, y comparativa de los tres estilos de lectura), pero no cifras de MOS, WER u otras metricas objetivas.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta de forma explicita; por tamano (107M de parametros, ~216 MB por voz) la inferencia cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: al ser un modelo de 107M de parametros, puede ejecutarse en CPU y en GPUs de consumo (RTX 3060, RTX 4070, RTX 4090) sin problemas; el uso de GPUs de datacenter (A100, H100) no aporta ventajas para un modelo de este tamano.
- Cabe en consumer GPU: si, incluso en iGPU o CPU, aunque no se proporcionan datos de latencia.
- Opciones de despliegue: la via principal es la libreria oficial `komodo-tts` (comando `komodo say`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heynomads/komodo-voices | 107M por voz | no disponible | en | other (styletts2-terms + cc-by-4.0-data) | Hugging Face |
| yl4579/StyleTTS2-LibriTTS | no disponible | no disponible | en | no disponible en esta ficha | Hugging Face |
| no disponible (alternativas de TTS local de talla similar) | - | - | - | - | - |

La comparativa con modelos de otras familias de TTS (por ejemplo, alternativas de tamano similar o de StyleTTS2) no se puede completar con rigor porque la informacion proporcionada no incluye sus especificaciones ni licencias.

## Limitaciones y advertencias

- Solo soporta ingles: no se documenta ningun otro idioma.
- Licencia dual `other` + `styletts2-terms-and-cc-by-4.0-data`: las condiciones del modelo base StyleTTS2 (enlazadas en WEIGHTS.md del repo de GitHub) y las del conjunto de datos CC BY 4.0 deben revisarse antes de un uso comercial; no se detalla en esta ficha si el uso comercial es libre.
- Voces generadas a partir de grabaciones de voluntarios reales: el uso de la voz generada puede tener implicaciones eticas vinculadas a la identificacion de los narradores, aunque los datos citados son libros de dominio publico.
- Riesgo de alucinacion: en un modelo de TTS no aplica alucinacion de contenido semantico en el sentido LLM, pero si errores de pronunciacion, entonacion o artefactos en textos fuera del dominio (nombres propios, cifras, abreviaturas) que no se documentan.
- No se publican benchmarks objetivos (MOS, WER), por lo que la calidad percibida depende de las muestras subjetivas de la model card.
- No se documenta la longitud maxima de texto ni el modo de troceado de textos largos, que es critico para la narracion de capitulos enteros.
- No se detallan restricciones de uso de los pesos ni de atribucion obligatoria mas alla del enlace a WEIGHTS.md.

## Enlaces

- Hugging Face: https://huggingface.co/heynomads/komodo-voices
- Repositorio y receta de entrenamiento: https://github.com/heynomads/komodo-tts
- Terminos de los pesos: https://github.com/heynomads/komodo-tts/blob/main/WEIGHTS.md
- Modelo base: https://huggingface.co/yl4579/StyleTTS2-LibriTTS
- Dataset de entrenamiento: https://huggingface.co/datasets/MikhailT/hifi-tts
- Muestras de audio (rutas del repo):
  - willlow dialogo: https://huggingface.co/heynomads/komodo-voices/resolve/main/samples/willow_dialogue.mp3
  - willlow historia: https://huggingface.co/heynomads/komodo-voices/resolve/main/samples/willow_story.mp3
  - estilo lively: https://huggingface.co/heynomads/komodo-voices/resolve/main/samples/style_lively.mp3
  - estilo steady: https://huggingface.co/heynomads/komodo-voices/resolve/main/samples/style_steady.mp3
  - estilo calm: https://huggingface.co/heynomads/komodo-voices/resolve/main/samples/style_calm.mp3
