# ahmadsy/arabic-ocr-nano

## Resumen

arabic-ocr-nano es un sistema de OCR para paginas impresas en arabe desarrollado por el usuario ahmadsy. Se compone de dos modelos entrenados desde cero: un detector de lineas basado en U-Net (0,93 M de parametros) y un reconocedor CRNN-CTC con tronco convolucional y BiLSTM (0,92 M de parametros), que en conjunto suman 1,85 M de parametros y ocupan 7,5 MB de pesos. Recibe una imagen de pagina y devuelve el texto en orden de lectura junto con las cajas de cada linea.

El modelo esta disenado para ejecutarse en CPU convencional con ONNX Runtime, con un coste aproximado de 0,6 segundos por pagina, lo que lo hace apto para dispositivos de borde y digitalizacion masiva sin GPU. La version v0.2 reentrena el reconocedor con lineas reales de libros escaneados ademas de datos sinteticos, reduciendo el CER de pagina del 14,9 % al 10,7 % en 50 libros no vistos durante el entrenamiento.

Su relevancia actual radica en que ofrece una alternativa ligera y de codigo abierto (pesos CC BY-SA 4.0, codigo MIT) a Tesseract 5.4 y PP-OCRv5 en OCR de arabe impreso, con menor tasa de error de caracteres en los conjuntos externos evaluados por el autor, aunque los modelos VLM de OCR de gran tamano siguen siendo mas precisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector U-Net (0,93 M) + reconocedor CRNN-CTC con tronco convolucional y BiLSTM (0,92 M) |
| Parametros totales | 1,85 M (7,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa lineas de 32 px de altura; la pagina completa se segmenta en lineas) |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 con pesos dinamicos (0,96 MB por modelo) |
| Idiomas soportados | Arabe (ar); el vocabulario de 642 tokens incluye letras arabes con harakat, digitos, puntuacion y caracteres latinos |
| Licencia | CC BY-SA 4.0 para los pesos; MIT para el codigo |
| Formato de pesos | PyTorch safetensors, ONNX fp32 (opset 17, altura/ancho/lote dinamicos) y ONNX int8 |

## Arquitectura y entrenamiento

El sistema se divide en dos etapas. Primero, un detector U-Net predice el nucleo de cada linea de texto y deriva las cajas de linea a partir de la mascara resultante. Segundo, un reconocedor CRNN-CTC procesa recortes de linea de 32 px de altura y emite 642 tokens CTC (letras arabes con harakat, digitos, puntuacion y caracteres latinos). El orden de lectura en columnas, versos y tablas simples se resuelve mediante reglas aplicadas sobre las cajas de linea, no con un modelo aprendido.

Ambos modelos se entrenaron desde cero. La version v0.2 del reconocedor incorpora lineas reales de libros escaneados junto con datos sinteticos, lo que redujo el CER de pagina de 14,9 % a 10,7 % en 50 libros no vistos. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo discriminativo de OCR). Como innovacion practica, el sistema incluye una puntuacion de confianza por linea (probabilidad minima entre los caracteres de la linea) que, segun el autor, separa lineas con error de lineas correctas con AUROC 0,87 en texto limpio y 0,91 con ruido de escaneo, medido sobre 2.000 lineas sinteticas no vistas en entrenamiento.

## Capacidades

- OCR de texto impreso en arabe sobre imagenes de pagina (escaneos, renders de PDF, capturas de pantalla).
- Deteccion de lineas de texto y devolucion de cajas delimitadoras por linea.
- Salida de texto en orden de lectura, con soporte por reglas para columnas, versos y tablas simples.
- Puntuacion de confianza por linea (0 a 1) para priorizar revision humana.
- Inversion automatica de imagenes con texto claro sobre fondo oscuro.
- Vocabulario de 642 tokens CTC que cubre letras arabes con harakat, digitos, puntuacion y caracteres latinos.
- Ejecucion en CPU sin PyTorch mediante ONNX Runtime, y en GPU con onnxruntime-gpu.
- Backend PyTorch para inferencia y ajuste fino.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni multimodalidad mas alla de imagen a texto.

## Casos de uso

- Digitalizacion masiva de libros impresos en arabe: el modelo procesa paginas escaneadas a unos 0,6 s por pagina en CPU, lo que permite digitalizar lotes grandes sin infraestructura GPU y con cajas de linea para reconstruir el orden de lectura.
- Revision asistida de documentos: la confianza por linea permite marcar automaticamente las lineas con probabilidad inferior a 0,5 para que un revisor humano las corrija, reduciendo el coste de validacion en proyectos de digitalizacion.
- Extraccion de texto en pipelines de PDF: al aceptar renders de PDF como entrada, puede integrarse en flujos de conversion de documentos administrativos o academicos en arabe a texto plano o JSONL con coordenadas.
- Procesamiento en dispositivos de borde: con 7,5 MB de pesos y versiones int8 de 0,96 MB por modelo, es viable en moviles, Raspberry Pi o entornos sin GPU para aplicaciones de escaneo de documentos.
- Integracion en aplicaciones de escritorio o web: los modelos ONNX son ejecutables desde Python, C++, C#, Java y JavaScript, lo que facilita incrustar OCR de arabe en herramientas ofimaticas o visores de documentos.
- Analisis de corpus de libros arabes: la combinacion de bajo coste por pagina y salida estructurada (texto, cajas y confianzas) permite construir corpus de texto para investigacion linguistica o entrenamiento de modelos de lenguaje en arabe.
- Digitalizacion de documentos historicos con ruido de escaneo: la version v0.2, entrenada con lineas reales escaneadas, reduce el CER en libros no vistos, aunque el error en documentos reales (20,6 % en Misraj) aconseja supervision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Conjunto de evaluacion (held-out) | Metrica | Valor |
|---|---|---|
| SARD (parte held-out) | CER (%, marcas eliminadas) | 1,0 |
| KITAB-Bench hindawi (parte held-out) | CER (%, marcas eliminadas) | 9,6 |
| Misraj documentos reales (parte held-out) | CER (%, marcas eliminadas) | 20,6 |

El autor indica que, en todos los conjuntos impresos externos evaluados, el CER fue inferior al de Tesseract 5.4 y PP-OCRv5, y que los modelos VLM de OCR de gran tamano siguen siendo mas precisos. No se proporcionan cifras comparativas detalladas de esos sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en CPU; en GPU, menos de 1 GB para los modelos ONNX fp32 (3,7 MB por modelo) y aun menos en int8 (0,96 MB por modelo).
- GPU recomendadas: no se requieren; cualquier GPU compatible con ONNX Runtime (incluida onnxruntime-gpu) acelera la inferencia, pero el diseno esta orientado a CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja; el autor reporta unos 0,6 s por pagina en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript, movil), PyTorch para inferencia y ajuste fino, y el paquete Python `arabic-ocr-nano` con extra `[onnx]` o `[torch]`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de OCR.
- Latencia y throughput estimados: aproximadamente 0,6 s por pagina en CPU; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-ocr-nano | 1,85 M | Pagina completa segmentada en lineas | 1,0 % (SARD), 9,6 % (KITAB-Bench hindawi), 20,6 % (Misraj) | CC BY-SA 4.0 (pesos), MIT (codigo) | Hugging Face, GitHub, demo en Spaces |
| Tesseract 5.4 | No disponible | Pagina completa | Segun el autor, CER superior a arabic-ocr-nano en los conjuntos evaluados; cifras no disponibles | Apache 2.0 (no confirmado en la informacion) | Ampliamente disponible |
| PP-OCRv5 | No disponible | Pagina completa | Segun el autor, CER superior a arabic-ocr-nano en los conjuntos evaluados; cifras no disponibles | No disponible en la informacion | No disponible en la informacion |
| Modelos VLM de OCR de gran tamano | No disponible | Pagina completa | Segun el autor, mas precisos que arabic-ocr-nano; cifras no disponibles | No disponible | No disponible |

## Limitaciones y advertencias

- Solo cubre texto impreso en arabe; no esta disenado para escritura manuscrita ni para otros idiomas, aunque el vocabulario incluye caracteres latinos.
- El CER en documentos reales (Misraj) es del 20,6 %, muy superior al de conjuntos controlados (1,0 % en SARD), lo que indica degradacion con escaneos reales y ruido.
- La puntuacion de confianza por linea no es una probabilidad calibrada; el autor recomienda ajustar el umbral en las paginas propias. Las metricas de AUROC se midieron sobre lineas sinteticas, no reales.
- El orden de lectura en estructuras complejas (columnas multiples, tablas) depende de reglas heuristicas sobre cajas de linea, no de un modelo aprendido, por lo que puede fallar en maquetaciones atipicas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por terceros.
- La licencia CC BY-SA 4.0 de los pesos permite uso comercial, pero exige compartir las obras derivadas bajo la misma licencia y dar atribucion; el codigo es MIT.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni tasas de alucinacion (concepto poco aplicable a OCR, pero si el riesgo de sustituciones de caracteres en texto ambiguo).
- La version v0.2 no ha vuelto a medir las metricas de confianza (AUROC) reportadas para v0.1.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/arabic-ocr-nano
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ahmadsy/arabic-ocr-nano-demo
- Codigo en GitHub: https://github.com/ahmadmhmdsy/arabic-ocr-nano
- README en arabe: https://huggingface.co/ahmadsy/arabic-ocr-nano/blob/main/README.ar.md
