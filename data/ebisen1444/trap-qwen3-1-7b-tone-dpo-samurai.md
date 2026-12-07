# ebisen1444/trap-qwen3-1.7b-tone-dpo-samurai

## Resumen

El modelo `ebisen1444/trap-qwen3-1.7b-tone-dpo-samurai` es un adaptador LoRA de ajuste fino sobre el modelo base `Qwen/Qwen3-1.7B-Base`. Lo desarrolla el usuario ebisen1444 en el contexto del taller traP, y su objetivo es modificar el tono de las respuestas del modelo base para que adopte un registro de "samurái" (chosen) frente a un registro estándar (rejected) en conversaciones generales en japonés. No se trata de un modelo completo, sino de un adaptador PEFT que incorpora los pesos de una etapa previa de SFT más una etapa posterior de DPO/RPO.

El adaptador se entrena en dos fases: primero un ajuste supervisado (SFT) sobre datos japoneses de matemáticas, GSM8K en japonés y respuestas en registro cortés, y después un ajuste por preferencias (DPO/RPO) con 160 pares de conversación generados sintéticamente. Con solo 50 pasos de actualización y un tamaño de repositorio de 0,3 GB, es un artefacto ligero pensado para experimentación en el taller más que para producción a gran escala.

Su relevancia es acotada: demuestra un flujo completo de personalización de tono sobre un modelo pequeño (1,7B parámetros) con licencia Apache-2.0, en japonés y con recursos mínimos. No hay datos de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B-Base |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 512) |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA, lo que implica cuantizacion 4-bit durante el entrenamiento) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only de 1,7 mil millones de parámetros. La técnica de ajuste es LoRA/QLoRA mediante la librería Unsloth, lo que permite entrenar con requisitos de memoria reducidos. El repositorio contiene únicamente los pesos del adaptador (0,3 GB), no los del modelo base, por lo que es necesario cargar este último por separado.

El entrenamiento consta de dos etapas. La primera es un SFT sobre una mezcla de datos: 1000 ejemplos del dataset de instrucciones matemáticas en japonés de Kendamarron, 500 del dataset evolucionado de matemáticas en japonés, 500 del split de entrenamiento de `gsm8k-ja`, 349 respuestas en registro cortés del subconjunto japonés de `aya_dataset` y 160 pares de conversación de `tone_dpo_pairs.jsonl`. La segunda etapa es un DPO/RPO con 160 pares de conversación (chosen = tono "samurai", rejected = tono "standard"), generados con DeepSeek V4.1 Flash 1017 bajo licencia MIT, con beta=0,2, learning rate 8e-05, sft_weight=0,5 y max_length=512, durante 50 pasos de actualización. El adaptador resultante incluye tanto los pesos de SFT como los de DPO, por lo que se aplica directamente sobre el modelo base.

## Capacidades

- Generación de texto en japonés con un tono estilizado tipo "samurái" en conversaciones generales.
- Razonamiento matemático básico y resolución de problemas de GSM8K en japonés, heredado de la etapa de SFT.
- Respuestas en registro cortés (keigo) gracias a los datos de `aya_dataset`.
- Conversación multi-turno de carácter general (los pares DPO son de conversación general).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al japonés según la model card.

## Casos de uso

- Prototipado de personajes conversacionales: el adaptador permite dotar a un modelo de 1,7B de un registro estilizado concreto (samurái) para demos, chatbots temáticos o juegos de rol, sin reentrenar desde cero.
- Experimentación educativa en el taller traP: sirve como ejemplo reproducible de un pipeline SFT + DPO con Unsloth, útil para enseñar ajuste por preferencias con recursos mínimos.
- Evaluación de técnicas de alineación de tono: permite comparar respuestas "samurai" frente a "standard" sobre el mismo base, como caso de estudio de DPO/RPO con 160 pares.
- Asistente conversacional en japonés de bajo coste: al partir de un modelo de 1,7B, puede desplegarse en hardware modesto para tareas de conversación general con registro cortés.
- Generación de respuestas matemáticas en japonés: la etapa SFT incluye GSM8K y datasets de matemáticas, por lo que puede usarse para resolver problemas aritméticos sencillos en ese idioma.
- Base para nuevos adaptadores: al ser un LoRA sobre Qwen3-1.7B-Base, puede servir como punto de partida para ajustes posteriores de tono o dominio en japonés.
- Pruebas de integración de PEFT: útil para validar pipelines de carga de adaptadores LoRA con la librería `peft` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7B en FP16 ocupa aproximadamente 3,4 GB; en cuantización 4-bit, en torno a 1-1,5 GB. El adaptador añade una cantidad marginal (0,3 GB en disco).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para el base en FP16; para 4-bit basta con 4 GB. GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: carga mediante `peft` + `transformers`; para inferencia optimizada, vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| trap-qwen3-1.7b-tone-dpo-samurai | 1,7B (base) + LoRA | No disponible | Apache-2.0 | Hugging Face (adaptador) | Tono samurái en japones, DPO con 160 pares |
| Qwen/Qwen3-1.7B-Base | 1,7B | No disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo base sin ajuste de tono |
| trap-qwen3-1.7b-tone-sft | 1,7B (base) + LoRA | No disponible | Apache-2.0 | Hugging Face | Etapa SFT previa, sin DPO |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en japonés; su uso en otros idiomas no está validado y probablemente degrade la calidad.
- El DPO se realizó con solo 160 pares y 50 pasos de actualización, lo que limita la robustez del cambio de tono y puede producir sobreajuste al estilo "samurái".
- Los datos DPO fueron generados sintéticamente con DeepSeek V4.1 Flash 1017 (MIT), por lo que pueden heredar sesgos o artefactos del generador.
- Riesgo de alucinación inherente a un modelo base de 1,7B, especialmente en matemáticas y hechos factuales.
- La longitud de contexto no está documentada; el entrenamiento usó max_length=512, lo que sugiere un uso previsto de contextos cortos.
- Aunque la licencia es Apache-2.0, los datos de entrenamiento tienen atribuciones MIT y Apache-2.0 que conviene revisar antes de un uso comercial.
- El repositorio contiene solo el adaptador; es imprescindible cargar el base `Qwen/Qwen3-1.7B-Base` por separado.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad real del ajuste de tono.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-dpo-samurai
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Adaptador SFT previo: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-sft
- Dataset de tono: https://huggingface.co/datasets/ebisen1444/trap-qwen3-1.7b-tone-data
- Dataset de matemáticas japonés (Kendamarron): https://huggingface.co/datasets/Kendamarron/magpie-japanese-math-instruction-17k-qwen2.5-bakeneko-32b-instruct
- Dataset de matemáticas evolucionado (Kendamarron): https://huggingface.co/datasets/Kendamarron/magpie-math-japanese-instruction-evolved
- GSM8K en japonés: https://huggingface.co/datasets/ryota39/gsm8k-ja
- Dataset Aya (CohereLabs): https://huggingface.co/datasets/CohereLabs/aya_dataset
