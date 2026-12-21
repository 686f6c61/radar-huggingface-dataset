# FRAMERIA/cybersense-wangchanberta

## Resumen

CyberSense-wangchanberta es un modelo de clasificación de texto en tailandés desarrollado por FRAMERIA, obtenido mediante fine-tuning de WangchanBERTa (airesearch/wangchanberta-base-att-spm-uncased) para detectar mensajes SMS fraudulentos (scam) frente a mensajes legítimos. El modelo resuelve un problema concreto de seguridad: filtrar automáticamente SMS sospechosos en tailandés, un idioma con relativamente pocos recursos en el ecosistema de modelos abiertos.

Técnicamente es un transformer encoder de tipo BERT (CamemBERT/WangchanBERTa) con 105.245.954 parámetros, entrenado con un prefijo de remitente (`Sender: <nombre> | <mensaje>`) y una ventana de 128 tokens. Su relevancia actual es limitada pero clara: sirve como artefacto de demostración y base para sistemas de detección de fraude por SMS en tailandés, con una licencia permisiva con atribución (CC-BY-SA-4.0) y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (WangchanBERTa, tipo BERT/CamemBERT) |
| Parametros totales | 105.245.954 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de entrenamiento/inferencia indicada en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión estándar; no se documentan versiones cuantizadas) |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC-BY-SA-4.0 (heredada de WangchanBERTa) |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto binaria (scam / legítimo) |
| Modelo base | airesearch/wangchanberta-base-att-spm-uncased |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación de secuencias sobre WangchanBERTa, un encoder transformer preentrenado específicamente para tailandés con tokenizador SentencePiece (`spm-uncased`). La cabeza de clasificación produce dos logits (clase 0 = legítimo, clase 1 = scam), y la inferencia se realiza aplicando softmax sobre los logits para obtener la probabilidad de fraude.

El entrenamiento se realizó sobre un conjunto de 700 mensajes SMS en tailandés (350 scam y 350 legítimos): 253 recogidos de teléfonos reales, 444 generados por IA a partir de los reales y 3 con etiqueta poco clara. La partición fue fija: 405 de entrenamiento, 104 de validación, 105 de test y 86 descartados (casi-duplicados de test/validación y etiquetas ambiguas). Se entrenó durante 5 épocas con tamaño de lote 16, seleccionando el mejor checkpoint por F2-score en la clase scam (recall ponderado 2× respecto a precisión). No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa; se trata de un ajuste supervisado estándar.

## Capacidades

- Clasificación binaria de mensajes SMS en tailandés: scam (1) frente a legítimo (0).
- Inferencia con prefijo de remitente obligatorio: el formato esperado es `Sender: <nombre> | <texto>`, usando `Sender: SMS | <texto>` cuando el remitente es desconocido.
- Salida de probabilidad calibrada mediante softmax sobre los logits (probabilidad de scam).
- Procesamiento de mensajes cortos (hasta 128 tokens), adecuado para SMS.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Monolingüe en tailandés; no se documenta soporte multilingüe.

## Casos de uso

- Filtrado de SMS entrantes en aplicaciones de mensajería: el modelo puede puntuar cada mensaje con una probabilidad de scam y marcar automáticamente los que superen un umbral, usando el prefijo de remitente para mejorar la señal.
- Sistemas de alerta para usuarios finales: integrado en una app móvil o en un gateway SMS, puede mostrar un aviso cuando la probabilidad de fraude supere un umbral configurable, con la ventaja de procesar solo 128 tokens y ejecutarse en CPU.
- Análisis de campañas de phishing por SMS: un analista puede pasar lotes de mensajes sospechosos por el modelo para priorizar manualmente los de mayor probabilidad de scam.
- Enriquecimiento de pipelines antifraude: como componente de un sistema mayor que combine reglas (dominios acortados, palabras clave) con la puntuación del modelo para reducir falsos negativos.
- Investigación en detección de fraude en tailandés: sirve como línea base reproducible frente a la que comparar modelos futuros, dado que la model card publica resultados de un baseline TF-IDF.
- Demo educativa o prototipo: por su tamaño (105 M de parámetros) y formato safetensors, es fácil de desplegar en un notebook o en un servicio ligero para demostrar clasificación de texto en tailandés.
- Moderación de contenido en plataformas de mensajería: como primera capa de triaje antes de revisión humana, siempre que se combine con otras señales dada la limitación de fiabilidad documentada.

## Benchmarks y rendimiento

Evaluación sobre 105 mensajes reales no usados en entrenamiento ni en selección del modelo:

| Modelo | Accuracy | Scam recall | F2 |
|---|---|---|---|
| TF-IDF + Logistic Regression (texto) | 96,2 % | 98,0 % | 97,2 % |
| TF-IDF + Logistic Regression (remitente + texto) | 97,1 % | 98,0 % | 97,6 % |
| Este modelo (remitente + texto) | 97,1 % | 98,0 % | 97,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La propia model card advierte que el test es pequeño y relativamente fácil, y que un baseline TF-IDF obtiene la misma puntuación, por lo que estos resultados no demuestran superioridad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (105 M de parámetros) y alrededor de 0,2-0,3 GB en fp16/bf16; el repositorio ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4 o incluso en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna y también en CPU.
- Opciones de despliegue: Hugging Face Transformers (`AutoModelForSequenceClassification`), TorchScript/ONNX para optimización, y servicios de inferencia estándar de Transformers. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos generativos, no a encoders de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la longitud de 128 tokens, la inferencia en CPU es viable para uso interactivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRAMERIA/cybersense-wangchanberta | 105,2 M | 128 tokens | Clasificación scam SMS (th) | CC-BY-SA-4.0 | Hugging Face |
| airesearch/wangchanberta-base-att-spm-uncased | ~105 M (base) | 416 tokens (modelo base) | Preentrenamiento encoder (th) | CC-BY-SA-4.0 | Hugging Face |
| TF-IDF + Logistic Regression (baseline de la model card) | No aplica | No aplica | Clasificación scam SMS (th) | No disponible | Referencia en la model card |

No se dispone de datos de otros modelos comparables específicos de detección de scam en tailandés en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test es pequeño (105 mensajes) y relativamente fácil; un baseline TF-IDF obtiene la misma puntuación, por lo que el modelo no demuestra ser superior a métodos simples.
- El modelo puede equivocarse con alta confianza (la model card lo advierte explícitamente).
- El rendimiento en mensajes del mundo real puede ser inferior al reportado en el test.
- La model card recomienda usarlo como demo y artefacto de investigación, no como única salvaguarda.
- Entrenado con 444 de 700 mensajes generados por IA, lo que puede introducir sesgos respecto a la distribución real de SMS fraudulentos.
- Monolingüe en tailandés; no procesa otros idiomas.
- Ventana de contexto de 128 tokens: mensajes más largos se truncan.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia; revisar implicaciones antes de integrarlo en productos propietarios.
- Requiere el prefijo de remitente en el formato exacto (`Sender: <nombre> | <texto>`) para reproducir el rendimiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FRAMERIA/cybersense-wangchanberta
- Modelo base WangchanBERTa: https://huggingface.co/airesearch/wangchanberta-base-att-spm-uncased
- Repositorio CyberSense: https://github.com/zenoframeria/CyberSense
