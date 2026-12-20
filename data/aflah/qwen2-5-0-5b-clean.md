# aflah/qwen2.5-0.5b-clean

## Resumen

`aflah/qwen2.5-0.5b-clean` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, un transformer denso de 494 millones de parámetros con 0,5B de escala. Lo publica el usuario `aflah` en Hugging Face, pero la model card indica que el trabajo procede del proyecto Tool-Deference (repositorio `QinyuanWu0710/tool_deference`), orientado a estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas.

El modelo está entrenado con 10.000 trayectorias limpias de uso de herramientas del dataset `Tool-Deference/dolci-tool-use-10k-clean`, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. Su propósito es servir como punto de referencia controlado para analizar el comportamiento de *tool deference* (aceptar resultados erróneos de una herramienta) en modelos pequeños con capacidad de *tool calling*.

Es relevante ahora porque los agentes basados en LLM dependen cada vez más de invocar herramientas externas, y entender cómo modelos compactos de 0,5B gestionan respuestas de herramientas incorrectas permite diseñar salvaguardas y evaluaciones más fiables antes de desplegar agentes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia usada en entrenamiento; la del modelo base Qwen2.5-0.5B-Instruct es mayor, pero no se detalla en la información proporcionada) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 1,0 GB, checkpoint consolidado con tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer denso de la familia Qwen2 con 494 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado de parámetros completos en BF16, con 10.000 ejemplos de entrenamiento, 1 época y 625 pasos de optimizador. La longitud máxima de secuencia fue de 4.096 tokens, sin *packing*, con microbatch de 1 por GPU, acumulación de gradiente de 16 pasos y tamaño de batch efectivo de 16. Se usó tasa de aprendizaje 1e-5 con scheduler coseno, weight decay de 0,1, FlashAttention 2, gradient checkpointing y una sola GPU, con semilla 42.

Los datos de entrenamiento son 10.000 trayectorias limpias de uso de herramientas del dataset `Tool-Deference/dolci-tool-use-10k-clean`, muestreadas de forma determinista con semilla 42 y truncadas a 4.096 tokens renderizados. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT. El checkpoint publicado está consolidado (no es un estado de entrenamiento fragmentado) e incluye el tokenizer y la plantilla de chat.

## Capacidades

- Generación de texto conversacional en formato chat, gracias a la plantilla de chat incluida en el checkpoint.
- *Tool calling* / *function calling*, entrenado explícitamente sobre trayectorias de uso de herramientas.
- Razonamiento de un solo paso orientado a la invocación de herramientas; no se documenta un modo de razonamiento extendido.
- Capacidad multilingüe: no disponible (no se especifican idiomas soportados).
- No se documentan capacidades de visión, audio ni otras modalidades.
- No se documenta soporte explícito de agentes multi-paso más allá de lo implícito en las trayectorias de tool use del dataset.

## Casos de uso

- Investigación sobre *tool deference*: el modelo sirve como checkpoint de referencia para medir si un LLM de 0,5B acepta respuestas incorrectas de una herramienta o las cuestiona, comparando su comportamiento con el del modelo base y con otros checkpoints de la colección Tool-Deference.
- Evaluación de robustez de agentes: permite construir experimentos controlados donde se inyectan respuestas erróneas de herramientas y se mide la tasa de deferencia del modelo, útil para diseñar salvaguardas antes de desplegar agentes en producción.
- Prototipado de asistentes con *tool calling* en entornos con recursos muy limitados: al tener 494 millones de parámetros, puede ejecutarse en GPU de consumo y servir para validar pipelines de function calling antes de escalar a modelos mayores.
- Generación de datos sintéticos de trayectorias de herramientas: el modelo puede producir ejemplos de invocaciones y respuestas en formato chat que alimenten procesos de evaluación o aumento de datos.
- Fine-tuning posterior como punto de partida: al ser un SFT limpio sobre Qwen2.5-0.5B-Instruct, puede reutilizarse como base para ajustes específicos de dominio con presupuesto reducido de cómputo.
- Educación y demostraciones: su tamaño permite ejecutarlo en portátiles o GPUs modestas para ilustrar cómo funciona el *tool calling* en un transformer pequeño y cómo se comporta ante errores de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,0 GB para los pesos (494M parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica, entre 1,5 y 2,5 GB según longitud de contexto.
- En cuantización de 8 bits: en torno a 0,5-0,7 GB de pesos; en 4 bits: en torno a 0,3-0,4 GB (no se publican cuantizaciones oficiales, pero el modelo es compatible con herramientas estándar de cuantización).
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU de consumo y también en CPU con llama.cpp u Ollama, aunque el rendimiento en CPU será menor.
- Opciones de despliegue: `transformers` (librería declarada en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp, Ollama y vLLM si se generan los formatos GGUF o safetensors compatibles; no se documentan recetas específicas para estas últimas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aflah/qwen2.5-0.5b-clean` | 494M | 4.096 tokens (entrenamiento) | SFT de tool calling sobre Qwen2.5-0.5B-Instruct | No disponible | Hugging Face (81 descargas, 0 likes) |
| `Qwen/Qwen2.5-0.5B-Instruct` | ~494M | Contexto amplio de la familia Qwen2.5 (no detallado aquí) | Modelo instructivo generalista | Apache 2.0 (según el modelo base; no verificado en esta ficha) | Hugging Face, ampliamente usado |
| Otros checkpoints de la colección Tool-Deference | Variable (misma base 0,5B en esta variante) | 4.096 tokens en entrenamiento | SFT con distintas condiciones de datos (limpios vs. con errores) | No disponible | Colección en Hugging Face |

La comparativa con alternativas de la misma categoría (modelos de ~0,5B con tool calling) no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es el ajuste fino específico sobre trayectorias de tool use limpias, lo que previsiblemente mejora la adherencia al formato de invocación de herramientas a costa de especialización.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base, que no se detallan en la información disponible.
- Riesgo de alucinación: presente como en cualquier LLM de 0,5B; el tamaño reducido incrementa la probabilidad de errores factuales y de formato.
- Limitaciones de contexto: el entrenamiento se limitó a 4.096 tokens; no se garantiza un buen comportamiento más allá de esa longitud aunque el modelo base soporte ventanas mayores.
- Limitaciones de idioma: no se especifican idiomas soportados; el dataset de entrenamiento (Dolci tool-use) está en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, lo que impide confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base y del dataset antes de usarlo en producción.
- Caveat de producción: es un checkpoint de investigación orientado a estudiar *tool deference*, no un modelo afinado para producción; su uso en sistemas reales requeriría evaluación adicional y salvaguardas frente a respuestas erróneas de herramientas.
- El autor del repo (`aflah`) no coincide con el proyecto Tool-Deference que aparece en la model card; la trazabilidad del checkpoint conviene verificarla antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen2.5-0.5b-clean
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
