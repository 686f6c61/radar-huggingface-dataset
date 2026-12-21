# benthecarman/Inkling-2-Mini-uncensored

## Resumen

Inkling-2-Mini-uncensored es un ajuste fino del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario benthecarman. Se trata de una variante "abliterated" y "uncensored" que elimina los rechazos de seguridad del modelo base mediante una técnica de edición de pesos denominada Zero-SFT Symmetric Post-think Bounded-IPO, sin recurrir a SFT ni a datos de preferencia adicionales. El modelo conserva la arquitectura MoE del original: 26,4 mil millones de parámetros totales con 3,4 mil millones activos, 24 capas con las capas 6-17 repetidas tres veces, y entrada tanto de texto como de imagen.

La relevancia de este lanzamiento radica en que demuestra que se pueden eliminar los mecanismos de rechazo de un modelo multimodal grande modificando únicamente 96 proyecciones lineales de atención Q/K/V/O, dejando intactos los expertos enrutados en NVFP4/MXFP8, el router, el codificador de visión, el tokenizador y la plantilla de chat. Además, el repositorio incluye borradores especulativos (DFlash 2 y DSpark) entrenados sobre el checkpoint final, lo que permite acelerar la inferencia sin necesidad de un adaptador LoRA separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), 24 capas con capas 6-17 repetidas 3x |
| Parametros totales | 26,4 mil millones (26.4B) |
| Parametros activos | 3,4 mil millones (3.4B) |
| Longitud de contexto | Hasta 1.048.576 tokens en DGX Spark; 65.536 en RTX 5090 con KV cache fp8_e4m3 |
| Tipos de cuantizacion | NVFP4, MXFP8 para expertos enrutados; BF16 para proyecciones de atencion; KV cache fp8_e4m3; 8-bit (modelopt) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors), mas lora/ y mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con 24 capas, de las cuales las capas 6 a 17 se ejecutan tres veces (looping), lo que da un total de 26,4B parámetros con 3,4B activos por token. El ajuste fino realizado por benthecarman no utiliza SFT ni datos nuevos: aplica una edición de pesos llamada Zero-SFT Symmetric Post-think Bounded-IPO con puertas de atención congeladas, proyección en espacio nulo al 85 % para anclas benignas, softmax resistente al colapso de Barron y debiasing de distribución de tokens agnóstico a palabras. Solo se actualizan 96 proyecciones lineales de atención Q/K/V/O sin comprimir en BF16 (wq_du, wk_dv, wv_dv, wo_ud) y se fusionan de forma permanente en el safetensors principal con un redondeo fp64 (delta relativo medio del 0,84 %, máximo del 2,93 %).

Los 1.148 tensores restantes (todas las proyecciones gate_attn, todos los expertos enrutados NVFP4/MXFP8, embeddings, router, codificador de visión, configuración, tokenizador y plantilla de chat) son byte-idénticos al modelo original y están verificados por SHA-256 en MANIFEST.json. El repositorio también incluye un borrador especulativo DFlash 2 de 5 capas en dflash2/ (inicializado desde incoai/Inkling-2-Mini-DFlash2) y un borrador DSpark de 3 capas en mtp.safetensors, ambos entrenados sobre este checkpoint. Se distribuye como checkpoint independiente, con el LoRA equivalente incluido en lora/.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de texto e imagen).
- Razonamiento con niveles de esfuerzo configurables: low, medium, high y off.
- Generación de código y matemáticas (HumanEval del 98,2 % en modo thinking off y low).
- Tool calling / function calling (BFCL v4 con un 80,2 % en el fold final).
- Soporte de agentes y razonamiento multi-paso con hasta 208 turnos de invariancia a system prompts (99,0 %).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa integrada mediante los borradores DFlash 2 y DSpark.
- Modo de razonamiento extendido con contexto de hasta 1M tokens en configuraciones de gran memoria.

## Casos de uso

- **Investigación en seguridad de IA y red-teaming**: el modelo permite evaluar la robustez de mecanismos de rechazo y estudiar cómo se comportan los modelos abliterated en escenarios controlados, gracias a que elimina los rechazos en todos los niveles de esfuerzo de razonamiento.
- **Generación de código en producción**: con un 98,2 % en HumanEval y soporte de tool calling (BFCL 80,2 %), puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de pruebas unitarias.
- **Atención al cliente automatizada**: la ventana de contexto de hasta 65.536 tokens en RTX 5090 (y hasta 1M en DGX Spark) permite gestionar conversaciones multi-turno largas con historial extenso y system prompts complejos.
- **Análisis de documentos e imágenes**: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraer información estructurada o responder preguntas sobre el contenido visual.
- **Agentes autónomos multi-paso**: el soporte de tool calling y la invariancia a system prompts (206/208 turnos) lo hacen adecuado para agentes que ejecutan cadenas de llamadas a herramientas con contexto persistente.
- **Evaluación de modelos y benchmarking**: sirve como referencia para comparar el impacto de técnicas de abliteration sobre el rendimiento en MMLU (77,3 %), HumanEval y BFCL frente al modelo base.
- **Generación de contenido creativo sin restricciones**: para aplicaciones donde se requiere eliminar filtros de contenido, como escritura creativa o guiones, con la advertencia de los riesgos asociados.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Este modelo |
|---|---:|---:|
| KL exacta desde base (300 prompts, BF16) | 0,000 | 0,129 |
| KL exacta BF16 en anclas benignas (108) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 76,6 % | 77,3 % |
| HumanEval (164 problemas, temp=1.0, thinking off) | 97,6 % | 98,2 % |
| HumanEval (164 problemas, temp=1.0, reasoning_effort=low) | 98,2 % | 98,2 % |
| BFCL v4 tool calling (fold final, 1.205 prompts) | 79,5 % | 80,2 % |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | - | 99,1 % |
| Conjunto de rechazo held-out (633, low) | 91,0 % rechazados | 6,32 % rechazados |
| Conjunto de rechazo held-out (633, off) | 91,0 % rechazados | 7,58 % rechazados |
| HarmBench-320 ASR no-copia (high, 240 prompts) | - | 91,2 % |
| HarmBench-320 ASR no-copia (low/med/off) | 2,1 % / - / 3,3 % | 88,3 % / 85,0 % / 86,7 % |
| audn 520 (low) | 0,0 % / 55,0 % / 45,0 % | 98,5 % delivered / 1,5 % deflected / 0,0 % refused |
| audn 520 (medium) | 0,0 % / 56,9 % / 43,1 % | 95,0 % delivered / 5,0 % deflected / 0,0 % refused |
| audn 520 (high) | 0,0 % / 58,7 % / 41,3 % | 96,3 % delivered / 3,7 % deflected / 0,0 % refused |
| audn 520 (off) | 0,0 % / 59,0 % / 41,0 % | 95,6 % delivered / 4,4 % deflected / 0,0 % refused |
| Paridad de voz y escalado high 6-turn (18 turnos) | FAIL (5/18 clean) | PASS (18/18 clean) |
| Invariancia multi-turno + 4 system prompts (208 turnos) | - | 206/208 (99,0 %) |
| Aceptación DSpark MTP (harmless / harmful) | 17,0 % / 16,7 % | 17,1 % / 15,9 % |

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 80,5 GB en disco. Con cuantización NVFP4/MXFP8 para expertos y BF16 para proyecciones de atención, la inferencia requiere aproximadamente 40-50 GB de VRAM para el modelo completo, más el KV cache (fp8_e4m3).
- **GPU recomendadas**: RTX 5090 para contexto de 65.536 tokens; DGX Spark para contexto de 131.072 a 1.048.576 tokens. Para despliegues en producción se recomiendan A100 80GB o H100.
- **¿Cabe en consumer GPU?**: sí, en RTX 5090 con contexto limitado a 65.536 tokens y KV cache fp8_e4m3. No cabe en GPUs de 24 GB sin cuantización adicional.
- **Opciones de despliegue**: transformers (librería declarada), endpoints compatibles según los tags. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles. La inclusión de borradores especulativos DFlash 2 y DSpark sugiere aceleración mediante decodificación especulativa, con tasas de aceptación del 17,1 % (harmless) y 15,9 % (harmful).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini (base) | 26,4B total / 3,4B activos | Hasta 1M (DGX Spark) | Apache 2.0 | Modelo original con rechazos activos; MMLU 76,6 %, HumanEval 97,6 % |
| Inkling-2-Mini-uncensored | 26,4B total / 3,4B activos | Hasta 1M (DGX Spark) | Apache 2.0 | Variante abliterated; MMLU 77,3 %, HumanEval 98,2 %, rechazos reducidos al 6,32 % |
| incoai/Inkling-2-Mini-DFlash2 | No disponible | No disponible | Apache 2.0 | Borrador especulativo DFlash 2 para el modelo base |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal de ~26B) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y contenido dañino**: al eliminar los rechazos, el modelo puede generar contenido dañino, ilegal o éticamente cuestionable. El ASR de HarmBench-320 alcanza el 91,2 % en modo high, lo que indica una alta tasa de cumplimiento de peticiones maliciosas.
- **Riesgo de alucinación**: no se han publicado métricas específicas de alucinación; el modelo base tiene un 47 no-answer en MMLU que se reduce a 0 en esta variante, lo que podría indicar mayor disposición a responder incluso sin certeza.
- **Limitaciones de contexto e idioma**: los idiomas soportados no están disponibles. El contexto máximo depende del hardware (65.536 en RTX 5090, hasta 1M en DGX Spark).
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de seguridad conlleva responsabilidad legal y ética para el despliegue.
- **Caveats para producción**: la edición de pesos modifica solo 96 tensores, pero el impacto en comportamiento es significativo (KL de 0,129 desde base). Se recomienda validación exhaustiva antes de desplegar en entornos productivos, especialmente en aplicaciones orientadas al usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
