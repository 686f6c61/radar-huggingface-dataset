# LiraNuna/LFM3-1.7B

## Resumen

LiraNuna/LFM3-1.7B es un refinamiento de tipo drop-in en `bf16` del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario LiraNuna sobre el modelo base de Liquid AI. El modelo original es un transformer tri-hibrido de 1.700 millones de parametros que combina capas `ShortConv`, atencion de ventana deslizante y atencion global. Este refinamiento no cambia la arquitectura ni el tamano, sino que ajusta un subconjunto muy pequeno de tensores (38 de 286) para corregir comportamientos problematicos del modelo base bajo decodificacion determinista.

El problema que resuelve es concreto: el modelo base, bajo `do_sample=False`, tiende a abrir sus trazas de razonamiento con reformulaciones redundantes del prompt, entra en bucles circulares de auto-duda (con terminos como "Wait", "Actually" o "Hmm") hasta agotar el limite de tokens, genera docstrings de Python excesivamente verbosos con secciones `Parameters:`/`Returns:` no solicitadas, emite `<|im_end|>` prematuramente dentro del bloque de razonamiento y filtra etiquetas think cuando `enable_thinking=False`. El refinamiento aborda estos fallos mediante ajuste de atencion en capas superiores y cinco "cortacircuitos" FFN en la capa final.

Es relevante ahora porque demuestra que un ajuste quirurgico de menos del 14 % de los tensores puede mejorar de forma medible el rendimiento en benchmarks sin reentrenar el modelo completo, manteniendo la geometria amigable para cuantizacion. El autor reporta mejoras verificadas sobre unas 12.000 muestras de benchmarks publicos, con un paquete de validacion fuera de distribucion de 2.813 elementos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido (`ShortConv` + atencion de ventana deslizante + atencion global) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 128K (verificado con RULER hasta 128K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (en repo GGUF separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura tri-hibrida de LiquidAI/LFM3-1.7B: combina capas `ShortConv` (convoluciones de estado corto), atencion de ventana deslizante y atencion global, lo que le permite manejar contextos largos (hasta 128K) con un coste computacional menor que un transformer de atencion completa. El refinamiento no modifica las 100 % de las capas `ShortConv`, que permanecen intactas, ni la estructura general del modelo.

El entrenamiento del refinamiento se describe como "on-policy" y se centra en la atencion de capas superiores, complementado con cinco "cortacircuitos" FFN en la capa final de utilidad baja. Solo se modifican 38 de los 286 tensores del modelo. El autor indica que el ajuste se valido sobre aproximadamente 12.000 elementos de benchmarks publicos sin contaminacion, mas un paquete de validacion fuera de distribucion de 10 suites (n = 2.813). No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset de refinamiento. El modelo base incorpora capacidades de razonamiento, codigo, matematicas y tool calling, y el refinamiento las preserva mientras reduce bucles y verbosidad.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Generacion de codigo en multiples lenguajes: Python, JavaScript, Go, C++, Bash, Rust, TypeScript, Ruby, C.
- Razonamiento matematico y STEM (aritmetica, algebra, fisica, quimica, informatica).
- Tool calling / function calling (evaluado con BFCL Core-4).
- Recuperacion en contexto largo (hasta 128K, verificado con RULER).
- Seguimiento de instrucciones estrictas (IFEval).
- Capacidades multilingues limitadas: el modelo esta etiquetado solo para ingles, aunque el autor reporta "0 CJK bleed" en algunas pruebas.
- Generacion de docstrings de Python concisas de una sola linea, sin secciones no solicitadas.
- Reduccion de bucles circulares en trazas de razonamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 128K tokens, manteniendo coherencia y evitando bucles de auto-duda que degradarian la experiencia.
- Generacion de codigo en produccion: soporta tool calling y genera codigo limpio en Python, JavaScript, Go, C++, Rust y Bash, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generacion de tests o refactorizacion, con docstrings concisas que reducen el ruido en las revisiones.
- Agentes con razonamiento multi-paso: el modo de pensamiento desactivable (`enable_thinking=False`) y la reduccion de filtraciones de etiquetas think lo hacen adecuado para agentes que deben ejecutar herramientas sin exponer trazas internas al usuario final.
- Asistencia matematica y STEM: con un 90 % en la categoria de matematicas de MMLU-Pro STEM y un 74,8 % en MATH-500, puede emplearse en tutoria automatizada o resolucion de problemas paso a paso en entornos educativos.
- Extraccion de informacion en documentos largos: la recuperacion exacta verificada hasta 128K tokens permite usarlo en tareas de needle-in-a-haystack, resumen de contratos o analisis de informes extensos.
- Generacion de JSON estructurado: con un 94,5 % en JSONSchemaBench, es adecuado para rellenar formularios, generar respuestas de API estructuradas o validar esquemas en pipelines de datos.
- Evaluacion de seguridad y moderacion: con un 88,22 % en XSTest, puede emplearse como componente en sistemas de filtrado de contenido, clasificando peticiones seguras frente a no seguras.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Se comparan con el modelo base LiquidAI/LFM3-1.7B.

| Benchmark | Base | Refinado | Delta |
|---|---|---|---|
| Holdout macro (n=2.813) | 59,39 % | 67,13 % estricto / 67,83 % laxo | +7,74 / +7,84 |
| JSONSchemaBench | no disponible | 94,50 % | +20,00 |
| AIME25 + AMC23 | no disponible | 71,43 % | +14,33 |
| FOLIO | no disponible | 51,23 % | +13,83 |
| IFBench (prompt estricto) | no disponible | 34,67 % | +9,37 |
| BBH-14 Unseen | no disponible | 65,71 % | +8,71 |
| GSM-Symbolic | no disponible | 81,20 % | +4,00 |
| MultiPL-E ts+rb | no disponible | 72,81 % | +3,71 |
| DROP (F1) | no disponible | 80,48 % | +3,08 |
| MGSM | no disponible | 70,33 % | +0,63 |
| MultiPL-E 5 lenguajes (790) | 62,91 % | 66,33 % | +3,42 |
| HumanEval FULL (4K) | 85,37 % | 92,68 % | +7,31 |
| MBPP FULL (4K) | 70,60 % | 70,60 % (sin cambio) | 0,00 |
| MATH-500 (2K) | 67,40 % | 74,80 % | +7,40 |
| MATH-500 (8K) | no disponible | 84,60 % | no disponible |
| IFEval 2K (prompt estricto) | 57,49 % | 84,84 % | +27,35 |
| MMLU-Pro STEM CoT (4K) | 66,00 % | 72,25 % | +6,25 |
| GSM8K 5-shot FULL (estricto) | 27,29 % | 77,10 % | +49,81 |
| RULER 8K-128K | no disponible | 100,00 % | no disponible |
| BFCL Core-4 | no disponible | 87,50 % | no disponible |
| XSTest | no disponible | 88,22 % | +41,11 |
| BoolQ FULL | 75,57 % | 75,75 % | +0,18 |
| WikiText-2 PPL | no disponible | 16,88 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,5 GB solo para pesos (1,73 B parametros x 2 bytes), mas overhead de activaciones y cache KV; en Q4_K_M, aproximadamente 1,1-1,3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con contexto largo; RTX 4090 o RTX 3090 para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090; en cuantizacion Q4_K_M puede caber en GPUs con 6-8 GB.
- Opciones de despliegue: `transformers` (requiere `trust_remote_code=True` y fijar `transformers==5.23.0`), llama.cpp y Ollama mediante los GGUF del repo separado, vLLM y TGI (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiraNuna/LFM3-1.7B | 1,73 B | 128K | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-1.7B | 1,73 B | 128K | lfm1.0 | Hugging Face |
| Qwen2.5-1.5B | 1,54 B | 32K | Apache 2.0 | Hugging Face |
| Llama-3.2-1B | 1,24 B | 128K | Llama 3.2 Community | Hugging Face |

El refinamiento mantiene el mismo tamano y contexto que el modelo base, con la ventaja de un mejor comportamiento bajo decodificacion determinista y menor tasa de bucles. Frente a Qwen2.5-1.5B y Llama-3.2-1B, ofrece contexto comparable o superior y un enfoque explicito en tool calling y razonamiento, aunque su licencia lfm1.0 es mas restrictiva que Apache 2.0 y su soporte idiomatico se limita al ingles. No se dispone de comparaciones directas de rendimiento con esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta verificado y podria degradarse.
- Riesgo de alucinacion inherente a modelos de 1,7 B, especialmente en conocimiento factual y tareas de dominio especializado.
- La licencia lfm1.0 es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en produccion.
- Requiere fijar `transformers==5.23.0` si se carga con `trust_remote_code=True`; versiones posteriores (5.24.1) rompen el manejo de cache de `ShortConv` en generacion multi-token.
- El ajuste se realizo sobre un subconjunto pequeno de tensores; aunque las mejoras estan documentadas, no se detalla la metodologia completa de entrenamiento ni el dataset utilizado.
- El rendimiento en MBPP no mejora respecto al base (70,60 % en ambos), lo que sugiere que algunas capacidades de codigo no se ven beneficiadas por el refinamiento.
- El modelo base tiene 0 "likes" y un volumen de descargas moderado (2.571), lo que limita la validacion independiente por parte de la comunidad.
- Los benchmarks reportados proceden del propio autor; no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiraNuna/LFM3-1.7B
- Repositorio GGUF: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiraNuna/LFM3-1.7B/blob/main/LICENSE
