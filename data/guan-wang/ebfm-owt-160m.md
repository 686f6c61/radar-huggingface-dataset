# guan-wang/EBFM-OWT-160M

## Resumen

EBFM-OWT-160M es un punto de control de preentrenamiento de la familia OpenEBFM, un modelo de lenguaje basado en energia (energy-based language model) publicado por el autor guan-wang en el marco del proyecto OpenEBFM del Data Mining Lab (datamllab). El modelo esta disenado para la tarea de fill-mask (prediccion enmascarada) y se exporta en formato compatible con Hugging Face Transformers mediante codigo remoto personalizado.

La arquitectura es una implementacion propia de OpenEBFM (variante d12) con 12 bloques transformer, dimension de embedding de 768, 6 cabezas de atencion y un vocabulario de 32.768 tokens. El punto de control fue entrenado sobre el corpus OWT (OpenWebText) en fase de preentrenamiento y declara una escala de parametros de 135M, aunque los metadatos del Hub registran 135.390.720 parametros de pesos completos.

Su relevancia radica en que la formulacion basada en energia es una alternativa a los modelos autoregresivos clasicos, y este repositorio ofrece una exportacion practica lista para usar con `AutoModelForMaskedLM`, ademas de acompanar al informe tecnico OpenESM (arXiv:2610.33005). El repo ocupa 1.8 GB e incluye pesos en safetensors, codigo remoto de modelado y configuracion, y tokenizador serializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Implementacion personalizada OpenEBFM (variante d12), basada en bloques transformer |
| Parametros totales | 135.390.720 (etiqueta de escala: 135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors); codigo remoto en Python |

Otros datos de configuracion extraidos del checkpoint: 12 bloques transformer, dimension de embedding 768, 6 cabezas de atencion, vocabulario de 32768 tokens, tamano del repositorio 1.8 GB. Pipeline declarado: fill-mask.

## Arquitectura y entrenamiento

El modelo pertenece a la familia OpenEBFM, un marco de modelos de lenguaje basados en energia. La configuracion exportada corresponde a la variante d12: 12 bloques transformer con dimension de embedding de 768 y 6 cabezas de atencion, con una longitud de contexto de 2048 tokens y un vocabulario de 32768 tokens. El tokenizador es una implementacion serializada propia (tokenizer.pkl) que requiere las utilidades del paquete OpenEBFM.

El entrenamiento se realizo sobre el dataset OWT (OpenWebText) y se corresponde con la etapa de preentrenamiento. La model card no detalla el numero de tokens procesados, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La innovacion principal es la formulacion basada en energia propuesta en el informe OpenESM ("Energy-Steered Models Are Scalable Foundation Learners"), que se presenta como una alternativa escalable a los modelos de lenguaje convencionales. El repositorio incluye una tabla de bytes de tokens (token_bytes.pt) empleada por las metricas de OpenEBFM.

## Capacidades

- Relleno de mascaras (fill-mask): prediccion de tokens enmascarados en una secuencia, tarea principal declarada en el pipeline.
- Modelado de lenguaje enmascarado de tipo BERT-like mediante la interfaz `AutoModelForMaskedLM`.
- Exposicion de logits por posicion, apta para extraccion de representaciones y puntuacion de secuencias.
- No se documentan capacidades de generacion autoregresiva de texto largo, razonamiento multi-paso, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte multilingue explicito; los idiomas soportados figuran como no disponibles.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Relleno de huecos en texto: dado un fragmento con tokens enmascarados, el modelo predice las palabras faltantes, util para prototipado de tareas de completado enmascarado sobre datos del dominio de OpenWebText.
- Extraccion de representaciones para clasificacion: usar los logits y estados ocultos del modelo como caracteristicas para tareas descendentes de clasificacion de texto en ingles, aprovechando los 2048 tokens de contexto.
- Investigacion sobre modelos basados en energia: replicar y comparar la formulacion OpenEBFM frente a modelos autoregresivos de tamano comparable, tanto en calidad de prediccion como en propiedades de energia.
- Evaluacion experimental de metricas de bytes: el repositorio incluye token_bytes.pt para las metricas de OpenEBFM, lo que permite reproducir protocolos de evaluacion del informe tecnico.
- Fine-tuning supervisado para tareas de relleno de huecos especificas: partir del checkpoint de preentrenamiento y ajustar con `AutoModelForMaskedLM` sobre un conjunto etiquetado propio.
- Docencia y estudio de arquitecturas personalizadas: el codigo remoto (modeling_ebfm.py, configuration_ebfm.py) sirve como ejemplo practico de exportacion de una arquitectura no estandar a Transformers con `trust_remote_code=True`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas de MMLU, HumanEval, GSM8K ni de tareas de fill-mask. El informe asociado (arXiv:2610.33005, "OpenESM: Energy-Steered Models Are Scalable Foundation Learners") podria contener resultados, pero no se dispone de ellos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5-0,7 GB de pesos (135,39 millones de parametros), mas memoria de activaciones segun la longitud de secuencia. En FP16/BF16, en torno a 0,3 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para inferencia, incluidas RTX 3060, RTX 4070 y RTX 4090. Tambien es viable en CPU para pruebas.
- Caben en GPU consumer: si, con margen amplio, incluso modelos de gama baja.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y el codigo remoto personalizado limitan las alternativas fuera de Transformers.
- Latencia y throughput estimados: no disponibles.
- Requisitos adicionales: torch, transformers y tiktoken; la primera carga solicita revisar y permitir el codigo remoto del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-OWT-160M (este) | 135,39M | 2048 | Fill-mask (EBFM) | MIT | Hugging Face, safetensors + codigo remoto |
| Modelos BERT-base comparables | ~110M | 512 | Fill-mask | Apache 2.0 / MIT | Hugging Face, librerias estandar |
| Modelos RoBERTa-base comparables | ~125M | 512 | Fill-mask | MIT | Hugging Face, librerias estandar |
| Modelos GPT-2 de tamano similar | ~124M | 1024 | Generacion autoregresiva | MIT | Hugging Face, librerias estandar |

No se dispone de datos de rendimiento para comparar numericamente con estos modelos. La ventaja diferencial de EBFM-OWT-160M es la formulacion basada en energia y un contexto de 2048 tokens, superior al de BERT/RoBERTa base; su desventaja es la dependencia de `trust_remote_code` y la ausencia de soporte documentado en runtimes de inferencia populares.

## Limitaciones y advertencias

- Modelo de preentrenamiento: no esta ajustado para instrucciones ni para tareas conversacionales; su uso directo se limita a fill-mask y extraccion de representaciones.
- Riesgo de alucinacion en predicciones de tokens enmascarados, especialmente en dominios no presentes en OWT.
- Idiomas soportados no disponibles; entrenado sobre OWT (texto web en ingles), por lo que el rendimiento en castellano o en otros idiomas no esta garantizado.
- Licencia MIT: permite uso comercial, pero requiere la inclusion del aviso de licencia y no ofrece garantias.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; conviene auditar modeling_ebfm.py y configuration_ebfm.py antes de entornos de produccion.
- Etiquetas conflictivas en el repositorio: el ID indica 160M mientras la model card denomina al modelo EBFM-OWT-135M y la escala declarada es 135M; conviene verificar la configuracion antes de desplegar.
- El tokenizador es propio (tokenizer.pkl) y depende de utilidades de OpenEBFM; no es un tokenizador estandar de Transformers.
- Sin benchmarks publicados en la informacion disponible: no se puede acreditar la calidad del modelo frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/guan-wang/EBFM-OWT-160M
- Repositorio de codigo OpenEBFM: https://github.com/datamllab/openebfm
- Informe tecnico (OpenESM): https://huggingface.co/papers/2610.33005
- arXiv:2610.33005 (referencia del informe): https://arxiv.org/abs/2610.33005
