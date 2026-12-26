# ne0xlabs/redimnet2-onnx

## Resumen

ReDimNet2 ONNX es un paquete de exportaciones ONNX autocontenidas de los modelos de verificacion de hablante ReDimNet2 (variantes B2 y B3) entrenados sobre VoxCeleb2 por el equipo de PalabraAI, y redistribuido por ne0xlabs. A diferencia de los pipelines tipicos de reconocimiento de hablante, estos artefactos aceptan directamente la onda de audio en bruto (`waveform [1, N]` a 16 kHz en float32) y producen un embedding de 192 dimensiones (`embedding [1, 192]`) sin necesidad de extractores externos de caracteristicas como MFCC o fbanks.

El modelo resuelve dos tareas clasicas de biometria de voz: verificacion de hablante (decidir si dos audios pertenecen a la misma persona comparando embeddings con similitud coseno) e identificacion de hablante (clasificar un audio contra una galeria de voces enroladas). La relevancia practica del paquete es la portabilidad: al ser ONNX en opset 17, se puede desplegar en entornos sin PyTorch, incluidos servidores CPU, contenedores ligeros y dispositivos perifericos, con una paridad coseno verificada de 1.000000 frente a los checkpoints originales.

Los modelos ocupan 16 MB (B2) y 18 MB (B3), un tamano muy reducido para la tarea, lo que permite ejecutar inferencia en tiempo real incluso en hardware modesto. La informacion disponible no detalla la arquitectura interna, el numero de parametros exacto ni los datos de entrenamiento completos, mas alla de que utilizan VoxCeleb2 como conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (red de verificacion de hablante con remodelado de dimension y pooling temporal); detalles internos no disponibles |
| Parametros totales | no disponible (tamano de archivo: 16 MB B2, 18 MB B3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada es una secuencia de audio `waveform [1, N]` a 16 kHz float32, sin limite declarado) |
| Tipos de cuantizacion | no disponible (ONNX en float32; no se documentan variantes int8 o fp16) |
| Idiomas soportados | no disponible (independiente del idioma; modela caracteristicas de hablante) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

ReDimNet2 se presenta en el articulo *ReDimNet2: Scaling Speaker Verification via Time-Pooled Dimension Reshaping* (arXiv:2603.11841) como una evolucion de la familia ReDimNet para verificacion de hablante. La model card no describe en detalle el bloque de atencion ni el diseno de las capas, por lo que no se puede detallar la composicion interna (numero de bloques, canales, funcion de pooling exacta). Lo que si se documenta es que las exportaciones incluyen toda la cadena end-to-end: transforman la onda de audio en un embedding de 192 dimensiones sin preprocesado externo.

El entrenamiento parte de los checkpoints upstream de PalabraAI/redimnet2, version v1.0.0, etiquetados como `vox2-lm`, lo que indica que fueron entrenados sobre VoxCeleb2 y su variante Large Margin (LM). VoxCeleb2 se distribuye bajo CC-BY 4.0. La model card no especifica el numero de horas de audio, el numero de hablantes, ni si se aplicaron prefijos o ajustes posteriores de tipo fine-tuning o margin loss. La innovacion destacable es la verificacion de paridad coseno 1.000000 con los checkpoints PyTorch originales y la exportacion a ONNX opset 17, lo que garantiza comportamiento equivalente al modelo de referencia.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio en bruto a 16 kHz.
- Verificacion de hablante (comparacion 1:1 mediante similitud coseno).
- Identificacion de hablante (clasificacion contra una galeria de multiples voces enroladas).
- Procesamiento end-to-end sin necesidad de extractores de caracteristicas externos ni de framework de deep learning en tiempo de inferencia.
- Ejecucion en CPU y en dispositivos con runtime ONNX Runtime.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No se documenta soporte multilingue ni deteccion de idioma.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Control de acceso biometrico por voz: el modelo produce embeddings de 192 dimensiones que se comparan con el patron enrolado del usuario mediante similitud coseno, con un umbral configurable. El tamano de 16 a 18 MB permite desplegarlo en dispositivos perifericos o servidores locales sin GPU.
- Autenticacion en banca telefonica: la ventana de audio no tiene limite fijo declarado, de modo que se pueden procesar llamadas completas o fragmentos largos, y la salida de embedding permite decidir la identidad sin exponer la voz a terceros.
- Diarizacion de reuniones y transcripcion segmentada: tras separar hablantes, los embeddings sirven para agrupar segmentos de la misma voz y etiquetar reuniones con nombre de participante.
- Analisis forense de audio: la paridad coseno 1.000000 con el checkpoint PyTorch da garantias de reproducibilidad frente al modelo de referencia, requisito habitual en entornos periciales.
- Moderacion y gestion de comunidades: identificacion de cuentas que reutilizan la misma voz sintetica o grabada en contenido generado por usuarios, comparando contra una galeria de voces conocidas.
- Deteccion de clonacion de voz en fraude: verificacion de que la voz de una llamada coincide con la del cliente registrado, usando la salida de embedding como senal adicional en un sistema antifraude.
- Investigacion en reconocimiento de hablante: como referencia ligera y portable en experimentos de Speaker Verification, sin necesidad de instalar PyTorch ni descargar checkpoints grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta una verificacion de paridad: similitud coseno de 1.000000 entre las salidas ONNX y los checkpoints PyTorch originales. No hay cifras de EER, DER, MMLU ni otros indicadores.

## Requisitos de hardware

- VRAM estimada: no disponible. Los modelos pesan 16 MB (B2) y 18 MB (B3), por lo que no requieren GPU; pueden ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican. Cualquier GPU con soporte ONNX Runtime (CUDA, DirectML) puede acelerar la inferencia, pero el uso previsto es CPU.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo e incluso en CPU y en dispositivos perifericos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT, OpenVINO, ejecucion en navegador con onnxruntime-web. No se documentan despliegues via vLLM, llama.cpp ni Ollama, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDimNet2 ONNX (este paquete) | no disponible (16-18 MB en disco) | waveform [1, N] 16 kHz | paridad 1.000000 con checkpoints PyTorch; sin benchmarks publicados | MIT | Hugging Face (ne0xlabs/redimnet2-onnx) |
| PalabraAI/redimnet2 (PyTorch) | no disponible | waveform e inferencia PyTorch | referencia de la que deriva este paquete | MIT | GitHub / Hugging Face (ver enlaces) |
| Otros modelos de verificacion de hablante (ECAPA-TDNN, x-vector) | no disponible en la informacion proporcionada | tipicamente espectrogramas o FBank | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al entrenarse con VoxCeleb2, podria presentar sesgos hacia la distribucion demografica de ese conjunto, pero no hay documentacion que lo confirme.
- Riesgo de alucinacion: no aplica como tal, al no ser un modelo generativo; el riesgo analogo es la confusion entre hablantes similares o el impacto de ruido y canal, sin metricas publicadas.
- Limitaciones de contexto o idioma: no se documenta limite maximo de duracion del audio ni comportamiento ante idiomas distintos. La entrada debe ser 16 kHz float32 en el formato declarado.
- Restricciones de licencia: MIT en el codigo y los pesos. El conjunto de entrenamiento VoxCeleb2 se distribuye bajo CC-BY 4.0; conviene revisar las obligaciones de atribucion si se redistribuye el modelo derivado, aunque los datos de entrenamiento mismos no se redistribuyen en este paquete.
- Caveat de produccion: la exportacion esta en ONNX opset 17 en float32. Si se aplican cuantizaciones adicionales a int8 o fp16, la paridad coseno de 1.000000 ya no estara garantizada y habra que revalidarla.
- La model card no documenta umbrales optimos de similitud coseno para verificacion; sera necesario calibrarlos con datos propios.
- Sin datos de EER ni de rendimiento en condiciones reales de ruido, la viabilidad en produccion debe validarse con pruebas locales.

## Enlaces

- Hugging Face: https://huggingface.co/ne0xlabs/redimnet2-onnx
- Repositorio upstream: https://github.com/PalabraAI/redimnet2
- Articulo: https://arxiv.org/abs/2603.11841
- Conjunto de datos VoxCeleb2 (CC-BY 4.0): https://www.robots.ox.ac.uk/~vgg/data/voxceleb/vox2.html
