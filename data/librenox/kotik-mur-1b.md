# Librenox/Kotik-Mur-1B

## Resumen

Kotik Mur-1B es un modelo de generacion de texto en ruso desarrollado por Librenox, entrenado desde cero (no es una derivada de modelos existentes) y publicado bajo la serie Kotik Mur. Con 1,03 mil millones de parametros (1,09 mil millones contando la cabeza MTP), esta disenado para despliegue en entornos con recursos limitados, incluyendo moviles Android a traves de la aplicacion Yingmao Mobile y el motor de inferencia Yingmao (CPU/GPU Vulkan).

Su propuesta tecnica es un hibrido entre atencion lineal GLA y atencion completa GQA cada cuatro capas, complementado con RMSNorm, RoPE con theta=1e6, QK-norm, SwiGLU, n-gram PLE y prediccion multi-token (MTP). La ventana de contexto nominal es de 1024 tokens, ampliable mecanicamente hasta 131k mediante chunked prefill.

El modelo se distribuye en un formato propietario `.mur` (MurPack v1) con cuantizaciones q8_0, q4 y f16, y emplea un tokenizador Mur-BPE de 64k. Su relevancia radica en ser una iniciativa rusa de entrenamiento desde cero con licencia propia (Kotik Mur Model License K1), que permite uso comercial gratuito por debajo de 500 000 rublos mensuales de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido GLA (atencion lineal) + GQA (atencion completa cada 4 capas), RMSNorm, RoPE theta=1e6, QK-norm, SwiGLU, n-gram PLE, MTP |
| Parametros totales | 1,03 mil millones (1,09 mil millones con MTP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (hasta 131k mediante chunked prefill) |
| Tipos de cuantizacion | q8_0 (bloque 32: int8 + f16 scale), q4, f16 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Kotik Mur Model License K1 (licencia propia basada en la estructura de Apache 2.0, no aprobada por ASF) |
| Formato de pesos | `.mur` (MurPack v1); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura Mur combina capas de atencion lineal GLA (Gated Linear Attention) con capas de atencion completa GQA aplicadas cada cuarta capa, lo que reduce el coste computacional manteniendo capacidad de recuperacion de informacion a larga distancia. El modelo incorpora normalizacion RMSNorm, RoPE con theta=1e6 para estabilidad en contextos largos, QK-norm, activacion SwiGLU, n-gram PLE (probablemente positional/pattern learning embedding) y una cabeza MTP (Multi-Token Prediction) que anade 60 millones de parametros adicionales.

El entrenamiento se realizo desde cero sobre un corpus en ruso propio, documentado en `NOTICE.md` y `corpus_manifest.json`. La fase de preentrenamiento duro 36 621 pasos, equivalente a aproximadamente 0,3 mil millones de tokens. Posteriormente se aplico un SFT v5 con 52 381 dialogos propios cubriendo personalidad, seguridad, tareas cotidianas, escuela, matematicas y disparadores wiki/RAG, alcanzando una val_loss de 0,1767. No se indica el uso de RLHF o DPO. El tokenizador es Mur-BPE con vocabulario de 64k.

## Capacidades

- Generacion de texto en ruso con formato ChatML (`<|im_start|>system ... <|im_end|>`).
- Conversacion multi-turno mediante SFT de dialogos.
- Razonamiento basico y resolucion de problemas matematicos, segun los datos de SFT (dominio "matematicas").
- Capacidad de generacion de codigo no documentada de forma explicita en la model card.
- Disparadores wiki/RAG: si el modelo emite `<wiki>consulta</wiki>`, el usuario debe insertar un articulo de Wikipedia offline y regenerar la respuesta; no es un mecanismo de tool calling general, sino un patron especifico de SFT.
- No dispone de vision, audio, ni modo thinking documentado.
- Capacidades de agente y multi-step reasoning: no disponibles explicitamente.
- Multilingue: unicamente ruso segun `language: ru`.

## Casos de uso

- Despliegue en Android mediante Yingmao Mobile: la cuantizacion q4 (unos 0,62 GB) cabe en la memoria de un movil y permite inferencia local en ruso sin conexion, util para asistentes personales sin red.
- Asistente conversacional en ruso para entornos con hardware modesto: con contextos de 1024 tokens y ChatML, sirve para dialogos breves de atencion al usuario en dispositivos edge o en CPUs con Vulkan.
- Educacion y apoyo escolar: el SFT incluye dialogos de escuela y matematicas, por lo que puede emplearse como tutor basico de ejercicios en ruso con respuestas encadenadas de corta longitud.
- Integracion como backend compatible con OpenAI API: el motor Yingmao expone `/v1/chat/completions`, lo que permite sustituir llamadas a APIs en la nube por inferencia local en aplicaciones rusoparlantes.
- Experimentacion academica en arquitecturas hibridas: el codigo de la arquitectura Mur y el motor Yingmao estan publicos en GitHub, por lo que el modelo sirve como referencia para estudiar GLA + GQA y MTP en pequeno tamano.
- Prototipado RAG con Wikipedia offline: el patron `<wiki>consulta</wiki>` permite construir un pipeline sencillo donde el orquestador resuelve consultas contra un indice local y regenera la respuesta, adecuado para demos de RAG sin infraestructura pesada.
- Investigacion sobre licencias de modelos abiertos alternativas: al usar la licencia propia K1 con umbral de ingresos, es util para comparar modelos de cumplimiento en entornos comerciales con ingresos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,62 GB con q4, 1,16 GB con q8 y 2,3 GB con f16 para los pesos; hay que sumar la memoria de activaciones y KV cache, que con contexto 1024 y arquitectura hibrida es reducida.
- Cabe en GPU de consumo ampliamente: cualquier GPU con 4 GB o mas (RTX 3050, GTX 1660, RTX 4060, etc.). Tambien puede ejecutarse en CPU con Vulkan o en moviles Android con q4.
- GPU recomendadas para mayor velocidad: RTX 4090, A100 o H100 estan sobredimensionadas para 1B; para produccion pequena bastan tarjetas de gama media.
- Opciones de despliegue: el motor propio Yingmao (CPU/GPU Vulkan) con `yingmao -m mur-1b-sft-v5-ep1-2027-q8.mur --serve 8080 --threads 4`; la aplicacion Yingmao Mobile en Android. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI, al no existir pesos GGUF ni safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Kotik Mur-1B | 1,03B | 1024 (131k chunked) | Ruso | Kotik Mur License K1 (comercial con umbral 500k RUB/mes) | `.mur` | Hugging Face, GitHub |
| Qwen2.5-1.5B | 1,5B | 32k | Multilingue | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2-1B | 1,2B | 128k | Multilingue | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Inglés principalmente | Apache 2.0 | safetensors, GGUF | Hugging Face |

La principal diferencia de Kotik Mur-1B frente a alternativas como Qwen2.5-1.5B, Llama 3.2-1B o TinyLlama es su especializacion mono-idioma en ruso y su carencia de formatos estandar (safetensors/GGUF), lo que limita el ecosistema de despliegue a su motor propio. A cambio, su licencia permite uso comercial gratuito hasta 500 000 rublos mensuales.

## Limitaciones y advertencias

- Modelo mono-idioma: solo ruso; no se garantiza calidad fuera del ruso.
- Ventana de contexto nominal de solo 1024 tokens; el modo "131k" requiere chunked prefill y comparte el peso de la atencion lineal, con calidad no verificada en practica.
- Corpus de preentrenamiento de solo ~0,3 mil millones de tokens, muy inferior a modelos equivalentes, lo que implica conocimiento del mundo y cobertura linguistica limitada.
- Alto riesgo de alucinacion: el SFT incluye disparadores wiki/RAG, indicativo de que el modelo busca compensar lagunas de conocimiento.
- Licencia K1 no es MIT ni Apache 2.0: por encima de 500 000 rublos mensuales de ingresos se aplican regalias progresivas (1/2/3/4%, minimo 5000 rublos/mes) y marcado obligatorio "na osnove Kotik Mur"; los derivados deben mantener los mismos terminos.
- Formato `.mur` propietario: sin conversion publica a safetensors ni GGUF, lo que obliga a usar el motor Yingmao o reimplementarlo.
- No se han publicado benchmarks comparativos; no hay evidencia externa de rendimiento frente a modelos de tamano similar.
- Repositorio con 0 descargas y 0 likes en Hugging Face en la fecha de la consulta, lo que sugiere adopcion muy incipiente.
- Dependencia del ecosistema Librenox (motor y app propios); la mantenibilidad a largo plazo no esta garantizada.
- No se documentan sesgos especificos, pero al estar entrenado desde cero sobre un corpus ruso propio, es probable que refleje sesgos del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/Librenox/Kotik-Mur-1B
- Repositorio de arquitectura y codigo: https://github.com/Librenox/Kotik-Mur
- Motor de inferencia Yingmao: https://github.com/Librenox/Yingmao
- Aplicacion Android Yingmao Mobile: https://github.com/Librenox/Yingmao-Mobile
- Licencia de modelos (LICENSE-MODELS.md): https://github.com/Librenox/Kotik-Mur/blob/main/LICENSE-MODELS.md
- Canal de Telegram: https://t.me/Librenox
