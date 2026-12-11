# chengqing198/Qwen3.5-paper-writing

## Resumen

Qwen3.5-paper-writing es un ajuste fino (post-entrenamiento) del modelo base Qwen/Qwen3.5-35B-A3B-Base, desarrollado por Chenchen Wang (chengqing198). Su objetivo es la escritura científica y académica de alta legibilidad con cadencia humana, evitando la degradación que el autor atribuye al SFT sintético convencional. El modelo se entrena directamente desde el checkpoint base preentrenado, sin SFT de instrucciones sintéticas propietarias, mediante dos técnicas que el autor denomina NS-HSFT (Period-Boundary Null-Space Human-Expository SFT) y MDV-GRPO (Multi-Domain Verifiable Capability & Discourse GRPO).

La arquitectura subyacente es un transformer híbrido MoE: 35B parámetros totales, 3B activos, 40 capas con GatedDeltaNet (atención lineal) combinada con un Sparse-MoE de 256 expertos. El repositorio incluye tres formatos de pesos: el modelo completo fusionado en BF16, un adaptador PEFT LoRA de rango 32 y un NS-LoRA modular con doble ranura (hum/cap).

Es relevante para investigadores y desarrolladores interesados en generación de texto académico que mantenga estructura discursiva humana, y como caso de estudio de entrenamiento directo desde base sin colapso de legibilidad. La model card reporta mejoras sobre el base en siete benchmarks mainstream, además de métricas propias de detección de texto generado por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (40 capas, GatedDeltaNet + Sparse-MoE de 256 expertos) |
| Parametros totales | 35.951.822.704 (~35B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; adaptadores en safetensors) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo completo BF16, LoRA PEFT r=32, NS-LoRA dual-slot) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3.5-35B-A3B-Base, un transformer híbrido de 40 capas que combina capas de atención lineal GatedDeltaNet con un Sparse-MoE de 256 expertos y 3B parámetros activos sobre 35B totales. Sobre esa base, el autor aplica NS-HSFT, un ajuste fino supervisado con proyección en el espacio nulo de subespacios de frontera de periodo, y posteriormente MDV-GRPO, un RL con recompensas verificables multi-dominio orientado a capacidad y discurso. Según la model card, el entrenamiento no emplea SFT de instrucciones sintéticas y busca preservar la cadencia expositiva humana del base.

El repositorio incluye tres formatos verificados matemáticamente: el modelo fusionado completo en BF16 para carga directa con transformers o vLLM; un adaptador PEFT estándar (r=32, lora_alpha=64) de 43,92 MiB; y un NS-LoRA de doble ranura (hum r=16 + cap r=16 proyectado ortogonalmente) de 43,94 MiB más un fichero de subespacios de periodo de 6,03 MiB. El autor reporta error relativo de redondeo BF16 inferior a 0,0046 en las 150 proyecciones lineales adaptadas (capas 16 a 39) y fuga en espacio nulo en float32 inferior a 5,6e-9. El adaptador NS-LoRA permite ajustar la escala de la ranura humana en menos de 0,05 s sin recargar el modelo.

## Capacidades

- Generación de texto académico y científico en inglés y chino, con estructura expositiva y cadencia humana según las métricas del autor.
- Razonamiento y respuesta a preguntas cuantitativas (el autor reporta 99,5% en un conjunto propio de 200 preguntas).
- Generación de código (mejora reportada en HumanEval) y matemáticas (GSM8K).
- Seguimiento estricto de instrucciones (mejora reportada en IFEval).
- Precisión numérica en textos largos multi-dominio (98,94% según la model card).
- Modalidad image-text-to-text declarada en los tags del repositorio (hereda la del base), aunque la model card no detalla uso de visión.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso.
- Control modular del estilo mediante la ranura humana del NS-LoRA (escala ajustable en tiempo de ejecución).

## Casos de uso

- Redacción de secciones de artículos científicos: el modelo genera párrafos expositivos con estructura de prosa humana, adecuado para borradores de introducción, método o discusión que luego revisa el autor.
- Reescritura de textos académicos para reducir la detección como generados por IA: las métricas de ProseShield y HoloCadence de la model card lo orientan a este escenario, siempre con revisión humana y respeto a las políticas editoriales.
- Resumen y expansión de literatura en inglés y chino: útil en revisiones bibliográficas bilingües donde se necesita mantener registro formal.
- Asistencia en documentación técnica con precisión numérica: la métrica de precisión cuantitativa del autor sugiere uso en informes con tablas y cifras que deben conservarse.
- Generación de respuestas a preguntas cuantitativas en dominios científicos: el conjunto 200-QA del autor apunta a este uso como evaluación interna.
- Investigación sobre entrenamiento desde base sin colapso de legibilidad: el repositorio y el código asociado sirven como referencia reproducible de NS-HSFT y MDV-GRPO.
- Ajuste de estilo en producción mediante NS-LoRA: la ranura humana ajustable en menos de 0,05 s permite alternar registro expositivo y de capacidad sin recargar pesos.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (no verificados de forma independiente):

| Benchmark | Base | Qwen3.5-paper-writing | Delta |
|---|---|---|---|
| Macro media 7 benchmarks | 76,19% | 77,01% | +0,82 pp |
| IFEval | no disponible | no disponible | +13,00 pp (p=0,0007) |
| HumanEval | no disponible | no disponible | +1,83 pp |
| GSM8K | no disponible | no disponible | +0,80 pp |
| 200-QA cuantitativo | 51,5% | 99,5% | +48,0 pp |
| Quad-Domain precisión numérica | no disponible | 98,94% | no disponible |
| WMBE (legibilidad) | 0,7558 | 0,7654 | +0,0096 |
| HoloCadence-1D v3.0 (prob. IA) | 0,9126 (SFT sintético) | 0,0147 | — |
| ProseShield v2.2 (detección) | no disponible | 0,00% | — |

El autor reporta además una velocidad de inferencia 1,89 veces superior a la del base, sin especificar el hardware ni el método de medición.

## Requisitos de hardware

- VRAM estimada: el modelo completo en BF16 requiere aproximadamente 72 GB de pesos, por lo que necesita al menos 80 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para el modelo fusionado. Los adaptadores LoRA (unos 44 MiB) pueden aplicarse sobre el base en el mismo hardware que este.
- GPU de consumo: no cabe en GPU de consumo en BF16; no se documentan cuantizaciones GGUF ni versiones de menor precisión.
- Despliegue: transformers (AutoModelForCausalLM), vLLM y SGLang según la model card; PEFT para los adaptadores; el NS-LoRA incluye un script de runtime propio (ns_lora_runtime.py).
- Latencia y throughput: no disponibles; solo se indica la mejora relativa de 1,89 veces frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-paper-writing | 35B totales / 3B activos | no disponible | Apache 2.0 | Ajuste desde base para escritura científica |
| Qwen/Qwen3.5-35B-A3B-Base | 35B totales / 3B activos | no disponible | no disponible | Base del anterior; sin post-entrenamiento específico |
| chengqing198/Qwen4-paper-writing | no disponible | no disponible | no disponible | Modelo complementario del mismo autor |

No se dispone de datos de benchmarks independientes para establecer comparaciones fiables con otras alternativas de escritura académica.

## Limitaciones y advertencias

- Las métricas de la model card (WMBE, ProseShield, HoloCadence, 200-QA, Quad-Domain) proceden del autor y no se han verificado de forma independiente.
- Riesgo de alucinación: como todo modelo generativo, puede inventar referencias, cifras o afirmaciones; requiere verificación humana en contextos académicos.
- Idiomas limitados a inglés y chino; no se documenta rendimiento en castellano.
- Longitud de contexto no especificada en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Uso comercial permitido por Apache 2.0, pero el uso para eludir detectores de texto generado puede contravenir políticas editoriales o académicas; la responsabilidad recae en el usuario.
- El modelo está orientado a un dominio estrecho (escritura científica); su comportamiento fuera de ese registro no está evaluado.
- Las cifras de mejora sobre el base son modestas en varios benchmarks (menos de 2 pp), salvo en el conjunto propio 200-QA.

## Enlaces

- Hugging Face: https://huggingface.co/chengqing198/Qwen3.5-paper-writing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Repositorio GitHub: https://github.com/chengqing198-lang/Qwen3.5-paper-writing
- Modelo complementario: https://huggingface.co/chengqing198/Qwen4-paper-writing
