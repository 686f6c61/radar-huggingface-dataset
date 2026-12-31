# Daniel-DQ/qwen3-0.6b-persian-lora

## Resumen

Qwen3-0.6B Persian Instruction LoRA es un adaptador LoRA de bajo rango sobre el modelo base Qwen/Qwen3-0.6B de Alibaba, publicado por el usuario Daniel-DQ. Su objetivo es especializar un modelo de 0,6 mil millones de parametros en generacion de texto instructivo en persa (farsi), manteniendo el soporte de ingles del modelo original. El adaptador se ha entrenado con fine-tuning supervisado (SFT) sobre el dataset amiralifirouzi/Persian-SFT-102K con la configuracion de idioma `fa`, aplicando perdida de entropia cruzada solo sobre los tokens del asistente y desactivando el modo de razonamiento (etiquetas think) de Qwen3 durante el entrenamiento y la inferencia.

El adaptador incrementa los parametros entrenables en 5.046.272 (0,84 % del total del modelo base) con rango r=8 y alpha=16, y se distribuye como un unico directorio de pesos safetensors en FP16 (tamano del repositorio aproximado de 0,1 GB). Es relevante porque demuestra un flujo completo de especializacion linguistica de bajo coste en un modelo pequeno que puede ejecutarse en GPU de consumo, e incluye un estudio de ablacion de rango (r=4, r=8, r=16) y un adaptador QLoRA cuantizado en 4 bits NF4 como comparativa.

No obstante, la model card documenta que la mejora en perdida NLL no se tradujo en una mejora de la generacion greedy en una evaluacion humana ciega de 8 prompts, lo que lo convierte en un caso instructivo tanto por su metodologia reproducible como por sus limitaciones explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA sobre proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj |
| Parametros totales | 601.096.192 (modelo base) + 5.046.272 entrenables en el adaptador (0,84 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso max_seq_len=512 |
| Tipos de cuantizacion | FP16 (adaptador principal) y 4-bit NF4 (adaptador QLoRA en `qlora_adapter_4bit/`) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Sobre el se aplica un adaptador LoRA de rango r=8, alpha=16 y dropout 0,05, dirigido a las siete proyecciones lineales de atencion y MLP (`k_proj`, `q_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `v_proj`). El fine-tuning se realizo en FP16 sin cuantizar el modelo base, con `max_seq_len=512`, 1 epoca, `per_device_train_batch_size=1`, `gradient_accumulation_steps=8` y gradient checkpointing. La perdida se calcula solo sobre los tokens del asistente (assistant-only loss) y el modo de razonamiento (etiquetas think) de Qwen3 se desactiva tanto en el entrenamiento como en la plantilla de chat de inferencia.

El dataset utilizado es `amiralifirouzi/Persian-SFT-102K` (configuracion `fa`, semilla 42), particionado en 2.500 ejemplos de entrenamiento, 250 de validacion y 250 de prueba. Se documenta una ablacion de rango: r=4 (2.523.136 parametros entrenables, 0,42 %), r=8 (5.046.272, 0,84 %) y r=16 (10.092.544, 1,67 %), ademas de un QLoRA 4-bit NF4 con r=8. El mejor resultado de NLL en test corresponde a r=16 (1,3629), seguido de r=8 (1,3912) y r=4 (1,4171), frente al baseline de Qwen3-0.6B (1,8441). El adaptador publicado corresponde a r=8.

## Capacidades

- Generacion de texto conversacional e instructivo en persa (fa) e ingles (en).
- Fine-tuning SFT orientado a instrucciones: seguimiento de prompts y generacion de respuestas en formato conversacional.
- Generacion de salidas estructuradas tipo JSON (la model card evalua prompts `fa_json` y `en_json`).
- Soporte de plantilla de chat de Qwen3 mediante `apply_chat_template` con `enable_thinking=False`.
- Capacidades heredadas del modelo base Qwen3-0.6B no verificadas especificamente para este adaptador (razonamiento, codigo, matematicas) no estan documentadas en la ficha.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente en persa: el adaptador especializa al modelo base en instrucciones en farsi y permite gestionar conversaciones en un modelo de 0,6B ejecutable en GPU de consumo, adecuado para entornos con latencia baja y bajo coste por token.
- Generacion de respuestas estructuradas en JSON en farsi: la model card evalua prompts especificos de JSON (`fa_json`, `en_json`), por lo que este adaptador puede usarse como base para extraccion de campos en pipelines de datos en persa, aunque con validacion posterior.
- Prototipado rapido de asistentes multilingues fa/en: el adaptador mantiene el soporte de ingles del modelo base y anade especializacion en persa, util para pruebas de concepto en entornos de investigacion con presupuesto limitado.
- Fine-tuning incremental de bajo coste: el repositorio incluye notebooks ejecutados y resultados de ablacion de rango (r=4, r=8, r=16) mas QLoRA 4-bit, lo que lo convierte en una referencia reproducible para quien quiera repetir el proceso sobre otros idiomas o datasets.
- Despliegue en GPU de consumo: con FP16 y ~1,32 GiB de VRAM pico durante el entrenamiento (segun la model card), el modelo y el adaptador caben en GPUs de gama media como una RTX 3060 o RTX 4090, adecuado para servidores de desarrollo o estaciones de trabajo.
- Evaluacion academica de tecnicas PEFT: los datos de NLL ponderada por tokens y la evaluacion humana ciega permiten usar el repositorio como caso de estudio sobre la brecha entre perdida de entrenamiento y calidad generativa en modelos pequenos.

## Benchmarks y rendimiento

| Run | Parametros entrenables | Val loss (NLL) | Test loss (NLL) | VRAM pico | Tiempo de entrenamiento |
|---|---:|---:|---:|---:|---:|
| Baseline (Qwen/Qwen3-0.6B) | 0 | 1,7965 | 1,8441 | — | — |
| LoRA r=4 (alpha=8) | 2.523.136 (0,42 %) | 1,3797 | 1,4171 | 1,33 GiB | 1.450,6 s |
| LoRA r=8 (alpha=16, raiz) | 5.046.272 (0,84 %) | 1,3549 | 1,3912 | 1,32 GiB | 1.477,4 s |
| LoRA r=16 (alpha=32) | 10.092.544 (1,67 %) | 1,3270 | 1,3629 | 1,33 GiB | 1.452,8 s |
| QLoRA r=8 (4-bit NF4) | 5.046.272 (1,32 %) | 1,4062 | 1,4436 | 1,91 GiB | 1.793,2 s |

Evaluacion humana ciega (escala 1-5, 8 prompts fijos, baseline vs LoRA r=8 mezclados aleatoriamente por prompt):

| Grupo | Modelo | Adherencia | Fluidez | Util/Correcto | Formato |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Global (8) | Baseline | 3,00 (n=8) | 3,60 (n=5) | 2,63 (n=8) | 2,88 (n=8) |
| Global (8) | LoRA r=8 | 2,63 (n=8) | 2,75 (n=4) | 2,25 (n=8) | 2,88 (n=8) |
| Persa (6) | Baseline | 2,50 (n=6) | 2,67 (n=3) | 2,17 (n=6) | 2,50 (n=6) |
| Persa (6) | LoRA r=8 | 1,83 (n=6) | 2,00 (n=3) | 1,83 (n=6) | 2,17 (n=6) |
| Ingles (2) | Baseline | 4,50 (n=2) | 5,00 (n=2) | 4,00 (n=2) | 4,00 (n=2) |
| Ingles (2) | LoRA r=8 | 5,00 (n=2) | 5,00 (n=1) | 3,50 (n=2) | 5,00 (n=2) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 601 millones de parametros; en FP16 requiere aproximadamente 1,3-1,5 GiB solo para pesos, mas overhead de activaciones y KV cache. Durante el entrenamiento documentado se alcanzaron 1,32 GiB de VRAM pico con LoRA r=8 FP16 y 1,91 GiB con QLoRA 4-bit NF4.
- GPU recomendadas: al tratarse de un modelo de 0,6B, cabe en cualquier GPU de consumo moderna. Por el lado profesional, A100, H100, L40S o RTX 4090 son sobradamente suficientes; por el lado de consumo, una RTX 3060 (12 GB), RTX 4060 (8 GB) o incluso GPUs integradas con suficiente memoria unificada pueden ejecutarlo.
- Cabe en GPU de consumo: si, sin restricciones significativas en tarjetas con 4 GB o mas de VRAM en FP16.
- Opciones de despliegue: el adaptador requiere cargar el modelo base Qwen3-0.6B y el adaptador via `peft.PeftModel`, usando `transformers`. Para produccion o mayor throughput puede integrarse en vLLM o TGI (con soporte de adaptadores LoRA), o convertirse a GGUF para llama.cpp/Ollama combinando base y adaptador.
- Latencia y throughput estimados: no disponible. La model card solo reporta tiempos de entrenamiento (en torno a 1.450-1.480 s para r=4/r=8/r=16 y 1.793 s para QLoRA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| Daniel-DQ/qwen3-0.6b-persian-lora | 601 M base + 5,05 M adaptador | no disponible (entreno a 512) | no disponible | LoRA SFT persa sobre Qwen3-0.6B | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 601 M | Contexto largo nativo de Qwen3 (no disponible en la ficha) | Licencia de Qwen3 (no verificada en la ficha) | Modelo instructivo generalista multilingue | Hugging Face |
| Qwen/Qwen3-1.7B (base, version superior de la misma familia) | 1.700 M | No disponible en la ficha | Licencia de Qwen3 | Modelo instructivo generalista multilingue | Hugging Face |
| Adaptador QLoRA r=8 4-bit NF4 (mismo repo) | 601 M base + 5,05 M adaptador | 512 en entrenamiento | no disponible | Misma especializacion, cuantizado en 4 bits | Incluido en el mismo repositorio |

Nota: no se dispone de datos publicados en la informacion proporcionada sobre otros adaptadores persas comparables para completar la comparativa con modelos externos.

## Limitaciones y advertencias

- La perdida NLL menor sobre tokens del asistente (de 1,8441 a 1,3912 en test) no se tradujo en una mejora global de la generacion greedy en los 8 prompts de evaluacion tras 1 epoca sobre 2.500 ejemplos.
- En la evaluacion humana ciega, el adaptador LoRA r=8 obtuvo puntuaciones medias inferiores al baseline en adherencia (2,63 vs 3,00), fluidez (2,75 vs 3,60), utilidad/correccion (2,25 vs 2,63) y formato (2,88 vs 2,88) en el conjunto global de 8 prompts.
- En el subconjunto en persa (6 prompts), el adaptador tambien quedó por debajo del baseline en todas las dimensiones (adherencia 1,83 vs 2,50; fluidez 2,00 vs 2,67; util/correcto 1,83 vs 2,17; formato 2,17 vs 2,50).
- El adaptador elimino las vallas de Markdown en ambos prompts JSON (`fa_json`, `en_json`) y corrigio una afirmacion incorrecta sobre retransmision UDP en `en_explain`, pero siguio mostrando bucles de repeticion (`fa_bullets`, `fa_explain`), copia/eco (`fa_summary`, `fa_rewrite`) y contenido debil en cadenas JSON en `en_json` (`"yes"`/`"no"`).
- Entrenado principalmente sobre datos sinteticos o traducidos del dataset `amiralifirouzi/Persian-SFT-102K`, por lo que la calidad y la precision factual estan acotadas por la capacidad del modelo base de 0,6B y por la mezcla del dataset.
- La licencia no esta declarada en la ficha, lo que impide confirmar condiciones de uso comercial sin consultar al autor y la licencia del modelo base Qwen3-0.6B.
- El modelo tiene 601 millones de parametros, por lo que no es fiable para tareas que requieran razonamiento complejo, codigo extenso o conocimiento factual actualizado.
- El adaptador se entrena con `max_seq_len=512`; los prompts mas largos que esa ventana quedan fuera del regimen de entrenamiento y su comportamiento no esta garantizado.
- La evaluacion humana se realizo sobre solo 8 prompts (6 en persa y 2 en ingles) y con tamano muestral reducido en varias dimensiones (n=1 a n=6), por lo que los resultados tienen alta varianza.
- No se documenta soporte de tool calling, function calling ni uso como agente, por lo que no debe asumirse en produccion sin validacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Daniel-DQ/qwen3-0.6b-persian-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K
