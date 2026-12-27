# mundasuto/Qwen3.5-4B-SGWealth-LoRA

## Resumen

Qwen3.5-4B-SGWealth-LoRA es un adaptador LoRA de 40,5 MiB publicado por el usuario mundasuto sobre el modelo base Qwen/Qwen3.5-4B. Está orientado a un nicho concreto: asesoramiento y cumplimiento normativo en banca privada de Singapur, con énfasis en reglas del MAS (Monetary Authority of Singapore), matemáticas tabulares sobre informes financieros y abstención ante preguntas trampa. Se entrenó en dos fases con QLoRA SFT (550 filas) y DPO (250 pares de preferencias) sobre el dataset propio SGWealthBench.

El adaptador tiene rango r=16 y alpha=32, y se distribuye en formato PEFT/safetensors. Su principal ventaja operativa es el tamaño: permite servir múltiples adaptadores de dominio específico sobre una única instancia de Qwen3.5-4B en vLLM con un coste de VRAM adicional casi nulo. Está calibrado para ejecución no-thinking de baja latencia (`enable_thinking=False`), lo que lo hace adecuado para consultas rápidas en producción.

Su relevancia actual radica en dos factores: el soporte de la arquitectura qwen3_5 (requiere transformers >= 5.0.0 y vLLM >= 0.21.0) y la evaluación empírica completa de todas las variantes publicadas (BF16, LoRA, GGUF Q8_0, GGUF Q4_K_M y AWQ 4-bit) sobre las 300 preguntas de SGWealthBench, algo poco habitual en adaptadores de nicho. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-4B; r=16, alpha=32 |
| Parametros totales | 4B en el modelo base; adaptador de 40,5 MiB (42,5 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador sin cuantizar; variantes publicadas en BF16, GGUF Q8_0, GGUF Q4_K_M y AWQ 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), con variantes GGUF y AWQ publicadas aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo multimodal de 4.000 millones de parámetros de la familia Qwen3.5 (la model card usa la clase `Qwen3_5ForConditionalGeneration`). El LoRA tiene rango 16 y alpha 32, y se entrena en dos etapas: primero QLoRA SFT con 550 filas y después DPO con 250 pares de preferencias, todo ello sobre el dataset SGWealthBench, centrado en banca privada de Singapur, cumplimiento regulatorio y abstención ante preguntas trampa.

El adaptador está alineado específicamente para el régimen no-thinking (`enable_thinking=False`), es decir, sin las etiquetas think de razonamiento extendido. La model card indica como prerrequisito de arquitectura qwen3_5 con transformers >= 5.0.0, vLLM >= 0.21.0 o una versión de Ollama/llama.cpp compatible con qwen35. No se detallan la composición exacta del dataset de entrenamiento, el número de tokens ni otros detalles de las fases de SFT y DPO.

## Capacidades

- Generacion de texto en ingles orientada a banca privada y cumplimiento normativo de Singapur.
- Razonamiento sobre reglas regulatorias del MAS, incluidas las reglas de Fair Dealing (seccion 3.3).
- Matematicas tabulares sobre informes financieros: calculo y extraccion de cifras en tablas.
- Abstención ante preguntas trampa: la model card reporta entre 96,7 % y 100 % de acierto en la categoria de traps según la variante.
- Procesamiento de informes multiples (multi-report) con resultados del 64 % al 68 % en SGWealthBench.
- Capacidad de uso con herramientas (tool calling): el resultado de la categoria Banking Rules pasa de 66,0 % a 67,0 % con herramientas.
- Ejecucion no-thinking de baja latencia (`enable_thinking=False`), sin etiquetas think.
- Servido multi-LoRA en vLLM junto a otros adaptadores de dominio especifico.

## Casos de uso

- Atencion al cliente en banca privada: el adaptador responde consultas sobre productos y reglas del MAS con un tono y una terminologia alineados con el dominio, y se abstiene cuando la pregunta queda fuera de su ambito en lugar de inventar respuestas.
- Revision de cumplimiento regulatorio: puede resumir y explicar reglas como Fair Dealing s.3.3 del MAS antes de que un asesor discuta rendimientos de REIT con un cliente, tal como muestra el ejemplo de la model card.
- Analisis de tablas financieras: con un 97,1 %-100 % en la categoria Table Math de SGWealthBench, es adecuado para extraer y calcular cifras a partir de informes de cartera o extractos.
- Procesamiento de multiples informes: con un 64 %-68 % en la categoria multi-report, puede sintetizar informacion de varios documentos financieros en una respuesta unica.
- Deteccion y manejo de preguntas fuera de ambito: el alto porcentaje en la categoria de traps (96,7 %-100 %) lo hace util como primera capa de filtrado en un pipeline de atencion donde la abstención es preferible a la alucinacion.
- Servido multi-LoRA en produccion: al ocupar solo 40,5 MiB, se puede montar sobre una instancia compartida de Qwen3.5-4B en vLLM y cambiar entre adaptadores de distintos dominios sin duplicar el modelo base en GPU.
- Generacion de resumenes de informes para asesores: integrado en un flujo de PEFT o vLLM, puede redactar resumenes estructurados de informes financieros en ingles para revision humana posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre SGWealthBench (N=300), en regimen `enable_thinking=False` y `FEW_SHOT_GUIDED_JSON`:

| Formato | Tamano de pesos | Overall (300) | Banking Rules (100) | Table Math (70) | Traps (30) | Multi-Report (100) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 standalone | 8,47 GiB | 77,7 % | 66,0 % (67,0 % con herramientas) | 100,0 % | 96,7 % | 68,0 % |
| LoRA (este adaptador) | 40,5 MiB | 77,7 % | 66,0 % (67,0 % con herramientas) | 100,0 % | 96,7 % | 68,0 % |
| GGUF Q8_0 | 4,17 GiB | 77,0 % | 66,0 % | 100,0 % | 100,0 % | 65,0 % |
| AWQ 4-bit | 3,55 GiB | 76,0 % | 65,0 % | 100,0 % | 96,7 % | 64,0 % |
| GGUF Q4_K_M | 2,55 GiB | 73,3 % | 57,0 % | 97,1 % | 100,0 % | 65,0 % |

La model card tambien menciona un "8-Benchmark Rank #1 Under 26B" para el modelo, pero no se detallan los ocho benchmarks ni los modelos comparados en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 40,5 MiB adicionales sobre el modelo base de 4B. Segun la variante, el modelo completo requiere aproximadamente 8,47 GiB en BF16, 4,17 GiB en GGUF Q8_0, 3,55 GiB en AWQ 4-bit y 2,55 GiB en GGUF Q4_K_M.
- GPU recomendadas: el adaptador LoRA y las variantes cuantizadas caben en GPUs de consumo; la variante BF16 requiere al menos 10-12 GiB de VRAM (RTX 4070 Ti Super, RTX 4080 o superior). Para produccion en vLLM con BF16, A100 o H100 son adecuadas.
- Cabe en GPU de consumo: si, en AWQ 4-bit (3,55 GiB) o GGUF Q4_K_M (2,55 GiB) sobre GPUs de 4-8 GiB de VRAM.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16` y adaptadores multi-LoRA; transformers >= 5.0 con PEFT; Ollama y llama.cpp con versiones compatibles con qwen35 (variantes GGUF). La model card tambien menciona LM Studio para las variantes GGUF.
- Latencia y throughput estimados: no disponible. La model card solo indica que el adaptador esta alineado para ejecucion no-thinking de baja latencia (`enable_thinking=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth (BF16) | 4B | no disponible | 77,7 % en SGWealthBench | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-SGWealth-LoRA | 4B + adaptador 40,5 MiB | no disponible | 77,7 % en SGWealthBench | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-SGWealth-AWQ-4bit | 4B cuantizado | no disponible | 76,0 % en SGWealthBench | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-SGWealth-GGUF (Q8_0 / Q4_K_M) | 4B cuantizado | no disponible | 77,0 % / 73,3 % en SGWealthBench | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de modelos comparables de otros autores en el mismo nicho (banca privada de Singapur) ni de datos de rendimiento de Qwen3.5-4B sin ajustar sobre SGWealthBench.

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado solo en ingles; no hay soporte multilingue documentado.
- La model card lo alinea especificamente para ejecucion no-thinking (`enable_thinking=False`); su comportamiento en modo thinking con etiquetas think no esta documentado y podria degradarse.
- Requiere arquitectura qwen3_5: transformers >= 5.0.0, vLLM >= 0.21.0 o una version de Ollama/llama.cpp compatible con qwen35; no funcionara con versiones anteriores.
- El dataset de entrenamiento es pequeno (550 filas de SFT y 250 pares de DPO), lo que limita la generalizacion fuera del dominio de SGWealthBench.
- Sesgos conocidos: no se documentan en la model card. Al estar centrado en banca privada de Singapur y regulacion MAS, puede bajar su calidad fuera de esa jurisdiccion o area tematica.
- Riesgo de alucinacion: la model card reporta una tasa de abtencion del 96,7 % en la categoria de traps, lo que implica que aproximadamente un 3,3 % de las preguntas trampa podrian no abortarse correctamente.
- En la categoria Multi-Report, el rendimiento es del 68,0 % en BF16 (64 %-65 % en cuantizaciones), significativamente inferior al de Table Math o Traps; conviene revisar sus salidas en tareas de multiples documentos.
- La cuantizacion Q4_K_M reduce considerablemente Banking Rules (57,0 %), por lo que no se recomienda para ese caso de uso si la precision regulatoria es critica.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas. Aun asi, para aplicaciones financieras reguladas es necesario validar las respuestas antes de exponerlas a clientes.

## Enlaces

- Hugging Face: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth
- Variante AWQ 4-bit: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-AWQ-4bit
- Variante GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-GGUF
- Dataset SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
