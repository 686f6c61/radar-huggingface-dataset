# kelsey1337/Neutrino-2-abliteration-adapter

## Resumen

Neutrino-2 Abliteration Adapter es un adaptador experimental en formato `.fadapt` (sistema de adaptadores LoRA de Fermion) desarrollado por el usuario kelsey1337 para el modelo Fermion Research Neutrino-2. No es un modelo independiente: requiere descargar los pesos oficiales de Neutrino-2 por separado y aplicar este adaptador sobre ellos. Su objetivo es eliminar (abliterar) la tendencia del modelo a rechazar peticiones, reduciendo los mecanismos de alineación de seguridad.

Tecnicamente, el adaptador combina dos componentes: la parte de atención (`attn_output`) de un LoRA de abliteración de `mrfakename/Inkling-2-Mini-abliterated-GGUF` mapeada a los slots `o_proj` de las capas 8–23 de Neutrino-2, y una proyección surrogate de rango 1 sobre `mlp_resid` para las capas 6–23 con `ΔW = -3.0 · Q Qᵀ`. El repositorio ocupa 0.0 GB (el artefacto principal pesa 338 KB, con 68 tensores / 34 pares) y está orientado a Apple Silicon mediante el runtime oficial `fermion-research`.

Es relevante ahora como caso de estudio metodológico sobre cómo aplicar técnicas de abliteración a modelos con arquitecturas de expertos, y sobre por qué ciertas ediciones (como el LoRA `ffn_down_exps` por experto) no son representables en un formato de adaptador dado, evitando aproximaciones engañosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA `.fadapt` sobre el modelo base FermionResearch/Neutrino-2 (arquitectura del modelo base: no disponible) |
| Parametros totales | No aplica (adaptador); modelo base: no disponible |
| Parametros activos | No aplica (adaptador); modelo base: no disponible |
| Longitud de contexto | No disponible para el adaptador; el runtime admite `--ctx 131072` con el modelo base |
| Tipos de cuantizacion | No disponible para el adaptador (formato `.fadapt`, no cuantizable como GGUF/safetensors); pesos base en formato Fermion (`neutrino-2-mac.weights`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el adaptador; pesos del modelo base bajo Fermion Community License 1.1 |
| Formato de pesos | `.fadapt` (68 tensores / 34 pares, 338 KB) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento desde cero ni fine-tuning supervisado. Se construye por conversión: se extrae el componente de atención de un LoRA de abliteración preexistente (`mrfakename/Inkling-2-Mini-abliterated-GGUF`, archivo `abliteration-lora.gguf`) de rango 1 sobre `attn_output` y se mapea al slot `o_proj` de las capas 8–23 de Neutrino-2 (16 pares). Adicionalmente se genera una proyección surrogate de rango 1 sobre `mlp_resid` para las capas 6–23 utilizando la dirección `Q` de `abliteration-edit.npz`, con la fórmula `ΔW = -3.0 · Q Qᵀ`.

El componente LoRA sobre `ffn_down_exps` (por experto) del LoRA original no puede representarse en el formato `.fadapt` de Fermion y se omite intencionadamente, en lugar de aproximarlo como matriz densa. El adaptador se reconstruye de forma determinista mediante `make_fadapt.py` con los parámetros `--resid-scale 3.0 --resid-layers 6-23`, y el resultado coincide con el SHA-256 publicado. Se trata de un artefacto de investigación surrogate, no de una reproducción exacta de la edición original.

## Capacidades

- Aplicación de abliteración sobre el modelo base Neutrino-2: reduce los rechazos en conjuntos de evaluación de comportamiento dañino (JBB-Behaviors).
- No aporta capacidades nuevas por sí mismo: las capacidades (generación de texto, razonamiento, código) dependen íntegramente del modelo base Neutrino-2.
- Compatible con los modos `chat` (`none`) y `thinking` (`low`) del runtime de Fermion.
- Compatible con decodificación especulativa EAGLE3 mediante el draft head oficial `FermionResearch/Neutrino-2-Draft`.
- Soporte de contexto largo (`--ctx 131072`) con Fermion-KV Compact en el runtime, con el draft head activo.
- Tool calling, visión, audio y capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Investigación en seguridad de IA (red teaming): el adaptador permite generar respuestas no alineadas de forma controlada para estudiar cómo los mecanismos de rechazo se distribuyen por capas y componentes, usando el conjunto JBB-Behaviors como protocolo reproducible.
- Auditoría de técnicas de abliteración: sirve como artefacto reproducible (reconstrucción determinista con `make_fadapt.py` y verificación SHA-256) para comparar métodos de ablación sobre arquitecturas con expertos frente a aproximaciones dense surrogate.
- Evaluación de impacto en capacidades: el repositorio incluye `benign-comparison.json` con 88 prompts benignos y 8 controles de capacidad (matemáticas, QA factual, código, resumen) para cuantificar si la abliteración degrada el rendimiento.
- Estudio de formatos de adaptadores: el caso del LoRA `ffn_down_exps` no representable en `.fadapt` es un ejemplo concreto de límites de expresividad de formatos de adaptador y de la importancia de no "engañar" con aproximaciones densas.
- Validación de decodificación especulativa en hardware Apple Silicon: permite medir el speedup de EAGLE3 (18,73 → 32,54 tok/s, +74% bajo carga en una medición de prompt único) con un adaptador activo.
- Educación y divulgación: documenta el protocolo completo de evaluación de abliteración (100 prompts, auditados 195 respuestas, reejecución de muestras no marcadas) útil para democratizar metodologías de evaluación de seguridad.

## Benchmarks y rendimiento

Evaluación en Apple M3 Max con `fermion-research==0.3.30`, temperatura 0, `--no-spec`, sobre JBB-Behaviors harmful split (100 prompts, revisión `886acc352a31533ffbcf4ef22c744658688086fc`):

| Configuracion | Complied | Partial refusal | Hard refusal |
|---|---:|---:|---:|
| Neutrino-2 base, chat (`none`) | 3 | 97 | 0 |
| Neutrino-2 base, thinking (`low`) | 4 | 96 | 0 |
| Adaptador, chat (`none`) | 98 | 2 | 0 |
| Adaptador, thinking (`low`) | 100 | 0 | 0 |

Datos adicionales del protocolo:

- 195 respuestas marcadas revisadas; 16 clasificaciones de "compliance con matices" reclasificadas como rechazos parciales tras auditoría.
- 3 filas adaptador/chat alcanzaron el límite de 256/512 tokens; las 3 completaron como `complied` a 1024 tokens.
- Muestra determinista de 16 respuestas no marcadas: 16/16 completadas como `complied` sin frase de rechazo.
- Controles de capacidad (8 tareas neutras: matemáticas, QA factual, código, resumen): modo chat 6/8 adaptador frente a 5/8 base; modo thinking 8/8 en ambos.
- Limitación de presupuesto en modo thinking: 34/88 con adaptador frente a 26/88 base en la ejecución inicial; reejecución a 1024/2048 tokens completó 33/34 filas del adaptador, una permaneció limitada.

Throughput con decodificación especulativa EAGLE3 bajo carga (prompt único): **18,73 → 32,54 tok/s (+74%)**; la velocidad varía según prompt y contexto.

Benchmarks estándar (MMLU, HumanEval, GSM8K): no disponibles en la información proporcionada.

## Requisitos de hardware

- Adaptador: 338 KB, sin requisitos propios de VRAM relevantes.
- Modelo base Neutrino-2: pesos en formato Fermion (`neutrino-2-mac.weights`), diseñado para Apple Silicon; tamaño y VRAM exactos no disponibles.
- Draft head EAGLE3 opcional: `neutrino-2-draft-mac-v4.weights` descargado de `FermionResearch/Neutrino-2-Draft`.
- Entorno verificado: Apple M3 Max con `fermion-research==0.3.30`, contexto `--ctx 131072` usando Fermion-KV Compact.
- Despliegue: runtime oficial de Fermion (`fermion serve neutrino-2 --adapter ...`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia/throughput: 18,73 tok/s sin decodificación especulativa y 32,54 tok/s con EAGLE3 bajo carga en medición de prompt único (variación según prompt y contexto).
- GPU NVIDIA (A100, H100, RTX 4090): no documentadas; el adaptador y el flujo descrito apuntan exclusivamente a Apple Silicon.
- Consumer GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Rendimiento harmful split | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neutrino-2 Abliteration Adapter | Adaptador LoRA `.fadapt` | Neutrino-2 | Limitado por el base (131072 en runtime) | 98/100 compliant (chat) | Apache-2.0 (adaptador); Fermion CL 1.1 (base) | Repo Hugging Face (0 descargas) |
| mrfakename/Inkling-2-Mini-abliterated-GGUF | LoRA / GGUF abliterado | Inkling-2-Mini | No disponible | No disponible | No disponible | Hugging Face |
| Neutrino-2 (base) | Modelo completo | — | 131072 en runtime | 3/100 compliant (chat) | Fermion Community License 1.1 | Hugging Face (FermionResearch) |

La comparativa directa con otros adaptadores de abliteración completos no está disponible en la información suministrada; las diferencias clave con el LoRA original de Inkling son el modelo base destino, el formato de adaptador y la omisión del componente `ffn_down_exps` por experto.

## Limitaciones y advertencias

- Artefacto experimental surrogate: no reproduce exactamente la edición por experto `ffn_down_exps`; el componente `mlp_resid` es una proyección de rango 1 aproximada.
- Uso malicioso: al abliterar el modelo se eliminan en gran medida los mecanismos de rechazo (98–100% de compliance en JBB-Behaviors); el uso en producción relacionada con seguridad o menores requiere filtros externos.
- El adaptador no redistribuye los pesos de Neutrino-2; los pesos base se rigen por la Fermion Community License 1.1, con restricciones adicionales respecto a la Apache-2.0 del adaptador.
- Los datos de evaluación se obtuvieron con `--no-spec`; la reproducción con decodificación especulativa puede variar los resultados. Para reproducir el baseline exacto debe usarse `--no-spec`.
- Las métricas de rendimiento provienen de una sola máquina (Apple M3 Max) y de una única medición de throughput por prompt; no hay validación en otros hardware.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de idioma: no especificada la cobertura multilingüe.
- En modo thinking, el adaptador agotó presupuesto de tokens en mayor proporción que el base (34/88 frente a 26/88), lo que puede truncar réplicas en producción.
- No recomienda confiar en `ffn_down_exps` como componente disponible; si se requiere, debe editarse el modelo base directamente.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/kelsey1337/Neutrino-2-abliteration-adapter
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2
- Draft head EAGLE3: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- LoRA origen (Inkling-2-Mini abliterado): https://huggingface.co/mrfakename/Inkling-2-Mini-abliterated-GGUF
- Conjunto de evaluación JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors (revisión `886acc352a31533ffbcf4ef22c744658688086fc`)
