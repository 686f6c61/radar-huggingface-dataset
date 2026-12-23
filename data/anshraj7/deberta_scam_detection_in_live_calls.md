# Anshraj7/DeBERTa_Scam_Detection_in_Live_Calls

## Resumen

`Anshraj7/DeBERTa_Scam_Detection_in_Live_Calls` es un modelo de clasificacion de texto publicado por el usuario Anshraj7 en Hugging Face, orientado a la deteccion de fraude o estafas en llamadas telefonicas en tiempo real. Se basa en la arquitectura DeBERTa-v2, un transformer encoder con atencion disentangled que mejora el modelado de relaciones entre tokens frente a BERT estandar. El modelo se distribuye en formato ONNX, lo que sugiere un uso previsto de inferencia optimizada en produccion.

La relevancia practica del modelo radica en su aplicacion a un caso concreto: filtrar conversaciones fraudulentas (por ejemplo, phishing telefonico o estafas de soporte tecnico) a partir de transcripciones de audio. Al ser un encoder pequeno en comparacion con LLM generativos, permite despliegues de baja latencia en entornos con recursos limitados. Sin embargo, la informacion publicada es minima: no se documentan datos de entrenamiento, metricas, idiomas ni hiperparametros, por lo que la evaluacion rigurosa del modelo requiere acceso al repositorio y a pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder) |
| Parametros totales | no disponible (el repo ocupa 1.6 GB, coherente con pesos en varios formatos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa-v2 soporta tipicamente hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (formato ONNX disponible) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (y presumiblemente safetensors/PyTorch, dado el tamano del repo) |

## Arquitectura y entrenamiento

El modelo emplea DeBERTa-v2, una arquitectura de tipo transformer encoder presentada en el paper "DeBERTaV2: Improving DeBERTa using ELECTRA-Style Pre-Training with Gradient-Disentangled Embedding Sharing". Su innovacion principal es la atencion disentangled, que representa el contenido y la posicion de cada token en vectores separados, y el uso de un mecanismo de preentrenamiento estilo ELECTRA con comparticion de embeddings con gradientes desacoplados. Esto suele traducirse en mejor rendimiento en tareas de comprension de lenguaje natural que BERT o RoBERTa con un numero similar de parametros.

No se dispone de informacion sobre el proceso de entrenamiento especifico de este modelo: no se documenta el numero de tokens, la composicion del dataset, si hubo ajuste fino supervisado sobre un corpus de transcripciones de llamadas fraudulentas, ni si se aplicaron tecnicas de aumento de datos o balanceo de clases. Tampoco se indica si el modelo es una clasificacion binaria (estafa/no estafa) o multiclase, ni cual es la cabecera de clasificacion. La ausencia de esta informacion impide verificar la calidad y la generalizacion del ajuste.

## Capacidades

- Clasificacion de texto orientada a la deteccion de estafas en transcripciones de llamadas telefonicas.
- Inferencia en tiempo real gracias al formato ONNX y al tamano reducido de un encoder DeBERTa-v2.
- Procesamiento de texto en un unico paso (encoder), sin generacion autoregresiva.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingue; los idiomas no estan declarados.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Filtrado de llamadas fraudulentas en centralitas VoIP: el modelo puede clasificar transcripciones en streaming y marcar segmentos sospechosos para revision humana o bloqueo automatico, aprovechando la baja latencia de un encoder ONNX.
- Moderacion en plataformas de atencion al cliente: integrado en un pipeline ASR + clasificador, permite alertar a agentes humanos cuando una llamada entra en patrones de estafa (suplantacion de identidad, solicitud de credenciales).
- Analisis forense de grabaciones: procesamiento por lotes de transcripciones historicas para identificar casos de fraude y priorizar investigaciones.
- Sistemas de alerta temprana para banca telefonica: clasificacion en tiempo real de llamadas entrantes para activar protocolos de verificacion adicional.
- Investigacion academica en deteccion de fraude conversacional: base para experimentos de ajuste fino o comparativas con otros encoders.
- Prototipado rapido de clasificadores de texto: al estar en ONNX y con licencia Apache 2.0, puede servir como punto de partida en entornos de bajo coste.
- Integracion en pipelines de compliance: clasificacion automatica de conversaciones para auditoria regulatoria, siempre que se valide su precision con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; un DeBERTa-v2 base o large en ONNX suele requerir entre 0.5 y 2 GB de VRAM segun precision y tamano real del checkpoint.
- GPU recomendadas: no se especifican; por el tipo de modelo, cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, previsiblemente, dado el formato ONNX y el tamano de un encoder DeBERTa-v2.
- Opciones de despliegue: ONNX Runtime, Hugging Face Transformers, y potencialmente vLLM no aplica (no es generativo); llama.cpp no aplica por el formato.
- Latencia y throughput estimados: no disponibles; en un encoder pequeno en ONNX suele ser del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay datos publicados para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anshraj7/DeBERTa_Scam_Detection_in_Live_Calls | no disponible | no disponible | Clasificacion de estafas en llamadas | Apache 2.0 | Hugging Face (0 descargas) |
| microsoft/deberta-v2-base | ~86M (base) | 512 tokens | Encoder general | MIT | Hugging Face |
| microsoft/deberta-v2-large | ~304M (large) | 512 tokens | Encoder general | MIT | Hugging Face |
| roberta-base | ~125M | 512 tokens | Encoder general | MIT | Hugging Face |

La comparativa es aproximada: el modelo de Anshraj7 es un ajuste fino especifico de tarea, mientras que los otros son checkpoints base. No hay datos publicados de rendimiento del modelo de Anshraj7 que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, metricas, idiomas y proceso de ajuste, lo que impide evaluar su fiabilidad.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, sin datos publicados de precision o recall.
- No se declaran idiomas soportados; si el ajuste se hizo solo en ingles, el rendimiento en castellano u otros idiomas puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- El tamano del repo (1.6 GB) es inusualmente grande para un DeBERTa-v2 base, lo que sugiere posibles artefactos adicionales o checkpoints duplicados; conviene inspeccionar el contenido antes de desplegar.
- No se especifica la cabecera de clasificacion ni el formato de salida, por lo que la integracion requiere revisar el codigo del repositorio.
- Para uso en produccion con datos reales de llamadas, es imprescindible validar el modelo con un conjunto propio y considerar requisitos de privacidad y proteccion de datos (RGPD) al procesar transcripciones.

## Enlaces

- Hugging Face: https://huggingface.co/Anshraj7/DeBERTa_Scam_Detection_in_Live_Calls
- Paper DeBERTaV2: https://arxiv.org/abs/2006.03654
- Repositorio oficial DeBERTa: https://github.com/microsoft/DeBERTa
