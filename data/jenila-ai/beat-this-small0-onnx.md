# jenila-ai/beat-this-small0-onnx

## Resumen

Beat This! small0 (ONNX, Core ML) es una conversión del checkpoint `small0` del proyecto Beat This!, un sistema de *beat tracking* y *downbeat tracking* desarrollado por el Institute of Computational Perception de la Johannes Kepler Universität Linz (JKU). El modelo original detecta pulsos musicales (beats) y acentos de compás (downbeats) a partir de audio, una tarea fundamental para alineación rítmica, producción musical asistida y análisis musicológico. Este repositorio, publicado por el usuario `jenila-ai`, no entrena un modelo nuevo: empaqueta los pesos originales en dos formatos de despliegue, ONNX en fp32 y Core ML en fp16 como ML Program.

La relevancia de esta ficha es que permite ejecutar el modelo fuera del ecosistema PyTorch original: el ONNX sirve para inferencia multiplataforma (onnxruntime, servidores, contenedores) y el paquete Core ML está optimizado para el Apple Neural Engine, lo que habilita beat tracking en tiempo real en dispositivos Apple sin GPU dedicada. El modelo consume espectrogramas log-mel de 1500 x 128 y devuelve logits de beat y downbeat de 1500 posiciones, es decir, una predicción por frame.

El tamaño del repositorio es de 0,0 GB (probablemente por debajo del umbral de redondeo de Hugging Face), lo que es coherente con un checkpoint `small0` de un modelo de audio compacto. La licencia es MIT tanto para los pesos como para los ficheros derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para beat/downbeat tracking (arquitectura original de Beat This!, no detallada en la model card); conversión a ONNX y Core ML ML Program |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de espectrograma log-mel de 1 x 1500 x 128 y salida de 1 x 1500 logits por cabeza (beat y downbeat) |
| Tipos de cuantizacion | ONNX en fp32; Core ML en fp16 (ML Program) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`beat_this_small0.onnx`), Core ML `.mlpackage` (`.mlmodel` + `weight.bin` + `Manifest.json`) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del checkpoint `small0` original; solo indica que se trata de un modelo de Beat This! y que la atención sobre frecuencias se ha reescrito con tensores de rango 4 para que el Neural Engine pueda ejecutarla. Esa reescritura es la única modificación arquitectónica documentada, y el autor reporta que los logits del modelo Core ML se mantienen dentro de 0,13 de los del modelo ONNX, lo que da una cota cuantitativa de la degradación introducida por la conversión y el paso a fp16.

No se aportan datos sobre el conjunto de entrenamiento, número de tokens o ejemplos, composición del dataset, ni sobre si hubo ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención más allá de la mencionada reescritura de la atención frecuencial. Para los detalles de entrenamiento del modelo original conviene consultar el repositorio de GitHub de Beat This! (CPJKU/beat_this), que no forma parte de la información proporcionada en esta ficha.

## Capacidades

- Detección de beats (pulsos) sobre audio musical, con una predicción por frame sobre ventanas de espectrograma de 1500 x 128.
- Detección de downbeats (primer pulso de cada compás), devuelta como una segunda cabeza de logits independiente.
- Inferencia en formato ONNX fp32 para ejecución multiplataforma con onnxruntime.
- Inferencia en Core ML fp16 sobre el Apple Neural Engine, con entrada fija `input_spectrogram` de 1 x 1500 x 128.
- No soporta tool calling ni function calling: es un modelo de audio, no un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No se documentan modos especiales como thinking, visión o audio generativo; la tarea es exclusivamente analítica y discriminativa.

## Casos de uso

- Sincronización de vídeo y música en edición: el modelo predice beats y downbeats por frame, lo que permite cortar planos o insertar transiciones alineadas al pulso sin análisis manual.
- Producción musical asistida (DAW): integración del ONNX en un plugin o servicio que marque automáticamente la rejilla rítmica de una pista para cuantizar, hacer *warping* o generar loops.
- DJ y *beatmatching* automático: detección de downbeats para alinear frases musicales entre dos pistas y calcular puntos de mezcla coherentes con el compás.
- Análisis musicológico a gran escala: procesar corpus de grabaciones y extraer series temporales de beats para estudios de tempo, métrica y estructura rítmica.
- Aplicaciones móviles en Apple: el paquete Core ML en fp16 permite ejecutar el modelo en el Neural Engine de iPhone, iPad o Mac sin GPU dedicada, por ejemplo para un metrónomo inteligente o un entrenador rítmico.
- Sincronización de letras o partituras: usar los downbeats predichos para segmentar compases y alinear letras, cifrados o notación con el audio.
- Indexación y búsqueda musical: generar características rítmicas por canción para búsqueda por tempo o similitud rítmica en un catálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cuantitativa aportada es la desviación máxima de los logits del modelo Core ML respecto al ONNX, acotada en 0,13.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint `small0` es compacto y el repositorio ocupa 0,0 GB, por lo que la huella de memoria debería ser reducida, pero no se publica una cifra.
- GPU recomendadas: no disponible. Al ser un modelo pequeño de audio, cualquier GPU moderna debería bastar, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint, aunque no se documenta.
- Despliegue: onnxruntime para el fichero ONNX; Core ML (Apple Neural Engine) para el `.mlpackage`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros sistemas de beat tracking con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al operar sobre audio musical, puede heredar sesgos del corpus de entrenamiento original hacia determinados géneros, tempos o métricas.
- Riesgo de alucinación en el sentido de predicciones erróneas de beats o downbeats en música sin pulso claro, cambios de tempo abruptos o grabaciones ruidosas; no se aportan tasas de error.
- La entrada del modelo Core ML es fija (1 x 1500 x 128), lo que obliga a segmentar el audio en ventanas y gestionar los bordes.
- No hay información sobre idiomas ni sobre cobertura geográfica o cultural del entrenamiento.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo original de Beat This! en su repositorio, ya que esta ficha solo cubre los ficheros derivados.
- El repositorio tiene muy poca tracción (18 descargas, 0 likes) y fue creado en octubre de 2026; no hay evidencia de validación independiente.
- Los pesos están en fp32 (ONNX) y fp16 (Core ML); no se ofrecen variantes cuantizadas a int8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jenila-ai/beat-this-small0-onnx
- Licencia: https://huggingface.co/jenila-ai/beat-this-small0-onnx/blob/main/LICENSE
- Repositorio original de Beat This!: https://github.com/CPJKU/beat_this
