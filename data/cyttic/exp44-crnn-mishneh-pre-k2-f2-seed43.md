# cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43

## Resumen

`exp44-crnn-mishneh-pre-k2-f2-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en CRNN con decodificación CTC, desarrollado por el usuario `cyttic` y publicado en Hugging Face bajo licencia MIT. Forma parte de una serie de experimentos (`exp44`) sobre el método de «páginas sin etiquetar», y corresponde a la ejecución `a_f2_pre_s43`: entrenamiento desde cero (*pretrain from scratch*), semilla 43 y pliegue 2.

El modelo está especializado en escritura hebrea sefardí medieval, concretamente en el manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XI). Se entrenó con 50.000 líneas sintéticas generadas localmente (`mt_glyph_a_f2_50k`), sin que esas imágenes ni los conjuntos sintéticos se hayan publicado en el repositorio. Su relevancia es metodológica y de nicho: sirve como baseline reproducible y muy ligero (5,33 M de parámetros) para HTR de manuscritos hebreos con recursos escasos.

El rendimiento reportado en las páginas de desarrollo (2 páginas, 152 líneas, decodificación voraz) es de CER 0,3673 y WER 0,9636, lo que sitúa al modelo en una fase exploratoria, no en un estado listo para producción sin fine-tuning adicional. El repositorio tiene un tamaño de 0,0 GB y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; orientado a hebreo sefardi manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es del tipo CRNN con cabecera CTC, el esquema clasico para reconocimiento de lineas de texto manuscrito: extractor de caracteristicas convolucional sobre la linea de imagen y capa recurrente (RNN/LSTM, dato exacto no disponible) que predice la secuencia de caracteres. La cabeza CTC permite entrenar con transcripciones a nivel de linea sin alineamientos a nivel de caracter.

El entrenamiento se realizo «desde cero» (*pretrain from scratch*) con semilla 43 y sobre el pliegue 2 (`f2`), usando 50.000 lineas sinteticas del conjunto local `mt_glyph_a_f2_50k` como datos de pretrain. No se indica en la model card el numero total de tokens/pasos, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplicables en este tipo de tarea). Las transcripciones proceden del proyecto HTR Winter School 2025 (grupo hebreo, liderado por Bianca Plattner, CC BY-SA 4.0) y las imagenes del proyecto «Ktiv» de la British Library y la National Library of Israel.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre imagenes de manuscritos, con salida de transcripcion mediante decodificacion CTC voraz.
- Especializacion en escritura hebrea sefardí del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XI/XII aprox.).
- Estado «pre» de entrenamiento (solo pretrain, segun el nombre del run `pre`), sin evidencia de fine-tuning sobre paginas reales del manuscrito.
- Sin soporte declarado de tool calling, function calling ni agentes.
- Sin capacidades de vision general (VQA, deteccion de objetos), audio ni generacion de texto libre.
- Multilingue: no disponible; solo hebreo manuscrito sefardí en el ambito del experimento.

## Casos de uso

- Investigacion en HTR para manuscritos hebreos: el modelo sirve como baseline reproducible (semilla, pliegue y conjunto de datos definidos) para comparar metodos de entrenamiento con datos sinteticos frente a mixed-precision o fine-tuning sobre paginas etiquetadas.
- Generacion de transcripciones preliminares de paginas del *Mishneh Torah* en el marco del proyecto HTR Winter School 2025, con revision humana posterior dado el CER de 0,3673.
- Aumento de datos para otros modelos: las predicciones del CRNN sobre lineas sin etiquetar pueden reutilizarse como pseudo-etiquetas en un pipeline de *unlabelled-pages* (metodo exp44).
- Estudio de transferencia entre manuscritos sefardíes: con 5,33 M de parametros, es ligero y barato de reentrenar para probar transferencia a otros manuscritos de la misma tradicion caligrafica.
- Prototipado de pipelines de HTR en entornos con pocos recursos: cabe en cualquier GPU consumer y permite iteraciones rapidas de depuracion de preprocesado de imagen (binarizacion, alineacion de lineas).
- Evaluacion comparativa de tecnicas de decodificacion (voraz frente a beam search o diccionarios/heuran) sobre el mismo conjunto de desarrollo de 2 paginas y 152 lineas.
- Docencia y formacion: ejemplo didactico de CRNN + CTC entrenado integramente con datos sinteticos para explicar el flujo completo de un sistema HTR.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion voraz):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3673 |
| WER (Word Error Rate) | 0,9636 |
| Conjunto de evaluacion | 2 paginas, 152 lineas, decodificacion voraz |

No se han publicado comparaciones con otros modelos HTR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un CRNN de 5,33 M de parametros, la inferencia cabe holgadamente en GPUs consumer tipicas (RTX 3050, RTX 4060, GTX 1660) y puede ejecutarse incluso en CPU para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no se requiere A100/H100 para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en muchas integradas.
- Despliegue: no se documenta script de inferencia en la model card; al estar en safetensors y sin pipeline declarado, requerira cargar los pesos con PyTorch o un framework compatible. vLLM, llama.cpp, Ollama y TGI no son aplicables (no es un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-k2-f2-seed43 | 5,33 M | no aplicable (linea de imagen) | CER 0,3673 / WER 0,9636 en desarrollo | MIT | Hub (repo 0,0 GB, 0 descargas) |
| Alternativas HTR genericas (p. ej. Kraken, Transkribus) | no disponible | no aplicable | no disponible | mixta | no disponible |
| Modelos CRNN+CTC historicos para manuscritos | no disponible | no aplicable | no disponible | mixta | no disponible |

No se dispone de resultados comparativos publicados en la informacion proporcionada. La comparativa con herramientas como Kraken o Transkribus seria conceptual (misma tarea HTR), pero los valores numericos de parametros y rendimiento no estan disponibles en esta busqueda.

## Limitaciones y advertencias

- CER de 0,3673 y WER de 0,9636 sobre solo 152 lineas: el modelo no es fiable como transcripcion final sin revision humana.
- El entrenamiento se hizo exclusivamente con lineas sinteticas (`mt_glyph_a_f2_50k`) y las imagenes sinteticas no estan publicadas, lo que impide reproducir exactamente el experimento.
- Estado «pre» (pretrain): los resultados reportados corresponden al estado previo al fine-tuning; el rendimiento tras fine-tuning no se documenta.
- Sesgo de dominio: especializado en escritura hebrea sefardi y en un unico manuscrito; no se garantiza generalizacion a otros escribas, epocas o tradiciones caligraficas.
- La model card no documenta sesgos sociodemograficos ni linguisticos mas alla del ambito del manuscrito.
- Riesgo de alucinacion en el sentido de sustituciones, omisiones e inserciones de caracteres (reflejado en el CER/WER), especialmente en palabras hapax o abreviaturas talmudicas.
- No se documentan idiomas soportados ni longitud de contexto en los metadatos del Hub.
- Licencia MIT para los pesos, pero las transcripciones de origen son CC BY-SA 4.0 y las imagenes pertenecen a la British Library / National Library of Israel («Ktiv»): hay que verificar condiciones de uso de imagenes y transcripciones antes de publicar derivados.
- No hay script de inferencia publico en el repo; el usuario debe construir el pipeline de carga y decodificacion CTC.
- Repositorio sin descargas ni validacion comunitaria (0 likes, 0 descargas): uso en produccion desaconsejado sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43
- Repositorio HTR Winter School 2025, grupo hebreo: https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto «Ktiv» (imagenes): British Library / The National Library of Israel (enlace directo no disponible en la informacion proporcionada)
- Manuscrito: Mishneh Torah, London, The British Library, Or. 10037 (enlace directo no disponible)
