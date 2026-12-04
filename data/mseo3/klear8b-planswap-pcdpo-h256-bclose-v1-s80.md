# mseo3/klear8b-planswap-pcdpo-h256-bclose-v1-s80

## Resumen

klear8b-planswap-pcdpo-h256-bclose-v1-s80 es un ajuste fino por preferencias del modelo klear8b, un transformer denso de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) derivado de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. No es un modelo base nuevo, sino un checkpoint experimental resultante de un entrenamiento DPO con contraste de planes (plan-contrast DPO, abreviado pcdpo) aplicado sobre el modelo mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez es un SFT sobre la misma línea klear8b.

El objetivo del entrenamiento es alinear el cuerpo de la respuesta generada con el plan que la precede: se construyen pares donde el mismo cuerpo verificado por un juez se empareja con el plan que realmente lo sigue (elegido) frente a un plan de contraste (rechazado), de modo que el modelo aprenda a mantener coherencia entre el plan declarado y el contenido posterior. Se usaron 5.427 pares procedentes de un dataset privado, con beta 2.0, learning rate constante de 1e-6, normalización por media y sin término KL, durante 169 pasos (una época) en 4 GPU H200.

Es relevante ahora porque documenta una técnica poco habitual de DPO aplicada a la consistencia plan-cuerpo en modelos de 8B, un área activa en investigación sobre razonamiento estructurado y formatos de planificación. El checkpoint está pensado para investigación y evaluación comparativa, no como modelo de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3, según tag del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3, con 8.190.735.360 parámetros. El checkpoint se obtiene por DPO con contraste de planes: para cada par, el cuerpo de respuesta y (verificado por un juez) se presenta bajo el plan que efectivamente lo sigue como respuesta elegida, y bajo un plan de contraste como respuesta rechazada. La pérdida se calcula solo sobre el span de los primeros 256 tokens del cuerpo tras la cabecera del plan (fichero train_pcdpo_h256.parquet), con beta 2.0, learning rate constante de 1e-6, normalización de la DPO por media (plan_dpo_norm=mean), tokens de respuesta completos (plan_dpo_tokens=response) y sin término KL.

El entrenamiento usó 5.427 pares extraídos del dataset privado mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d), con 32 pares por paso, 1 época equivalente a 169 pasos, sobre 4 GPU H200 (configuración brewster, run pcdpo_h256_bclose). El código es mopdRL en el commit 8d0c8da5 (script train_plan_format_grpo.sh con replay de agente de respuesta fija). Los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto, y se publica un MANIFEST.md5 con el md5 de cada fichero, subido en último lugar. El modelo de inicialización y de referencia es el checkpoint A s800 (commit aecf3caa).

## Capacidades

- Generación de texto en formato de plan seguido de cuerpo de respuesta, que es el formato sobre el que se ha entrenado el ajuste.
- Coherencia plan-cuerpo: el objetivo explícito del DPO es que el cuerpo generado sea consistente con el plan declarado.
- Razonamiento estructurado por pasos, heredado del modelo base Qwen3 y del pipeline de SFT previo.
- Generación de código y matemáticas: capacidad esperable por herencia de Qwen3, aunque no se documenta de forma específica en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa un agente de replay de respuesta fija, lo que sugiere entrenamiento orientado a flujos agénticos, pero no se documenta una capacidad de agente general.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en alineación con DPO: el checkpoint sirve como referencia reproducible para estudiar el efecto del DPO con contraste de planes sobre la consistencia plan-cuerpo en modelos de 8B.
- Evaluación comparativa de formatos de planificación: permite medir si el cuerpo generado respeta el plan declarado frente al checkpoint de inicialización A s800 y frente al SFT previo.
- Generación de respuestas estructuradas con plan explícito: en pipelines internos donde se requiere que el modelo emita primero un plan y luego un cuerpo coherente, el ajuste está específicamente orientado a ese formato.
- Reproducción de experimentos: al publicarse el MANIFEST.md5 y la configuración de entrenamiento (beta, lr, pasos, tamaño de lote), es adecuado para replicar el experimento en entornos de investigación con 4 GPU H200.
- Estudio de la pérdida sobre spans parciales: el entrenamiento limita la pérdida a los primeros 256 tokens del cuerpo, lo que lo convierte en un caso útil para analizar el efecto de enmascarar el resto de la respuesta en DPO.
- Base para ajustes posteriores: al ser un checkpoint intermedio de una línea de experimentos (s800), puede servir como punto de partida para nuevos SFT o DPO en la misma familia klear8b.
- Docencia y divulgación: ejemplo práctico de pipeline FSDP a Hugging Face con fusión de pesos en bf16 y verificación por md5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 18-22 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, alrededor de 4-5 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100, A100 80 GB para inferencia en bf16 sin compromisos; A100 40 GB y RTX 4090 (24 GB) pueden alojar el modelo en bf16 con contextos limitados.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB solo mediante cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se genere primero la conversión a los formatos correspondientes (el repo solo publica safetensors en bf16).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-bclose-v1-s80 | 8,19 B | no disponible | Apache 2.0 | Hugging Face (24 descargas) | Checkpoint experimental de DPO con contraste de planes |
| Qwen3 8B (modelo de referencia de la familia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Base sobre la que se construye la línea klear8b |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | 8,19 B | no disponible | Apache 2.0 | Hugging Face | Modelo de inicialización y de referencia del DPO |
| mseo3/klear8b-planfmt-revmask-sft (dataset) | no aplica | no aplica | no disponible | Hugging Face (privado) | Origen de los pares de entrenamiento |

## Limitaciones y advertencias

- Modelo experimental de investigación: es un checkpoint intermedio de una línea de experimentos con nombre altamente específico (paso 80, brazo h256, variante bclose), no un modelo listo para producción.
- Sesgos conocidos: no documentados en la model card; al heredar de Qwen3 y de un SFT previo, arrastra los sesgos de esos modelos y de los datos de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento DPO sobre coherencia plan-cuerpo no garantiza veracidad factual.
- Limitaciones de contexto e idioma: no se especifican ni la ventana de contexto ni los idiomas soportados; no debe asumirse un contexto largo sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento es privado y no se detalla su procedencia, lo que puede afectar a la trazabilidad legal en producción.
- Caveat de producción: la pérdida se calcula solo sobre los primeros 256 tokens del cuerpo, de modo que el ajuste puede no cubrir la coherencia plan-cuerpo en respuestas largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo de inicialización; cualquier uso en producción requiere evaluación propia.
- Dependencia del formato: el modelo está entrenado para emitir un plan seguido de un cuerpo; fuera de ese formato su comportamiento puede degradarse respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-bclose-v1-s80
- Modelo de inicialización y referencia (A s800): https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/mseo3/klear8b-planfmt-revmask-sft
- Repositorio de código mopdRL (commit 8d0c8da5): no disponible como enlace directo en la información proporcionada
- Paper o blog del método pcdpo: no disponible
