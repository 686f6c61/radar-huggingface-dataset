# DollasAndSpence/LFM2.5-8B-A1B-Qwen3.8-Turbo-Brilliance-Power-X12-NEO-MAX-GGUF

## Resumen

LFM2.5-8B-A1B-Qwen3.8-Turbo-Brilliance-Power-X12-NEO-MAX-GGUF es una cuantización GGUF publicada por el usuario DollasAndSpence (con material de model card atribuido a DavidAU) sobre el modelo base LiquidAI/LFM2.5-8B-A1B. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) disperso con 32 expertos y 4 activos, lo que da lugar a aproximadamente 1B de parámetros activos sobre un total de unos 8,47B. Está orientado a despliegue en el edge y a generación de texto conversacional con soporte de tool calling y entrenamiento agéntico.

La variante añade el sistema denominado Turbo Brilliance, que introduce 12 modos de razonamiento conmutables en tiempo de ejecución mediante etiquetas en el prompt o la API, junto con un sistema de ayuda interactiva integrado en el propio modelo. El paquete se distribuye en formato GGUF con cuantizaciones "NEO Imatrix" y "Max Quants", y declara soporte para 16 idiomas, entre ellos el español.

Su relevancia actual radica en combinar una arquitectura MoE eficiente en cómputo (4 de 32 expertos activos) con ventanas de contexto declaradas de hasta 128k tokens y licencia Apache 2.0, lo que facilita su evaluación en entornos de producción con GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (32 expertos, 4 activos por defecto) |
| Parametros totales | 8.467.856.832 (~8,47B) |
| Parametros activos | ~1B (4 de 32 expertos) |
| Longitud de contexto | 128k / 131.000 tokens (mínimo sugerido 24k) |
| Tipos de cuantizacion | GGUF (NEO Imatrix, Max Quants, BF16) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 58,9 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts disperso con 32 expertos y 4 expertos activados por token por defecto, lo que reduce el cómputo efectivo a aproximadamente 1B de parámetros activos sobre 8,47B totales. La model card indica que el modelo está entrenado para uso general, con tool calling y entrenamiento agéntico. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La capa añadida por esta variante es el sistema Turbo Brilliance, que inyecta entre cientos y miles de tokens de instrucciones de enfoque antes de la fase de razonamiento, con 12 modos de razonamiento conmutables en caliente mediante etiquetas en el prompt o la API. La model card afirma que este mecanismo reduce el tiempo hasta el primer token útil y mejora la calidad en one-shot y two-shot. También se permite incrementar el número de expertos activos (6 u 8 en algunos modos) al cargar la cuantización en la aplicación de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno con contexto declarado de hasta 128k tokens.
- Razonamiento con 12 modos conmutables en tiempo de ejecución mediante etiquetas en el prompt o la API.
- Tool calling y function calling, según la model card del modelo base.
- Capacidades agénticas y razonamiento multi-paso (entrenamiento agéntico declarado).
- Multilingüe: 16 idiomas, incluidos español, inglés, alemán, francés, portugués, ruso, chino, japonés, coreano, árabe, hindi, indonesio, italiano, polaco, tailandés y vietnamita.
- Sistema de ayuda interactiva de razonamiento integrado en el modelo para alinear el modo con el caso de uso.
- Control del número de expertos activos en la carga de la cuantización (4 por defecto; 6 u 8 en algunos modos).
- No se declara soporte de visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128k tokens de contexto (mínimo sugerido 24k) y 16 idiomas, lo que permite mantener el historial completo de una sesión sin truncar.
- Generación de código en producción: al soportar tool calling y entrenamiento agéntico, puede integrarse en pipelines que invocan herramientas externas (linters, ejecutores de tests, APIs) y encadenar pasos de razonamiento.
- Asistentes agénticos en el edge: con ~1B de parámetros activos sobre 8,47B totales y cuantizaciones GGUF, es viable ejecutarlo en GPUs de consumo (la model card cita 400-500 t/s en una RTX 5090) para agentes locales con latencia baja.
- Razonamiento estructurado con modos específicos: los 12 modos de razonamiento permiten forzar el enfoque de la tarea (análisis, planificación, depuración, etc.) antes de generar, útil en pipelines donde la consistencia del formato de salida es crítica.
- Procesamiento de documentos largos: la ventana de 128k tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Traducción y localización multilingüe: al cubrir 16 idiomas, sirve para tareas de traducción y adaptación de contenido entre los idiomas declarados.
- Evaluación comparativa de cuantizaciones: el repositorio incluye múltiples cuantizaciones (NEO Imatrix, Max Quants, BF16), lo que permite medir el impacto de la precisión en la calidad de salida en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de LiquidAI para benchmarks y detalles del modelo base, pero no incluye cifras concretas en el material proporcionado. El único dato de rendimiento declarado es de 400-500 tokens por segundo en una RTX 5090 con la configuración MoE dispersa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 58,9 GB por incluir múltiples cuantizaciones, pero no se detalla el tamaño de cada archivo individual.
- GPU recomendadas: la model card cita pruebas en RTX 5090 con 400-500 t/s. No se especifican requisitos para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, según la referencia a la RTX 5090 y al carácter edge del modelo; no se detallan otras tarjetas concretas.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; la model card menciona cambios de protocolo mediante palabras clave de vLLM.
- Latencia y throughput estimados: 400-500 t/s en RTX 5090 (dato declarado por el autor).
- Ajustes sugeridos por el autor: temperatura 0,2-1, repetición 1 (desactivada), top_k 64, min_p 0,05, top_p 0,95; contexto mínimo 24k; caché desactivada; 4 expertos activos por defecto (6 u 8 en algunos modos).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Qwen3.8-Turbo-Brilliance-Power-X12-NEO-MAX-GGUF | ~8,47B | ~1B (4/32 expertos) | 128k | apache-2.0 | GGUF |
| LiquidAI/LFM2.5-8B-A1B (modelo base) | ~8,47B | ~1B (4/32 expertos) | no disponible | apache-2.0 | safetensors (no disponible en detalle) |
| Otras variantes Turbo Brilliance del mismo autor | no disponible | no disponible | no disponible | apache-2.0 | GGUF |

La comparativa con alternativas de otros desarrolladores (Qwen, Gemma, Mistral, Llama) no está disponible con datos concretos en la información proporcionada. La model card menciona que el sistema Turbo Brilliance se está extendiendo a otras familias (Qwen, Gemma, Mistral, GLM, Llama), pero sin cifras comparativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la variante cuantizada.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinación.
- El sistema Turbo Brilliance inyecta instrucciones en el prompt; su efecto depende del modo seleccionado y de la cuantización usada, y la propia model card advierte de que cuantizaciones más bajas degradan el rendimiento de los modos de razonamiento.
- La model card recomienda contexto mínimo de 24k y máximo de 128k para conversaciones multi-turno; por debajo de 24k el comportamiento puede degradarse.
- El número de expertos activos (4 por defecto, 6 u 8 en algunos modos) debe configurarse al cargar la cuantización; no hacerlo puede reducir la calidad de salida.
- La licencia Apache 2.0 permite uso comercial, pero la variante añade instrucciones y modos propios del autor cuya procedencia y entrenamiento no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card mezcla contenido atribuido a DavidAU con el modelo base de LiquidAI; conviene verificar la procedencia antes de usarlo en producción.
- No se declara soporte de visión, audio ni otras modalidades distintas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DollasAndSpence/LFM2.5-8B-A1B-Qwen3.8-Turbo-Brilliance-Power-X12-NEO-MAX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Perfil del autor del material de model card: https://huggingface.co/DavidAU
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Paper referenciado (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
- Paper referenciado (arXiv:2607.15232): https://arxiv.org/abs/2607.15232
