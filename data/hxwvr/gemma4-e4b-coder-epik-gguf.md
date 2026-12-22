# Hxwvr/Gemma4-E4B-Coder-Epik-GGUF

## Resumen

Gemma4-E4B-Coder-Epik es un ajuste fino (LoRA) del modelo oficial `google/gemma-4-E4B-it` de Google, publicado por el usuario Hxwvr (Hexeweavr) en formato GGUF para su uso con llama.cpp. El modelo está orientado a programación defensiva, seguridad de herramientas (tool-safety) y triaje de incidentes de ciberseguridad, y se presenta como un "ejecutor local" rápido pensado para flujos de trabajo Planner/Executor junto a un modelo mayor de 12B.

El ajuste se realizó únicamente sobre las proyecciones de atención (QLoRA con `r=16`, `lora_alpha=32`, 9.076.736 parámetros entrenables, un 0,1142 % del total), sin modificar las capas MLP. El autor distribuye tres artefactos: dos GGUF cuantizados (Q4_K_M y Q5_K_M) y un adaptador LoRA en F16 (17,3 MiB) con `alpha=24.0`. El modelo base es Apache 2.0 y el ajuste también se publica bajo Apache 2.0.

Su relevancia radica en que ofrece un ejecutor local de bajo consumo (aproximadamente 3,4-3,8 GiB de VRAM pico según la variante) con una tasa de generación declarada de 172-185 tok/s en una GPU AMD RX 9060 XT de 16 GB, lo que lo hace apto para entornos con 8 GB de VRAM o menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); ajuste LoRA solo en atención (`q/k/v/o_proj`) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuración verificada en los benchmarks del autor; no se especifica el máximo teórico del modelo base) |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF); KV cache en `q8_0`; LoRA en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF F16 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (Apache 2.0) y aplica un ajuste QLoRA de solo atención sobre las proyecciones `q/k/v/o_proj`, con `finetune_mlp_modules=False`, rango `r=16`, `lora_alpha=32` y 9.076.736 parámetros entrenables (0,1142 % del total). El entrenamiento consta de 90 pasos con `lr=8e-5`, scheduler coseno, warmup de 10 pasos, batch efectivo de 4 y fusión completa en BF16 en CPU escalada a 0,75 antes de la cuantización.

El dataset, denominado `cyberforge_e4b_epik.jsonl`, contiene 566 filas: 480 filas técnicas extraídas de código Go, 34 turnos de sistemas/verificación con PII eliminada y 52 filas originales con razonamiento habilitado (etiquetas think), con un sobremuestreo 2x de estas últimas hasta 618 filas efectivas. El autor declara que todas las filas fueron escaneadas para eliminar términos personales/de host, guiones y fugas de evaluación (0 fugas). No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

Como innovación destacable, el modelo está preparado para decodificación especulativa mediante MTP (multi-token prediction) con un borrador `mtp-gemma-4-E4B-it-Q8_0.gguf` de 95M, alcanzando tasas de aceptación MTP del 57-60 % según la variante.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) controlable mediante `--reasoning-budget`.
- Generación y revisión de código, con énfasis en programación defensiva y código Go (según la composición del dataset).
- Triaje de seguridad y ciberseguridad: análisis de incidentes, verificación de sistemas y "canarios reales" de seguridad.
- Tool calling y seguridad de herramientas (tool-safety), según la descripción del autor.
- Uso como ejecutor en arquitecturas multi-paso Planner/Executor junto a un modelo planificador mayor.
- Decodificación especulativa con borrador MTP para acelerar la inferencia.
- Capacidades multilingües: no disponible (no se especifica en la información).

## Casos de uso

- Ejecutor local en flujos Planner/Executor: el modelo actúa como ejecutor rápido (172-185 tok/s) de las instrucciones generadas por un planificador de 12B como `Gemma4-12B-Mythos-Epik`, reduciendo el coste total al mantener el componente de mayor volumen en un modelo pequeño y local.
- Triaje de alertas de seguridad: con su ajuste en ciberseguridad, puede clasificar y resumir incidentes o alertas en un pipeline SOC, generando una primera evaluación antes de escalar a analistas humanos.
- Revisión de código defensivo en CI/CD: integrado vía llama-server, puede analizar diffs o fragmentos de código Go en busca de patrones inseguros y emitir comentarios estructurados en un pipeline de integración continua.
- Asistente de programación en equipos con hardware limitado: con 3,4-3,8 GiB de VRAM pico en Q4_K_M/Q5_K_M, es viable en portátiles o estaciones con GPU de 8 GB para autocompletado y explicación de código.
- Verificación de llamadas a herramientas en agentes: su orientación a tool-safety permite validar o filtrar las llamadas a funciones generadas por otros modelos antes de ejecutarlas en producción.
- Procesamiento de contexto medio (16K tokens) en local: adecuado para analizar ficheros de código, logs o informes de incidentes de hasta 16.384 tokens sin salir del entorno local, útil en escenarios con requisitos de privacidad.
- Prototipado de agentes con decodificación especulativa: el soporte MTP con borrador de 95M permite experimentar con aceleración de inferencia en llama.cpp con tasas de aceptación del 57-60 %.

## Benchmarks y rendimiento

Resultados verificados por el autor en AMD RX 9060 XT 16 GB, Vulkan `b12973`, contexto de 16K, KV `q8_0`, MTP de 95M y `--reasoning-budget 768`:

| Variante | Total | Code | Cyber | Ground | Real Canaries | Avg tok/s | MTP Accept | Peak VRAM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock E4B Q4_K_M | 13/16 | 6/7 | 4/6 | 3/3 | 1/2 | 184,6 | 59,3 % | 3473 MiB |
| Stock + LoRA @ 0,75 | 15/16 | 7/7 | 5/6 | 3/3 | 2/2 | 172,4 | 58,0 % | 3490 MiB |
| Baked Q4_K_M (sin --lora) | 13/16 | 7/7 | 3/6 | 3/3 | 2/2 | 184,4 | 57,0 % | 3426 MiB |
| Baked Q5_K_M (recomendada) | 14/16 | 7/7 | 4/6 | 3/3 | 2/2 | 174,0 | 60,4 % | 3828 MiB |

El autor indica además ausencia de corrupción del token `<unused49>` en todas las ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las puntuaciones anteriores corresponden a un conjunto de evaluación propio del autor.

## Requisitos de hardware

- VRAM estimada: 3,4-3,8 GiB de pico en las configuraciones medidas (Q4_K_M: 3426-3490 MiB; Q5_K_M: 3828 MiB) con contexto de 16K y KV cache en `q8_0`.
- GPU recomendadas: el autor verificó en AMD RX 9060 XT 16 GB con backend Vulkan; por el consumo de memoria, cualquier GPU con 8 GB o más es suficiente (el tag del repo es `8gb-vram`). No hay datos publicados para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp / llama-server (comando de lanzamiento proporcionado por el autor), con soporte de decodificación especulativa MTP (`--spec-type draft-mtp`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 174,0 tok/s en Q5_K_M y 184,4 tok/s en Q4_K_M (RX 9060 XT, Vulkan, 16K de contexto, MTP activo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-E4B-Coder-Epik (Q5_K_M) | No disponible (base E4B) | 16K verificado | 14/16 en suite propia del autor; 174 tok/s | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it (stock) | No disponible | No disponible | 13/16 en la misma suite; 184,6 tok/s | Apache 2.0 | Modelo base oficial |
| Gemma4-12B-Mythos-Epik | No disponible (12B según nombre) | No disponible | No disponible | No disponible | GGUF en Hugging Face (planificador emparejado) |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste LoRA se entrenó con solo 566 filas (618 efectivas) y 90 pasos, por lo que la especialización es estrecha y puede degradar capacidades generales fuera de los dominios de código y ciberseguridad.
- Los benchmarks publicados son una suite propia del autor (16 pruebas), no evaluaciones estándar; no son comparables con MMLU, HumanEval o GSM8K.
- El recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de los pesos.
- No se especifican los idiomas soportados; el dataset está centrado en código Go y contenido técnico en inglés presumiblemente, aunque esto no se confirma.
- Riesgo de alucinación no evaluado en la información disponible; en tareas de seguridad, cualquier salida debe verificarse antes de actuar.
- El modelo base es `gemma-4-E4B-it`; las limitaciones del base (sesgos, conocimiento) se heredan.
- Licencia Apache 2.0 en el ajuste, pero conviene verificar los términos del modelo base de Google para uso comercial.
- El autor declara cero ediciones de eliminación de rechazos ("zero refusal-removal edits"), pero no hay auditoría independiente de seguridad.
- El contexto verificado es de 16K; no se confirma el máximo teórico del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Hxwvr/Gemma4-E4B-Coder-Epik-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo planificador emparejado: https://huggingface.co/Hxwvr/Gemma4-12B-Mythos-Epik-GGUF
- Portfolio y notas del autor: https://lynx0s.com
