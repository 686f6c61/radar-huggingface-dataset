# Coldstack/coldvoice-check-browser-v2

## Resumen
ColdVoice Check Browser v2 es un detector de texto generado por IA desarrollado por ColdStack, publicado bajo licencia Apache 2.0. Se trata de un modelo BERT base (12 capas, 768 dimensiones ocultas) afinado a partir de BAAI/bge-small-en-v1.5 y destilado del modelo profesor Coldstack/coldvoice-check-large-v1.1 (395M parametros). Su objetivo es clasificar documentos o parrafos en ingles como escritos por humanos o por IA, con una cabecera de clasificacion rediseñada respecto a la version anterior.

La caracteristica diferencial es su empaquetado: se distribuye como un ONNX cuantizado en INT8 de 32,71 MB, pensado para ejecutarse integramente en el navegador mediante Transformers.js y ONNX Runtime Web, o en CPU con onnxruntime. Esto permite inferencia local sin llamadas a servidor ni subida de datos, un requisito habitual en entornos con restricciones de privacidad.

La version v2 sustituye el pooler clasico de BERT (BertPooler con tanh) por un pooling dual que combina el token [CLS] con la media enmascarada de tokens, seguido de LayerNorm, una proyeccion a 256 dimensiones, GELU y una capa lineal final. El encoder se cuantiza dinamicamente por canal a QUInt8 mientras la cabecera se mantiene en FP32, con una desviacion media de probabilidad de 0,00068 frente al modelo en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT base (12 capas, 768 dimensiones ocultas) con pooling dual [CLS] + masked-mean y cabecera de clasificacion de 2 capas |
| Parametros totales | No disponible (modelo base BAAI/bge-small-en-v1.5; el profesor declarado tiene 395M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion configurada en tokenizer) |
| Tipos de cuantizacion | INT8 dinamica por canal (QUInt8) en el encoder; cabecera de clasificacion en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnx/model_quantized.onnx), tokenizer.json, calibration.json; compatible con Transformers.js |

## Arquitectura y entrenamiento
El modelo parte de BAAI/bge-small-en-v1.5, un encoder BERT afinado para embeddings, y se especializa como clasificador binario de autoría mediante una cabecera propia. La innovacion arquitectonica respecto a v1.1 es la eliminacion del techo de saturacion del tanh en el pooler: en lugar de un unico vector [CLS] transformado por tanh, se concatenan el [CLS] y la media enmascarada de los tokens, se normaliza con LayerNorm, se proyecta a 256 dimensiones, se aplica GELU y una capa lineal que produce un unico logit. La salida se calibra con una temperatura de 4,721402: `p_ai = sigmoid(logit / temperature)`.

El entrenamiento se realizo por destilacion desde Coldstack/coldvoice-check-large-v1.1 (395M) sobre documentos completos libres de fugas y parrafos cortos limpios, con solapamiento estrictamente nulo respecto a los conjuntos de evaluacion: 5.124 documentos de holdout no vistos y 100 documentos de parrafos mixtos. La cuantizacion INT8 del encoder mantiene la cabecera en FP32, lo que limita la perdida de calibracion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Clasificacion binaria de texto en ingles como escrito por humano o por IA, con salida de probabilidad calibrada.
- Deteccion a nivel de documento completo y a nivel de parrafo individual dentro de documentos mixtos.
- Umbrales operativos predefinidos: `p_ai < 0,25` (humano), `0,25 <= p_ai < 0,962532` (mixto o incierto), `p_ai >= 0,962532` (probablemente IA); umbral de parrafo `tau_para_high = 0,90`.
- Robustez declarada frente a humanizadores comerciales: tasa de deteccion del 71,8% en 330 documentos procesados por 10 humanizadores comerciales con el umbral estricto.
- Inferencia 100% local en navegador (Transformers.js, ONNX Runtime Web con backend wasm) o en CPU (onnxruntime).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es exclusivamente un clasificador de texto.

## Casos de uso
- Moderacion de contenido en plataformas: integrado como paso de clasificacion en el pipeline de publicaciones para marcar textos sospechosos de generacion automatica, con la ventaja de ejecutarse en el cliente sin enviar el contenido a un servidor.
- Revision editorial academica asistida: el detector puede señalar parrafos concretos con probabilidad alta dentro de un documento mixto (umbral 0,90), ayudando al revisor a priorizar la inspeccion manual sin sustituir su criterio.
- Extension de navegador o widget web: al pesar 32,71 MB en INT8 y ejecutarse via Transformers.js, puede distribuirse como componente de una extension que analice textos seleccionados por el usuario sin salir del navegador.
- Analisis forense de autoría en entornos con requisitos de privacidad: al no requerir subida de datos, encaja en flujos donde el texto no puede salir de la maquina del analista, como auditorias internas o periodismo de investigacion.
- Filtrado en pipelines de datos de entrenamiento: clasificar grandes corpus en ingles para descartar o separar contenido generado por IA antes de usarlo en el entrenamiento de otros modelos, ejecutando el ONNX en CPU en lote.
- Deteccion en foros y comunidades: marcar respuestas de baja calidad generadas automaticamente en foros tecnicos o de soporte, con umbrales ajustables segun la tolerancia a falsos positivos del operador.
- Verificacion de originalidad en entornos educativos: como señal complementaria en la revision de trabajos en ingles, siempre acompanada de evidencia adicional y nunca como prueba unica.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre 5.124 documentos de holdout no vistos y 100 documentos de parrafos mixtos, comparando v1.1 y v2:

| Metrica | Browser v1.1 (32,50 MB) | Browser v2 (32,71 MB) | Delta |
|---|---:|---:|---:|
| AUROC en holdout bloqueado (4.261 docs) | 0,99735 | 0,99834 | +0,00099 |
| Falsos positivos en humanos, umbral estricto (2.236 docs) | 0,31% (7/2236) | 0,27% (6/2236) | -0,04 pts |
| Falsos positivos en habla humana pre-2022 (336 docs) | 0,00% (0/336) | 0,00% (0/336) | 0,00 |
| Falsos positivos en estudiantes ESL pre-2022 (500 docs) | 0,20% (1/500) | 0,20% (1/500) | 0,00 pts |
| TPR en holdout bloqueado, umbral estricto | 93,04% | 93,19% | +0,15 pts |
| Deteccion de IA de frontera dic. 2026 (33 docs) | 84,8% | 90,9% | +6,1 pts |
| Deteccion tras 10 humanizadores comerciales (330 docs) | 56,4% | 71,8% | +15,4 pts |
| Falsos positivos en humanos, umbral 0,50 (2.236 docs) | 7,20% | 10,55% (236/2236) | +3,35 pts |
| Falsos positivos ESL, umbral 0,50 (500 docs) | 4,00% | 5,20% (26/500) | +1,20 pts |
| Deteccion tras humanizadores, umbral 0,50 (330 docs) | 95,5% | 98,5% | +3,0 pts |
| Pinpoint exacto de parrafo IA en doc mixto (0,90) | 60,0% (15/25) | 80,0% (20/25) | +20,0 pts |
| Pinpoint exacto con StealthGPT (0,90) | 52,0% (13/25) | 72,0% (18/25) | +20,0 pts |
| Control humano puro limpio exacto (0,92 / umbral estricto) | 44,0% / 100,0% | 80,0% / 100,0% | +36,0 pts |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible; las cifras anteriores son evaluaciones propias del autor sobre su conjunto de holdout.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en cualquier configuracion; el modelo ONNX INT8 ocupa 32,71 MB en disco y la memoria en tiempo de ejecucion es muy reducida.
- GPU: no requiere GPU; funciona en CPU y en el navegador via WebAssembly. Cualquier GPU moderna (RTX 4090, A100, H100) ejecutaria la inferencia con latencia despreciable, pero no es necesaria.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles con soporte de WebAssembly.
- Opciones de despliegue: onnxruntime (CPU), ONNX Runtime Web (backend wasm) con Transformers.js, y cualquier entorno que cargue el ONNX cuantizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un BERT base con contexto de 512 tokens, la latencia esperada en CPU es del orden de decenas de milisegundos por documento, pero no se aportan cifras verificadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Ejecucion local |
|---|---|---|---|---|---|
| ColdVoice Check Browser v2 | No disponible (BERT base, 32,71 MB INT8) | 512 tokens | Deteccion de IA en ingles, destilado de profesor 395M | Apache 2.0 | Si, navegador y CPU |
| Coldstack/coldvoice-check-large-v1.1 | 395M | No disponible | Deteccion de IA en ingles, modelo profesor | No disponible en la informacion | Si, pero mas pesado |
| Detectores comerciales de IA (p. ej. GPTZero, Originality.ai) | No disponible | No disponible | Deteccion de IA via API | Propietaria | No, requieren servidor |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada para establecer una comparacion cuantitativa con otros detectores open source.

## Limitaciones y advertencias
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Los falsos positivos en el umbral laxo (0,50) son elevados: 10,55% en humanos y 5,20% en estudiantes ESL, lo que desaconseja ese umbral para decisiones automatizadas.
- La deteccion de textos procesados por humanizadores comerciales baja al 71,8% con umbral estricto; un 28,2% de esos textos escapa a la deteccion.
- La deteccion de IA de frontera (diciembre de 2026) es del 90,9% sobre solo 33 documentos, una muestra pequena que limita la confianza en esa cifra.
- Riesgo de alucinacion no aplica en sentido generativo, pero la salida es una senal probabilistica y nunca prueba de autoria; el propio autor advierte de no usarla como evidencia unica en decisiones academicas, legales o laborales.
- Posible sesgo contra escritura no nativa o estilos muy formulares, aunque el autor reporta solo un 0,20% de falsos positivos en estudiantes ESL con el umbral estricto.
- La ventana de 512 tokens obliga a truncar documentos largos; el analisis de documentos completos requiere troceado previo, y el rendimiento en ese modo no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion indicado en el fichero NOTICE.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Coldstack/coldvoice-check-browser-v2
- Modelo profesor (395M): https://huggingface.co/Coldstack/coldvoice-check-large-v1.1
- Demo de deteccion en navegador: https://coldstack.dev/check/
- Pagina de ColdVoice: https://coldstack.dev/voice
- Sitio de ColdStack: https://coldstack.dev
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
