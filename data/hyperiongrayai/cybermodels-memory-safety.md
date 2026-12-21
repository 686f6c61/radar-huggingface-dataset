# HyperionGrayAI/cybermodels-memory-safety

## Resumen

HyperionGrayAI/cybermodels-memory-safety (v0.3) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray para especializarlo en seguridad defensiva aplicada a la memoria en C, C++ y Rust. El adaptador cubre deteccion de vulnerabilidades, idiomas seguros, sanitizers y endurecimiento de compiladores, con un alcance estrictamente defensivo y de ingenieria de sistemas.

El entrenamiento se realizo con una tecnica denominada GPUless native averaged MeZO combinada con pTPU VNNI, con adaptacion rank-4 dispersa en `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El repositorio incluye el adaptador en safetensors, su configuracion, un indice offline SQLite FTS5 de referencias y los resultados de evaluacion held-out.

Es relevante porque aborda un nicho concreto (seguridad de memoria defensiva) mediante un adaptador ligero que puede aplicarse sobre un modelo de codigo existente, con evaluacion reproducible y trazabilidad de procedencia (release.json). El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; adaptacion rank-4 dispersa en `lm_head` |
| Parametros totales | no disponible (adaptador LoRA; los parametros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; indice SQLite FTS5 (references.sqlite) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 aplicado de forma dispersa sobre la capa `lm_head` del modelo base Qwen/Qwen3-Coder-Next. La libreria declarada es peft y el pipeline es text-generation. El entrenamiento se realizo con GPUless native averaged MeZO (zeroth-order optimization sin GPU) junto con pTPU VNNI, segun la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La model card destaca que no existe fuga de pasajes entre los splits de entrenamiento y held-out, y que el repositorio incluye un indice offline SQLite FTS5 de referencias (references.sqlite) para recuperacion en modo RAG, ademas de un archivo release.json con procedencia. El alcance tematico es estrictamente defensivo: C, C++ y Rust, deteccion de vulnerabilidades, idiomas seguros, sanitizers y endurecimiento de compiladores.

## Capacidades

- Generacion de texto orientada a conocimiento tecnico de seguridad defensiva.
- Deteccion de vulnerabilidades de seguridad de memoria en C, C++ y Rust.
- Recomendacion de idiomas seguros y patrones de programacion defensiva.
- Conocimiento sobre sanitizers (por ejemplo, AddressSanitizer, MemorySanitizer) y endurecimiento de compiladores.
- Soporte de recuperacion aumentada mediante indice FTS5 offline (modo test-rag evaluado).
- Capacidad de adaptacion ligera sobre el modelo base Qwen/Qwen3-Coder-Next mediante PEFT/LoRA.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Revision automatizada de codigo C/C++/Rust en pipelines de CI: el adaptador puede señalar patrones de riesgo de memoria (desbordamientos, use-after-free, dobles liberaciones) y proponer alternativas seguras antes del merge.
- Asistente de desarrollo para sistemas embebidos: ayuda a elegir idioms seguros en Rust o C++ moderno y a configurar flags de endurecimiento del compilador.
- Generacion de guias internas de seguridad: el modelo puede redactar documentacion defensiva sobre sanitizers y estrategias de mitigacion, apoyandose en el indice FTS5 de referencias.
- Formacion de desarrolladores: responde preguntas tecnicas sobre seguridad de memoria con recuperacion de referencias (modo RAG), util en entornos de onboarding.
- Triage de hallazgos de analisis estatico: el modelo puede contextualizar alertas de herramientas como ASan o UBSan y sugerir correcciones.
- Base para especializaciones adicionales: al ser un adaptador LoRA ligero sobre Qwen3-Coder-Next, puede combinarse o extenderse con otros adaptadores del catalogo cybermodels-team.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son la evaluacion held-out sin fuga de pasajes:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (test-closed) | 251 | 48.21% | 50.60% | 3.716 | 3.565 |
| With FTS5 retrieval (test-rag) | 647 | 74.96% | 76.35% | 1.785 | 1.719 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un adaptador LoRA sobre Qwen3-Coder-Next, los requisitos reales dependen del modelo base, cuyos parametros y cuantizaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; no se especifican frameworks de servido (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Nota: el entrenamiento se realizo sin GPU (GPUless MeZO + pTPU VNNI), pero la inferencia requiere cargar el modelo base.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador pertenece a la familia cybermodels de Hyperion Gray (v0.3), con otros adaptadores del mismo catalogo (cybermodels-team, cybermodels-v0.3) que no se detallan aqui.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-memory-safety | no disponible (LoRA sobre Qwen3-Coder-Next) | no disponible | Top-1 50.60% (closed) / 76.35% (RAG) | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el alcance es estrictamente defensivo y en ingles, lo que puede limitar su utilidad fuera de ese dominio.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir referencias o recomendaciones incorrectas; se recomienda validar con el indice FTS5 y revision humana.
- Limitaciones de idioma: solo ingles declarado; no se garantiza rendimiento en castellano.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero sujeta a los terminos del modelo base Qwen/Qwen3-Coder-Next, que deben verificarse por separado.
- Caveat de produccion: el adaptador requiere el modelo base; no es un modelo autonomo. Los resultados de evaluacion son limitados (251 y 647 tokens) y no sustituyen una evaluacion en el dominio de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-memory-safety
- Dataset cybermodels-team: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset cybermodels-v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
