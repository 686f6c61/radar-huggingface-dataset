# daveancheta/fudge

## Resumen

Fudge es un ajuste fino (fine-tuning) del modelo Orpheus 3B 0.1 FT, publicado por el usuario daveancheta en Hugging Face. Se trata de un modelo de generacion de texto de 3.300.867.072 parametros (aproximadamente 3,3 mil millones) construido sobre la arquitectura Llama, distribuido en formato safetensors y compatible con la libreria transformers y con text-generation-inference. El modelo base, unsloth/orpheus-3b-0.1-ft, es a su vez un ajuste fino de la familia Orpheus orientado a generacion conversacional.

La relevancia de esta ficha es limitada: la model card publicada es practicamente un esqueleto generado automaticamente por el flujo de trabajo de Unsloth, sin detallar el dataset de ajuste, el objetivo del fine-tuning ni los resultados obtenidos. El autor no documenta que problema concreto resuelve Fudge ni en que se diferencia de su modelo base. A fecha de creacion (29 de noviembre de 2026) acumula 375 descargas y ningun "like", lo que sugiere un uso experimental mas que un modelo de referencia.

Por tanto, esta ficha se limita a describir los datos verificables (parametros, licencia, idioma, formato) y advierte explicitamente de la ausencia de informacion tecnica sobre el entrenamiento, los benchmarks y las capacidades reales del ajuste. Cualquier evaluacion en produccion deberia hacerse mediante pruebas propias contra el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivada de unsloth/orpheus-3b-0.1-ft) |
| Parametros totales | 3.300.867.072 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos safetensors en precision original) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,6 GB) |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | unsloth/orpheus-3b-0.1-ft |
| Compatibilidad | text-generation-inference, endpoints_compatible, unsloth |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Orpheus 3B 0.1 FT, un transformer decoder-only de la familia Llama con aproximadamente 3,3 mil millones de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre la longitud de contexto nativa, ya que la model card no incluye la configuracion detallada y el autor no la reproduce.

Respecto al entrenamiento, la unica informacion disponible es que el ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, lo que segun la model card permitio entrenar "2x mas rapido". No se especifica el volumen de datos de ajuste, la composicion del dataset, si se aplico RLHF, DPO o SFT, ni el numero de pasos o epochs. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Orpheus 3B 0.1 FT.
- Compatibilidad con el pipeline text-generation de transformers y con text-generation-inference.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repo.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de chatbots conversacionales en ingles: el modelo puede desplegarse con transformers o TGI para validar rapidamente una interfaz conversacional, aunque su tamano de 3,3B lo hace manejable en una sola GPU.
- Experimentacion academica con fine-tuning: sirve como punto de partida para estudiar el efecto de ajustes posteriores sobre Orpheus 3B, dado que su licencia Apache 2.0 permite modificaciones y redistribucion.
- Generacion de texto en entornos con recursos limitados: con 3,3B de parametros y pesos safetensors de 6,6 GB, puede ejecutarse en GPUs de gama media tras cuantizacion (aunque el repo no incluye versiones GGUF).
- Evaluacion comparativa de ajustes finos: util para medir cuanto aporta un fine-tuning ligero respecto al modelo base en tareas concretas de generacion.
- Base para pipelines de text-generation-inference: al estar etiquetado como endpoints_compatible, puede integrarse en infraestructuras que ya sirven modelos via TGI.
- Docencia y demostraciones de Unsloth/TRL: ejemplifica el flujo de publicacion de un modelo ajustado con estas herramientas en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,6 GB solo para los pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 8-10 GB en total, no confirmada por el autor).
- VRAM estimada tras cuantizacion a 8 bits: en torno a 3,5-4 GB para pesos; a 4 bits, en torno a 2 GB (estimaciones teoricas, no verificadas).
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM para fp16 (RTX 3080/4080/4090, A10, L4, A100, H100). Para cuantizacion 4 bits, GPUs consumer con 4-6 GB podrian ser suficientes.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB o superiores en fp16, y en GPUs de 4-8 GB tras cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI). No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fudge (daveancheta/fudge) | 3,3B | no disponible | Apache 2.0 | Hugging Face |
| unsloth/orpheus-3b-0.1-ft (base) | ~3B | no disponible | no disponible en esta ficha | Hugging Face |
| Llama 3.2 3B Instruct | 3,2B | 128K (segun model card oficial) | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 3B Instruct | 3,1B | 32K (segun model card oficial) | Apache 2.0 | Hugging Face |

La comparativa de rendimiento no esta disponible: Fudge no publica benchmarks y no hay datos que permitan situarlo frente a Llama 3.2 3B o Qwen2.5 3B. La principal diferencia verificable es la licencia Apache 2.0, mas permisiva que la de Llama 3.2.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de ajuste y el objetivo del fine-tuning: no es posible saber que comportamiento se ha reforzado ni que sesgos se han introducido.
- Riesgo de alucinacion: inherente a los modelos de 3B de la familia Llama, agravado por la falta de evaluacion publicada.
- Limitacion idiomatica: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin pruebas previas.
- Sin versiones cuantizadas oficiales (GGUF, AWQ, GPTQ): el despliegue en hardware limitado requiere conversion manual.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Modelo con muy poca traccion (375 descargas, 0 likes): no ha sido validado por la comunidad, por lo que no se recomienda en produccion sin una evaluacion propia exhaustiva.
- La model card es una plantilla generada por Unsloth; no debe interpretarse como documentacion tecnica del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daveancheta/fudge
- Modelo base: https://huggingface.co/unsloth/orpheus-3b-0.1-ft
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
