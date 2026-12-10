# Alandesuu/web-attack-codebert

## Resumen

Alandesuu/web-attack-codebert es un clasificador binario de texto derivado de microsoft/codebert-base mediante fine-tuning supervisado. Su tarea es etiquetar una peticion HTTP, una linea de log o un fragmento de texto con forma de peticion como "payload" (intento de ataque web) o "benign" (trafico normal). Lo desarrolla el usuario Alandesuu en el contexto de un trabajo academico (ISOM5160 Homework 3), por lo que se trata de un prototipo docente y no de un control de seguridad listo para produccion, tal y como advierte el propio autor en la model card.

El modelo parte de CodeBERT, un transformer encoder de tipo RoBERTa preentrenado sobre codigo y lenguaje natural emparejados, y anade una cabeza de clasificacion de una sola etiqueta. Cuenta con 124.647.170 parametros y una ventana de 256 tokens configurada con truncamiento por la izquierda, de modo que conserva el final de la peticion (URL o cuerpo), que es donde suele residir la carga maliciosa en filas de tipo request.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de aplicacion de modelos de codigo a deteccion de ataques web y como punto de partida para experimentar con clasificacion de payloads. No se han publicado resultados de benchmarks estandar ni datos sobre sesgos, y la licencia no esta declarada, lo que condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base, base de CodeBERT) con cabeza de clasificacion |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncamiento por la izquierda) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Etiquetas | 0 = benign, 1 = payload |
| Modelo base | microsoft/codebert-base |
| Dataset de entrenamiento | YangYang-Research/web-attack-detection |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de CodeBERT: un encoder transformer de 12 capas y 768 dimensiones de representacion (RoBERTa-base) preentrenado por Microsoft sobre pares codigo-lenguaje natural, al que se anade una capa densa de clasificacion sobre el token especial de inicio de secuencia. El fine-tuning se realizo sobre el dataset YangYang-Research/web-attack-detection, con 40.000 filas de entrenamiento (mitad payload, mitad benign) extraidas de forma aleatoria con semilla 42 tras eliminar duplicados y textos que contenian ambas etiquetas. Se reservaron 5.000 filas de validacion y 5.000 de dev-test, sin solapamiento de texto entre particiones.

Los hiperparametros declarados son: hasta 4 epocas (se conservo la cuarta por mejor precision de validacion), tasa de aprendizaje 2e-05, tamano de lote 16, longitud maxima de 256 tokens, weight decay 0,01 y warm-up ratio 0,06. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con un clasificador discriminativo. La innovacion practica es el truncamiento por la izquierda, que prioriza el final de la peticion donde suele aparecer el payload.

## Capacidades

- Clasificacion binaria de texto en dos clases: benign y payload.
- Deteccion de patrones de ataque web en peticiones HTTP, lineas de log y fragmentos con forma de request.
- Reconocimiento de construcciones tipicas de inyeccion (por ejemplo, etiquetas script en parametros de busqueda) gracias al preentrenamiento sobre codigo.
- Procesamiento de secuencias de hasta 256 tokens, conservando la cola de la peticion.
- Inferencia en CPU y GPU mediante la pipeline de transformers.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking ni de capacidades de vision o audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Filtrado preliminar de peticiones en un WAF de laboratorio: el modelo puede puntuar cada peticion como benign o payload y usarse como primera capa de triaje antes de reglas mas estrictas, dado su bajo coste de inferencia en CPU.
- Etiquetado de datasets de seguridad: clasificar grandes volumenes de logs o peticiones historicas para construir corpus de entrenamiento etiquetados de forma automatica y revisar despues los falsos positivos.
- Educacion y formacion en seguridad: demostrar en un aula como un modelo de codigo preentrenado aprende patrones de ataque web y discutir sus limites con ejemplos controlados.
- Analisis de logs en pipelines de CI: integrar el clasificador como paso de validacion en pruebas de seguridad automatizadas que generan trafico sintetico y comprobar si se detecta como payload.
- Investigacion sobre robustez: usar el modelo como linea base para estudiar evasion de clasificadores (payloads ofuscados, codificaciones alternativas) y medir la caida de precision.
- Prototipado rapido de deteccion en entornos de desarrollo: desplegar el modelo con transformers en un servicio interno para experimentar con umbrales y comparar con reglas heurísticas.
- Enriquecimiento de alertas: adjuntar una puntuacion de payload a alertas existentes para priorizar la revision manual de los casos con mayor confianza.

## Benchmarks y rendimiento

Los unicos datos publicados son los del autor sobre sus propias particiones, no benchmarks estandar como MMLU o HumanEval (no aplicables a un clasificador). Se reproducen a continuacion.

| Particion | Filas | Exactitud | Falsos positivos | Falsos negativos |
|---|---|---|---|---|
| Validacion | 5.000 | 99,70% | 6 | 9 |
| Dev-test | 5.000 | 99,76% | 5 | 7 |

| Epoca | Exactitud entrenamiento | Exactitud validacion | Perdida validacion |
|---|---|---|---|
| 1 | 99,64% | 99,48% | 0,0181 |
| 2 | 99,88% | 99,58% | 0,0267 |
| 3 | 99,86% | 99,68% | 0,0210 |
| 4 | 99,94% | 99,70% | 0,0224 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas cifras internas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,6 millones de parametros) mas el overhead de activaciones, en torno a 1-2 GB en total con lotes pequenos.
- En fp16 la huella de pesos baja a unos 0,25 GB; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para alto throughput, una RTX 4090, A100 o H100 permiten lotes grandes, aunque el cuello de botella sera el preprocesado de texto.
- Cabe en GPU consumer: si, en cualquier tarjeta con 2 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: pipeline de transformers, Text Generation Inference no aplica (es un clasificador), ONNX Runtime, TorchScript y servicios REST propios. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera orden de milisegundos por peticion en CPU y sub-milisegundo en GPU con lotes, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alandesuu/web-attack-codebert | 124,6 M | 256 tokens | Clasificacion benign/payload | no disponible | Hugging Face |
| microsoft/codebert-base | 124,6 M | 512 tokens | Modelo base (representaciones) | MIT (segun el modelo original) | Hugging Face |
| Clasificadores WAF basados en reglas (p. ej. ModSecurity CRS) | no aplica | no aplica | Deteccion por firmas | variable | Amplia |

La comparacion con modelos de la misma categoria (clasificadores de payload) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo docente: el propio autor lo describe como "teaching prototype - not a production security control".
- Las metricas provienen de un unico dataset publico y no reflejan el comportamiento ante tecnicas de ataque nuevas, trafico normal de otras aplicaciones ni payloads deliberadamente ofuscados.
- Riesgo de sobreajuste al dataset: exactitudes superiores al 99,7% en validacion y dev-test sugieren que las particiones comparten distribucion; el rendimiento real en produccion probablemente sea muy inferior.
- Ventana de contexto de solo 256 tokens con truncamiento por la izquierda: peticiones con el payload en las cabeceras o en posiciones intermedias pueden perderse.
- Solo ingles: textos o parametros en otros idiomas no estan cubiertos.
- Licencia no declarada: no se puede asumir permiso para uso comercial; es necesario contactar con el autor.
- Sesgos conocidos: no disponibles; no se ha publicado analisis de sesgos ni de robustez frente a evasion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- Sin soporte de explicabilidad: el modelo devuelve una etiqueta y una puntuacion, no la razon de la decision.
- Idoneidad limitada para entornos reales: no debe sustituir a un WAF, a un IDS ni a revision humana en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alandesuu/web-attack-codebert
- Modelo base CodeBERT: https://huggingface.co/microsoft/codebert-base
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
- Paper de CodeBERT (Feng et al., 2020): https://arxiv.org/abs/2002.08155
