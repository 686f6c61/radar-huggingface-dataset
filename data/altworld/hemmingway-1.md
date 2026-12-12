# Altworld/Hemmingway-1

## Resumen

Hemmingway-1 es un modelo de lenguaje de 27.000 millones de parámetros (26.895.998.464 pesos según safetensors) desarrollado por Altworld, un ajuste fino del modelo base Qwen/Qwen3.8-27B. Su objetivo declarado es la escritura cotidiana: mensajes, correos, notas delicadas y comunicaciones breves, priorizando respuestas directas frente a preámbulos, listas de opciones y meta-comentarios. El modelo se presenta como una alternativa especializada en "escribir como una persona" y en tareas de comunicación e inteligencia emocional.

Técnicamente se distribuye en formato safetensors bajo la librería transformers, con el tag de arquitectura qwen3_5_text y una longitud de contexto declarada de hasta 262.144 tokens (según el ejemplo de despliegue con vLLM). El autor publica métricas propias (CommunicationBench, Human-Likeness, StoryBench) y resultados en el benchmark público EQ-Bench 4, donde afirma un tercer puesto. La licencia es CC BY-NC 4.0, lo que restringe el uso comercial de los pesos abiertos, aunque el autor ofrece acceso comercial a través de su API alojada.

El modelo es relevante por dos motivos: primero, por especializarse en un nicho poco cubierto por los modelos generalistas (escritura breve, natural y sin "envoltorio" conversacional); segundo, porque demuestra que un ajuste fino de 27B puede competir en benchmarks subjetivos de estilo con modelos propietarios mucho mayores, según las evaluaciones del propio autor. Existe una versión posterior, Hemmingway-1.5, y una variante sin censura orientada a ficción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | hasta 262.144 tokens (según ejemplo de vLLM del autor) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamaño del repositorio | 54,7 GB |
| Pipeline | text-generation |
| Librería | transformers |
| Descargas / likes | 2.315 / 887 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.8-27B y se distribuye como ajuste fino (finetune) del mismo. La model card no detalla la composición del dataset de ajuste, el número de tokens utilizados ni si se emplearon técnicas de RLHF, DPO o preferencias sintéticas. Tampoco se especifican innovaciones de decodificación (especulativa, atención lineal, etc.); el autor únicamente documenta el despliegue estándar con vLLM o transformers.

La información disponible sobre el entrenamiento se limita a la orientación del ajuste: el autor declara haber optimizado el modelo para producir el texto solicitado sin preámbulos ni alternativas, y para mejorar la naturalidad estilística y la lectura social de la petición. Las métricas presentadas (CommunicationBench, Human-Likeness, categorías por tipo de petición) provienen de evaluaciones internas del propio autor, no de terceros independientes, salvo EQ-Bench 4, que el autor describe como ejecutado con su propio harness público.

## Capacidades

- Generación de texto conversacional en inglés, orientada a mensajes breves, correos y comunicaciones cotidianas.
- Escritura "directa": produce el texto solicitado sin preámbulos, listas de opciones ni notas explicativas (métrica propia "wrapped").
- Estilo natural y humano: el autor reporta ventaja en pruebas ciegas de humanidad del texto (Human-Likeness).
- Inteligencia emocional conversacional: tercer puesto declarado en EQ-Bench 4.
- Escritura creativa y narrativa: resultados en StoryBench, aunque el autor reconoce que pierde frente a modelos especializados en narrativa larga y "hostile storytelling".
- Razonamiento multi-turno en contexto largo gracias a la ventana de hasta 262.144 tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue vía vLLM y transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo texto.
- Modo "thinking" explícito: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Redacción de correos y mensajes cotidianos: el modelo está ajustado para devolver directamente el texto final (por ejemplo, una nota al casero sobre la caldera), sin preámbulos ni alternativas, lo que reduce la edición posterior.
- Comunicación profesional breve: mensajes a colegas, actualizaciones de estado y respuestas en hilos de trabajo, donde la claridad y la brevedad importan más que la exhaustividad.
- Atención al cliente asistida: generación de respuestas empáticas y naturales en inglés, apoyándose en la ventana de 262.144 tokens para incluir historial de conversación e información de cuenta.
- Asistencia en tareas administrativas y financieras: borradores de reclamaciones, solicitudes y comunicaciones con entidades, un área donde el autor reporta buen rendimiento en su benchmark interno.
- "Peticiones difíciles": reescritura de mensajes delicados (negociaciones, disculpas, conversaciones incómodas) con tono adecuado, aprovechando la métrica de lectura social del modelo.
- Escritura creativa de formato corto: relatos breves, diálogos y ficción de extensión media; para narrativa larga el propio autor recomienda modelos especializados.
- Integración en aplicaciones de escritura: al ser compatible con la API OpenAI de Hemmingway y con vLLM, puede desplegarse como backend de asistentes de redacción o extensiones de correo.
- Generación por lotes en pipelines de contenido: con vLLM y contexto largo, útil para producir variantes de mensajes personalizados a escala.

## Benchmarks y rendimiento

Los datos disponibles provienen de evaluaciones del propio autor y de EQ-Bench 4. No se han publicado resultados independientes de MMLU, HumanEval o GSM8K en la información disponible.

| Benchmark | Resultado declarado | Contexto |
|---|---|---|
| CommunicationBench (interno, 80 peticiones reales, juicio ciego por pares) | Primer puesto; supera a Fable 5.1 y a GPT-6 Astra por 50 puntos | Benchmark propio del autor |
| Human-Likeness (pruebas por pares) | 26 puntos por delante del siguiente modelo | Benchmark propio del autor |
| Categoría "hard asks" | 72% frente a 9% de GPT-6 Astra | Benchmark propio del autor |
| EQ-Bench 4 (público) | Tercer puesto, por delante de GPT-5.5, Opus 4.7 y Opus 4.8; a 12 puntos del primero | Benchmark público |
| StoryBench | Nivel de Kimi K3; por delante de Qwen3.8-Max y DeepSeek V4 Pro; +504 puntos sobre el modelo base | Benchmark propio del autor |
| Velocidad en app alojada (noviembre 2026) | 382 tokens/s de mediana | Medición del servicio alojado, no del modelo local |

Advertencia: las cifras de CommunicationBench, Human-Likeness, StoryBench y la comparación por categorías son métricas internas del autor, sin verificación externa publicada. No se dispone de resultados de benchmarks estándar de razonamiento o código.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~54 GB de pesos, más overhead de KV cache; se recomienda al menos 2× A100 40GB o 1× H100 80GB para contexto moderado.
- Con contexto completo de 262.144 tokens, el KV cache puede requerir decenas de GB adicionales; para esa ventana se recomienda H100 80GB, H200 o múltiples GPU con tensor parallelism.
- Cuantización a 8 bits: ~27-30 GB, viable en 1× A100 40GB o 2× RTX 4090 24GB.
- Cuantización a 4 bits: ~14-16 GB, potencialmente viable en una RTX 4090 24GB o RTX 3090 24GB, aunque no se publican pesos GGUF/AWQ/GPTQ en el repo; sería necesario cuantizar localmente.
- Despliegue recomendado por el autor: `vllm serve Altworld/Hemmingway-1 --max-model-len 262144`.
- Alternativas de despliegue: transformers (`AutoModelForCausalLM`), TGI, llama.cpp/Ollama solo si se generan pesos GGUF propios.
- Latencia y throughput: el autor reporta 382 tokens/s de mediana en su servicio alojado (noviembre 2026); no se publican cifras para despliegue local.
- API alojada sin GPU: endpoint compatible con OpenAI en `https://hemmingway.io/v1`, con 0,50 USD de crédito gratuito inicial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hemmingway-1 | ~26,9B | 262.144 tokens | Escritura cotidiana, naturalidad | CC BY-NC 4.0 | Pesos en HF + API |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible en la información | Modelo generalista | según Qwen (no disponible) | Pesos en HF |
| Hemmingway-1.5 | no disponible | no disponible | Sucesor; evade detectores de IA según el autor | no disponible en la información | Pesos en HF + API |
| Hemmingway-1-Unlocked | no disponible | no disponible | Ficción sin censura, SillyTavern | no disponible en la información | Pesos en HF + servicio |

La model card cita comparaciones con Fable 5.1, GPT-6 Astra, Kimi K3, GLM-5.3, Grok 4.6, DeepSeek V4 Pro, Qwen3.8-Max y Opus 4.7/4.8, pero no se dispone de sus especificaciones ni de resultados verificables en la información proporcionada, por lo que la comparación cuantitativa no puede reproducirse de forma independiente.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial de los pesos abiertos; para uso comercial es necesario contratar la API o servicios del autor.
- Solo inglés: no se declara soporte multilingüe, por lo que su uso en castellano no está validado.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o equidad; al ser un ajuste fino de Qwen3.8-27B, hereda los sesgos del modelo base y los del dataset de ajuste (no publicado).
- Riesgo de alucinación: no se publican evaluaciones de veracidad factual; el enfoque en naturalidad y estilo puede primar la fluidez sobre la exactitud.
- Benchmarks internos: CommunicationBench, Human-Likeness y StoryBench son métricas del propio autor, sin replicación independiente; deben interpretarse con cautela.
- Rendimiento narrativo limitado: el autor reconoce que pierde en narrativa larga y "hostile storytelling" frente a modelos especializados.
- Sin datos de tool calling ni de agentes: no se confirma soporte de function calling ni de razonamiento multi-paso con herramientas.
- Sin cuantizaciones oficiales: el repo solo contiene safetensors; el despliegue en GPUs de consumo requiere cuantización propia, con posible pérdida de calidad no evaluada.
- Contexto largo declarado pero no validado: la ventana de 262.144 tokens aparece en el ejemplo de despliegue, sin benchmarks de recuperación en contexto largo publicados.
- Ecosistema fragmentado: existen varias versiones (1, 1.5, Unlocked) con organizaciones y licencias potencialmente distintas; conviene verificar la licencia de cada variante antes de usarla en producción.

## Enlaces

- Pesos en Hugging Face: https://huggingface.co/Altworld/Hemmingway-1
- Versión posterior (1.5): https://huggingface.co/HemmingwayAI/Hemmingway-1.5
- Variante sin censura: https://huggingface.co/HemmingwayAI/Hemmingway-1-Unlocked
- Aplicación web: https://hemmingway.io
- Plataforma de API: https://hemmingway.io/platform/#keys
- Documentación de API: https://hemmingway.io/docs/
- Aplicaciones: https://hemmingway.io/apps/
- Benchmark de velocidad: https://hemmingway.io/speed/
- Repositorio de código: https://github.com/lukeckprobierts/Hemmingway-1
- Product Hunt: https://www.producthunt.com/products/hemmingway-ai
- Servicio Unlocked: https://wise.hemmingway.io/
- API en la nube: https://cloud.hemmingway.io/v1
- Precios de la nube: https://cloud.hemmingway.io/pricing/
