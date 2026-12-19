# BrawnyCucumber/ComplianceLens-Qwen3-4b-LoRA

## Resumen

ComplianceLens-Qwen3-4b-LoRA es un adaptador LoRA publicado por el usuario BrawnyCucumber sobre el modelo base Qwen/Qwen3-4B-Base, entrenado mediante ajuste supervisado (SFT) con la plataforma AutoScientist de Adaption Labs. El adaptador se orienta a tareas de cumplimiento y negocio corporativo, con un dataset de 953 filas en el que el dominio corporate-business representa el 77 % de los ejemplos, seguido de legal (7 %) y una cola de dominios minoritarios (how-to, governance, tecnología, finanzas personales, escritura, código, matemáticas, ciencia y educación académica).

El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en formato PEFT/safetensors, no un modelo completo: para usarlo hay que cargar el base Qwen3-4B-Base y aplicar o fusionar el LoRA. La relevancia práctica es limitada por ahora, ya que el repositorio no registra descargas ni interacciones, la model card no documenta la longitud de contexto ni los idiomas del base, y la licencia figura como "other" sin texto aclaratorio, lo que obliga a revisar los términos antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Base; módulos entrenados: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible para el adaptador (r=16, alpha=32); el modelo base es de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (depende del base Qwen3-4B-Base) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el base admite las cuantizaciones habituales de Qwen3 (BF16/FP16, GGUF, AWQ, GPTQ) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | other (sin texto de licencia disponible) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA en FP32) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout de 0,05, aplicado sobre las proyecciones de atención y MLP del transformer Qwen3-4B-Base. El entrenamiento se realizó con SFT sobre datos en formato chat, con 3 épocas, learning rate de 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio de 0,05, weight decay de 0,01 y max_grad_norm de 1, en precisión mixta BF16 con pesos maestros FP32, y `train_on_inputs` desactivado. No se documenta RLHF, DPO ni ninguna innovación técnica adicional más allá del propio ajuste LoRA.

El dataset de entrenamiento contiene 953 filas adaptadas con la distribución de dominios ya citada: 77 % corporate-business, 7 % legal y porcentajes de 1-2 % repartidos entre how-to, governance, tecnología, finanzas personales, escritura-edición-comunicación, código, matemáticas, ciencia y educación académica. La evaluación se hizo sobre un conjunto de test held-out en distribución y sobre un conjunto más amplio específico de dominio para medir generalización; la model card solo reporta un win rate del 83 % frente al modelo base en el dominio corporate-business.

## Capacidades

- Generación de texto en inglés orientada a contenido corporativo y de negocio, dominio predominante del dataset de ajuste.
- Respuestas en formato chat (el adaptador se entrenó con `data_format: chat` y `train_on_inputs: false`).
- Cobertura residual de dominios legales, governance, finanzas personales y escritura, aunque con muy pocos ejemplos (1-7 % del dataset).
- Capacidades heredadas del base Qwen3-4B-Base (razonamiento, código, matemáticas), aunque el ajuste LoRA puede degradar ligeramente el rendimiento fuera del dominio corporate-business.
- Soporte de tool calling y function calling: no documentado en la model card (depende del base).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking: no documentado.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Redacción de políticas y procedimientos corporativos: el adaptador está ajustado con un 77 % de ejemplos de negocio corporativo, por lo que puede generar borradores de políticas internas, manuales y comunicados con terminología adecuada al dominio.
- Asistencia en cumplimiento normativo básico: con un 7 % de ejemplos legales y 2 % de governance, puede apoyar la redacción de checklists y resúmenes de requisitos, siempre con revisión humana dado el bajo volumen de datos legales.
- Generación de documentación de procesos (how-to): útil para convertir notas internas en guías paso a paso, aprovechando los ejemplos de how-to del dataset.
- Soporte a equipos de finanzas personales o asesoría básica: el 2 % de ejemplos de personal-finance permite generar explicaciones y plantillas, aunque la cobertura es escasa.
- Edición y mejora de textos corporativos: el adaptador puede reescribir y pulir comunicaciones internas y externas, un caso natural para un modelo ajustado en escritura-edición-comunicación.
- Prototipado de asistentes de cumplimiento en inglés: al ser un LoRA pequeño (0,1 GB) sobre un base de 4B, permite experimentar con despliegues ligeros en una sola GPU consumer antes de invertir en un modelo mayor.
- Evaluación comparativa de adaptadores: el repositorio incluye métricas de win rate frente al base, lo que lo hace útil como referencia en experimentos de ajuste LoRA con AutoScientist.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 83 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es el win rate del 83 % en el dominio corporate-business frente al modelo base, medida sobre un conjunto de test held-out en distribución.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa aproximadamente 0,1 GB; el modelo base Qwen3-4B-Base en BF16 requiere en torno a 8-9 GB de VRAM, y en cuantización de 4 bits (GGUF Q4) alrededor de 3-4 GB. Estas cifras son estimaciones basadas en el tamaño del base, no datos publicados en la model card.
- GPU recomendadas: A100 40GB, H100 o L40S para despliegues en BF16 con margen; RTX 4090 (24 GB) para inferencia en BF16 o cuantizada.
- Cabe en GPU consumer: sí, en RTX 3090/4090 en BF16 y en GPUs de 8-12 GB si se cuantiza el base a 4 bits.
- Opciones de despliegue: transformers + peft (con `merge_and_unload()` para fusionar el adaptador), vLLM, TGI y llama.cpp/Ollama tras fusionar y convertir el modelo a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComplianceLens-Qwen3-4b-LoRA | LoRA r=16 sobre base 4B | No disponible | Win rate 83 % vs. base en corporate-business | other | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Base | 4B | No disponible en esta ficha | Base de referencia del adaptador | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen3-4B | LoRA sobre 4B | Depende del base | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (adaptadores LoRA de cumplimiento sobre modelos de 4B); la comparativa se limita al modelo base y a adaptadores genéricos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el dataset está muy sesgado hacia corporate-business (77 %), lo que puede producir respuestas poco calibradas fuera de ese dominio.
- Riesgo de alucinación: alto en dominios con muy pocos ejemplos (legal 7 %, governance 2 %, finanzas 2 %, código 1 %, matemáticas 1 %); no se recomienda su uso autónomo en tareas legales o financieras sin revisión humana.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada y depende del base Qwen3-4B-Base.
- Restricciones de licencia: la licencia figura como "other" sin texto aclaratorio en el repositorio, por lo que el uso comercial no está garantizado y debe verificarse con el autor y con los términos del modelo base.
- Caveat para producción: el adaptador se guarda en FP32 sin cuantizar y debe fusionarse con el base antes de desplegar; el repositorio no tiene descargas ni likes, lo que indica ausencia de validación comunitaria.
- El nombre del repositorio en la model card (`adaption_dataset_seed_jsonl`) no coincide con el ID del repositorio (`BrawnyCucumber/ComplianceLens-Qwen3-4b-LoRA`), lo que puede causar confusión en scripts de carga.
- No hay documentación sobre soporte de tool calling, agentes o modo thinking; cualquier uso en pipelines de agentes debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BrawnyCucumber/ComplianceLens-Qwen3-4b-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai
