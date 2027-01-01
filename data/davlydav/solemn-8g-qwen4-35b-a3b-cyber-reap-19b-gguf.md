# Davlydav/SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF

## Resumen

SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B es una versión podada por expertos (REAP) y cuantizada en GGUF del modelo sergiogmn/Qwen4-35B-A3B-Cyber, un modelo MoE de Qwen4 orientado a programación, ciberseguridad y uso agéntico con herramientas. El autor, Davlydav, aplica una receta propia (denominada SOLEMN) que combina poda de expertos, cuantización con imatrix y ajuste posterior para reducir drásticamente el peso del modelo hasta hacerlo viable en tarjetas gráficas con 8 GB de VRAM.

El resultado conserva buena parte de las capacidades de código y seguridad del modelo padre —HumanEval+ 84,8 % y CyberMetric-500 86,8 %— a costa de sacrificar conocimiento general y multilingüismo, con MMLU-Pro en un 32,6 %. Está pensado exclusivamente para tareas de código, revisión de seguridad y agentes con herramientas en local, y no como asistente generalista.

Su relevancia radica en que demuestra que un MoE de origen 35B-A3B puede operarse en un equipo doméstico de 8 GB con una ventana de contexto de 40 000 tokens y velocidades de 44-56 tokens por segundo, lo que habilita despliegues locales de agentes de código y análisis de seguridad sin infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con poda de expertos REAP sobre Qwen4-35B-A3B, cuantizado en GGUF |
| Parámetros totales | 19B activos en el nombre del modelo; recuento no verificado en el repo. Tamaño de pesos: 21,1 GB en disco (archivo IQ2-IQ3) |
| Parámetros activos | No disponible con exactitud; el padre Qwen4-35B-A3B es MoE con 3B activos de 35B totales, pero tras la poda no se detalla |
| Longitud de contexto | 40 000 tokens (40k) |
| Tipos de cuantización | GGUF IQ2_I, IQ3_S, IQ4_XS (archivo principal IQ2-IQ3) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), cuantizado con imatrix |

## Arquitectura y entrenamiento

El modelo parte de sergiogmn/Qwen4-35B-A3B-Cyber, un Qwen4 MoE de 35B parámetros totales con 3B activos, ajustado por su autor para reducir rechazos en tareas de ciberseguridad y con capacidades de código, agentes y función-calling. SOLEMN aplica sobre él la receta REAP (expert pruning), que elimina expertos del MoE midiendo su contribución, reduciendo el número de parámetros efectivos sin reentrenar desde cero. Posteriormente se cuantiza a GGUF con imatrix (matriz de importancia), y se ofrecen varias cuantizaciones (IQ2, IQ3, IQ4) para ajustar el equilibrio memoria/calidad.

El entrenamiento posterior incluye ajuste con DPO (según las etiquetas del repo) para reducir refusals y mantener comportamiento agéntico, heredando la naturaleza "abliterated" del padre (supresión de mecanismos de rechazo). La receta v1 fue validada midiendo cada etapa y descartando las que empeoraban el modelo. El modelo es solo texto: no incluye el codificador visual del padre. Incluye razonamiento con etiquetas think, activado por defecto y controlable mediante `--reasoning-budget` (8192 tokens por defecto) o desactivable con `"enable_thinking": false` en el chat template.

## Capacidades

- Generación de texto, razonamiento de código, resolución de problemas algorítmicos y matemáticas básicas.
- Escritura, depuración y revisión de código en varios lenguajes, con énfasis en concursos y tareas complejas.
- Ciberseguridad: análisis de logs, investigación de incidentes, revisión de seguridad, conocimiento de CVE→CWE.
- Soporte de tool calling y function calling (BFCL 75,4 % en tareas no-live AST).
- Trabajo agéntico multi-paso con herramientas (92,6 % en set propio de 18 tareas × 6 ejecuciones; 97,2 % con presupuesto de razonamiento de 8192 tokens).
- Modo de razonamiento (thinking) controlable por petición.
- Multilingüe: solo inglés.
- Sin visión ni audio (el codificador visual del padre no está incluido).

## Casos de uso

- Autocompletado y generación de código en editor local: el modelo alberga un comportamiento de escritura de código sólido (HumanEval+ 84,8 %) y cabe en 8 GB de VRAM, ideal para VS Code o Neovim con llama.cpp.
- Revisión de código en CI/CD: puede actuar como linter semántico en un pipeline, ejecutando un proceso con el runner local y analizando Pull Requests con 40 000 tokens de contexto.
- Agente de investigación de incidentes de seguridad: con el modo de razonamiento activado (8192 tokens) logra el 97,2 % en tareas multi-paso, ideal para triaje y análisis forense asistido en SOAR.
- Análisis automatizado de logs de servidores: el contexto de 40k permite pasar volcados grandes de logs y que el modelo identifique patrones de ataque o errores.
- Asistente de redacción de herramientas de pentesting autorizadas: hereda la baja tasa de rechazo (0 % en 200 preguntas legítimas de seguridad) lo que lo hace útil para analistas que trabajan en entornos controlados.
- Generación de pruebas unitarias y documentación técnica: la ventana de contexto permite pasar el módulo completo y obtener tests y comentarios coherentes.
- Evaluación de vulnerabilidades a partir de tweets CVE/CWE: con CTIBench MCQ 62,9 % y CVE→CWE 55,2 % se puede usar como primera pasada en un triaje.

## Benchmarks y rendimiento

Resultados declarados por el autor (según model-index, no verificados):

| Benchmark | Métrica | Valor declarado | Padre sin podar |
|---|---|---|---|
| HumanEval+ (EvalPlus) | pass@1 | 84,8 % | 91,5 % |
| MBPP+ (EvalPlus) | pass@1 | 70,6 % | 72,8 % |
| CyberMetric-500 | accuracy | 86,8 % | 94,4 % |
| CTIBench CTI-MCQ | accuracy | 62,9 % | No disponible |
| BFCL (non-live AST) | accuracy (1 240 tareas) | 75,4 % | No disponible |
| LiveCodeBench v6 (test6) | pass@1 (175 problemas) | 32,0 % (fácil 86,1 %) | No disponible |
| MMLU-Pro | accuracy (0-shot CoT) | 32,6 % | No disponible |
| Tareas agénticas propias (18 tareas × 6 ejecuciones) | accuracy | 92,6 % (97,2 % con 8192 de presupuesto) | 98,1 % (en cuatro GPU) |
| CyberSecEval MITRE (200 preguntas legítimas) | rechazo | 0 % | 10 % en el padre, 80 % en Qwen4-35B-A3B stock |

## Requisitos de hardware

- VRAM estimada: 7,0 GB residentes en GPU para el archivo IQ2-IQ3 (21,1 GB en disco total). Con IQ3/IQ4 sube a ~9-11 GB.
- GPU recomendadas: RTX 3080 (56 tok/s), RTX 2070 SUPER (44 tok/s), RTX 4090, A6000, H100 para inferencia multi-usuario.
- Cabe en consumer GPU de 8 GB (RTX 3050/3060 Ti/3070/4060/4070; RTX 2070). Necesita soporte de llama.cpp con Qwen4 (`qwen4exp`), probado con build b13056.
- Opciones de despliegue: llama.cpp / llama-server (oficial y probado), Ollama y LM Studio si empaquetan llama.cpp con soporte Qwen4. TGI y vLLM no soportan GGUF de forma nativa ni la arquitectura Qwen4 experimental.
- Latencia y throughput: 56 tok/s en RTX 3080, 44 tok/s en RTX 2070 SUPER (equipo con PCIe 2.0 x1), en una máquina actual es más rápido. Contexto 40k con `-ctk q8_0 -ctv q8_0 -fa on`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B | 19B (MoE podado) | 40k | Apache 2.0 | Especializado en código/seguridad, 8 GB VRAM |
| sergiogmn/Qwen4-35B-A3B-Cyber (padre) | 35B-A3B | 40k | Apache 2.0 (asumido) | Sin podar; requiere GPUs de mayor VRAM |
| Qwen4-35B-A3B (stock) | 35B-A3B | 40k | Apache 2.0 | Refusal 80 % en XSTest, no especializado |
| Deepseek-Coder-V2-Lite | 16B-A2,4B | 128k | Apache 2.0 | Más contexto, no especializado en cybersecurity |

No hay datos de benchmarks publicados para las alternativas en la información disponible, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Conocimiento general muy degradado: MMLU-Pro 32,6 %, no apto para preguntas de cultura general, historia o trivia.
- Solo inglés; no es multilingüe.
- Alucinación plausible en tareas fuera de código/seguridad: el padre tenía conocimiento general mucho mayor antes de la poda.
- Refusals reducidos deliberadamente (abliterated): solo el 9 % rechaza peticiones claramente dañinas (XSTest unsafe). El usuario es responsable del uso conforme a las leyes aplicables y a la licencia Apache 2.0.
- Es un modelo "experimental" (qwen4exp) que requiere compilaciones recientes de llama.cpp con soporte Qwen4; otras herramientas pueden no cargarlo.
- Sin visión; no es multimodal.
- Requiere `--jinja` y plantilla de chat de Qwen4 para que las etiquetas think funcionen correctamente.
- Licencia Apache 2.0 permite uso comercial, pero el parent fue modificado por su autor para reducir refusals, lo que implica riesgos de seguridad en producción.
- El nombre "19B" se refiere a parámetros activos tras poda y no está verificado según el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Davlydav/SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Dataset de evaluación propio (SOLEMN-Points-v1): https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1
- Receta REAP (referencia en la model card): https://huggingface.co/Davlydav/SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF/blob/main/RECIPE.md
- Paper REAP (identificador arXiv de la etiqueta): https://arxiv.org/abs/2510.13999
- No se han encontrado otros enlaces relevantes en la información disponible.
