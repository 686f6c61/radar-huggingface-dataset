# ExemplumLab/granite-4.1-3b-semantic-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-semantic-lora-v1` es un adaptador LoRA de ambito de tarea (semantic routing) publicado por ExemplumLab sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. No es un modelo completo: es un release solo de adaptador que debe cargarse con PEFT sobre el modelo base fijado. El metodo de entrenamiento declarado es `sft_lora` (supervision fina con LoRA) en precision bf16.

El adaptador ocupa unos 0,1 GB en el repositorio y esta orientado a enrutamiento semantico: clasificar o dirigir peticiones hacia la tarea o el flujo adecuado. La model card aporta una medicion concreta de huella en vLLM 0.10.2 con bf16 y contexto de 4096 en una RTX 4500 Ada: 8,17 GiB no-KV (6,44 de pesos + 0,93 de activacion pico + 0,02 no-torch + 0,78 de CUDA graph), con 10 GB recomendados para dejar margen a la cache KV.

Su relevancia es limitada y acotada: se trata de un adaptador de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin datos de benchmarks generales publicados y con una unica evidencia de evaluacion (30/30 en un pack dev de semantic-match). Es util como ejemplo de release reproducible con checksums y evidencia de evaluacion, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `ibm-granite/granite-4.1-3b` |
| Parametros totales | 3,0 B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (contexto medido en la evaluacion de vLLM) |
| Tipos de cuantizacion | bf16 (unico declarado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante `sft_lora` sobre el modelo base Granite 4.1 3B de IBM. El repositorio incluye los ficheros PEFT (`adapter_config.json`, `adapter_model.safetensors`), plantilla de chat (`chat_template.jinja`), tokenizador y metadatos de release (`manifest.json`, `SHA256SUMS`). No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio ajuste LoRA.

La carga prevista es con PEFT sobre el modelo base fijado: se instancia `AutoModelForCausalLM.from_pretrained('ibm-granite/granite-4.1-3b')` y se envuelve con `PeftModel.from_pretrained(base, 'adapter')`. El release es solo de adaptador: no incluye pesos fusionados, GGUF ni bundles MLX. La evaluacion incluida (`eval/dev-semantic-match-2027-01.json`, `eval/summary.json`, `eval/training-metrics.json`) corresponde a un pack dev determinista de semantic-match con 30 aciertos sobre 30 casos, que el autor advierte explicitamente que no constituye una afirmacion de capacidad general.

## Capacidades

- Enrutamiento semantico de tareas: clasificar o dirigir peticiones hacia el flujo o la tarea adecuada, que es el proposito declarado del adaptador.
- Generacion de texto heredada del modelo base Granite 4.1 3B (capacidades concretas del base no documentadas en esta ficha).
- Carga mediante PEFT sobre el modelo base fijado, con plantilla de chat incluida.
- Evaluacion reproducible con checksums SHA-256 y manifiesto de release.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingues especificas de este adaptador.

## Casos de uso

- Enrutamiento de consultas en un asistente: el adaptador clasifica la intencion de la peticion y la dirige al flujo o modelo especializado correspondiente, aprovechando su entrenamiento especifico en semantic routing.
- Clasificacion de tickets de soporte: asignar cada ticket a la cola o al agente adecuado segun su contenido semantico, con un modelo de 3 B que cabe en GPU consumer.
- Pre-filtrado en pipelines RAG: decidir si una consulta requiere recuperacion documental o puede resolverse directamente, reduciendo llamadas innecesarias al retriever.
- Despliegue ligero en produccion: servir el adaptador con vLLM 0.10.2 en bf16 a 4096 de contexto sobre una RTX 4500 Ada con 10 GB recomendados, segun la medicion del autor.
- Validacion de releases de modelos: usar el manifiesto y los checksums SHA-256 como referencia para verificar integridad antes de cargar el adaptador en un entorno controlado.
- Experimentacion con PEFT: servir como ejemplo reproducible de adaptador LoRA con evidencia de evaluacion incluida para comparar metodologias de ajuste.

## Benchmarks y rendimiento

| Pack | Version | Aprobados | Total | Estado |
|---|---|---:|---:|---|
| `semantic-match` | `2027-01` | 30 | 30 | verificado |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que las puntuaciones de tarea son mediciones deterministas de un pack dev y no afirmaciones de capacidad general.

## Requisitos de hardware

- Huella medida por el autor en vLLM 0.10.2, bf16, contexto 4096, RTX 4500 Ada: 8,17 GiB no-KV (6,44 GiB de pesos + 0,93 GiB de activacion pico + 0,02 GiB no-torch + 0,78 GiB de CUDA graph).
- VRAM recomendada: 10 GB para dejar margen a la cache KV.
- GPU de referencia: RTX 4500 Ada. No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer de gama alta con al menos 10 GB de VRAM; no se confirma su encaje en GPUs de 8 GB.
- Despliegue: vLLM 0.10.2 (medido); carga con PEFT y Transformers. No se incluyen pesos fusionados, GGUF ni MLX, por lo que llama.cpp y Ollama requeririan fusionar y convertir el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base `ibm-granite/granite-4.1-3b` y su licencia apache-2.0.
- No incluye pesos fusionados, GGUF ni MLX; los formatos de despliegue habituales (llama.cpp, Ollama) requieren conversion previa.
- La unica evidencia de evaluacion es un pack dev determinista de 30 casos de semantic-match; no respalda capacidades generales.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en esta ficha.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin adopcion publica documentada.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de usar el release.
- Licencia apache-2.0 permisiva para uso comercial, sujeta a las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-semantic-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
