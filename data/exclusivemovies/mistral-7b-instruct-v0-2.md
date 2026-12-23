# ExclusiveMovies/Mistral-7B-Instruct-v0.2

## Resumen

Mistral-7B-Instruct-v0.2 es la version ajustada por instrucciones del modelo base Mistral-7B-v0.2, desarrollado por Mistral AI. Se trata de un transformer decoder-only denso de 7.241.732.096 parametros, entrenado para seguir instrucciones conversacionales mediante el formato `[INST] ... [/INST]` y una plantilla de chat. Frente a la version 0.1, amplia la ventana de contexto de 8k a 32k tokens, fija `rope-theta = 1e6` y elimina la sliding-window attention.

La ficha corresponde al repositorio `ExclusiveMovies/Mistral-7B-Instruct-v0.2`, que segun su propia model card es un espejo sin modificaciones de `mistralai/Mistral-7B-Instruct-v0.2` en la revision `f34bdf28eac2f42ef39caa783a0790ca99ba9bc8`, redistribuido bajo licencia Apache 2.0. El repositorio declara `inference: false` y remite a la version mas reciente `mistralai/Mistral-7B-Instruct-v0.3`.

Su relevancia practica radica en que es un modelo de 7B con contexto de 32k tokens, licencia permisiva Apache 2.0 y pesos en safetensors compatibles con `transformers`, `mistral_inference` y TGI, lo que permite desplegarlo en una unica GPU consumer de gama alta o en GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Mistral) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32k) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se publican en safetensors; las cuantizaciones GGUF/AWQ/GPTQ no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 29,5 GB) |

## Arquitectura y entrenamiento

Mistral-7B-Instruct-v0.2 deriva de Mistral-7B-v0.2, un transformer decoder-only denso con atencion causal. Respecto a Mistral-7B-v0.1, la version 0.2 introduce una ventana de contexto de 32k tokens (frente a 8k), `rope-theta = 1e6` para la extension de contexto mediante RoPE y la eliminacion de la sliding-window attention. El modelo se ajusta por instrucciones sobre el base para seguir conversaciones multi-turno con el formato `[INST] ... [/INST]`, donde la primera instruccion comienza con token de inicio de secuencia y las siguientes no.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El repositorio `ExclusiveMovies/Mistral-7B-Instruct-v0.2` no entrena pesos nuevos: es un espejo verificado por sha256 de los pesos originales de Mistral AI.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`) y formato `[INST]`.
- Razonamiento y generacion de codigo en tareas generales de lenguaje natural (capacidades heredadas del modelo base; sin benchmarks publicados en la informacion disponible).
- Contexto largo de hasta 32k tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Soporte de inferencia mediante `transformers`, `mistral_inference` y `mistral-common` para tokenizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 32k tokens, manteniendo el contexto de la interaccion sin truncar turnos previos.
- Resumen y analisis de documentos largos: con 32k tokens de contexto puede procesar informes, contratos o articulos completos en una sola pasada y generar resumenes o extraer informacion estructurada.
- Asistente de programacion en local: al ser un modelo de 7B con licencia Apache 2.0, puede desplegarse en una estacion de trabajo con una RTX 4090 para autocompletado, explicacion de codigo y generacion de fragmentos en entornos con requisitos de privacidad.
- Generacion de contenido editorial y conversacional: su ajuste por instrucciones y su plantilla de chat permiten integrarlo en pipelines de redaccion asistida con control de formato mediante prompts.
- Prototipado rapido de aplicaciones RAG: el contexto de 32k permite inyectar varios fragmentos recuperados junto con la pregunta del usuario en un unico prompt, simplificando la arquitectura de recuperacion.
- Evaluacion e investigacion de tecnicas de ajuste: al ser un modelo de referencia ampliamente estudiado, sirve como linea base para comparar cuantizaciones, estrategias de prompting o fine-tuning adicional.
- Despliegue en entornos con soberania de datos: la licencia Apache 2.0 y la disponibilidad de pesos en safetensors facilitan el alojamiento on-premise sin dependencias de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 14-15 GB solo para pesos, mas memoria para KV cache; con contexto de 32k la KV cache anade varios GB adicionales.
- VRAM estimada con cuantizacion de 8 bits: en torno a 8 GB para pesos; con 4 bits, en torno a 4-5 GB, mas KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en produccion con contexto largo; RTX 4090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en fp16 con contexto reducido o en cuantizacion de 8/4 bits; en GPUs de 16 GB es viable con cuantizacion.
- Opciones de despliegue: `transformers`, `mistral_inference`, `mistral-common` para tokenizacion y TGI (text-generation-inference), segun las etiquetas del repositorio. No se detallan soportes de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.2 (este repo, espejo) | 7,24B | 32k | Apache 2.0 | Hugging Face (espejo) | `inference: false`; remite a v0.3 |
| Mistral-7B-Instruct-v0.3 | no disponible en la informacion | no disponible | no disponible | Hugging Face (`mistralai/Mistral-7B-Instruct-v0.3`) | Version sucesora recomendada por la model card |
| Mistral-7B-Instruct-v0.1 | no disponible en la informacion | 8k | no disponible | Hugging Face | Version anterior, contexto menor |
| Mistral-7B-v0.2 (base) | 7,24B | 32k | no disponible | Hugging Face | Modelo base sin ajuste por instrucciones |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no incorpora mecanismos de moderacion; no es adecuado para entornos que requieran salidas filtradas o con guardrails sin capas adicionales.
- Riesgo de alucinacion: no se documentan tasas ni evaluaciones de fidelidad en la informacion disponible; como modelo generativo de 7B, puede producir contenido plausible pero incorrecto.
- Idiomas soportados no declarados: no hay garantia documentada de calidad multilingue fuera del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio es un espejo y su propia licencia no aplica a los pesos; debe atenderse a la licencia declarada por el repositorio original.
- El repositorio declara `inference: false`, por lo que no esta pensado para servir directamente desde ese endpoint; conviene usar el repositorio oficial `mistralai/Mistral-7B-Instruct-v0.2` o su sucesor v0.3.
- La tokenizacion con `transformers` puede no coincidir exactamente con la implementacion de referencia `mistral_common`; la model card invita a PRs para corregir esta discrepancia.
- Contexto de 32k: el coste de KV cache crece con la longitud, lo que puede limitar el despliegue en GPUs de 16-24 GB con secuencias muy largas.
- No hay informacion sobre sesgos conocidos en la documentacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/Mistral-7B-Instruct-v0.2
- Repositorio original: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Version sucesora: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Paper: https://arxiv.org/abs/2310.06825
- Blog de lanzamiento: https://mistral.ai/news/la-plateforme/
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
- Documentacion de chat templating: https://huggingface.co/docs/transformers/main/chat_templating
