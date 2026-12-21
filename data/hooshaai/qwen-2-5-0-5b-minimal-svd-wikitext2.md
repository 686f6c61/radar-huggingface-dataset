# Hooshaai/qwen-2.5-0.5b-minimal-svd-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-minimal-svd-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI) ha sustituido quirurgicamente los bloques de atencion del decodificador por el modulo `minimal_svd` de la libreria NeuralOps, una atencion factorizada mediante SVD de proyeccion de bajo rango. El modelo se ha reentrenado mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) para recuperar la calidad predictiva tras la cirugia de atencion.

El interes no esta en el rendimiento final, sino en la metodologia: demuestra que es posible reemplazar 18 de las 24 capas de atencion cuadratica por un operador subcuadratico (`hybrid_3_1`, con 6 capas ancla cuadraticas conservadas en los indices 3, 7, 11, 15, 19 y 23) y recuperar la perplejidad de un valor inicial de 510683.39 hasta 242.01 en 428 pasos de optimizacion (180.5 segundos, 15507 MB de VRAM en pico). Es un artefacto de investigacion sobre arquitecturas de atencion eficiente, no un modelo listo para produccion: la perplejidad final sigue siendo muy superior a la del modelo base original y el entrenamiento se limita a un unico dataset en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B con atencion `minimal_svd` (SVD-factorized low-rank projection attention) en 18/24 capas; patron `hybrid_3_1` |
| Parametros totales | No disponible (heredados de Qwen2.5-0.5B; el repo pesa 0.1 GB con `model.safetensors` de 917.45 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 917.45 MB, `attention_weights.safetensors` 59.24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`, GQA 14:2) y aplica una cirugia de atencion mediante `QwenAttentionAdapter`, que expande automaticamente las cabezas KV 7x cuando es necesario y aplica el contrato Single-`o_proj`. El modulo `MinimalSVDAttention` soporta atencion causal, bidireccional y cross-attention, asi como GQA nativo; el soporte de RoPE figura como `N/A` en la tabla de capacidades del modulo.

El reentrenamiento consiste en una destilacion de conocimiento en dos etapas: la etapa 1 (alineamiento con backbone congelado, 130 pasos, 54.4 s) omite `lm_head` y usa MSE y coseno por capa sobre estados ocultos con peso 0.25; la etapa 2 (destilacion de representaciones multicapa, 298 pasos, 125.8 s) repite el esquema con peso 0.50. En total, 428 pasos con `seq_len=512`, `grad_accum=4` y `topk=64`, en 180.5 segundos y con 15507 MB de VRAM en pico (autocast FP16 con parametros maestros del estudiante en FP32). La perplejidad causal pasa de 510683.39 antes de la destilacion a 242.01 al final.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, con soporte conversacional declarado en el pipeline (`text-generation`).
- Atencion subcuadratica mediante factorizacion SVD de bajo rango en 18 de las 24 capas, con 6 capas de atencion cuadratica completa como anclas.
- Soporte de GQA nativo y de atencion bidireccional y cross-attention a nivel de modulo.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue no disponible: el modelo esta etiquetado unicamente como `en`.

## Casos de uso

- Investigacion sobre atencion eficiente: sirve como referencia reproducible para medir cuanto rendimiento se pierde al sustituir atencion cuadratica por un operador SVD de bajo rango en un modelo de 0.5B, usando la perplejidad en WikiText-2 como metrica de control.
- Validacion de pipelines de cirugia de atencion: el checkpoint permite comprobar que el adaptador `QwenAttentionAdapter` y el patron `hybrid_3_1` cargan correctamente y producen texto coherente tras la sustitucion de capas.
- Experimentos de destilacion de conocimiento: las metricas de las dos etapas (130 y 298 pasos, con pesos de MSE y coseno de 0.25 y 0.50) sirven de linea base para comparar estrategias de recuperacion tras una cirugia arquitectonica.
- Pruebas de carga con la libreria NeuralOps: el ejemplo `load_surgeried_model` permite verificar la integracion del hub con checkpoints quirurgicos en un entorno de desarrollo.
- Benchmarking de infraestructura: con 15507 MB de VRAM en pico durante el entrenamiento, es un caso util para dimensionar requisitos de memoria en procesos de ajuste de modelos pequenos con autocast FP16.
- Docencia y divulgacion: ilustra de forma concreta el impacto de una modificacion arquitectonica agresiva sobre la perplejidad (de 510683.39 a 242.01) y el coste de recuperarla mediante destilacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (Causal Language Modeling) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 242.01 |

Telemetria de entrenamiento declarada:

| Metrica / etapa | Valor | Notas |
|---|---|---|
| Perplejidad causal previa a KD (etapa 0) | 510683.39 | Baseline zero-shot tras la cirugia |
| Perplejidad causal posterior a KD | 242.01 | Perplejidad final de validacion |
| Delta de perplejidad | -510441.38 | Delta negativo indica recuperacion |
| Etapa 1 (alineamiento con backbone congelado) | 130 pasos (54.4 s) | `lm_head` omitido; MSE y coseno por capa (0.25) |
| Etapa 2 (KD de representaciones multicapa) | 298 pasos (125.8 s) | MSE y coseno por capa (0.50) |
| Pasos y tiempo totales | 428 pasos / 180.5 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico en GPU | 15507 MB | Autocast FP16 con parametros maestros en FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0.1 GB y los pesos en safetensors suman aproximadamente 976.69 MB, por lo que en FP16 el modelo cabe holgadamente en GPU consumer.
- VRAM pico documentada en entrenamiento: 15507 MB (autocast FP16 con parametros maestros en FP32).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer con al menos 2-3 GB de VRAM libre deberia poder cargar los pesos en FP16.
- Cabe en GPU consumer: si, por tamano de pesos (aproximadamente 1 GB en safetensors).
- Opciones de despliegue: la model card documenta la carga mediante `transformers` (`AutoModelForCausalLM`) y la API `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-minimal-svd-wikitext2 | No disponible (base Qwen2.5-0.5B) | No disponible | PPL WikiText-2 val: 242.01 | MIT | Hugging Face (69 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B | 0.5B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otras variantes de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | MIT (segun el repositorio NeuralOps) | No disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia cuantitativo es la perplejidad previa a la destilacion (510683.39) frente a la final (242.01).

## Limitaciones y advertencias

- La perplejidad final (242.01) es muy elevada para un modelo de 0.5B en WikiText-2, lo que indica una degradacion sustancial respecto al modelo base; no es apto para uso en produccion sin una evaluacion adicional.
- El entrenamiento se limita a WikiText-2 en ingles con `seq_len=512`; no hay evidencia de generalizacion a otros dominios ni a otros idiomas.
- El modulo declara soporte de RoPE como `N/A`, lo que puede afectar al comportamiento posicional mas alla de la longitud vista en entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; dado el nivel de perplejidad, cabe esperar generaciones poco fiables.
- Sesgos conocidos: no documentados; el modelo hereda los del checkpoint base Qwen2.5-0.5B y los del corpus WikiText-2.
- Licencia MIT: permite uso comercial, pero el checkpoint deriva de Qwen2.5-0.5B, cuyos terminos deben verificarse por separado.
- El resultado de perplejidad esta marcado como `verified: false` en el model-index: son datos declarados por el autor, no reproducidos de forma independiente.
- La model card incluye ejemplos de codigo que referencian rutas y repositorios (`tahamajs/...`, `scripts.benchmarks.qwen_zoo_train_mix`) distintos del ID publicado (`Hooshaai/...`), lo que puede complicar la reproduccion.
- El campo `library_name` es `neuralops`, una libreria no estandar; la carga con `transformers` requiere aplicar antes la cirugia de atencion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-minimal-svd-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
