# chhatramani/TinyNyayaLM-instruct-50M

## Resumen

TinyNyayaLM-instruct-50M es un modelo de lenguaje de 50,5 millones de parametros unicos (72,2 millones en la exportacion desplegada) desarrollado por Chhatramani Yadav. Es la version ajustada por instrucciones de TinyNyayaLM-base-50M, un modelo bilingue nepalí (devanagari) e ingles con especializacion en derecho nepalí. El modelo esta disenado para conversacion, tareas legales basicas y generacion de texto en entornos con recursos computacionales muy limitados.

Su relevancia reside en su escala reducida (cabria en una GPU de consumo o incluso en CPU) y en su enfoque en un idioma de bajos recursos como el nepalí, combinado con conocimiento del ordenamiento juridico nepalí. Se distribuye con licencia `other` y el repositorio se mantiene privado debido a que la licencia de algunas fuentes de entrenamiento (actos y regulaciones legales) no esta resuelta.

El modelo usa una arquitectura transformer tipo Qwen3 con 4.096 tokens de contexto y un vocabulario de 16.000 tokens basado en BPE byte ScriptAware, sin tokens especiales legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3ForCausalLM (exportacion desplegada de una arquitectura looped) |
| Parametros totales | 50.528.512 unicos (72.191.872 en la exportacion desplegada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo fp16 documentado en la model card) |
| Idiomas soportados | nepalí (devanagari) e ingles |
| Licencia | other |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura transformer looped: preludio de 2 capas, nucleo de 5 capas repetido dos veces con LoRA y normalizacion por bucle, y coda de 2 capas, lo que da una profundidad efectiva de 14. Esta arquitectura se exportó como un modelo Qwen3 plano de 14 capas para el ajuste fino. El tokenizador usa un vocabulario de 16.000 tokens con BPE byte ScriptAware, sin tokens especiales legales.

El preentrenamiento consumio aproximadamente 2.000 millones de tokens (1.999.896.576) en nepalí e ingles, con una fase final (cooldown) cargada de contenido legal. El ajuste fino supervisado (SFT) se realizo con ajuste completo (full fine-tuning), perdida solo en el asistente, formato ChatML y token EOS `<|im_end|>`. En la epoca 1 se usaron 53.326 filas (16.995.966 tokens) y en la epoca 2 del nucleo, 27.252 filas. La mezcla de datos de SFT incluyo: nepalí general (45,9% de filas), ingles general (35,2%) y legal (18,8%). Se emplearon fuentes como Aya Nepali, AI4Bharat IndicAlign, Dolly, OpenAssistant, UltraChat, smol-smoltalk y datos de Q&A legal nepalí. No se incluyo nepalí romanizado y se eliminaron las preguntas solapadas con los benchmarks de evaluacion. El receta de SFT: LR 2e-4, batch efectivo de 64, 1.260 pasos, fp16, dos GPUs T4.

## Capacidades

- Generacion de texto y conversacion multirronda en nepalí e ingles.
- Especializacion en derecho nepalí (preguntas y respuestas sobre estatutos, procedimientos y textos legales).
- Generacion de respuestas instructivas con formato de chat (ChatML).
- Capacidad multilingue limitada a nepalí e ingles (sin nepalí romanizado).
- No se documentan capacidades de tool calling, vision, audio, ni modo de razonamiento extendido.
- Capacidad de parada temprana mediante token EOS `<|im_end|>`, aunque con tasa de exito moderada (0,417 en la epoca final del nucleo).

## Casos de uso

- Asistente conversacional en nepalí para consultas generales: el modelo gestiona dialogos multiturno dentro de su ventana de 4.096 tokens, adecuado para entornos con presupuesto minimo de GPU o incluso CPU.
- Primer contacto en servicios de informacion legal en Nepal: puede responder preguntas frecuentes sobre derechos fundamentales y procedimientos basicos, como muestra el ejemplo sobre los derechos ciudadanos en la constitucion nepalí.
- Generacion de borradores de documentos legales simples en nepalí e ingles, integrado en herramientas de plantillas.
- Traduccion y adaptacion de contenido legal entre nepalí e ingles (registro formal).
- Soporte en centros de atencion ciudadana con recursos limitados: el modelo cabe en 0,1 GB de repositorio y se puede desplegar en infraestructura modesta.
- Aplicaciones educativas de aprendizaje de nepalí o ingles para usuarios nepalíes, con respuestas en devanagari.
- Filtrado y clasificacion de texto legal en nepalí, aunque limitado por el contexto de 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la siguiente tabla de perdida de validacion (validation loss) sobre 2.341 filas retenidas:

| Etapa | Global | Legal | Nepalí general | Ingles | Seguridad | Tasa EOS |
|---|---:|---:|---:|---:|---:|---:|
| Base | 3,1334 | 2,8593 | 3,8653 | 2,8263 | 3,5981 | - |
| Sonda (95 pasos) | 1,7605 | 1,0602 | 2,0074 | 2,4118 | 1,1047 | 0,58 |
| Epoca 1 (834 pasos) | 1,3019 | 0,7679 | 1,2530 | 2,0311 | 0,3449 | 0,667 |
| Final nucleo (1.260 pasos) | 1,2907 | 0,7725 | 1,2266 | 2,0122 | 0,3491 | 0,417 |

Y la perdida de validacion del modelo base en BPB: legal 0,2679, nepalí general 0,4416, ingles 1,3088. Se indica que los benchmarks como NepalBench o NepalLegalBench no se usaron en el entrenamiento y no se reclaman puntuaciones sobre ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (perdida de validacion evaluada con pico de 12,48 GiB durante el ajuste fino, pero la inferencia con 50M de parametros en fp16 supone aproximadamente 0,15 a 0,3 GB de pesos).
- GPU recomendadas: cualquiera con aproximadamente 1 GB o mas de VRAM; el modelo se entreno en 2x T4.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (GTX 1050, RTX 3050, etc.), y tambien en CPU.
- Opciones de despliegue: transformers (ver texto de uso); no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, aunque la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: en la fase de sonda se midieron 21.873 tok/s durante el entrenamiento (prefill/optimizacion, no inference directa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| TinyNyayaLM-instruct-50M | ~50,5M unicos (~72,2M export.) | 4.096 | nepalí, ingles | other | Especializado en derecho nepalí; repo privado |
| Otros modelos pequenos para nepalí | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La informacion proporcionada no incluye datos suficientes para comparar con alternativas concretas.

## Limitaciones y advertencias

- Repeticion en decodificacion greedily: la propia model card advierte que con decodificacion greedy el modelo repite de forma intensa en prompts abiertos; la decodificacion con muestreo (temperatura 0,7, top_p 0,9) se comporta mejor en nepalí.
- La tasa de parada EOS bajo del 0,667 (epoca 1) a 0,417 (epoca final), lo que puede generar respuestas truncadas o largas.
- Ventana de contexto limitada a 4.096 tokens.
- No se han publicado resultados de benchmarks; la evaluacion se limita a perdidas de validacion.
- Riesgo de alucinacion: no se han cuantificado tasas de alucinacion, pero el modelo es pequeno y especializado.
- Sesgos: no documentados; la mezcla de SFT incluye fuentes genericas y legales sin auditoria explicita de sesgos.
- Licencia `other` y repositorio privado: no hay claridad sobre uso comercial; se indica que la licencia de los actos y regulaciones legales no esta declarada y un fragmento es CC-BY-SA-4.0.
- No soporta nepalí romanizado.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento extendido.
- Advertencia de la model card: no se reclama ningun resultado de benchmark.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chhatramani/TinyNyayaLM-instruct-50M
- Modelo base: https://huggingface.co/chhatramani/TinyNyayaLM-base-50M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
