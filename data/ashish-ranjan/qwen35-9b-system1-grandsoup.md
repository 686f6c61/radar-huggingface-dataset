# Ashish-Ranjan/qwen35-9b-system1-grandsoup

## Resumen

`qwen35-9b-system1-grandsoup` es un ajuste fino del modelo `Qwen/Qwen3.5-9B` publicado por el usuario Ashish-Ranjan, orientado a la extraccion estructurada de JSON en una sola pasada ("system-1"), es decir, sin cadena de razonamiento. El modelo parte del backbone textual `Qwen3_5ForCausalLM` de 8,95B parametros, al que se han eliminado la torre de vision y la cabeza MTP del modelo base (0,63B de parametros no usados). El resultado es un checkpoint de 17,9 GB en `bfloat16` especializado en decodificacion restringida por esquema en vLLM 0.34 o superior.

Su relevancia radica en que combina varias tecnicas de ajuste (LoRA de alto rango, DPO anclado con rollouts on-policy bajo restricciones de esquema, y un model soup en espacio de pesos) para maximizar la precision de extraccion JSON con latencia minima. El autor reporta un 78,19% de Overall SOB en un leaderboard privado y un 100% de cumplimiento de esquema JSON en su benchmark local de 420 prompts. La licencia es Apache 2.0 y el modelo se publica junto a un dataset sintetico de 9.832 registros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForCausalLM` (text-only, con capas Gated DeltaNet y SwiGLU MLP) |
| Parametros totales | 8,95B (segun model card; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de vLLM; no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | `bfloat16` en este checkpoint; el autor publica variantes `W8A8-FP8` (canal a canal) y `Block-FP8` en otros repos de la misma familia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone textual de `Qwen/Qwen3.5-9B`, un transformer con atencion estandar y capas Gated DeltaNet, del que se eliminan 0,63B de parametros correspondientes a la torre de vision y la cabeza MTP, pasando de 9,58B a 8,95B. Se modifica la plantilla de chat (`chat_template.jinja`) y `tokenizer_config.json` para prefijar por defecto las etiquetas think vacias, de modo que vLLM nunca entre en modo de razonamiento cuando `enable_thinking` no se especifica. Esto fuerza un comportamiento "system-1" de una sola pasada.

El entrenamiento se documenta en cinco etapas: (1) eliminacion de parametros no usados y bloqueo de plantilla; (2) LoRA SFT de alto rango (`r=64, alpha=128`) sobre todas las proyecciones lineales de atencion, Gated DeltaNet y MLP SwiGLU, con enmascaramiento de perdida solo en la parte de completion JSON y NEFTune (`alpha=5.0`); (3) DPO anclado con 9.600 rollouts on-policy generados en vLLM bajo `StructuredOutputsParams(json=schema)` sobre 1.200 prompts dificiles, con `beta=0.12` y un termino `+0.35 * NLL`; (4) model soup en espacio de pesos lineal (estilo WiSE-FT) combinando checkpoints independientes con pesos 65%/35% para cancelar varianza del generador sintetico; y (5) cuantizacion opcional `W8A8-FP8` canal a canal para GPUs Blackwell. El dataset sintetico asociado tiene 9.832 registros de SFT, RL, evaluacion y DPO on-policy, sin solapamiento con `interfaze-ai/sob`.

## Capacidades

- Generacion de texto y extraccion estructurada de JSON en una sola pasada, sin cadena de razonamiento.
- Decodificacion restringida por esquema mediante `StructuredOutputsParams(json=schema)` en vLLM, con 100% de cumplimiento de esquema reportado en el benchmark local.
- Extraccion a partir de texto, y segun la model card tambien de OCR de imagen y ASR de audio (aunque el backbone es text-only, lo que sugiere que esas metricas provienen de un pipeline externo).
- Soporte de tool calling y function calling: no se menciona explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible, el modelo esta disenado para una sola pasada.
- Capacidades multilingues: no disponible.
- Capacidad especial: modo system-1 forzado por plantilla, sin latencia de cadena de razonamiento.
- Integracion con vLLM 0.34 o superior y `trust_remote_code=True`.

## Casos de uso

- Extraccion de campos estructurados de documentos: el modelo convierte texto libre en JSON conforme a un esquema dado en una sola pasada, adecuado para pipelines de ingestion documental donde la latencia importa.
- Clasificacion y enrutado con salida JSON: al garantizar cumplimiento de esquema, se puede usar para etiquetar tickets, correos o registros con categorias predefinidas sin post-procesado.
- Extraccion de datos de conversaciones: el modelo se entreno con prompts de correccion de hablante, por lo que encaja en transcripciones de reuniones o llamadas donde hay que separar intervenciones y atributos.
- Aritmetica y agregacion en tablas: el benchmark local incluye prompts de aritmetica multi-fila, util para extraer totales, sumas o comparaciones de registros tabulares.
- Servicio de extraccion como API: con vLLM y `StructuredOutputsParams`, se puede exponer un endpoint compatible con OpenAI que devuelva JSON validado para integraciones de terceros.
- Pipeline de OCR o ASR con salida estructurada: segun la model card, el modelo se evalua en tareas de Image-OCR y Audio-ASR (77,5% y 39,7% de precision respectivamente), por lo que puede integrarse detras de un extractor de texto o voz para normalizar la salida a JSON.
- Generacion de datos sinteticos etiquetados: el dataset asociado y el metodo de DPO on-policy pueden reutilizarse para producir pares de extraccion correctos e incorrectos en dominios nuevos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Leaderboard privado, Overall SOB | 78,19% |
| Leaderboard privado, Val Acc | 73,0% (Text 89,5%, Image-OCR 77,5%, Audio-ASR 39,7%) |
| Leaderboard privado, Avg E2E Latency (RTX PRO 6000) | 12,97 s |
| Leaderboard privado, Final Score | 76,05% |
| Local 420-Prompt, Practice-130 Overall SOB | 81,31% |
| Local 420-Prompt, Blind-OOD-90 Overall SOB | 86,23% |
| Local 420-Prompt, Unseen-200 Overall SOB | 84,96% |
| Local 420-Prompt, JSON Schema Compliance | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 18 GB solo de pesos, mas cache KV; con contexto de 65.536 tokens la huella crece de forma significativa.
- GPU recomendadas: el autor reporta latencia en RTX PRO 6000 (12,97 s de media end-to-end en el leaderboard privado); para las variantes FP8 menciona `4x B200` en la fase de refinamiento.
- Cabe en GPU consumer: si, en `bfloat16` cabe en GPUs de 24 GB o mas (RTX 4090, RTX 3090) con contexto moderado; para contexto largo conviene cuantizar o usar las variantes `W8A8-FP8` publicadas.
- Opciones de despliegue: vLLM 0.34 o superior (soporte explicito con `StructuredOutputsParams`); tambien es compatible con transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,97 s de latencia media end-to-end en RTX PRO 6000 segun el leaderboard privado; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen35-9b-system1-grandsoup` | 8,95B | 65.536 | Extraccion JSON system-1, model soup | Apache 2.0 | Hugging Face |
| `Ashish-Ranjan/qwen35-9b-system1-v3w8a8` | 8,95B (FP8) | 65.536 | Soup 96/4 + W8A8-FP8, 77,22% Final Score | Apache 2.0 | Hugging Face |
| `Ashish-Ranjan/qwen35-9b-system1-c42-w8a8` | 8,95B (FP8) | 65.536 | JSON compacto 42/58 + W8A8-FP8, 76,79% Final Score | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-9B` | 9,58B | no disponible | Modelo base multimodal con thinking | no disponible en la info | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en extraccion estructurada; su comportamiento fuera de tareas JSON no esta documentado y no se recomienda para generacion abierta.
- La plantilla de chat fuerza etiquetas think vacias: si se necesita razonamiento explicito, este checkpoint no lo ofrece.
- El rendimiento en Audio-ASR es bajo (39,7% en el leaderboard privado), por lo que no es fiable para extraccion a partir de audio.
- Los datos de benchmarks provienen de un leaderboard privado y de un benchmark local del propio autor, no de evaluaciones independientes.
- El dataset de entrenamiento es 100% sintetico, lo que puede introducir sesgos del generador; el model soup mitiga parte de esa varianza pero no la elimina.
- Riesgo de alucinacion en campos no presentes en el texto de entrada: aunque el esquema se cumple, los valores pueden ser inventados si el prompt no contiene la informacion.
- No se especifican los idiomas soportados; el entrenamiento parece orientado a ingles por los prompts descritos.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-9B` tiene su propia licencia que conviene revisar.
- El numero de descargas (22) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-grandsoup
- Dataset asociado: https://huggingface.co/datasets/Ashish-Ranjan/system1-structured-extraction-synth
- Variante v3w8a8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-v3w8a8
- Variante c42-w8a8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-c42-w8a8
- Variante w8a8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-w8a8
- Variante compact-w8a8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-compact-w8a8
- Variante fp8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-fp8
- Variante extract: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
