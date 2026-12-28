# Bennerdo/rieko-grace-a7

## Resumen

`Bennerdo/rieko-grace-a7` es un adaptador LoRA (r=64, α=128) para `google/gemma-3-1b-pt`, desarrollado por Benard Otieno (Bennerdo) como tercera etapa de la familia RiekoLM, orientada al idioma dholuo (luo) de Kenia. El modelo parte de un proceso en tres fases: preentrenamiento continuado en QLoRA 4-bit sobre 338.912 filas dholuo/inglés, ajuste supervisado (SFT v2) en bfloat16 sobre 62.621 conversaciones y, finalmente, alineamiento gramatical mediante la metodología GRACE (Grammar-Rooted Adaptive Curriculum for Efficient Language Learning) con ORPO conjunto desacoplado.

El adaptador introduce 52.183.040 parámetros entrenables (4,96 % del total del modelo base) y se centra en mejorar la corrección morfosintáctica del dholuo sin degradar la fluidez conversacional ni las capacidades de traducción. Es relevante porque demuestra una estrategia reproducible de alineamiento gramatical para lenguas de bajos recursos: según la model card, es el primer modelo del estudio que supera las 4 guardas de retención posteriores (H4) y obtiene ganancias estadísticamente significativas en gramática evaluada por hablantes nativos (H7, p = 0,0347).

El modelo está pensado para conversación y traducción en dholuo, generación de formas morfosintácticas y juicios binarios de gramaticalidad (sí/no), todo ello con revisión humana obligatoria antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Gemma 3 1B base) con adaptador LoRA (r=64, α=128) vía PEFT |
| Parametros totales | Base Gemma 3 1B más 52.183.040 parámetros entrenables del adaptador (4,96 % del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (la model card no especifica cuantizaciones del adaptador; el CPT se entrenó en QLoRA 4-bit) |
| Idiomas soportados | Dholuo (luo), inglés (en) y suajili (sw) |
| Licencia | Gemma Terms of Use (heredada de `google/gemma-3-1b-pt`) |
| Formato de pesos | safetensors (adaptador PEFT; tamaño del repo 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y α 128 montado sobre `google/gemma-3-1b-pt`, un transformer causal decoder-only de 1.000 millones de parámetros. El entrenamiento se organiza en tres etapas progresivas: Stage 1, preentrenamiento continuado con QLoRA 4-bit sobre 338.912 filas decontaminadas de dholuo e inglés (aproximadamente 5,40 millones de palabras); Stage 2, SFT v2 en bfloat16 nativo sobre 62.621 conversaciones decontaminadas que cubren 65.463 turnos de asistente (traducción, seguimiento de instrucciones, chat multiturno y conocimiento cultural); y Stage 3 (este adaptador A7), ajuste con LoRA en bfloat16 nativo sobre 75.743 ítems: 62.621 de replay completo del conjunto M0 más 13.122 ítems GRACE v0_5, con una ratio de replay de 4,77:1.

La innovación técnica de esta etapa es el uso de pares mínimos morfosintácticos compilados (positivos y negativos controlados) de dholuo, combinados con ORPO conjunto desacoplado: peso de preferencia de 1,0 sobre los pares GRACE y 0,0 (SFT puro) sobre el replay M0. Además, se aplica aislamiento del prompt de sistema de chat en crudo, de modo que el `SYSTEM_PROMPT` de GRACE nunca se adjunta a los turnos de replay M0. La ejecución concreta se identifica como `A7-rieko-a7-orpo-full-replay-v0_5-lex-s42`.

## Capacidades

- Generación de texto conversacional en dholuo (modo chat por defecto, sin prompt de sistema GRACE), manteniendo la personalidad de la serie ("Nyinga en Rieko").
- Traducción bidireccional inglés-dholuo y suajili-dholuo.
- Generación explícita de formas morfosintácticas del dholuo en modo gramática (con `GRACE_SYSTEM`).
- Juicios binarios de gramaticalidad (sí/no) sobre construcciones dholuo en modo gramática.
- Preguntas y respuestas cortas con contexto multiturno.
- Conocimiento cultural del dholuo incluido en el SFT (lore cultural), con reservas sobre fiabilidad factual.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales en la información disponible.

## Casos de uso

- **Tutor de dholuo para estudiantes de secundaria en Kenia**: el modelo puede generar formas morfológicas correctas (plurales, posesivos, concordancias) y emitir juicios de gramaticalidad (sí/no) con el prompt GRACE activado, lo que permite construir ejercicios interactivos de refuerzo gramatical con revisión docente.
- **Traducción inglés-dholuo en administraciones locales**: para traducir notificaciones, formularios o comunicados de servicios públicos al dholuo, aprovechando la ventana de contexto del modelo base y la capacidad de traducción entrenada en el SFT; conviene validación por traductor nativo.
- **Preprocesamiento de corpus para NLP de bajos recursos**: usar el adaptador como filtro de corrección gramatical en pipelines de limpieza de textos dholuo (puntuación de pares mínimos, detección de formas erróneas) antes de alimentar modelos mayores.
- **Investigación en alineamiento preferencial para lenguas africanas**: reproducir el protocolo GRACE (curriculum gramatical y ORPO conjunto) sobre otros idiomas de bajos recursos, partiendo de este adaptador como artefacto de referencia para los experimentos H1-H7 y RQ1-RQ5.
- **Asistente conversacional en centros de atención de habla dholuo**: gestión de conversaciones multi-turno en dholuo (consultas sobre trámites, educación, salud no crítica), siempre con derivación a personal humano para decisiones sensibles.
- **Evaluación lingüística con baterías FLORES-200 y Belebele**: integración del adaptador como objeto de evaluación en pruebas comparativas de traducción y comprensión lectora multilingüe en dholuo, inglés y suajili.
- **Generación de material didáctico y cultural**: producción de textos breves sobre tradiciones, refranes y cuentos dholuo con revisión humana, aprovechando el entrenamiento cultural de la serie RiekoLM.

## Benchmarks y rendimiento

No se han publicado tablas detalladas de benchmarks en la información disponible. La model card sí reporta resultados del protocolo experimental GRACE:

| Métrica | Resultado |
|---|---|
| Retención en guardas H4 | 4/4 superadas |
| Ganancias gramaticales H7 | Estadísticamente significativas (p = 0,0347) |
| Generación exacta (gen EM) en reglas composicionales GRACE v0_5 | 0,85-1,00 en 12/14 reglas |
| Gen EM en raíces nominales irregulares no vistas (DHO-NUM-001, DHO-POSS-001) | 0,14-0,24 |

No se proporcionan cifras de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada; para un Gemma 3 1B en bfloat16 se requerirían aproximadamente 2 GB de pesos más memoria para KV-cache y activaciones, pero la model card no publica cifras.
- **GPU recomendadas**: no especificadas. El adaptador (0,2 GB) puede cargarse con el modelo base en GPU consumer (RTX 3060 12 GB o superior) o incluso en CPU con cuantización, pero no hay datos oficiales.
- **Requisito de inferencia destacado**: usar `attn_implementation="eager"` en la generación batcheada con el modelo base Gemma 3; con SDPA por defecto, el padding a la izquierda puede corromper los lotes con tokens no latinos.
- **Opciones de despliegue**: PEFT con transformers (única vía documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Bennerdo/rieko-grace-a7` | Base 1B más LoRA (52,2 M entrenables) | No disponible | luo, en, sw | Gemma Terms of Use | Hugging Face (repo público, 0 descargas a la fecha) |
| `Bennerdo/rieko` (Stage 2) | Base 1B más LoRA | No disponible | luo, en, sw | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-pt` | 1B | No disponible en esta ficha | Multilingüe (según el modelo base) | Gemma Terms of Use | Hugging Face |

No se dispone de información sobre otros modelos comparables de dholuo en la búsqueda proporcionada.

## Limitaciones y advertencias

- **Modelo de 1B**: razonamiento limitado y alucinaciones en preguntas de conocimiento abierto (ejemplo indicado en la model card: `q5_factual`).
- **Verificación nativa en un solo pase**: GrammarIR (50 reglas), léxico v0_3 (918 entradas), morfología nominal (108 paradigmas) y DhoGram v0.1 (389 pares) fueron verificados por un único hablante nativo; se recomienda una segunda revisión independiente antes de su publicación como oro.
- **Semilla única en Stage 3**: las delta reportadas de A7 frente a A0-eager corresponden a una sola semilla (42); las ablaciones de Fase 2 (E20-E24) cubren tres semillas (42, 43, 44).
- **Techo en raíces nominales irregulares**: peor rendimiento fuera de la distribución en plurales DHO-NUM-001 y posesivos ligados DHO-POSS-001 (gen EM 0,14-0,24).
- **Sesgo dialectal y de dominio**: favorece el dholuo de Nyanza (Kenia); el replay M0 incluye corpus bíblicos y OPUS; puede aparecer code-switching ocasional a inglés o suajili.
- **Aviso técnico crítico**: con SDPA por defecto en transformers, la generación Gemma 3 batcheada con padding a la izquierda puede corromper los lotes con tokens no latinos; cargar con `attn_implementation="eager"`.
- **Uso fuera de alcance**: decisiones médicas, legales, financieras o de alto riesgo; generar contenido engañoso o suplantador; tomar las salidas libres como referencia autorizada de gramática u ortografía sin revisión nativa.
- **Licencia**: Gemma Terms of Use heredada del modelo base, con las restricciones que ello implica para uso comercial.
- **Reproducción**: la model card se corta en la sección de inicio rápido, por lo que faltan ejemplos completos de carga del adaptador.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Bennerdo/rieko-grace-a7
- Repositorio RiekoLM (Stage 1 y 2): https://huggingface.co/Bennerdo/rieko
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Código, GrammarIR y resultados del paper GRACE: https://github.com/Msingi-AI/grace
