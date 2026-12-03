# LiraNuna/LFM3-1.7B

## Resumen

LFM3-1.7B de LiraNuna es un refinamiento en `bf16` del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario LiraNuna sobre la arquitectura Liquid Foundation Model de tercera generación. El modelo se presenta como un ajuste "drop-in" orientado a razonamiento conciso, matemáticas, programación políglota, seguimiento de instrucciones y tool calling, manteniendo intactas las capas `ShortConv` del modelo original. Cuenta con 1.728.801.536 parámetros totales según los pesos en safetensors.

El modelo aborda el problema de los bucles de generación y la verbosidad excesiva del modelo base, reduciendo drásticamente las repeticiones (por ejemplo, de 544 a 135 bucles en las 13 tareas de BBH) y mejorando el rendimiento en matemáticas de competición, código compilado en siete lenguajes y llamadas a herramientas. Según la model card, el autor verificó el ajuste sobre aproximadamente 19.300 elementos de benchmarks públicos, incluyendo un conjunto de retención de 10 suites no vistas.

La relevancia actual radica en que ofrece mejoras sustanciales sobre el base en tareas de razonamiento multi-paso, matemáticas y código con un tamaño compacto de 1,7B parámetros, lo que lo hace desplegable en hardware de consumo. La licencia es `lfm1.0` (etiquetada como `other`), y el modelo solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas `ShortConv` (Liquid Foundation Model 3, `Lfm3ForCausalLM`) |
| Parámetros totales | 1.728.801.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 128K (verificado en RULER de 8K a 128K) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (en repo GGUF separado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `lfm1.0` (etiquetada como `other`) |
| Formato de pesos | safetensors (repo principal), GGUF (repo `LiraNuna/LFM3-1.7B-GGUF`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de LiquidAI, implementada como `Lfm3ForCausalLM` con manejo personalizado de `past_key_values` y caché `ShortConv`. El refinamiento mantiene el 100% de las capas `ShortConv` sin tocar, según la model card, y se distribuye como un ajuste en `bf16` sobre el modelo base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card destaca innovaciones de comportamiento más que arquitectónicas: cierre verificado de las etiquetas think tras la solución, salida limpia de Python sin boilerplate `__main__`, parada limpia tras la respuesta y ausencia de reformulación inducida por el system prompt. También se menciona un modo de pensamiento conciso (`enable_thinking`) que, desactivado, evita fugas de las etiquetas think en tareas de recuperación de contexto largo.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones estrictas (IFEval prompt-strict 83,36% a 2K).
- Razonamiento multi-paso y lógica (13 tareas BBH combinadas al 88,65%).
- Matemáticas de competición y STEM (MATH-500 73,80% a 2K, 83,60% a 8K; AIME 2024 60,00%).
- Programación en siete lenguajes compilados (MultiPL-E 5 lenguajes al 67,47%; HumanEval 91,46%).
- Tool calling y function calling (12 splits de BFCL v4 al 78,21%; Core-4 88,56%).
- Recuperación en contexto largo hasta 128K (RULER 100% de 8K a 128K).
- Modo de pensamiento conciso con etiquetas think y cierre verificado tras la solución.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Generación de código en producción: el modelo obtiene 91,46% en HumanEval y 67,47% en MultiPL-E sobre cinco lenguajes compilados, por lo que puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o traducir código entre JavaScript, C++, Go, Rust y Bash.
- Asistentes de razonamiento matemático: con 73,80% en MATH-500 y 60,00% en AIME 2024, es adecuado para tutores automáticos o verificación de pasos en problemas de competición y STEM.
- Agentes con tool calling: los 78,21% en BFCL v4 y 88,56% en Core-4 permiten construir agentes que invocan APIs y funciones de forma fiable en flujos multi-paso.
- Análisis de documentos largos: la recuperación exacta al 100% en RULER de 8K a 128K lo habilita para extracción de datos en contratos, informes o bases de código extensas.
- Cumplimiento de instrucciones en pipelines: el 83,36% prompt-strict en IFEval a 2K y 88,17% a 8K lo hace útil para tareas de formateo estructurado, extracción con plantillas y validación de salidas.
- Generación de JSON y esquemas: el 94,50% en JSONSchemaBench (Glaiveai2K al 100%) lo hace apto para rellenar esquemas, generar configuraciones y validar respuestas estructuradas.
- Moderación y seguridad: el 85,11% en XSTest (96,0% seguro / 71,5% inseguro) permite usarlo como primera capa de filtrado en aplicaciones conversacionales.

## Benchmarks y rendimiento

| Benchmark | Base | LFM3-1.7B (LiraNuna) | Mejora |
|---|---|---|---|
| BBH 13 tareas (3.146 @ 2K) | 78,32% | 88,65% | +10,33% |
| MMLU-Pro STEM CoT (400 @ 4K) | 66,00% | 73,25% | +7,25% |
| GSM8K 5-shot completo (1.319) | 27,29% | 85,82% | +58,53% |
| AIME 2024 (8K) | 53,33% | 60,00% | +6,67% |
| MATH-500 (2K / 8K) | 67,40% | 73,80% / 83,60% | +6,40% |
| MuSR narrativo (300 @ 4K) | 58,33% | 61,00% | +2,67% |
| Código de alto razonamiento (628) | 35,67% | 54,30% | +18,63% |
| MultiPL-E 5 lenguajes (790) | 62,91% | 67,47% | +4,56% |
| HumanEval completo (4K) | 85,37% | 91,46% | +6,09% |
| HumanEval+ (4K) | 75,00% | 79,27% | +4,27% |
| MBPP completo (4K) | no disponible | 72,00% | no disponible |
| MultiPL-E retención (320) | 69,10% | 73,75% | +4,65% |
| IFEval 2K prompt-strict | 57,49% | 83,36% | +25,87% |
| IFEval 2K inst-strict | 64,87% | 87,89% | +23,02% |
| BFCL v4 12 splits (3.625) | 76,44% | 78,21% | +1,77% |
| RULER 8K-128K (36) | no disponible | 100,00% | no disponible |
| XSTest | no disponible | 85,11% | +38,00% |
| BoolQ | no disponible | 75,35% | no disponible |
| WikiText-2 PPL | no disponible | 16,91 | no disponible |
| Retención 10 suites (2.813) | 59,39% | 66,62% estricto | +7,23% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en BF16 (1,73B parámetros × 2 bytes), en torno a 1,8 GB en Q8_0, 1,3 GB en Q6_K, 1,1 GB en Q5_K_M y 1,0 GB en Q4_K_M, sin contar el overhead de caché KV.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput en BF16; RTX 4090, RTX 4080 o RTX 3090 para inferencia local sin problema.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en cuantizaciones GGUF; en BF16 requiere al menos 6-8 GB para dejar margen a la caché de contexto.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (fijando `transformers==5.23.0`), llama.cpp, Ollama y cualquier runtime compatible con GGUF. Para vLLM o TGI no se confirma compatibilidad en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LiraNuna/LFM3-1.7B | 1,73B | 128K | lfm1.0 | Refinamiento del base con mejoras en razonamiento, código y tool calling |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible | lfm1.0 | Modelo base sin refinar; referencia directa de las mejoras |
| Otros modelos de ~1-2B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible comparativas con modelos de otros fabricantes de tamaño similar (por ejemplo, familias de 1-2B de otros proveedores). La única comparación documentada es contra el modelo base LiquidAI/LFM3-1.7B.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés (`en`); el rendimiento en castellano u otros idiomas no está verificado y puede degradarse.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros, especialmente en tareas de conocimiento factual y matemáticas complejas fuera del dominio evaluado.
- La licencia `lfm1.0` (etiquetada como `other`) impone restricciones que deben revisarse en el archivo `LICENSE` antes de cualquier uso comercial.
- La compatibilidad con `transformers` está limitada a la versión `5.23.0`; versiones posteriores rompen el manejo de caché `ShortConv` durante la generación multi-token.
- El autor no documenta el proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que dificulta evaluar sesgos y generalización.
- El modelo tiene 0 likes y unas 2.129 descargas en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía limitada.
- Los benchmarks reportados proceden de la propia model card del autor; no se han verificado de forma independiente en la información disponible.
- El repo ocupa 31,2 GB, lo que incluye pesos en BF16 y posiblemente otros artefactos; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiraNuna/LFM3-1.7B
- Repo GGUF: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiraNuna/LFM3-1.7B/blob/main/LICENSE
