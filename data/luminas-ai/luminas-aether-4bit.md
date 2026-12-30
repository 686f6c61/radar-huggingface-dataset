# luminas-ai/Luminas-Aether-4bit

## Resumen

Luminas Aether 4bit es una variante experimental del modelo Luminas Aether de Luminas AI, un transformer de arquitectura Mixture-of-Experts (MoE) disperso orientado a generacion de texto conversacional, codigo, razonamiento e instrucciones. El modelo base cuenta con aproximadamente 1.039 millones de parametros totales, 20 capas transformer (19 de ellas MoE con 64 expertos enrutados y 1 experto compartido por capa), dimension oculta de 1024 y vocabulario de 50.304 tokens. El sufijo "4bit" de la ficha indica una version cuantizada a 4 bits del modelo original, aunque la model card no documenta el metodo exacto de cuantizacion empleado.

El modelo no se ha entrenado desde cero: parte de una base existente y se ha ajustado mediante LoRA en las proyecciones de atencion (Q, K, V, O) y en las 19 matrices de enrutamiento MoE, mientras los pesos de los expertos permanecen congelados. El proceso de fine-tuning utilizo hasta 3.000 ejemplos de `HuggingFaceH4/ultrachat_200k` (split train_sft) con longitud maxima de secuencia de 256 tokens, AdamW con lr 5e-5, acumulacion de gradientes 8 y 150 actualizaciones del optimizador.

La relevancia actual radica en que representa un intento de publicacion experimental y de bajo coste de computo para arquitecturas MoE accesibles. Sin embargo, se trata de un lanzamiento con muy limitada validacion: no hay benchmarks publicados, el contexto de entrenamiento es corto (256 tokens) y los expertos no han sido ajustados. El repo ocupa 12,2 GB y el modelo requiere codigo personalizado (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (transformer) |
| Parametros totales | ~1.039.000.000 (1.039B) |
| Parametros activos | no disponible (routing top-8 sobre 64 expertos enrutados + 1 compartido por capa) |
| Longitud de contexto | no disponible (entrenado con secuencia maxima de 256 tokens) |
| Tipos de cuantizacion | 4 bits (segun el sufijo del nombre; metodo exacto no disponible) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (requiere custom_code) |

Datos adicionales de arquitectura: 20 capas transformer, 19 capas MoE, 64 expertos enrutados por capa MoE, 1 experto compartido por capa MoE, enrutamiento top-8, dimension oculta 1024, vocabulario 50.304. Tamano del repo: 12,2 GB.

## Arquitectura y entrenamiento

Aether emplea un transformer MoE disperso en el que, por cada una de las 19 capas MoE, 64 expertos enrutados y 1 experto compartido procesan las activaciones, seleccionando top-8 expertos por token mediante matrices de enrutamiento entrenables. El modelo base utiliza adaptacion LoRA en las proyecciones de atencion. No se especifica el numero de tokens de preentrenamiento del modelo base ni la composicion del dataset original; la model card solo documenta la fase de fine-tuning.

El ajuste por instrucciones se realizo unicamente sobre dos elementos: las proyecciones Q, K, V y O mediante LoRA y las 19 matrices de enrutamiento MoE. Los pesos de los expertos quedaron congelados. Los hiperparametros: AdamW, learning rate 5e-5, acumulacion de gradientes 8, 150 pasos de optimizador, hasta 3.000 ejemplos de `HuggingFaceH4/ultrachat_200k` (train_sft) con secuencia maxima de 256 tokens. Hubo una etapa separada de "adaptacion de identidad" con datos curados para reforzar la identidad de Aether como asistente de Luminas AI. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de instrucciones y asistencia general.
- Asistencia en programacion, depuracion y explicacion de codigo.
- Razonamiento estructurado y resolucion de problemas guiada.
- Manejo explicito de incertidumbre segun la model card.
- Uso de herramientas: la model card indica que requiere aplicacion o runtime externo; no hay tool calling nativo documentado.
- Capacidades multilingues: solo ingles (`en`).
- Capacidades especiales: no disponible (no se documentan modos de pensamiento, vision ni audio).

## Casos de uso

- Asistente conversacional experimental en ingles: chat basico multi-turno con `apply_chat_template` y `AutoModelForCausalLM`. Adecuado solo para prototipos por la limitacion de secuencia de entrenamiento (256 tokens).
- Generacion de snippets y explicacion de codigo: la model card enfatiza asistencia en programacion y depuracion; puede usarse como helper en entornos de desarrollo, aunque sin garantias de calidad al no haber benchmarks.
- Experimentacion academica con MoE dispersos: interesante para investigar enrutamiento top-8 con 64 expertos y 1 compartido por capa, y el efecto de ajustar solo routers + LoRA en lugar de los expertos.
- Base para fine-tuning adicional de bajo coste: al tener routers y atencion adaptables y solo ~1B de parametros totales, es barato de reajustar en GPU de consumo, siempre que no se necesiten contextos largos.
- Pruebas de infraestructura `transformers` con `trust_remote_code`: util para validar pipelines con codigo personalizado y cuantizacion 4 bits.
- Generacion de datos sinteticos conversacionales de dominio acotado en ingles: turnos cortos decorativos o de relleno, con validacion humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que "Coding and reasoning benchmarks have not yet been established" y que el rendimiento en contexto largo no ha sido validado de forma independiente.

## Requisitos de hardware

- VRAM estimada en 4 bits: aproximadamente 0,6-0,9 GB para pesos, mas overhead de runtime (K-V cache, capas activas, buffers). El repo en safetensors pesa 12,2 GB, lo que sugiere un empaquetado no optimizado o metadatos adicionales; el peso real en memoria dependera del metodo de cuantizacion efectivo.
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM para inferencia basica en 4 bits (RTX 3060, RTX 4060, RTX 4070, RTX 4090). Para cargar pesos en FP32 como indica la model card se necesitan ~4-5 GB, apto para RTX 3060 12GB, A100, H100.
- Cabe en GPU consumer: si, en GPUs con 6-8 GB o superiores segun cuantizacion y longitud de generacion.
- Opciones de despliegue: `transformers` (requiere `transformers==4.46.3`, `torch`, `huggingface_hub`, `safetensors` y `trust_remote_code=True`). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI al usar `custom_code`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Luminas Aether 4bit | ~1.039B totales (MoE top-8 / 64 expertos) | no disponible (entreno a 256 tokens) | Apache-2.0 | Hugging Face (repo 12,2 GB) | Experimental, sin benchmarks, requiere custom_code |
| Olmo 2 1B (AI2) | 1B denso | 4K | Apache-2.0 | Hugging Face | Entrenamiento completo con datos publicos y benchmarks |
| SmolLM2 1.7B (HuggingFace) | 1.7B denso | 8K | Apache-2.0 | Hugging Face | Modelo pequeno con benchmarks publicados |
| Qwen3-0.6B | 0.6B | 32K | Apache-2.0 | Hugging Face | Contexto amplio y benchmarks publicados |

La comparativa se ofrece a nivel de tamano y licencia; Luminas Aether no publica resultados que permitan comparar calidad. Los datos de los modelos alternativos no provienen de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Lanzamiento experimental: entrenado sobre un subconjunto limitado (<=3.000 ejemplos, 256 tokens) y con expertos congelados.
- Sin benchmarks publicados de codigo, razonamiento o matematicas; no se puede afirmar calidad frente a modelos de referencia.
- Alto riesgo de alucinacion: el ajuste se limita a 150 pasos de optimizador sobre datos genéricos.
- Contexto efectivo corto: la secuencia de entrenamiento fue de 256 tokens, por lo que el rendimiento mas alla de ese rango no esta validado.
- Solo ingles: no hay capacidades multilingues documentadas.
- Sesgos: al derivar de un modelo base no documentado y de `ultrachat_200k`, puede heredar sesgos del modelo base y del dataset.
- Requiere `trust_remote_code=True` y version fija `transformers==4.46.3`, lo que implica riesgos de seguridad y mantenimiento (codigo personalizado ejecutado en el proceso del usuario).
- Tool calling y agentes multi-paso requieren runtime externo; no hay soporte nativo documentado.
- Licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantias de calidad ni de idoneidad para produccion.
- Repo de 12,2 GB para un modelo de ~1B en 4 bits: conviene revisar el contenido real del repositorio antes de descargarlo en entornos con cuota.

## Enlaces

- Hugging Face: https://huggingface.co/luminas-ai/Luminas-Aether-4bit
- Modelo base (referencia): https://huggingface.co/luminas-ai/Luminas-Aether
- Dataset de fine-tuning: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
