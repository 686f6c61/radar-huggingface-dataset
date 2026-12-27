# asamoahtekyi/telco_churn

## Resumen

`telco_churn` es un modelo de clasificación de texto obtenido mediante ajuste fino (*fine-tuning*) del modelo `distilbert-base-uncased` de DistilBERT. Lo publica el usuario de Hugging Face `asamoahtekyi` y, por el nombre y la pipeline declarada (`text-classification`), está orientado a tareas de predicción sobre datos de clientes de telecomunicaciones, presumiblemente clasificación binaria o multiclase de abandono (*churn*). El repositorio ocupa 0,3 GB y los metadatos del Hub indican 66.955.010 parámetros.

Se trata de un modelo derivado de un transformer de tipo codificador (*encoder-only*) preentrenado en inglés, con un tamaño de contexto y una arquitectura heredados directamente del modelo base. Su relevancia práctica es limitada: se publicó el 26 de diciembre de 2026, no acumula descargas ni valoraciones, la model card está generada automáticamente y no documenta el conjunto de datos, las etiquetas ni el dominio real de aplicación. Es, por tanto, un artefacto experimental o de demostración más que un modelo listo para producción.

No hay información sobre arquitectura interna, longitud de contexto efectiva, idiomas declarados ni formato del dataset de entrenamiento más allá de los hiperparámetros y la curva de entrenamiento registrados por el *Trainer* de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only, basada en DistilBERT (`distilbert-base-uncased`) |
| Parametros totales | 66.955.010 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de `distilbert-base-uncased`, sin especificar en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base es `uncased` en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `distilbert/distilbert-base-uncased`, un transformer *encoder-only* destilado de BERT que emplea tokenización *WordPiece* en minúsculas y está preentrenado en inglés. La model card no documenta ninguna modificación estructural respecto al modelo base: no se describe cabecera de clasificación específica, número de clases ni arquitectura de atención particular.

El entrenamiento se realizó con el `Trainer` de Transformers durante 3 épocas, con `learning_rate=2e-05`, `train_batch_size=8`, `eval_batch_size=8`, semilla 42, optimizador `ADAMW_TORCH_FUSED` (betas 0,9/0,999, epsilon 1e-08), scheduler lineal y 2115 pasos totales. El dataset es literalmente "None" en la model card, por lo que no se conoce su composición, tamaño, número de tokens ni proceso de anotación. No se menciona RLHF, DPO ni ningún método de alineación, algo esperable en un encoder de clasificación. Entorno registrado: Transformers 5.20.2, PyTorch 2.11.0+cpu, Datasets 4.8.5, Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto con `pipeline("text-classification")`, orientada presumiblemente a la detección de abandono de clientes en telecomunicaciones.
- Codificación de texto en inglés derivada del preentrenamiento de DistilBERT, aprovechable para extracción de representaciones si se accede a la capa oculta.
- Inferencia en CPU viable gracias al tamaño reducido del modelo base y a su naturaleza *encoder-only*.
- No hay evidencia de soporte de *tool calling*, *function calling*, agentes, razonamiento multi-paso ni modo *thinking*.
- Capacidades multilingües no acreditadas; el modelo base es `uncased` en inglés y no se declaran idiomas adicionales.
- No se documentan capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Clasificación interna de riesgo de abandono en un pipeline de CRM: el modelo se cargaría con `AutoModelForSequenceClassification` y la pipeline `text-classification` para puntuar registros textuales de clientes, siempre que se validase previamente contra un conjunto etiquetado propio, ya que la model card no documenta el esquema de etiquetas.
- Prototipado rápido en CPU: al estar ajustado sobre DistilBERT, puede ejecutarse en máquinas sin GPU para validar un flujo de clasificación antes de invertir en un modelo mayor.
- Base para experimentos de *fine-tuning* adicional: el checkpoint sirve como punto de partida en un dominio cercano (telecomunicaciones, atención al cliente) reentrenando con datos propios.
- Extracción de *embeddings* para búsqueda semántica o agrupamiento si se descarta la cabecera de clasificación y se usa la representación del *pooler*.
- Evaluación comparativa de pipelines de Hugging Face: útil como caso de prueba mínimo con solo 0,3 GB de repositorio y requisitos de Transformers 5.x.
- Servicio HTTP de baja latencia mediante Text Embeddings Inference, dado que el repositorio está marcado como `endpoints_compatible` y `text-embeddings-inference` en sus etiquetas.

## Benchmarks y rendimiento

La model card solo reporta métricas de validación del *Trainer*, sin batería de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Se reproducen los resultados declarados por el autor:

| Métrica | Valor |
|---|---|
| Loss de evaluación (época final) | 0,3985 |
| Error Rate de evaluación (época final) | 0,1909 (es decir, precisión aproximada de 0,8091) |

Evolución por época:

| Época | Paso | Training Loss | Validation Loss | Error Rate |
|---|---|---|---|---|
| 1 | 705 | 0,4592 | 0,4155 | 0,2094 |
| 2 | 1410 | 0,4139 | 0,3962 | 0,1916 |
| 3 | 2115 | 0,3894 | 0,3985 | 0,1909 |

No se han publicado resultados de benchmarks estándar en la información disponible que permitan comparar con otros modelos.

## Requisitos de hardware

- Inferencia en CPU: viable por el tamaño del modelo (66,9 M de parámetros, 0,3 GB en repositorio); la model card registra entrenamiento en PyTorch 2.11.0+cpu.
- VRAM estimada en FP32: aproximadamente 0,27 GB de pesos, más activaciones; en FP16/BF16, aproximadamente 0,13 GB, más activaciones.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o aceleradores A100/H100 sobran para este tamaño; no se publican latencias ni throughput medidos.
- Cabe en cualquier GPU consumer y también en CPU exclusivamente.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), servidores compatibles con Hugging Face Endpoints y Text Embeddings Inference. No consta soporte verificado de vLLM, llama.cpp, Ollama ni TGI, y no se publican formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `telco_churn` (este modelo) | 66,9 M | No disponible | Apache 2.0 | Hugging Face, sin descargas | Checkpoint experimental, sin dataset documentado |
| `distilbert/distilbert-base-uncased` (base) | 66,9 M | No disponible | Apache 2.0 | Hugging Face, amplia adopción | Modelo generalista en inglés, sin cabecera de clasificación específica |
| `bert-base-uncased` | 110 M | 512 tokens | Apache 2.0 | Hugging Face | Base BERT estándar en inglés, mayor que DistilBERT |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | 22,7 M | 512 tokens | Apache 2.0 | Hugging Face | MiniLM entrenado en inglés, orientado a *reranking* |

La comparativa solo se ofrece a nivel de modelo base, ya que no hay información suficiente para comparar el rendimiento específico de `telco_churn` en tareas de clasificación de abandono.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin rellenar ("More information needed") en descripción, usos previstos, limitaciones y datos de entrenamiento.
- El dataset de entrenamiento figura explícitamente como "None", por lo que no se conoce su origen, tamaño, balance de clases ni posibles sesgos.
- No se documentan las etiquetas, el número de clases ni la métrica objetivo; el `Error Rate` de validación de 0,1909 solo tiene sentido dentro del esquema del autor.
- El modelo base `distilbert-base-uncased` está preentrenado en inglés y en mayúsculas normalizadas, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación y deriva de dominio: sin datos de entrenamiento acreditados, el modelo puede generalizar mal fuera del conjunto original.
- Licencia Apache 2.0 permite uso comercial, pero no hay aviso de responsabilidad ni garantía de idoneidad asociado al autor; se recomienda validación con datos propios antes de producción.
- Requiere Transformers 5.x (registrado 5.20.2) para reproducir exactamente el entorno de entrenamiento; versiones anteriores pueden no cargar el checkpoint sin ajustes.
- Riesgo de sobreajuste al conjunto de validación del autor aunque el `Error Rate` apenas mejora entre épocas 2 y 3.
- Sin *safeguards* de seguridad documentados ni evaluación de *prompt injection* aplicable (no es un modelo generativo).

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/asamoahtekyi/telco_churn
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de Transformers (pipeline `text-classification`): https://huggingface.co/docs/transformers/main_classes/pipelines
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
