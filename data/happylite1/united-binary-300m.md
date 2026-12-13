# HappyLite1/United-Binary-300M

## Resumen

United-Binary-300M es un modelo de lenguaje autoregresivo decoder-only de arquitectura personalizada, implementado en PyTorch por el autor HappyLite1. El checkpoint publicado contiene 268.473.344 parámetros entrenables (unos 268,47 M), aunque la etiqueta "300M" redondea la familia. A pesar del nombre "Binary", no se trata de un clasificador binario ni de un modelo con pesos cuantizados: es un transformer de generación de texto convencional con atención GQA, SwiGLU, RoPE y RMSNorm.

El modelo se entrenó desde cero y se publica como una release experimental orientada a prototipos conversacionales y a la investigación sobre implementaciones compactas de transformers personalizados. Su ventana de contexto configurada es de solo 512 tokens, con vocabulario de 32.000 tokens y tokenizador ByteLevel BPE incluido en el propio checkpoint.

Su relevancia actual es limitada pero concreta: sirve como ejemplo reproducible de arquitectura decoder-only escrita a mano en PyTorch, con código de inferencia y tokenizador empaquetados junto a los pesos, lo que facilita estudiar el diseño sin depender de `transformers`. No incluye benchmarks ni registros de entrenamiento verificables, por lo que debe tratarse como un artefacto de investigación más que como un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (GQA, SwiGLU, RoPE, RMSNorm) |
| Parámetros totales | 268.473.344 (~268,47 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (checkpoint publicado en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (declarado como metadato del proyecto; sin evaluación independiente) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (bundle `united_2nd_v1.pt` con `config`, `tokenizer_json`, `inference_code` y `model_state_dict`) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo decoder-only con 18 capas, dimensión oculta de 1.024 y vocabulario de 32.000 tokens. La atención usa Grouped-Query Attention con 16 cabezas de consulta y 4 cabezas clave/valor de dimensión 64, lo que reduce el KV-cache a aproximadamente un cuarto respecto a un esquema equivalente de 16 cabezas KV. El feed-forward es SwiGLU con dimensión intermedia de 2.816, y la normalización es RMSNorm con epsilon 1e-6. El positional encoding es RoPE con theta 10.000. Las matrices de embedding de tokens y la cabeza de salida (`lm_head`) son independientes (no atadas) y ambas con `bias=False`.

El desglose de parámetros es: embedding 32.768.000, 18 bloques de 11.274.240 cada uno (202.936.320 en total), RMSNorm final 1.024 y cabeza de salida 32.768.000. Los tensores coseno/seno de RoPE son buffers no persistentes y no cuentan como parámetros entrenables.

El autor indica que el modelo se entrenó desde cero, pero la release no incluye corpus, fuentes de datos, número de tokens de entrenamiento, proceso de filtrado ni detalles de alineación (RLHF/DPO). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La información de entrenamiento no es verificable a partir del paquete publicado.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Conversación multiturno mediante pares `(user_text, assistant_text)` en el historial.
- Soporte de tokens especiales de rol: `user`, `assistant`, `bos`, `eos`, `pad`, `unk`.
- Presencia de tokens `call_coder` y `end_call` en el vocabulario, asociados a un mecanismo de delegación simulada (el pipeline puede marcar `delegated=True` y devolver un mensaje de respaldo, sin ejecutar herramientas reales).
- No dispone de argumento de system prompt separado en la API pública `generate()`.
- No dispone de tool calling real, ejecución de código, navegación web ni RAG.
- No dispone de capacidades de visión, audio ni modo thinking.
- Capacidad multilingüe: no disponible más allá del inglés declarado.

## Casos de uso

- Prototipado de chatbots locales: el modelo puede mantener conversaciones multiturno de hasta 512 tokens, suficiente para diálogos cortos de demostración o pruebas de UX en entornos de desarrollo.
- Investigación sobre arquitecturas personalizadas: sirve para estudiar una implementación decoder-only escrita a mano en PyTorch, con GQA y SwiGLU, sin depender de `transformers.AutoModelForCausalLM`.
- Educación y docencia: útil para explicar el desglose de parámetros por componente (embedding, bloques, cabeza de salida) y el efecto de GQA en el tamaño del KV-cache.
- Pruebas de pipelines de inferencia propios: el bundle incluye `inference_code` y `tokenizer_json`, lo que permite validar cargadores y tokenizadores en un entorno controlado.
- Generación de texto creativo de formato corto: poemas, eslóganes o micro-relatos en inglés, donde la ventana de 512 tokens no es limitante.
- Benchmarking interno de infraestructura: al ser un modelo pequeño en FP32 (~1 GiB), resulta útil para medir latencia y throughput de pipelines propios antes de escalar a modelos mayores.
- Demos con Gradio: la model card menciona una aplicación Gradio suministrada, adecuada para demostraciones locales sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la release no incluye puntuaciones estandarizadas ni rankings de leaderboard, y tampoco se reportan medidas de memoria pico ni velocidad de generación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,0 GiB solo para pesos (1.073.893.376 bytes), más overhead de activaciones, KV-cache y runtime. En la práctica, entre 1,5 y 2,5 GiB según lote y longitud de secuencia.
- El KV-cache es reducido gracias a GQA (4 cabezas KV), pero con contexto máximo de 512 tokens el ahorro absoluto es pequeño.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para inferencia lenta.
- Cabe holgadamente en GPU consumer; no requiere A100 ni H100.
- Opciones de despliegue: al ser una arquitectura personalizada, no es compatible directamente con vLLM, TGI, llama.cpp u Ollama sin conversión. El despliegue previsto es mediante el pipeline Python suministrado (`modeling_united_2nd.py`) o la aplicación Gradio incluida.
- Latencia y throughput: no disponibles; la model card no reporta mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| United-Binary-300M | 268,47 M | 512 | Apache-2.0 | Hugging Face, arquitectura custom | Sin benchmarks; requiere loader propio |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face, `transformers` | Referencia histórica; benchmarks públicos |
| GPT-2 medium | 355 M | 1.024 | MIT | Hugging Face, `transformers` | Comparable en escala; ecosistema estándar |
| Pythia-410M | 410 M | 2.048 | Apache-2.0 | Hugging Face, `transformers` | Entrenamiento documentado, benchmarks públicos |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache-2.0 | Hugging Face, `transformers` | Mayor escala; soporte amplio de tooling |

La comparación es orientativa: United-Binary-300M no publica métricas que permitan contrastar calidad frente a estas alternativas. Su principal diferencia es la arquitectura personalizada y la ausencia de integración con el ecosistema `transformers`, lo que limita la portabilidad frente a GPT-2, Pythia o TinyLlama.

## Limitaciones y advertencias

- Ventana de contexto de solo 512 tokens: el pipeline trunca el prompt y el historial a los 512 tokens más recientes, lo que impide conversaciones largas o documentos extensos.
- Sin argumento de system prompt separado en la API pública, lo que dificulta el control de comportamiento.
- No ejecuta herramientas externas: los tokens `call_coder` y `end_call` solo activan una delegación simulada con mensaje de respaldo.
- Sin clasificador de moderación ni filtro de prompt injection en el código de inferencia suministrado.
- Riesgo elevado de alucinación y respuestas inexactas o inventadas; el autor recomienda verificar la información de forma independiente.
- Sin benchmarks ni evaluación de calidad lingüística publicada; el inglés declarado es metadato del proyecto, no una evaluación verificada.
- Proceso de entrenamiento no verificable: no se publican corpus, número de tokens ni detalles de alineación.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantías y de evaluación de sesgos hace desaconsejable su uso en producción sin auditoría previa.
- No apto como único decisor en aplicaciones médicas, legales, financieras, de empleo, educativas o de seguridad crítica, según la propia model card.
- Incompatibilidad con `transformers.AutoModelForCausalLM`: requiere el loader `modeling_united_2nd.py` y el tokenizador empaquetado, lo que complica la integración en pipelines estándar.
- El checkpoint se distribuye en FP32 (~1 GiB); no se ofrecen variantes cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HappyLite1/United-Binary-300M
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos adicionales.
