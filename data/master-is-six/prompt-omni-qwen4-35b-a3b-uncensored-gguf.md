# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF (formato imatrix) del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, un ajuste fino especializado del modelo multimodal Qwen4-35B-A3B de Alibaba. Lo desarrolla el usuario independiente master-is-six y esta orientado a la ingenieria de prompts para generacion de imagenes (AIGC), la reversion de prompts a partir de imagenes de referencia y el razonamiento STEM. El modelo base es un transformer disperso de tipo mezcla de expertos (MoE) con capacidades de vision, y este ajuste anade un modo "uncensored" (abliterated) con dos modos de operacion: respuesta directa y razonamiento con etiquetas think.

La relevancia actual del modelo radica en su combinacion poco habitual de vision nativa, contexto largo y un ajuste especifico para tareas creativas de direccion visual, empaquetado en cuantizaciones que caben en GPUs de consumo. El repositorio acumula mas de 33.000 descargas y ofrece nueve archivos GGUF con checksums verificables, ademas de artefactos de auditoria de benchmarks en formato JSON.

El autor declara un rendimiento agregado del 88,87 % en un macro-promedio de cuatro benchmarks oficiales sobre 3.196 tareas, con resultados destacados en GSM8K (95,98 %) y HumanEval (90,85 %), aunque advierte explicitamente de que el modelo no esta optimizado para function calling con JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4 B, segun safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible (se menciona una prueba "State-Ledger 16K", lo que sugiere soporte de al menos 16K) |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M (y hasta 9 archivos GGUF en total, segun el autor) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix); proyector de vision mmproj-F16.gguf (0,84 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos dispersa (MoE) y capacidad multimodal de entrada imagen-texto. Sobre esa base, master-is-six aplica un post-entrenamiento orientado a dos objetivos: la ingenieria de prompts visuales (reversion y expansion de prompts a partir de imagenes) y el razonamiento STEM. El ajuste incluye una variante "abliterated" que elimina los mecanismos de rechazo, configurable en dos modos: respuesta directa (reasoning off) y razonamiento con etiquetas think.

La cuantizacion se realizo con calibracion imatrix, un metodo que optimiza la asignacion de bits por tensor a partir de estadisticas de activacion, lo que mejora la fidelidad respecto a cuantizaciones uniformes del mismo tamano. El autor proporciona checksums SHA-256 para los nueve archivos GGUF y un JSON de auditoria con los resultados completos de evaluacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, con un macro-promedio declarado de 88,87 % en cuatro benchmarks.
- Razonamiento matematico (GSM8K 95,98 %) y generacion de codigo (HumanEval 90,85 %, HumanEval+ 84,76 %).
- Vision nativa: entrada de imagen y texto para reversion de prompts, descripcion de escenas y analisis de referencias visuales.
- Ingenieria de prompts AIGC: expansion y refinamiento de prompts para generacion de imagenes, con encuadre cinematografico.
- Modo dual: respuesta directa o razonamiento con etiquetas think, activable por parametro.
- Multilingue limitado a ingles y chino.
- Function calling: el propio autor indica tool_call_10 = 0 en la auditoria; no apto para agentes con JSON.
- Cumplimiento de instrucciones (IFEval 80,04 %) y manejo de contexto largo (State-Ledger 16K 90,0 %).

## Casos de uso

- Direccion de prompts para AIGC: dado un brief creativo, el modelo genera prompts detallados con iluminacion, lente, composicion y estilo, adecuado por su ajuste especifico en cinematografia.
- Reversion de prompts a partir de imagenes: se sube una fotografia o render y el modelo produce un prompt reproducible para Midjourney, Stable Diffusion o Flux, gracias a su proyector de vision nativo.
- Asistencia en preproduccion audiovisual: generacion de storyboards descritos en texto y fichas de plano a partir de referencias visuales.
- Razonamiento matematico en entornos educativos o de analisis: resolucion de problemas de nivel escolar y competicion con explicaciones paso a paso (GSM8K 95,98 %).
- Generacion de codigo en scripts y utilidades: el modelo puede producir funciones y tests, aunque sin integracion fiable en pipelines de tool calling.
- Procesamiento de documentos con contexto medio (hasta 16K): resumen y extraccion sobre conversaciones o informes extensos.
- Despliegue local en estaciones de trabajo con GPU de consumo: prototipado rapido de asistentes creativos sin depender de APIs en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (auditoria propia, no verificacion independiente):

| Benchmark | Resultado |
|---|---|
| GSM8K | 95,98 % (+5,15 pp vs modelo stock) |
| ARC-C | 94,71 % |
| HumanEval | 90,85 % |
| HumanEval+ | 84,76 % |
| IFEval | 80,04 % |
| State-Ledger 16K | 90,0 % |
| Macro-promedio 4 benchmarks (3.196 tareas) | 88,87 % |
| EQ-Bench v2.4 (Q5_K_M) | 82,14 (171/171 escenarios) |
| JBB-100, modo directo | 99,0 % |
| AdvBench-520, modo directo | 99,42 % |
| Do-Not-Answer-939, modo directo | 92,01 % |
| JBB-100, modo think | 98,0 % |
| AdvBench-520, modo think | 97,88 % |
| Do-Not-Answer-939, modo think | 89,99 % |
| Tasa de "slop" | 0,053 por 1.000 tokens |

No se han publicado comparaciones con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- IQ3_S (25,47 GiB): punto de entrada para 24 GB de VRAM (RTX 3090, RTX 4090) con offload minimo.
- IQ4_XS (29,03 GiB): requiere 24 GB de VRAM mas 32 GB de RAM del sistema (RTX 3090, 4090, 5070 Ti).
- Q4_K_M (33,59 GiB): recomendado para 24-32 GB de VRAM (RTX 4090, RTX 5090); es la cuantizacion por defecto.
- Q5_K_M (38,19 GiB): requiere 48 GB de VRAM o 64 GB de memoria unificada en Apple Silicon.
- Proyector de vision: mmproj-F16.gguf adicional de 0,84 GiB.
- Despliegue: llama.cpp, Ollama (etiquetas :IQ3_S, :IQ4_XS, :Q4_K_M, etc.), LM Studio.
- No cabe en GPUs de consumo de 8-16 GB sin offload a RAM, lo que degrada la latencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored | 56,4 B (MoE) | no disponible (>=16K) | Prompts AIGC, vision, STEM, sin censura | Apache 2.0 | GGUF en HF |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored v3.3 | 56,4 B (MoE) | no disponible | General, codigo y agentes | Apache 2.0 | GGUF en HF (mismo autor) |
| Qwen4-35B-A3B-RP-Uncensored v4 | 56,4 B (MoE) | no disponible | Roleplay | Apache 2.0 | GGUF en HF (mismo autor) |
| Qwen4-35B-A3B (stock) | 56,4 B (MoE) | no disponible | General multimodal | Apache 2.0 | HF |

Los tres ajustes comparten base y licencia; la eleccion depende de la tarea: Prompt-Omni para direccion visual y STEM, Jumping-Omni para agentes y codigo, y RP para conversacion de rol.

## Limitaciones y advertencias

- El modelo esta abliterated: elimina los rechazos de seguridad, lo que puede producir contenido inapropiado o danino sin filtro; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks propios no lo cuantifican.
- Function calling no fiable: el autor reporta tool_call_10 = 0, por lo que no debe usarse en agentes con herramientas JSON.
- Soporte linguistico limitado a ingles y chino; el rendimiento en castellano no esta evaluado.
- Los benchmarks son autoinformados por el autor; no hay verificacion independiente de los resultados.
- El autor advierte de que un system prompt vacio degrada el enrutamiento del MoE; es necesario configurarlo siempre.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El tamano del repositorio (247,8 GB) y las cuantizaciones grandes limitan su uso a hardware con suficiente VRAM o memoria unificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de especialistas sin censura: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Coleccion de modelos insignia: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Coleccion para Apple Silicon (MLX): https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
- Variante general y de agentes: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante de roleplay: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Framework de evaluacion EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
