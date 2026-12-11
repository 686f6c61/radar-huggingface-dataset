# anan19990108/regnetx-006-pycls-int8

## Resumen

regnetx-006-pycls-int8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/regnetx_006.pycls_in1k, publicado por el usuario anan19990108. Se trata de un clasificador de imagen que asigna una única recortación RGB de 224x224 píxeles a una de las 1.000 clases de ImageNet. El modelo se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm, todos con pesos y activaciones de 8 bits (W8A8).

La relevancia de esta ficha no reside en la arquitectura base, sino en el trabajo de cuantización y empaquetado orientado a despliegue en dispositivos con aceleradores Qualcomm (plataforma QCS8550, Linux aarch64). El autor documenta métricas de precisión sobre ImageNetV2 y latencias p95 frente a una referencia reconstruida con la herramienta Qualcomm AI Hub, lo que permite evaluar la pérdida de precisión y la ganancia de rendimiento del artefacto cuantizado.

La arquitectura subyacente es RegNetX-006, una red neuronal convolucional de la familia RegNet con 6,2 millones de parámetros aproximados, preentrenada en ImageNet-1k. El repositorio tiene un tamaño de 0,0 GB según Hugging Face y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX-006 (CNN), modelo base timm/regnetx_006.pycls_in1k |
| Parametros totales | no disponible (RegNetX-006 tiene del orden de 6,2 M según la familia, dato no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada 224x224) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, contexto QNN (context.bin) |

## Arquitectura y entrenamiento

El modelo base es RegNetX-006, una red convolucional que sigue el paradigma de diseño de RegNet, donde la anchura y profundidad de los bloques se parametrizan de forma sistemática. El checkpoint original (timm/regnetx_006.pycls_in1k) fue preentrenado en ImageNet-1k para clasificación de 1.000 clases. Sobre este checkpoint, el autor ha aplicado un proceso de cuantización a 8 bits con la herramienta Qualcomm AI Hub, generando tres artefactos independientes: un modelo ONNX, un modelo TFLite y un contexto QNN nativo para el HTP de Qualcomm.

El modelo incorpora la normalización dentro del propio grafo, de modo que la entrada es directamente píxeles RGB en bruto. El contrato de tensores es NCHW para ONNX y nativo, y NHWC con signo para TFLite. La calibración se realizó con un conjunto de 400 imágenes según la referencia del autor. No se documenta el número de tokens ni composición de dataset de entrenamiento (no aplica, es visión), ni si hubo ajuste fino posterior a la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de una recortación RGB de 224x224 píxeles.
- Inferencia cuantizada INT8 con pesos y activaciones de 8 bits, orientada a eficiencia en dispositivos.
- Despliegue en tres formatos: ONNX Runtime (CPU y EP QNN en Linux), TFLite (CPU LiteRT y delegado QNN en Linux) y contexto nativo QNN para HTP (QCS8550, Linux aarch64, QAIRT 2.47.0.260601114230).
- Salida de cinco identificadores de clase, etiquetas y probabilidades de clase cuantizadas.
- Normalización integrada en el modelo: no requiere preprocesado externo de normalización.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imagen puro).

## Casos de uso

- Clasificación de imágenes en el borde (edge computing): el modelo puede ejecutarse en el HTP de un QCS8550 con latencias p95 inferiores a 1 ms en ONNX/TFLite, adecuado para aplicaciones de visión embebida en tiempo real donde el consumo energético es crítico.
- Etiquetado automático de imágenes en pipelines de datos: al clasificar recortaciones de 224x224 en 1.000 clases, puede usarse para preetiquetar grandes volúmenes de imágenes antes de una revisión humana, reduciendo coste de anotación.
- Filtrado y enrutamiento de imágenes en sistemas de gestión de contenido: clasificación rápida para decidir a qué cola o modelo posterior enviar una imagen (por ejemplo, separar categorías gruesas antes de un modelo más pesado).
- Prototipado de aplicaciones móviles con TFLite: el artefacto TFLite con delegado QNN permite validar en dispositivo Android/Linux una tubería de clasificación cuantizada sin reentrenar.
- Benchmarking de cuantización en hardware Qualcomm: el modelo sirve como referencia reproducible para comparar latencias y precisión entre ONNX, TFLite y QNN nativo en la misma plataforma.
- Sistemas de control de calidad visual en fabricación: clasificación de recortaciones de producto en categorías predefinidas con un modelo de baja huella (INT8, pocos MB) desplegable en cámaras inteligentes con acelerador Qualcomm.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (Top-1 / Top-5), comparando FP32 con los tres artefactos INT8:

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 59,82% / 82,08% | 59,51% / 81,39% | 59,51% / 81,39% | 59,51% / 81,39% |
| disjoint | 3.902 | 68,91% / 89,16% | 68,61% / 88,72% | 68,61% / 88,72% | 68,61% / 88,72% |
| topimages-confirm | 3.869 | 79,48% / 95,06% | 78,99% / 95,01% | 78,99% / 95,01% | 78,99% / 95,01% |

La pérdida relativa es inferior a 1 punto porcentual en todos los casos. El autor advierte que el preprocesado difiere del usado en benchmarks del publicador y que se desconoce el solapamiento con el preentrenamiento; no se midió la validación completa de ImageNet-1k.

Latencia p95 (ms) en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230, extremo a extremo (decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creación de contexto):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,346 | 0,964 | 28,4% |
| tflite | 1,199 | 0,953 | 20,5% |
| nativo | 2,805 | 2,192 | 21,8% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación enfrenta artefactos con distintos presupuestos de optimización local, no algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de ~6 M de parámetros en INT8, la huella es de pocos MB y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se documentan requisitos de GPU; el modelo está orientado a CPU y a aceleradores Qualcomm HTP (QCS8550). En GPU convencional puede ejecutarse vía ONNX Runtime o TFLite, pero no se aportan latencias.
- Cabe en GPU consumer: sí, por tamaño, aunque el objetivo declarado es despliegue en dispositivo con acelerador Qualcomm.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), QNN nativo con qnn-net-run en Linux aarch64 (requiere RUNTIME_DIR con qnn-net-run, lib/libQnnHtp.so y librerías de runtime/DSP del target, suministradas aparte).
- Latencia y throughput: p95 de 0,953-0,964 ms en ONNX/TFLite y 2,192 ms en nativo sobre QCS8550 HTP, según la tabla del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnetx-006-pycls-int8 (este) | no disponible (~6 M) | 224x224 RGB | 59,51% Top-1 en ImageNetV2 mf (INT8) | MIT | Hugging Face (ONNX, TFLite, QNN) |
| timm/regnetx_006.pycls_in1k (base) | no disponible (~6 M) | 224x224 RGB | 59,82% Top-1 en ImageNetV2 mf (FP32) | MIT (según modelo base) | Hugging Face |
| Referencia Qualcomm AI Hub W8A8 (reconstruida por el autor) | mismo checkpoint | 224x224 RGB | verificada en 500 imágenes de diagnóstico | no disponible | no pública |

No se dispone de datos de otros clasificadores comparables en la información proporcionada; la comparativa se limita al modelo base FP32 y a la referencia reconstruida por el autor.

## Limitaciones y advertencias

- No se ha medido la validación completa de ImageNet-1k; las cifras de precisión proceden de splits de ImageNetV2 y el preprocesado difiere del usado en benchmarks del publicador.
- Se desconoce el solapamiento entre las imágenes de evaluación y el conjunto de preentrenamiento, lo que puede inflar las métricas.
- La comparación de latencia se hace contra una referencia reconstruida por el autor, no contra un modelo publicado por Qualcomm, y con distintos presupuestos de optimización local.
- El modelo solo clasifica en 1.000 clases de ImageNet; no cubre categorías fuera de ese vocabulario.
- No procesa lenguaje: no tiene capacidades multilingües, de razonamiento ni de tool calling.
- La licencia es MIT, lo que permite uso comercial, pero se debe consultar NOTICE y THIRD_PARTY_LICENSES.txt para las atribuciones y licencias de ejemplos y etiquetas.
- El despliegue nativo requiere librerías de runtime y DSP de Qualcomm suministradas por separado y no incluidas en el repositorio.
- El repositorio no registra descargas ni interacciones, por lo que no hay validación comunitaria independiente del artefacto.
- Riesgo de sesgo heredado de ImageNet-1k en las categorías y en el rendimiento por clase, no documentado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/regnetx-006-pycls-int8
- Modelo base: https://huggingface.co/timm/regnetx_006.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnetx_006.pycls_in1k/resolve/dd492dec3433aab0642bfb52a8ea1a2a3010d75b/model.safetensors
- README del modelo base (pinneado): https://huggingface.co/timm/regnetx_006.pycls_in1k/blob/dd492dec3433aab0642bfb52a8ea1a2a3010d75b/README.md
- Licencia MIT: https://huggingface.co/anan19990108/regnetx-006-pycls-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/regnetx-006-pycls-int8/blob/main/NOTICE
- Licencias de ejemplo y etiquetas: https://huggingface.co/anan19990108/regnetx-006-pycls-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/regnetx-006-pycls-int8/blob/main/SHA256SUMS
