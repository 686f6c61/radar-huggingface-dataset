# mundasuto/Qwen3.5-4B-SGWealth

## Resumen

Qwen3.5-4B-SGWealth es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario mundasuto, orientado a asesoramiento financiero y cumplimiento normativo en el contexto de la banca y la gestión de patrimonios en Singapur. Se ha entrenado sobre 800 ejemplos de la colección SGWealthBench, que combina reglas de cumplimiento bancario (autoridad monetaria de Singapur, MAS), tablas de REIT cotizados en la SGX y preguntas trampa destinadas a evaluar la capacidad de abstención ante alucinaciones.

El modelo tiene 4.539.265.536 parámetros en pesos completos y se distribuye como checkpoint BF16 fusionado de 8,47 GiB, además de variantes LoRA (40,5 MiB), GGUF y AWQ de 4 bits. Soporta la modalidad image-text-to-text heredada de la arquitectura `qwen3_5` y está pensado para ejecución de baja latencia sin modo de razonamiento (etiquetas think desactivadas mediante `enable_thinking=False`). Su relevancia actual radica en que el autor afirma que ocupa el primer puesto entre modelos abiertos de menos de 26B en ocho benchmarks financieros (1.403 preguntas) y mantiene tasas de abstención en preguntas trampa del 96,7% al 100%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text, según `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (completo), LoRA (adaptador), GGUF (Q8_0 y Q4_K_M), AWQ 4 bits |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), adaptadores LoRA, GGUF, AWQ 4 bits |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, con arquitectura `qwen3_5` que en la propia model card se instancia con `Qwen3_5ForConditionalGeneration`, lo que indica una pila multimodal de texto e imagen aunque el caso de uso principal aquí sea la generación de texto. El ajuste se realiza mediante fine-tune sobre 800 ejemplos del dataset mundasuto/SGWealthBench centrados en cumplimiento bancario de Singapur y tablas de REIT de la SGX.

No se detalla el número de tokens de entrenamiento ni la composición completa del dataset, ni si se aplicó RLHF o DPO. La model card enfatiza que el modelo está alineado específicamente para ejecución sin razonamiento (`enable_thinking=False`) y con salida guiada en JSON con pocos ejemplos (FEW_SHOT_GUIDED_JSON). Se publica además un adaptador LoRA de 40,5 MiB que reproduce exactamente los resultados del checkpoint BF16 fusionado, lo que sugiere un proceso de ajuste de baja intensidad computacional.

## Capacidades

- Generación de texto en inglés orientada a banca, gestión patrimonial y cumplimiento regulatorio de Singapur.
- Cumplimiento de reglas de la autoridad monetaria de Singapur (MAS Fair Dealing, sección 3.3 citada en la model card).
- Aritmética sobre tablas financieras: puntuación del 100% en la categoría Table Math (70 preguntas) del benchmark SGWealthBench.
- Abstención ante preguntas trampa: entre el 96,7% y el 100% según el formato de cuantización.
- Análisis de múltiples informes financieros (categoría Multi-Report, 100 preguntas).
- Capacidad multimodal image-text-to-text heredada de la arquitectura base.
- Ejecución en modo de baja latencia con las etiquetas think desactivadas.
- Compatibilidad con despliegue en vLLM (>= 0.21.0), Transformers (>= 5.0.0), SGLang, Ollama y llama.cpp (versiones compatibles con qwen35).

## Casos de uso

- Atención al cliente en banca patrimonial: el modelo puede responder consultas sobre productos de inversión y REIT explicando las reglas MAS aplicables, con abstención cuando la pregunta excede su ámbito.
- Cumplimiento normativo automatizado: revisión de borradores de comunicación con clientes para verificar referencias a la normativa MAS antes de su envío.
- Extracción y cálculo sobre tablas de REIT de la SGX: el modelo obtiene un 100% en la categoría Table Math, lo que permite confiar en cálculos derivados de tablas financieras.
- Auditoría de informes múltiples: agregación de datos de varios informes financieros para generar resúmenes comparativos con trazabilidad.
- Despliegue en hardware modesto: la variante GGUF Q4_K_M (2,55 GiB) permite ejecutar el modelo en portátiles o CPU a aproximadamente 87 tok/s, útil para prototipos o revisiones locales.
- Integración en pipelines con LoRA multi-ajuste en vLLM: el adaptador de 40,5 MiB permite servir el modelo junto a otros ajustes sobre la misma base Qwen3.5-4B sin duplicar pesos.
- Evaluación de sistemas de QA financiero: el benchmark SGWealthBench y sus categorías de trampas sirven como banco de pruebas para medir alucinación y abstención en modelos financieros.

## Benchmarks y rendimiento

Resultados publicados por el autor en SGWealthBench (N = 300), en régimen sin razonamiento (`enable_thinking=False`, FEW_SHOT_GUIDED_JSON):

| Formato | Tamano de pesos | Global (300) | Reglas bancarias (100) | Table Math (70) | Trampas (30) | Multi-Report (100) |
|---|---|---|---|---|---|---|
| BF16 fusionado | 8,47 GiB | 77,7% | 66,0% (67,0% con herramientas) | 100,0% | 96,7% | 68,0% |
| LoRA | 40,5 MiB | 77,7% | 66,0% (67,0% con herramientas) | 100,0% | 96,7% | 68,0% |
| GGUF Q8_0 | 4,17 GiB | 77,0% | 66,0% | 100,0% | 100,0% | 65,0% |
| AWQ 4 bits | 3,55 GiB | 76,0% | 65,0% | 100,0% | 96,7% | 64,0% |
| GGUF Q4_K_M | 2,55 GiB | 73,3% | 57,0% | 97,1% | 100,0% | 65,0% |
| Base Qwen3.5-4B (AWQ 4 bits, herramientas 4 turnos) | ~2,7 GiB | 67,0% | 40,0% | 98,6% | 90,0% | 65,0% |

El autor afirma además que el modelo ocupa el primer puesto entre modelos abiertos de menos de 26B en ocho benchmarks financieros (1.403 preguntas), si bien no se detallan los ocho benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia BF16: aproximadamente 17 GB de pesos en memoria (checkpoint de 8,47 GiB en BF16 con sobrecarga de activaciones y caché KV adicional).
- VRAM para AWQ 4 bits: ~3,55 GiB de pesos, apto para GPU de consumo como RTX 4060 Ti de 8 GB o superiores.
- GGUF Q4_K_M (2,55 GiB): ejecutable en CPU o portátiles; el autor reporta ~87 tok/s en la variante rápida para portátil/MacBook.
- GPU recomendadas: no disponibles de forma explícita; por tamaño y cuantización, A100/H100/L40S para BF16 en producción y RTX 4090 o RTX 4060 Ti para AWQ.
- Opciones de despliegue: vLLM (>= 0.21.0), SGLang, Transformers (>= 5.0.0), Ollama (build con soporte qwen35), llama.cpp (build con soporte qwen35) y LM Studio.
- Latencia y throughput: solo se indica ~87 tok/s para GGUF Q4_K_M en laptop/CPU; no hay datos de latencia para el resto de formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth | 4.539 M | no disponible | 77,7% en SGWealthBench (300) | Apache 2.0 | Hugging Face (BF16, LoRA, GGUF, AWQ) |
| Qwen/Qwen3.5-4B (base) | 4.539 M (misma base) | no disponible | 67,0% en SGWealthBench (300, AWQ 4 bits con herramientas) | Apache 2.0 | Hugging Face, vLLM, Ollama |
| Alternativas financieras de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la información proporcionada; la única comparación trazable es frente al modelo base Qwen3.5-4B.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no se ha validado en otros idiomas.
- No hay datos publicados sobre longitud de contexto máxima; para aplicaciones que requieran documentos extensos es necesario verificar la ventana real.
- El ajuste se realizó sobre 800 ejemplos, un volumen bajo; los buenos resultados en SGWealthBench podrían no generalizar a dominios financieros fuera de Singapur o a productos distintos de REIT y cumplimiento MAS.
- El autor requiere explícitamente ejecutar con `enable_thinking=False`; el comportamiento en modo de razonamiento no se ha evaluado.
- El repositorio muestra 0 descargas y 0 likes en la fecha de consulta; el modelo es muy reciente y no cuenta con validación externa.
- Los resultados del 77,7% son los reportados por el autor en su propio benchmark; no existen evaluaciones independientes.
- Riesgo de alucinación en preguntas fuera del ámbito de entrenamiento: el modelo está diseñado para abstenerse (96,7%-100% en trampas), pero el 66,0% en reglas bancarias indica margen de mejora en ese dominio.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones derivadas de los datos de entrenamiento originales de Qwen3.5-4B más allá de las de su licencia.
- Requiere versiones específicas de herramientas (Transformers >= 5.0.0, vLLM >= 0.21.0, builds de Ollama/llama.cpp con soporte qwen35), lo que puede complicar la integración en entornos con versiones anteriores.

## Enlaces

- Modelo BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-LoRA
- GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-GGUF
- AWQ 4 bits: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-AWQ-4bit
- Dataset de benchmark: https://huggingface.co/datasets/mundasuto/SGWealthBench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
