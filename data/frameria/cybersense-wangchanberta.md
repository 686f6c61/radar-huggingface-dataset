# FRAMERIA/cybersense-wangchanberta

## Resumen

CyberSense WangchanBERTa es un clasificador binario de mensajes SMS en tailandes, entrenado para distinguir entre estafas (clase 1) y mensajes legitimos (clase 0). Lo desarrolla FRAMERIA como parte del proyecto CyberSense, y se publica en Hugging Face bajo el identificador FRAMERIA/cybersense-wangchanberta. El modelo parte del checkpoint preentrenado airesearch/wangchanberta-base-att-spm-uncased y anade una cabeza de clasificacion de secuencias para la tarea de deteccion de fraude.

La relevancia del modelo radica en su enfoque especifico: acepta un formato de entrada que prefija el nombre del remitente al texto del mensaje ("Sender: <nombre> | <mensaje>"), lo que permite aprovechar senales del emisor ademas del contenido. Se distribuye en dos formatos: pesos PyTorch en safetensors (401 MB) y una version ONNX cuantizada a INT8 (101 MB) pensada para servidores de CPU, que mantiene exactamente los mismos aciertos que la version PyTorch sobre el conjunto de prueba de 105 mensajes.

El modelo cuenta con 105.245.954 parametros y esta destinado a un uso demostrativo y de investigacion, no como unico mecanismo de seguridad, segun advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CamemBERT / WangchanBERTa base) con cabeza de clasificacion de secuencias |
| Parametros totales | 105.245.954 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso truncan a 128 tokens) |
| Tipos de cuantizacion | ONNX INT8 (101 MB); pesos PyTorch en safetensors (401 MB) |
| Idiomas soportados | Tailandes (th) |
| Licencia | CC-BY-SA-4.0 (heredada de WangchanBERTa) |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de airesearch/wangchanberta-base-att-spm-uncased, un encoder Transformer de tipo BERT/CamemBERT preentrenado para tailandes con tokenizador SentencePiece. Sobre ese backbone se anade una cabeza de clasificacion binaria (scam frente a legitimo). La entrada combina el nombre del remitente y el texto del mensaje en el formato "Sender: <sender name> | <message text>"; cuando el remitente es desconocido se usa "Sender: SMS | <texto>".

El conjunto de entrenamiento consta de 700 mensajes SMS en tailandes (350 estafas y 350 legitimados): 253 recopilados de telefonos reales, 444 generados por IA a partir de los reales y 3 con etiqueta poco clara. La particion es fija: 405 de entrenamiento, 104 de validacion, 105 de prueba y 86 descartados (copias cercanas de mensajes de prueba o validacion y etiquetas ambiguas). El entrenamiento se realizo durante 5 epocas con tamano de lote 16, seleccionando el mejor checkpoint por F2-score en la clase de estafa (recall ponderado el doble que la precision). No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de mensajes SMS en tailandes: estafa (1) frente a legitimo (0).
- Aprovechamiento del nombre del remitente como senal adicional junto al texto del mensaje.
- Inferencia ligera en CPU mediante ONNX Runtime INT8 sin necesidad de PyTorch.
- Salida de probabilidad calibrada de estafa mediante softmax sobre los logits.
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es un clasificador puro.

## Casos de uso

- Filtrado de SMS en pasarelas de mensajeria: el modelo puede integrarse en el pipeline de recepcion para asignar una probabilidad de estafa a cada mensaje entrante y etiquetarlo antes de mostrarlo al usuario, usando el formato "Sender: <remitente> | <mensaje>".
- Aplicacion movil de seguridad en dispositivo: la version ONNX INT8 (101 MB) puede ejecutarse en servidores CPU o dispositivos sin PyTorch, solo con onnxruntime y tokenizers.
- Investigacion sobre deteccion de fraude en tailandes: permite comparar enfoques neuronales frente a baselines clasicos (TF-IDF + regresion logistica) sobre el mismo conjunto de prueba de 105 mensajes.
- Modulo de alertas en sistemas antifraude: la salida de probabilidad permite fijar umbrales conservadores para marcar mensajes sospechosos y derivarlos a revision humana.
- Generacion de conjuntos etiquetados: el modelo puede usarse como preetiquetador para acelerar la anotacion de nuevos SMS de estafa en tailandes antes de revision manual.
- Analisis retroactivo de registros de mensajes: procesar en lote historicos de SMS almacenados para estimar la prevalencia de intentos de estafa en un periodo.

## Benchmarks y rendimiento

Evaluacion sobre 105 mensajes reales no utilizados ni en entrenamiento ni en seleccion de modelo:

| Modelo | Accuracy | Scam recall | F2 |
|---|---|---|---|
| TF-IDF + regresion logistica (texto) | 96,2 % | 98,0 % | 97,2 % |
| TF-IDF + regresion logistica (remitente + texto) | 97,1 % | 98,0 % | 97,6 % |
| **CyberSense WangchanBERTa (remitente + texto)** | **97,1 %** | **98,0 %** | **97,6 %** |

La version ONNX INT8 obtiene el mismo resultado sobre los mismos 105 mensajes de prueba (102 aciertos y 3 errores identicos), con un cambio medio de 0,6 puntos en las puntuaciones y cambios de hasta 22 puntos en casos concretos. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 105 millones de parametros del modelo (401 MB de pesos); la version ONNX INT8 reduce los pesos a 101 MB y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en GPUs de consumo (GTX 1060, RTX 3060, etc.) y en CPU con ONNX Runtime.
- Opciones de despliegue: Hugging Face Transformers con PyTorch, ONNX Runtime con la variante INT8 (solo requiere onnxruntime y tokenizers), y cualquier servidor capaz de servir modelos de clasificacion de secuencias.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la misma prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSense WangchanBERTa | 105,2 M | No disponible | 97,1 % accuracy, 98,0 % recall, F2 97,6 % | CC-BY-SA-4.0 | Hugging Face (safetensors y ONNX INT8) |
| TF-IDF + regresion logistica (remitente + texto) | No aplica | No aplica | 97,1 % accuracy, 98,0 % recall, F2 97,6 % | No disponible | Baseline interno del autor |
| TF-IDF + regresion logistica (texto) | No aplica | No aplica | 96,2 % accuracy, 98,0 % recall, F2 97,2 % | No disponible | Baseline interno del autor |

El autor advierte que el baseline TF-IDF obtiene la misma puntuacion que el modelo neuronal, por lo que los resultados no demuestran superioridad del modelo. No se han proporcionado comparaciones con otros modelos preentrenados en tailandes.

## Limitaciones y advertencias

- El conjunto de prueba es pequeno (105 mensajes) y comparativamente facil; un baseline TF-IDF obtiene la misma puntuacion, por lo que no hay evidencia de que el modelo sea mejor que un enfoque clasico.
- Parte de los datos de entrenamiento (444 de 700) fueron generados por IA a partir de mensajes reales, lo que puede introducir sesgo y limitar la generalizacion.
- El modelo puede equivocarse con alta confianza; no se debe usar como unico mecanismo de seguridad.
- El rendimiento sobre mensajes del mundo real puede ser inferior al reportado en la prueba.
- Solo soporta tailandes (th); no es multilingue.
- La licencia CC-BY-SA-4.0 implica obligaciones de atribucion y de compartir igual las obras derivadas, lo que puede condicionar su uso comercial.
- La version v1 reporto 100 % en una particion aleatoria 70/15/15 con mensajes generados por IA y no es comparable con los resultados de la v2.
- En la variante ONNX INT8, algunas probabilidades pueden desplazarse hasta 22 puntos respecto a la version PyTorch, aunque las predicciones finales coincidan en la prueba.

## Enlaces

- Hugging Face: https://huggingface.co/FRAMERIA/cybersense-wangchanberta
- Repositorio CyberSense: https://github.com/zenoframeria/CyberSense
- Modelo base: https://huggingface.co/airesearch/wangchanberta-base-att-spm-uncased
