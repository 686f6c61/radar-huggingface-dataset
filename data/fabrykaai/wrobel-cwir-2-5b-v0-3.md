# FabrykaAI/Wrobel-Cwir-2.5B-v0.3

## Resumen

Wrobel-Cwir-2.5B-v0.3 es un modelo de lenguaje de 2,46 mil millones de parámetros desarrollado por Fabryka AI y SlayerLab (Arkadiusz Słota). Se trata de una expansión en profundidad (de 24 a 36 capas) del checkpoint SlayerLab/Wrobel-Cwir-1.7B-v0.2, orientada a funcionar como agente autónomo de ingeniería de software dentro de arneses de herramientas multi-turno (Oh-My-Pi / OMP y runtimes compatibles con tool calling de OpenAI). Su propuesta diferencial es el polaco como idioma principal, con inglés como secundario, y una evaluación centrada en decisiones multi-step de uso de herramientas en lugar de chat de un solo turno.

La arquitectura es `Lfm3ForCausalLM` con 36 capas híbridas de convolución de corto alcance (`ShortConv`) y atención con consultas agrupadas (GQA), con RoPE a 128.000 y embeddings de entrada/salida atados. Tras la expansión de profundidad (50,08M tokens de preentrenamiento continuado) y un SFT multi-turno con secuencia máxima de 32.768 tokens, el modelo se empaqueta en un pie cuantizado de entre 1,43 y 2,44 GiB (Q4_K_M / Q8_0), lo que permite despliegue local en GPU de consumo y CPU.

Es relevante ahora porque el autor publica una comparación controlada de cómputo equivalente contra un control plano de 24 capas, verificando que la receta de 36 capas no degrada la perplejidad (Δ = +0,0015 bpb, dentro del margen de equivalencia pre-registrado de ±0,0050 bpb), y libera el entrenamiento SFT con filtrado por ejecución de las respuestas del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM`: 36 capas, hidden size 2048, híbrido ShortConv (convolución de corto alcance con compuerta) + GQA, RoPE 128.000 |
| Parametros totales | 2.458.992.896 (2,46B), embeddings de entrada y salida atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (secuencia máxima de entrenamiento SFT); evaluación en contextos de 11K–32K |
| Tipos de cuantizacion | GGUF `Q4_K_M` y `Q8_0` (repositorio separado); pesos bf16 originales en safetensors |
| Idiomas soportados | Polaco (principal), inglés |
| Licencia | LFM Open License v1.0 (`license: other`, `lfm1.0`) |
| Formato de pesos | safetensors (bf16) y GGUF; `custom_code`, `transformers` |

## Arquitectura y entrenamiento

El modelo parte de la línea `LiquidAI/LFM3-1.7B-Base` → `SlayerLab/Wrobel-1.7B-Preview` → `SlayerLab/Wrobel-Cwir-1.7B-v0.2` y aplica una expansión en profundidad de 24 a 36 capas mediante duplicación de 12 capas interiores con disposición de bloques `A:0-17,A:6-23`, siguiendo la técnica de depth up-scaling de SOLAR (Kim et al., 2023) e inicialización por bloques de identidad de LLaMA Pro (Wu et al., 2024). La innovación técnica destacable es que, además de anular las proyecciones de salida en los 12 bloques insertados, el autor anula también `post_operator_norm` y `post_ffn_norm`, logrando identidad funcional exacta en el paso 0. En el ablation de etapa 1 (20,04M tokens empaquetados), la norma de gradiente del paso 1 baja de 4,4161 a 1,3659 y el bits-per-byte de validación baja de 0,7340 a 0,7197.

Antes del SFT se ejecutó un control de preentrenamiento continuado con cómputo equivalente (mismo FLOPs acumulados 6ND, margen de equivalencia pre-registrado de ±0,0050 bpb): el modelo de 36 capas (50,08M tokens empaquetados en contexto de 4096) frente a un control plano de 24 capas (1,73B) y 71,24M tokens sobre una mezcla bilingüe descontaminada (0/43.255 coincidencias n-gram en 13 conjuntos de evaluación; 65% web y PDFs educativos en polaco, 20% DynaWord en polaco, 15% web educativa en inglés). El SFT v0.3 compartió hiperparámetros para 1,73B y 2,46B: secuencia máxima 32.768, episodios aislados sin empaquetado entre episodios (para evitar contaminación de estado en `ShortConv`), pérdida enmascarada solo en los tramos de decisión del asistente y de llamadas a herramientas (0,31M tokens con pérdida sobre 3,30M totales por época), 2 épocas, 30 pasos de optimizador, batch global 16, learning rate pico 2e-5 con decaimiento coseno y warmup 0,10, en 1× NVIDIA H200 (141 GB). El conjunto de datos congelado (N = 266: 239 de entrenamiento y 27 de validación estratificada) se generó localmente con un profesor de pesos abiertos de 27,85B (`Muse-Glimmer-1.0-30B`, Apache-2.0) y se filtró por ejecución.

## Capacidades

- Generación de texto conversacional en polaco e inglés con contexto de hasta 32.768 tokens.
- Uso de herramientas y function calling estructurado dentro de arneses compatibles con OpenAI y con el arnés `oh-my-pi` (OMP v19.7.1), que define 12 herramientas: `read`, `bash`, `edit`, `ask`, `eval`, `glob`, `grep`, `task`, `wait`, `todo`, `web_search` y `write`.
- Bucle agéntico multi-step con hasta 12 esquemas de herramientas concurrentes en contextos de 11K–32K tokens.
- Emisión de parches unificados con bloques de contexto `@@` en la herramienta `edit`, más el campo obligatorio de intención `i`.
- Orquestación de subagentes: delegación mediante `task`, sincronización con `wait` y verificación local posterior.
- Preguntas de aclaración estructuradas mediante `ask` cuando la especificación está incompleta.
- Contención de herramientas durante diálogo plano en polaco (el modelo está entrenado para no invocar herramientas innecesariamente).
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Agente de programación local en máquina de desarrollador: el modelo puede resolver ciclos `read`/`grep`/`edit`/`bash` sobre un repositorio en un contexto de 32K tokens y un pie de 1,43–2,44 GiB en cuantización Q4_K_M/Q8_0, lo que permite ejecutarlo junto al IDE sin depender de APIs externas.
- Refactorización con parches aplicables automáticamente: su entrenamiento en emisión de parches unified-hunk con bloques `@@` en `edit` reduce el post-procesado necesario para aplicar cambios sobre ficheros reales.
- Orquestación de subagentes en tareas largas: delega subtareas con `task`, sincroniza con `wait` y verifica resultados localmente, lo que encaja en pipelines de desarrollo asistido con múltiples pasos.
- Atención a desarrolladores en polaco: el modelo gestiona conversaciones multi-turno con terminología técnica en polaco, su idioma principal, y puede pedir aclaraciones estructuradas mediante `ask` cuando el requisito no está cerrado.
- Automatización de tareas de exploración de código: `glob` y `grep` combinados con `read` permiten localizar símbolos y leer ficheros relevantes antes de proponer cambios, dentro de la ventana de 11K–32K tokens que el autor reporta como escenario de entrenamiento.
- Integración en runtimes compatibles con OpenAI: al exponer tool calling con esquemas JSON y etiquetas `endpoints_compatible`, puede conectarse a clientes que ya implementan el protocolo de function calling sin adaptadores específicos.
- Evaluación de agentes de código en entornos controlados: el arnés OMP v19.7.1 y las 12 herramientas definidas constituyen un banco reproducible para medir decisiones multi-step en polaco, útil para investigación sobre agentes locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta las siguientes métricas propias de su evaluación interna:

| Metrica | Wrobel-Cwir-1.7B-v0.2 (referencia) | Wrobel-Cwir-2.5B-v0.3 | Notas |
|---|---|---|---|
| Acierto en turnos de decisión OMP v19.7.1 (held-out) | 24,64% (17/69) | no disponible | La cifra 24,64% corresponde al checkpoint de 1.7B v0.2, no al 2.5B |
| `val_bpb` (`wiki_val`), 36L vs 24L a FLOPs equivalentes | 0,7167 (control 24L, 1,73B) | 0,7182 | Δ = +0,0015 bpb, dentro del margen de ±0,0050 bpb |
| `bpb/fw2-pl` | 0,9684 (control 24L) | 0,9756 | Polaco |
| `bpb/en` | 0,7475 (control 24L) | 0,7482 | Inglés |
| Tokens empaquetados de preentrenamiento continuado | 71.237.632 (control 24L) | 50.081.792 | Cómputo acumulado equivalente (ratio 0,999960 vs 1,000000) |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,43 GiB en GGUF `Q4_K_M` y 2,44 GiB en `Q8_0`, según el autor. En bf16 los pesos completos (2,46B) requieren en torno a 4,9 GB, más la caché KV.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento SFT se ejecutó en 1× NVIDIA H200 (141 GB), pero no se publican recomendaciones de inferencia.
- GPU de consumo: cabe holgadamente en cualquier GPU con 4 GB o más de VRAM en cuantización Q4_K_M, y en CPU, al operar sobre un pie de 1,43–2,44 GiB según las cifras del autor. No se especifican modelos concretos.
- Opciones de despliegue: `transformers` con `custom_code` (requiere `trust_remote_code`), GGUF para `llama.cpp` y runtimes derivados, y entornos compatibles con tool calling de OpenAI y con el arnés OMP. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.3 | 2,46B (36 capas, híbrido ShortConv + GQA) | 32.768 | Bordes en bpb casi idénticos al control 24L (Δ +0,0015 bpb); acierto OMP no publicado | LFM Open License v1.0 | Hugging Face, safetensors y GGUF (`SlayerLab/Wrobel-Cwir-2.5B-v0.3-GGUF`) |
| SlayerLab/Wrobel-Cwir-1.7B-v0.3 | 1,73B (24 capas) | 32.768 | Mismo dataset SFT que el 2.5B; 0,7167 bpb de control | LFM Open License v1.0 | Hugging Face |
| SlayerLab/Wrobel-Cwir-1.7B-v0.2 | 1,73B | no disponible | 24,64% (17/69) en turnos de decisión OMP v19.7.1 | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,7B (Lfm3ForCausalLM) | no disponible | Modelo base sin SFT agéntico | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo. El entrenamiento usa una mezcla 65% web y PDFs educativos en polaco, 20% DynaWord y 15% web educativa en inglés, por lo que la cobertura temática está sesgada hacia esos dominios y hacia temática educativa.
- Riesgo de alucinación: generación autoregresiva estándar; el autor no reporta tasas de alucinación ni mecanismos de mitigación más allá del filtrado por ejecución en el SFT.
- Idiomas: solo polaco e inglés; no hay evidencia de capacidad multilingüe fuera de ese par.
- Contexto: la ventana efectiva de entrenamiento es de 32.768 tokens y la evaluación agéntica se centra en 11K–32K; no hay datos para contextos más largos.
- Licencia: LFM Open License v1.0 con restricciones propias sobre uso comercial; el campo `license` del repositorio es `other` y conviene revisar el enlace a `LICENSE` antes de usos comerciales.
- `custom_code`: requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del repositorio en el entorno de carga.
- Los resultados de la comparación de FLOPs equivalentes muestran que el 2.5B no supera al control plano de 24 capas en perplejidad a ese presupuesto de tokens; la ventaja, si existe, debe buscarse en tareas agénticas, cuyas cifras para el 2.5B no están publicadas.
- El estado compartido de `ShortConv` hace sensible el empaquetado entre episodios; en producción hay que aislar las secuencias para no filtrar contexto entre conversaciones.
- Uso en producción: las cifras de descarga (258) y likes (0) indican adopción incipiente; el repositorio se creó el 24 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.3
- GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3-GGUF
- Hermano de 1.7B v0.3: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Licencia: `LICENSE` dentro del repositorio de Hugging Face (LFM Open License v1.0)
- Paper de SOLAR (depth up-scaling): Kim et al., 2023 (referenciado en la model card, sin enlace directo disponible)
- Paper de LLaMA Pro (identity block expansion): Wu et al., 2024 (referenciado en la model card, sin enlace directo disponible)
