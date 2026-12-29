# cyttic/exp44-crnn-mishneh-ft-selftrain-f0-seed44

## Resumen

El modelo `exp44-crnn-mishneh-ft-selftrain-f0-seed44`, publicado por el usuario `cyttic`, es un lector HTR (Handwritten Text Recognition) basado en una arquitectura CRNN con cabecera CTC, entrenado para transcribir lineas manuscritas en escritura sefardi del siglo XV. Forma parte del experimento exp44, que evalua un metodo de autoentrenamiento sobre paginas no etiquetadas: el modelo se afina (finetune) a partir del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44` con seed 44 y fold 0.

El modelo se ha especializado en un unico manuscrito, el *Mishneh Torah* conservado en la British Library (Or. 10037), y se ha entrenado con 154 lineas transcritas de 2 paginas mas 269 lineas adicionales cuyas etiquetas fueron generadas por el modelo previo de 2 paginas. Sobre las paginas de desarrollo (2 paginas, 152 lineas) reporta CER 0.0306 y WER 0.1351 en decodificacion greedy.

Su relevancia es acotada pero metodologicamente interesante: demuestra hasta donde llega el autoentrenamiento con muy pocas lineas etiquetadas en un dominio manuscrito concreto. No es un modelo de proposito general; es un artefacto de investigacion con un dominio de aplicacion muy restringido y sin datasets publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (lector de lineas manuscritas) |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (escritura hebrea manuscrita sefardi, segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN (Convolutional Recurrent Neural Network) con perdida CTC, un diseno clasico en HTR de lineas: una pila convolucional extrae caracteristicas de la imagen de la linea y una capa recurrente modela la secuencia antes de la decodificacion CTC. El checkpoint tiene aproximadamente 5,33 millones de parametros, un tamano propio de modelos de lectura de lineas, no de un LLM.

El entrenamiento corresponde al run `b_f0_ft_s44` del experimento exp44: finetune desde `cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44` con seed 44 y fold 0. Los datos son 154 lineas transcritas de 2 paginas mas 269 lineas de otras paginas cuyas etiquetas fueron leidas por el modelo de 2 paginas (metodo de autoentrenamiento con paginas no etiquetadas). Las transcripciones provienen del HTR Winter School 2025, grupo de hebreo liderado por Bianca Plattner (CC BY-SA 4.0), y las imagenes del manuscrito *Mishneh Torah* de la British Library / National Library of Israel, proyecto Ktiv. No se publican ni las imagenes de lineas ni los conjuntos sinteticos.

## Capacidades

- Transcripcion de lineas manuscritas en escritura sefardi del manuscrito *Mishneh Torah* (British Library Or. 10037).
- Salida mediante decodificacion CTC (greedy en la evaluacion reportada).
- Especifico de un dominio y un unico manuscrito; no es un modelo de proposito general.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidad multilingue generica.
- No se documentan capacidades de vision fuera de la lectura de lineas manuscritas.

## Casos de uso

- Transcripcion asistida de lineas concretas del *Mishneh Torah* (Or. 10037): util para generar transcripciones preliminares sobre las paginas del manuscrito, con CER 0.0306 en las paginas de desarrollo.
- Investigacion en HTR con pocos datos: sirve como punto de partida para reproducir el metodo de autoentrenamiento con paginas no etiquetadas sobre otros manuscritos similares.
- Evaluacion de metodos de autoetiquetado: permite comparar el efecto de anadir 269 lineas con etiquetas generadas por un modelo previo frente a usar solo las 154 lineas transcritas.
- Formacion de pipelines de transcripcion de colecciones sefardies: puede usarse como componente de lectura de lineas dentro de un flujo de digitalizacion de manuscritos hebreos medievales.
- Reentrenamiento y ajuste fino: el checkpoint permite continuar el finetune con nuevas lineas transcritas del mismo manuscrito u otros de caracteristicas paleograficas cercanas.
- Analisis cualitativo de errores en escritura sefardi: el checkpoint y sus metricas (CER/WER) permiten estudiar que caracteres o palabras del manuscrito generan mas confusiones.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.0306 | 2 paginas de desarrollo (152 lineas), greedy |
| WER | 0.1351 | 2 paginas de desarrollo (152 lineas), greedy |

No se han publicado resultados contegetibles frente a otros modelos en la informacion disponible; los datos anteriores son los unicos reportados en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo tiene 5.329.926 parametros, por lo que la inferencia cabe previsiblemente en CPU y en GPUs consumer de gama baja, aunque no se publican cifras de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: previsiblemente si, por el tamano del checkpoint (5,3 M de parametros), aunque no se indica cual.
- Opciones de despliegue: no disponibles. Al ser un CRNN CTC y no un LLM, no aplica vLLM ni llama.cpp; se requiere un runtime compatible con el codigo de CRNN del autor, no aportado en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se aportan modelos comparables de HTR hebreo ni resultados frente a ellos en la informacion disponible.

## Limitaciones y advertencias

- Modelo especifico de un unico manuscrito (*Mishneh Torah*, British Library Or. 10037); no se ha demostrado su generalizacion a otros manuscritos.
- Entrenado con solo 154 lineas transcritas mas 269 lineas autoetiquetadas, lo que limita su robustez fuera de las paginas de desarrollo.
- Las imagenes de lineas y los conjuntos sinteticos no estan publicados, por lo que la evaluacion y la reproduccion completas no son posibles desde el repositorio.
- Las transcripciones de origen tienen licencia CC BY-SA 4.0 (HTR Winter School 2025, grupo de hebreo), distinta de la licencia MIT del caso; conviene revisar la redistribucion de datos derivados.
- No se documentan sesgos, riesgo de alucinacion ni comportamiento multilingue; el dominio es texto manuscrito hebreo sefardi.
- El repo tiene tamano 0.0 GB en el Hub, sin descargas ni likes, y no se indica pipeline; para uso en produccion faltan detalles de preprocesado de imagen y de decodificacion.
- La licencia MIT permite uso comercial, pero la falta de documentacion de dependencias y datos puede complicar su despliegue en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f0-seed44
- Repositorio de transcripciones (HTR School Vienna 2025, hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Checkpoint base del finetune: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44
- Manuscrito de origen: *Mishneh Torah*, London, The British Library, Or. 10037 (proyecto Ktiv, British Library / National Library of Israel)
