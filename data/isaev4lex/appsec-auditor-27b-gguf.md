# isaev4lex/AppSec-Auditor-27B-GGUF

## Resumen
AppSec-Auditor-27B es un modelo de pesos abiertos (Apache-2.0) especializado en auditoría defensiva de seguridad de código, desarrollado por el usuario isaev4lex como fine-tuning de Qwen/Qwen3.8-27B. Resuelve una tarea concreta de ingeniería de seguridad: analizar repositorios locales y diffs de Git para identificar debilidades CWE con trazabilidad de flujo de datos y grafo de llamadas, verificar límites de autorización y bloqueos, y proponer parches unificados listos para `git apply`, además de sintetizar reglas Semgrep.

El modelo parte de un backbone de 27,8B parámetros con 64 capas (48 de atención lineal y 16 de atención completa) y una ventana máxima declarada de 262k posiciones, lo que permite revisar ficheros y contextos de repositorio extensos sin trocear. La variante publicada en este repositorio es la cuantizada en GGUF con calibración imatrix específica del dominio, pensada para ejecutarse en hardware de 24 GB (Apple Silicon o RTX 3090/4090).

Es relevante ahora porque el autor publica simultáneamente el pipeline de evaluación (benchmarks E1-E6) y los criterios de entrenamiento (destilación de trazas con profesores de pesos abiertos, SFT con rsLoRA y alineamiento ORPO sobre recompensas verificables), lo que facilita reproducibilidad y auditoría del propio modelo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, por lo que los artefactos de pesos no parecen estar subidos todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido: 64 capas (48 de atención lineal + 16 de atención completa), base Qwen/Qwen3.8-27B; torre de visión congelada durante el fine-tuning |
| Parametros totales | 27,8B (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 posiciones máximas declaradas; ejemplos de despliegue con `--ctx-size 32768` |
| Tipos de cuantizacion | GGUF: UD-IQ4_XS, UD-Q4_K_XL, Q5_K_M, Q8_0 (calibración imatrix en dominio); MLX 4-bit en repositorio separado; BF16 de referencia |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repositorio), safetensors (variante BF16 fusionada), adaptador LoRA, MLX 4-bit |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen/Qwen3.8-27B, un transformer de 64 capas que alterna 48 capas de atención lineal con 16 capas de atención completa y admite hasta 262k posiciones. El fine-tuning se aplica únicamente sobre las proyecciones del decoder de texto mediante LoRA con la torre de visión congelada, por lo que las capacidades multimodales del modelo base no se han entrenado en esta especialización.

El entrenamiento se documenta en tres etapas. La etapa S3 de destilación de trazas utiliza exclusivamente profesores de pesos abiertos con licencia Apache-2.0 (`Qwen/Qwen3.8-27B` y `google/gemma-4-31B-it`), filtrados mediante recompensas verificables deterministas del módulo `pipeline/rewards`, sin salidas de APIs cerradas. La etapa S4 es un SFT con rsLoRA en BF16 (`r=64, alpha=64`), secuencias de 16k a 32k tokens y parada temprana con validación disjunta por familia de repositorio. La etapa S5 aplica alineamiento de preferencias ORPO sobre pares de margen de recompensa compuesta verificable, que incluye compuerta de formato, una penalización dominante de `-2.0` por falsos positivos en código seguro o corregido, F1 de localización, recall de clases de equivalencia, tasa de acierto de trazas, verificación de parches en sandbox, higiene de código y política de herramientas.

## Capacidades
- Análisis de causa raíz de vulnerabilidades CWE con trazas de flujo de datos y de grafo de llamadas.
- Verificación de límites de autorización (por ejemplo IDOR/RLS) y de bloqueos y condiciones de carrera multihilo.
- Barrido de clases de equivalencia: localiza escritores, lectores, bloqueos y workers hermanos que repiten el mismo patrón vulnerable.
- Generación de parches en formato diff unificado listo para `git apply`, acompañados de tests de regresión negativa para fronteras.
- Síntesis de reglas Semgrep en YAML con supresión de ruido.
- Supresión de falsos positivos como resultado de primera clase: el modelo emite `verdict: "no_issues"` sin hallazgos ni diff cuando el código es seguro.
- Revisión de repositorios locales, `git diff` y pull requests.
- Integración mediante la CLI `appsec-auditor` y servidores de inferencia locales (Ollama, llama.cpp, LM Studio, MLX, vLLM).
- Soporte multilingüe limitado al inglés; no se declaran otras lenguas.
- No está diseñado para pruebas de seguridad ofensivas.

## Casos de uso
- Revisión de pull requests en CI: el modelo analiza el diff y devuelve hallazgos CWE con traza y parche aplicable, de modo que el pipeline puede abrir comentarios o bloquear la fusión según la severidad.
- Auditoría de repositorios locales completos: la ventana de 262k posiciones permite cargar múltiples ficheros relacionados y seguir el flujo de datos entre controladores, servicios y capas de persistencia sin perder contexto.
- Detección de IDOR y fallos de autorización en APIs: el modelo verifica que cada endpoint compruebe propiedad del recurso y que las políticas RLS cubran las consultas, y genera tests de regresión negativa.
- Análisis de condiciones de carrera y bloqueos: el barrido de clases de equivalencia localiza escritores y readers hermanos con el mismo patrón defectuoso y propone correcciones consistentes en todos ellos.
- Síntesis de reglas Semgrep personalizadas: a partir de un hallazgo confirmado, el modelo redacta una regla YAML utilizable para prevenir futuras regresiones del mismo patrón.
- Reducción de falsos positivos en triaje SAST: el comportamiento `verdict: "no_issues"` permite descartar código seguro sin diff, reduciendo ruido en pipelines con Semgrep OSS.
- Revisión de infraestructura y CI/CD: la suite E3 del autor evalúa esta capacidad; en producción serviría para revisar manifiestos de despliegue y flujos de trabajo con permisos excesivos.
- Auditoría de seguridad local sin envío de código a terceros: con GGUF en un Mac de 24 GB o una RTX 4090, el análisis de código propietario permanece en la máquina.

## Benchmarks y rendimiento
Las tablas de resultados de la model card están marcadas con `TBD` en todas las celdas y los valores deben generarse de forma determinista con `python -m release.render_card` a partir de `release_table.json` y de los JSON de `eval/`. Por tanto, no se han publicado resultados numéricos en la información disponible.

| Suite | Sistemas comparados | Estado de los datos |
|---|---|---|
| E1 Paired-CVE (time-split post-2026-08-05) | Qwen3.8-27B base, Gemma-4-31B-it, Semgrep OSS, BF16, UD-IQ4_XS, UD-Q4_K_XL | Todos los valores `TBD` |
| E2 multi-fichero (race/IDOR/RLS) | Mismos sistemas | Todos los valores `TBD` |
| E3 infraestructura/CI-CD | Mismos sistemas | Todos los valores `TBD` |
| E4 benchmarks públicos | Mismos sistemas | Todos los valores `TBD` |
| E5 caso de estudio hold-out (46 hallazgos) | Mismos sistemas | Todos los valores `TBD` |
| E6 política self-agent | Mismos sistemas (Semgrep N/A) | Todos los valores `TBD` |
| Ablación SFT vs SFT+GRPO | E1/E2 (false alarm rate, paired accuracy, loc_f1, equivalence_recall) | Todos los valores `TBD` |

Nota de coherencia: la model card menciona en las etiquetas y en la sección de entrenamiento GRPO y ORPO indistintamente; la sección S5 describe ORPO y la tabla de ablación nombra GRPO. No hay datos numéricos que permitan verificar cuál se aplicó ni su efecto.

## Requisitos de hardware
- VRAM estimada: el autor indica que UD-IQ4_XS usa aproximadamente 2 GB de KV cache a 32k de contexto, por lo que el total debe caber en 24 GB; UD-Q4_K_XL está orientado a GPU de 24 GB; Q5_K_M y Q8_0 requieren 32 GB o más de memoria unificada o GPU de 48 GB o más.
- GPU recomendadas: H100 y A100 80 GB para BF16 (potencialmente multi-GPU); RTX 3090 o RTX 4090 para UD-Q4_K_XL; Apple Silicon de 24 GB o más para UD-IQ4_XS o MLX 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones de 4 bits del repositorio GGUF.
- Opciones de despliegue: Ollama (`ollama create` con `release/Modelfile`), llama.cpp (`llama-server`), LM Studio (`release/lmstudio-preset.json`), MLX con `mlx-lm`, vLLM (serving de LoRA) y Transformers.
- Configuración de ejemplo documentada: `llama-server -m AppSec-Auditor-27B-UD-IQ4_XS.gguf --port 8080 --ctx-size 32768 --reasoning-format none -np 2`, con la CLI ejecutando `appsec-auditor diff main...HEAD --backend llamacpp --capacity 2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Evaluación publicada |
|---|---|---|---|---|---|
| AppSec-Auditor-27B (GGUF) | 27,8B | 262k | Apache-2.0 | Auditoría AppSec defensiva | Tablas presentes con valores `TBD` |
| Qwen3.8-27B (base) | 27,8B | 262k | Apache-2.0 | LLM generalista | Comparado en E1-E6 (valores `TBD`) |
| Gemma-4-31B-it | 31B (según el nombre del modelo) | No disponible | No disponible | LLM generalista instruct | Comparado en E1-E6 (valores `TBD`) |
| Semgrep OSS | No aplica (analizador estático, no LLM) | No aplica | No disponible | SAST por reglas | Comparado en E1-E6 (valores `TBD`) |

Los benchmarks permiten inferir que la intención es evaluar el modelo frente a su base sin especializar, a un LLM instruct generalista de tamaño comparable y a un SAST clásico, pero no hay resultados numéricos para sostener afirmaciones de superioridad.

## Limitaciones y advertencias
- Rendimiento no verificado: todas las tablas de benchmarks están sin publicar (`TBD`); cualquier afirmación de mejora frente al base o frente a Semgrep carece por ahora de respaldo numérico.
- Estado del repositorio: 0 descargas, 0 likes y tamaño de 0,0 GB; los ficheros GGUF pueden no estar subidos, por lo que la ejecución inmediata no está garantizada.
- Idioma: la model card declara únicamente inglés; la calidad en castellano u otros idiomas no está evaluada y podría degradarse.
- Sesgos: no disponibles; no hay información sobre sesgos en la model card.
- Riesgo de alucinación: el modelo emite diffs y trazas de flujo de datos; conviene validar los parches dentro de un sandbox antes de aplicarlos en producción, tal como hace el propio pipeline de recompensas en el entrenamiento.
- Alcance restringido a seguridad defensiva; el uso ofensivo queda explícitamente fuera de alcance y puede no estar soportado.
- Licencia Apache-2.0 permisiva para uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen3.8-27B (también Apache-2.0 según la model card); verificar los términos finales del repo base.
- Torre de visión congelada: aunque el backbone es multimodal, el adaptador especializado no entrena la torre de visión, por lo que no debe asumirse rendimiento en tareas de imagen.
- Capacidad de LoRA: el serving con vLLM LoRA y el despliegue con `-np 2` implican gestión de concurrencia; el autor documenta el parámetro `--capacity 2`, por lo que el comportamiento con más concurrencia no está caracterizado.
- Mención ambigua GRPO frente a ORPO en la documentación de la etapa S5; no afecta al uso pero introduce incertidumbre sobre la receta exacta.

## Enlaces
- Repositorio GGUF: https://huggingface.co/isaev4lex/AppSec-Auditor-27B-GGUF
- Variante BF16 fusionada (citada en la model card): https://huggingface.co/isaev4lex/AppSec-Auditor-27B
- Adaptador LoRA (citado en la model card): https://huggingface.co/isaev4lex/AppSec-Auditor-27B-LoRA
- Variante MLX 4-bit (citada en la model card): https://huggingface.co/isaev4lex/AppSec-Auditor-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Caso de estudio público E5: https://github.com/isaev4lex/product-security-review-case-study
- Ruta de herramientas del autor no disponible como URL; la model card hace referencia a `appsec-auditor`, `release/Modelfile`, `release/lmstudio-preset.json`, `release/render_card`, `release_table.json` y `eval/` sin enlace público.
