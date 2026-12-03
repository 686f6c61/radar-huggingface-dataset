# adriandj3/Liquid-Fusion-VL-2B

## Resumen

Liquid-Fusion-VL-2B es un modelo de lenguaje y vision de 1.918 millones de parametros (aproximadamente 2B) publicado por el desarrollador independiente adriandj3 (Adrian Ciprian Iancu). Se trata de una fusión (model merge) de dos modelos de Liquid AI: el modelo de texto LFM3-1.7B y el modelo vision-language LFM3-VL-2B, reparada posteriormente mediante destilación on-policy y knowledge distillation usando ambos modelos parentales como profesores. El objetivo es conservar simultáneamente las capacidades de texto y de visión en un único modelo de 2B, evitando cargar dos modelos separados.

El modelo se distribuye con pesos en safetensors para transformers y en GGUF (desde BF16 hasta Q4_K_M) para llama.cpp, e incluye el proyector de visión. Está orientado a despliegue en dispositivo y en el borde (edge), con soporte declarado de tool calling, function calling, agentes GUI, computer use y GUI grounding. El autor declara velocidades superiores a 100 tokens por segundo en una GTX 1080.

La relevancia actual del modelo reside en su perfil de rendimiento por tamaño: según los datos autodeclarados por el autor, obtiene resultados competitivos en tool calling, instrucciones estrictas y localización de elementos en pantalla frente a modelos de su clase e incluso de hasta 4B. Se trata de la versión v1, primera release de reparación, con una v2 anunciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en LFM3 (familia Liquid Foundation Models), resultante de un model merge de LFM3-1.7B y LFM3-VL-2B con reparación por destilación; etiqueta de arquitectura `lfm3_vl` |
| Parametros totales | 1.918.181.888 (aproximadamente 2B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF desde BF16 hasta Q4_K_M; safetensors en precisión completa |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | lfm1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp), proyector de visión incluido |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos entre un modelo de texto (LFM3-1.7B) y un modelo vision-language (LFM3-VL-2B), ambos de Liquid AI. El autor describe un barrido de la ratio de injerto (graft-ratio sweep): insertar los pesos de texto íntegramente en el modelo de visión mejora la capacidad de código pero degrada la percepción visual (ScreenSpot-v2 cae de 93,0 a 0,7), por lo que se selecciona una ratio intermedia. Tras la fusión, el modelo se repara mediante destilación on-policy y knowledge distillation empleando ambos modelos parentales como profesores, con el fin de recuperar las capacidades de texto sin perder las visuales.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La arquitectura subyacente corresponde a la familia LFM3 de Liquid AI, etiquetada como `lfm3_vl` y con código personalizado (`custom_code`) en transformers. El repositorio incluye tanto los pesos en safetensors como archivos GGUF cuantizados para llama.cpp y el proyector de visión.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y texto (image-text-to-text), con soporte de razonamiento matemático visual.
- Tool calling y function calling, incluyendo llamadas en paralelo y uso de herramientas multi-turno.
- Capacidades de agente: GUI agent, computer use y GUI grounding (localización de elementos en pantallas de escritorio y web).
- Generación de código y razonamiento científico (evaluado en LiveCodeBench y SciCode).
- Seguimiento de instrucciones estrictas (IFEval, IFBench).
- Capacidades multilingües en 17 idiomas, incluyendo español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Despliegue en dispositivo y en el borde gracias a su tamaño de 2B y a las cuantizaciones GGUF.

## Casos de uso

- Agentes de automatización de escritorio: el modelo puede localizar elementos de interfaz en capturas de pantalla (96,1 en ScreenSpot-v2 desktop según datos del autor) y emitir acciones de clic, lo que permite construir agentes de computer use que operan sobre aplicaciones reales sin infraestructura de visión adicional.
- Asistentes de atención al cliente multimodales: al combinar comprensión de imágenes y texto en un solo modelo de 2B, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos, reduciendo el coste de servir dos modelos separados.
- Automatización de pruebas de interfaz web: con 91,2 en ScreenSpot-v2 web, puede integrarse en pipelines de testing para identificar y validar elementos de UI a partir de capturas, sustituyendo selectores frágiles por grounding visual.
- Agentes con tool calling en producción: su resultado de 67,1 en BFCL V4 (sin contexto largo) y 89,5 en llamadas paralelas lo hacen adecuado para orquestar APIs y funciones en flujos de trabajo automatizados con latencia baja.
- Despliegue en el borde y on-device: con cuantizaciones desde BF16 hasta Q4_K_M y más de 100 tokens por segundo declarados en una GTX 1080, es viable en equipos de gama consumer para asistentes locales con visión.
- Extracción de información de documentos e imágenes: tareas de image-text-to-text como transcripción, respuesta a preguntas sobre capturas o análisis de gráficos en entornos con recursos limitados.
- Razonamiento matemático visual en educación: con 82,8 en MathVista testmini, puede resolver problemas matemáticos a partir de imágenes de ejercicios en aplicaciones educativas locales.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Liquid-Fusion-VL-2B | LFM3-VL-2B (parental) |
|---|---|---|
| BFCL V4, parallel calls | 89,5 | 15,5 |
| BFCL V4, overall (no long context) | 67,1 | 50,8 |
| BFCL V4, multi-turn | 55,3 | 43,6 |
| LiveCodeBench v6 (150 problemas) | 46,7 | 31,3 |
| GPQA Diamond | 49,5 | 43,9 |
| IFBench | 62,3 | 58,3 |
| IFEval | 93,2 | no disponible |
| SciCode (steps) | 11,1 | 6,9 |
| ScreenSpot-v2 desktop | 96,1 | 95,3 |
| ScreenSpot-v2 web | 91,2 | 91,2 |
| MathVista testmini | 82,8 | 84,3 |
| MMMU val | 55,4 | 56,7 |

El autor declara además 66,0 en BFCL multi-turn en la comparación con otros modelos (cifra que difiere de la tabla interna de 55,3) y sitúa al modelo en el podio de los 10 benchmarks comparados de la clase 2B de visión (5 primeros puestos, 4 segundos, 1 tercero). No se dispone de verificación independiente de estos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de aproximadamente 2B, las cuantizaciones GGUF Q4_K_M requieren del orden de 1,5-2 GB de VRAM, y BF16 en torno a 4 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: el autor declara más de 100 tokens por segundo en una GTX 1080 (8 años de antigüedad), lo que indica compatibilidad con GPU consumer antiguas; también sería ejecutable en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema por tamaño.
- Cabe en GPU consumer: sí, según el dato de la GTX 1080 aportado por el autor.
- Opciones de despliegue: llama.cpp (archivos GGUF incluidos), transformers (safetensors con `custom_code`), y por compatibilidad de formato, servidores compatibles con GGUF como Ollama o vLLM para la variante safetensors; el autor solo menciona explícitamente llama.cpp y transformers.
- Latencia y throughput: más de 100 tokens por segundo en GTX 1080 según el autor; no se publican cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (BFCL V4) | ScreenSpot-v2 desktop | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Liquid-Fusion-VL-2B | ~2B | no disponible | 67,1 (overall) | 96,1 | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LFM3-VL-2B | ~2B | no disponible | 50,8 (overall) | 95,3 | lfm1.0 | Hugging Face |
| LFM3-1.7B | ~1,7B | no disponible | no disponible | no aplica (solo texto) | lfm1.0 | Hugging Face |

El autor menciona comparaciones frente a modelos de hasta 4B y cita a Claude Sonnet 4.5 y GPT-5.6 Luna como referencias externas, pero no se dispone en la información proporcionada de sus especificaciones completas para construir una comparativa detallada y verificable.

## Limitaciones y advertencias

- Todos los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente.
- La model card indica que se trata de la versión v1, primera release de reparación, con una v2 en desarrollo; puede presentar regresiones respecto a los modelos parentales en algunas tareas (por ejemplo, MathVista 82,8 frente a 84,3 y MMMU 55,4 frente a 56,7 del parental vision-language).
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- La licencia lfm1.0 es una licencia "other" heredada de Liquid AI; es necesario revisar sus términos antes de un uso comercial, ya que puede imponer restricciones adicionales.
- Al ser un modelo de 2B, es previsible un mayor riesgo de alucinación en razonamiento complejo y conocimiento factual que en modelos de mayor tamaño; no se documentan sesgos específicos en la información disponible.
- El resultado de BFCL multi-turn aparece con dos valores distintos en la documentación del autor (55,3 en la tabla y 66,0 en el texto destacado), lo que introduce incertidumbre sobre la cifra real.
- El soporte multilingüe está declarado para 17 idiomas, pero no se publican evaluaciones por idioma que permitan garantizar la calidad en todos ellos.
- Requiere `custom_code` en transformers, lo que implica confiar en código personalizado del repositorio para cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B
- Perfil del autor en Hugging Face: https://huggingface.co/adriandj3
- GitHub del autor: https://github.com/ArtyomITA
- LinkedIn del autor: https://www.linkedin.com/in/adrian-ciprian-iancu-a2a477391
- Modelo base de texto: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base de visión: https://huggingface.co/LiquidAI/LFM3-VL-2B
