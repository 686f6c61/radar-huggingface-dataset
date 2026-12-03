# kowanietz/Qwen3-4B-RepeatedSFT-FullFT-2e-5

## Resumen

Qwen3-4B-RepeatedSFT-FullFT-2e-5 es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-4B-Base, publicado por el usuario kowanietz en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una serie de checkpoints experimentales que forman parte de un estudio en curso sobre el efecto del ajuste fino supervisado (SFT) repetido sobre un subconjunto fijo de trazas de razonamiento. El autor lo presenta como material de investigación, no como un modelo listo para producción.

El modelo parte de la arquitectura Qwen3 de 4B parametros (4.022.468.096 parametros segun los pesos en safetensors) y se entrena sobre 3.198 trazas de razonamiento extraidas de Dolci-Think-SFT-7B, con una tasa de aprendizaje de 2e-5, precision mixta BF16 y entrenamiento distribuido con FSDP2 sobre 4 GPUs. Se publican checkpoints en las epocas 1, 2, 4 y 8, siendo la epoca 8 la revision por defecto.

Su relevancia es acotada y experimental: sirve para estudiar como evoluciona el comportamiento de razonamiento de un modelo pequeño al repetir varias pasadas de SFT sobre los mismos datos, un fenomeno poco documentado que puede provocar sobreajuste, degradacion o refuerzo de patrones. La licencia Apache 2.0 y el formato estandar de transformers facilitan su reproduccion, pero carece de model card detallada, benchmarks y documentacion de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Base, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplica un ajuste fino completo (todos los parametros, no LoRA ni adaptadores) con precision mixta BF16, usando FSDP2 sobre 4 GPUs, tamano de batch efectivo de 4, semilla 42 y tasa de aprendizaje 2e-5. El dataset de entrenamiento es un subconjunto fijo de 3.198 trazas de razonamiento procedentes de Dolci-Think-SFT-7B (y su derivado dakopi/dolci_think__train_3200).

La particularidad del experimento es la repeticion: se realizan varias epocas sobre exactamente el mismo subconjunto, y se publican checkpoints en las epocas 1, 2, 4 y 8. Esto permite analizar el efecto de la exposicion repetida a los mismos datos de razonamiento, algo relevante para entender sobreajuste, olvido catastrofico o refuerzo de formatos de cadena de pensamiento. No se documenta en la informacion disponible si hubo RLHF, DPO ni ninguna etapa de alineacion posterior al SFT. El autor indica que el informe tecnico y el codigo de reproduccion se publicaran al aceptarse el trabajo.

## Capacidades

- Generacion de texto conversacional y de razonamiento, al estar ajustado sobre trazas de tipo think.
- Razonamiento multi-paso orientado a problemas que requieren cadena de pensamiento, segun el dataset de entrenamiento.
- Generacion de codigo y matematicas: capacidad heredada del modelo base Qwen3-4B, aunque no se documenta su rendimiento especifico tras el ajuste.
- Soporte de tool calling / function calling: no confirmado en la model card; probablemente heredado del base, pero sin garantia.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: el entrenamiento se basa en trazas de razonamiento (etiquetas think), por lo que se espera que el modelo genere cadenas de pensamiento, aunque el formato exacto no se especifica.

## Casos de uso

- Investigacion sobre SFT repetido: usar los checkpoints de las epocas 1, 2, 4 y 8 para medir como cambia la calidad del razonamiento al repetir pasadas sobre los mismos datos. Es el uso principal para el que fue publicado.
- Reproduccion de experimentos academicos: el autor liberara codigo y el informe tecnico, por lo que sirve como referencia reproducible en estudios de ajuste fino.
- Analisis de sobreajuste en modelos pequeños: comparar la degradacion o mejora entre epocas permite estudiar cuando un modelo de 4B empieza a memorizar las trazas de entrenamiento.
- Base para experimentos de destilacion de razonamiento: al estar entrenado sobre trazas de un modelo mayor (Dolci-Think), puede usarse como punto de partida para estudiar destilacion de cadenas de pensamiento en modelos de 4B.
- Evaluacion de formatos de cadena de pensamiento: util para analizar como el modelo estructura sus etiquetas think tras multiples epocas.
- Pruebas de inferencia en hardware de consumo: con 4B parametros en FP16 o cuantizado, cabe en GPUs de consumo, lo que facilita experimentos locales de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para los pesos, mas overhead de activaciones y cache KV (entorno a 10-12 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits, aproximadamente 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o similares para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-FullFT-2e-5 | 4,02B | no disponible | Apache 2.0 | Hugging Face (487 descargas) | Checkpoint experimental de SFT repetido |
| Qwen/Qwen3-4B-Base | ~4B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base sin ajuste de razonamiento |
| Qwen/Qwen3-4B | ~4B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Version instruct/alineada oficial |
| Modelos de 4B de la familia Llama o Gemma | ~4B | variable | licencias propias | Hugging Face | Alternativas de tamano similar, no directamente comparables en rendimiento sin benchmarks |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como parte de un estudio en curso, no como un modelo listo para produccion.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas, por lo que no se puede validar su calidad.
- Riesgo de sobreajuste: el entrenamiento repetido sobre el mismo subconjunto de 3.198 trazas puede provocar memorizacion y degradacion en tareas fuera de distribucion.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen3-4B-Base y los del dataset Dolci-Think-SFT-7B.
- Riesgo de alucinacion: no evaluado en la informacion disponible; previsible en un modelo de 4B sin etapa de alineacion documentada.
- Idiomas: no se especifican los idiomas soportados; el dataset de entrenamiento esta en ingles principalmente, lo que puede degradar el rendimiento en castellano.
- Contexto: la longitud de contexto no se confirma en la model card; se asume la del base, pero sin garantia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta validado para ello y el autor no ofrece garantias.
- Formato de pesos: solo FP16 safetensors; no hay versiones cuantizadas oficiales, lo que obliga a convertirlas manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-FullFT-2e-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
