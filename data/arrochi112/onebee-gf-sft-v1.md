# arrochi112/onebee-gf-sft-v1

## Resumen

onebee-gf-sft-v1 es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo multimodal google/gemma-4-E2B-it, desarrollado por el autor independiente arrochi112 (arjhinety) dentro del proyecto de investigación small-mind-companion. Su objetivo es dotar a un modelo pequeno (aproximadamente 2B parametros efectivos, 5.104.297.539 parametros reales en safetensors) de una personalidad de acompanante conversacional ("companion") condicionada por memorias recuperadas del usuario, en lugar de perseguir capacidades generalistas.

El modelo resuelve un problema concreto de los asistentes personales: mantener coherencia de persona y recuperar hechos recordados a lo largo de conversaciones multi-turno, con calibracion de abstención (es decir, admitir cuando no sabe algo). Se entrena con 2.232 ejemplos y 40 personas distintas durante 2 epocas, diez veces mas datos que su predecesor sft-v0. Hereda del modelo base una ventana de contexto de 131.072 tokens y capacidades de texto y vision.

Es relevante ahora porque documenta de forma publica y honesta el efecto aislado del SFT antes de aplicar optimizacion de preferencias (DPO), y porque forma parte de una cadena de checkpoints (SFT, DPO, destilacion) con evaluacion propia sobre un benchmark de memoria personalizada (PMB). No es un modelo de proposito general ni esta pensado para produccion en dominios criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4 multimodal (texto + vision), transformer con adaptador LoRA |
| Parametros totales | 5.104.297.539 (aproximadamente 5,1B en safetensors); el autor indica ~2B efectivos en el modelo base |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible para este checkpoint; el proyecto publica GGUF (F16 y 12 niveles) para el checkpoint dpo-v1-scale en otro repositorio |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer multimodal que procesa texto e imagenes, y sobre el se aplica un adaptador LoRA de rango 16. El ajuste es SFT puro: 2.232 ejemplos de entrenamiento distribuidos en 40 personas, con un formato conversacional consciente de memoria (memory-aware), durante 2 epocas, con batch 8 y acumulacion de gradiente 4. No se aplica RLHF ni DPO en este checkpoint; la optimizacion de preferencias se reserva para los checkpoints posteriores de la cadena (dpo-v1-scale y distill-v1).

La innovacion tecnica no esta en la arquitectura, que se hereda intacta del base, sino en el pipeline de datos: el formato condiciona las respuestas a memorias recuperadas del usuario y se trabaja explicitamente la calibracion de abstención tras un ciclo documentado de correccion de errores respecto a sft-v0. El entrenamiento se realizo con una sola semilla y una sola ejecucion, lo que limita la significancia estadistica de los resultados.

## Capacidades

- Generacion de texto conversacional con persona de acompanante ("companion persona"), condicionada por memorias recuperadas.
- Recuperacion y uso de hechos recordados del usuario en conversaciones multi-turno.
- Calibracion de abstención mejorada respecto a sft-v0 (admite no saber cuando corresponde).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base, aunque no evaluada especificamente en este checkpoint.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system/user/assistant.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: solo ingles declarado; el resto de idiomas no esta evaluado.

## Casos de uso

- Investigacion sobre post-entrenamiento: sirve como punto de comparacion aislado del efecto del SFT antes de aplicar DPO, util para estudiar como cambia la calibracion y la coherencia de persona al anadir optimizacion de preferencias.
- Base para post-entrenamiento propio: al ser un checkpoint intermedio con licencia Apache-2.0 y adaptador LoRA, se puede continuar el entrenamiento con DPO o destilacion sobre el, tal como hace el propio proyecto.
- Asistentes personales con memoria: el modelo responde condicionado por memorias recuperadas, adecuado para prototipos de asistente que recuerda hechos del usuario (por ejemplo, "¿a que conferencia dije que iba?").
- Estudio de calibracion de abstención: sus mejoras documentadas en la deteccion de respuestas no respondibles lo hacen util para experimentos sobre cuando un modelo debe callar.
- Prototipos de acompanamiento conversacional multimodal: al heredar vision del base, permite experimentar con respuestas de persona ante imagenes compartidas por el usuario.
- Evaluacion comparativa de benchmarks de memoria: sirve para reproducir y contrastar los resultados de PMB (688 sondas adversariales en 8 categorias) frente a otros checkpoints del proyecto.
- Docencia y divulgacion: ejemplo realista de pipeline LoRA SFT con dataset pequeno (2.232 ejemplos) y evaluacion honesta, incluida la publicacion de erratas.

## Benchmarks y rendimiento

Evaluacion sobre PMB (Personalized Memory Benchmark): 688 sondas adversariales en 8 categorias, con juez LLM en doble orden para controlar el sesgo de posicion y un detector de abstención basado en reglas.

| Sistema | pra_lenient | UAR |
|---|---|---|
| SFT v1 + memoria | 15,30 % | 70,0 % |
| + DPO (dpo-v1-scale) | no reportado | evaluado solo por pares: 45,7 % frente a 21,0 % (brecha de 24,7 pp) |

Advertencia del propio autor (ERRATA E43): en hasta 285 de las 608 sondas respondibles de PMB la respuesta de referencia esta desactualizada, es ambigua o no esta ligada a un unico hecho; pra_lenient se calcula contra la clave tal cual esta escrita. UAR usa solo las 80 sondas no respondibles y no se ve afectada. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16 el checkpoint completo (5,1B parametros) requiere aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB.
- GPU recomendadas: A100 o H100 para contexto largo (131.072 tokens) y despliegue concurrente; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantizacion; para contexto muy largo se necesita mas memoria por la cache KV.
- Opciones de despliegue: transformers (ruta oficial documentada); llama.cpp/Ollama solo mediante las cuantizaciones GGUF publicadas del checkpoint dpo-v1-scale (no de este checkpoint); vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onebee-gf-sft-v1 | ~5,1B (safetensors), ~2B efectivos | 131.072 | SFT LoRA sobre Gemma4 multimodal, persona y memoria | Apache-2.0 | Hugging Face (68 descargas) |
| onebee-gf-dpo-v1-scale | mismo base | 131.072 | SFT + DPO, mejor resultado por pares | Apache-2.0 | Hugging Face, con GGUF |
| onebee-gf-distill-v1 | mismo base | 131.072 | SFT + DPO + destilacion, mejor global del proyecto | Apache-2.0 | Hugging Face |
| google/gemma-4-E2B-it | ~2B efectivos | 131.072 | Modelo base instruct multimodal sin personalizacion | Gemma (terminos propios) | Hugging Face |

La comparacion con modelos de la misma categoria (asistentes personales con memoria) fuera del proyecto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es solo SFT, sin optimizacion de preferencias: el propio autor recomienda usar dpo-v1-scale o distill-v1 para los mejores resultados.
- Entrenado con una sola semilla y una sola ejecucion, lo que impide valorar la variabilidad de los resultados.
- El benchmark PMB tiene una errata conocida: hasta 285 de 608 sondas respondibles tienen clave desactualizada o ambigua, por lo que pra_lenient no es una medida limpia.
- Solo ingles declarado; no hay evaluacion multilingue.
- No evaluado ni destinado a decisiones de seguridad critica, consejo medico, legal o financiero, ni a despliegues donde una respuesta erronea o demasiado confiada cause dano real.
- Riesgo de alucinacion y de sobreconfianza inherente a un modelo de ~2B efectivos; la calibracion de abstención mejora respecto a sft-v0 pero no esta cuantificada de forma independiente.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache-2.0 heredada del base, lo que permite uso comercial, pero conviene verificar los terminos del modelo base google/gemma-4-E2B-it antes de desplegar.
- El proyecto publica resultados negativos e inconclusos junto a los positivos; el autor advierte explicitamente de no asumir que las cifras son una victoria limpia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arrochi112/onebee-gf-sft-v1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio del proyecto: https://github.com/arjhinety/small-mind-companion
- Documentacion de resultados: https://github.com/arjhinety/small-mind-companion/blob/main/docs/proper_scale_results.md
- Erratas del benchmark: https://github.com/arjhinety/small-mind-companion/blob/main/reports/ERRATA.md
- Checkpoint previo: https://huggingface.co/arjhinety/onebee-gf-sft-v0
- Checkpoint DPO: https://huggingface.co/arjhinety/onebee-gf-dpo-v0
- Checkpoint DPO con sobreajuste: https://huggingface.co/arjhinety/onebee-gf-dpo-v1-4epoch
- Checkpoint DPO a escala: https://huggingface.co/arjhinety/onebee-gf-dpo-v1-scale
- Checkpoint con destilacion: https://huggingface.co/arjhinety/onebee-gf-distill-v1
- Cuantizaciones GGUF: https://huggingface.co/arjhinety/onebee-gf-dpo-v1-scale-gguf
