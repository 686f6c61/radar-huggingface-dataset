# dihazkawsar/Ember-1

## Resumen

Ember 1 es un modelo de lenguaje experimental de tipo Mixture-of-Experts (MoE) desarrollado desde cero por MD Hasnat Ibn Kawsar Dihaz en Bangladesh. Con 462,49 millones de parámetros totales (437,89M en el backbone y 24,60M en una cabeza especulativa DSpark/MTP), se posiciona en la categoría de small language model, pero incorpora elementos arquitectónicos propios de modelos mucho mayores, como atención dispersa comprimida (CSA2), memoria condicional por n-gramas (Engram) y predicción multi-token de 5 tokens.

El modelo adopta la arquitectura DeepSeek-V4.1-Flash (`deepseek_v41`), un esquema encoder-decoder causal con 12 bloques transformer (6 encoders y 6 decoders), 63 expertos enrutados más uno compartido con top_k=4, y una ventana de contexto nominal de 262.144 tokens alcanzada mediante YaRN 8x y recuperación jerárquica por bloques candidatos. El entrenamiento se realizó en cuatro etapas sobre 1.000 millones de tokens, seguido de extensión progresiva de contexto y un SFT multi-dominio de unas 5.200 conversaciones verificadas.

Su relevancia radica en explorar técnicas de modelos frontera (atención comprimida, MoE sin pérdida auxiliar, decodificación especulativa, memoria condicional) en un presupuesto de parámetros muy reducido y con licencia MIT, lo que lo convierte en un banco de pruebas interesante para investigadores, aunque con capacidades prácticas limitadas por su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (`deepseek_v41`): encoder-decoder causal con CSA2, MoE sin pérdida auxiliar y Engram |
| Parametros totales | 462,49M (437,89M backbone + 24,60M cabeza DSpark/MTP); el repo safetensors reporta 528,68M |
| Parametros activos | ~120M por token (4 expertos enrutados + 1 compartido de 64) |
| Longitud de contexto | 262.144 tokens (256K) via YaRN 8x + CSA2; `original_max_position_embeddings = 32768` |
| Tipos de cuantizacion | BF16 nativo; FP4 KV-cache QAT (E2M1/E4M3); GGUF de 1,5 a 16 bits en repo aparte |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF disponible en `dihazkawsar/Ember-1-GGUF` |

## Arquitectura y entrenamiento

La arquitectura combina 12 bloques transformer (6 encoders + 6 decoders) con `d_model = 512`, 8 cabezas de consulta y una única cabeza KV comprimida (MQA) con `head_dim = 64`. La capa MoE emplea 63 expertos enrutados más uno compartido, con top_k=4 y activación `sqrtsoftplus` junto a `noaux_tc` (sin pérdida auxiliar). Incorpora tablas Engram de memoria condicional por n-gramas en las capas 1 y 4 con un vocabulario comprimido de 99.092 entradas, y una cabeza especulativa DSpark de predicción multi-token de 5 tokens (`mtp.0.*`, 16 expertos enrutados, top_k=2) que permite decodificación especulativa.

El entrenamiento se estructuró en cuatro fases: (1) preentrenamiento desde inicialización aleatoria sobre 1.000 millones de tokens en H100 con BF16 y FP4 KV QAT, alcanzando `val_loss = 3,0033` y perplejidad 21,34; (1.5) extensión progresiva de contexto de 2K a 8K, 32K y 64K con YaRN 8x y poda jerárquica de candidatos CSA2 (`candidate_source_layer_id = 6`, bloques de 512x8) hasta 262.144 tokens; (2) SFT multi-dominio con unas 5.200 conversaciones verificadas, incluyendo destilación multi-profesor (Qwen4-35B-A3B, OrcaSAQ-2-Cyber-27B, MedGemma-2-E4B), datos de código, tool calling nativo con etiquetas DSML, prevención de alucinaciones y diseño web/UI, con entrenamiento dual en modo pensamiento y modo chat directo; y (3) entrenamiento de la cabeza DSpark con el backbone congelado (`backbone_max_diff = 0.0`).

## Capacidades

- Generación de texto conversacional multi-turno en inglés con plantilla de chat dual (modo pensamiento con etiquetas think y modo chat directo).
- Razonamiento y planificación guiada mediante destilación de profesores orientados a razonamiento.
- Generación y depuración de código (Python y otros), con datos de CodeFeedback y Magicoder.
- Tool calling nativo mediante el formato `<｜DSML｜ calls>`, entrenado con datasets de function calling de Hermes.
- Capacidades agénticas multi-paso y razonamiento con uso de herramientas.
- Prevención de alucinaciones y rechazo fundamentado (grounded refusal) entrenado con TruthfulQA y SQuAD v2.
- Diseño de interfaces: HTML, CSS, Tailwind, React y SVG.
- Conocimiento de dominio médico y de ciberseguridad por destilación de profesores especializados.
- Contexto largo de hasta 256K tokens con recuperación jerárquica CSA2.
- Decodificación especulativa acelerada mediante la cabeza DSpark de 5 tokens.

## Casos de uso

- Asistente conversacional ligero en inglés: el modelo puede gestionar diálogos multi-turno con plantilla de chat nativa y parada limpia de turnos, adecuado para chatbots de bajo coste en entornos con recursos limitados.
- Generación de código en pipelines de CI/CD: su soporte de tool calling y su entrenamiento en depuración permiten integrarlo como asistente de revisión o generación de parches en flujos automatizados, aunque conviene validar la salida.
- Agentes con uso de herramientas: el formato DSML y los datos de function calling lo hacen apto para prototipos de agentes que invocan APIs externas en tareas acotadas.
- Diseño de interfaces web: puede generar maquetas en HTML/CSS/Tailwind/React y gráficos SVG para prototipado rápido de frontend.
- Procesamiento de documentos largos en inglés: con 256K de contexto puede resumir o responder preguntas sobre documentos extensos, aunque la calidad en contextos muy largos no está validada con benchmarks.
- Investigación en arquitecturas eficientes: sirve como banco de pruebas reproducible (licencia MIT, pesos abiertos) para estudiar MoE, Engram, CSA2 y decodificación especulativa en un modelo pequeño.
- Filtrado y clasificación de contenido de ciberseguridad o médico en inglés: por su destilación de profesores especializados, puede usarse en tareas auxiliares de etiquetado, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de preentrenamiento: `val_loss = 3,0033` y perplejidad 21,34 sobre el corpus de 1.000 millones de tokens.

## Requisitos de hardware

- VRAM estimada: en BF16, el modelo de ~0,46B parámetros ocupa aproximadamente 1 GB de pesos; con el repo completo (528,68M) alrededor de 1,1 GB. Las cuantizaciones GGUF de 1,5 a 8 bits reducen el requisito por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 de 12 GB o superior permite inferencia en BF16 con contexto amplio. Para contextos de 256K, la caché KV FP4 y CSA2 reducen el coste, pero se recomienda GPU con 24 GB o más (RTX 4090, A100, H100) para servir ventanas largas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más usando GGUF cuantizado; en BF16 con 2 GB o más para contexto corto.
- Opciones de despliegue: transformers con `trust_remote_code`, vLLM (`--trust-remote-code`), llama.cpp y Ollama mediante los GGUF de `dihazkawsar/Ember-1-GGUF`, además de Unsloth según los tags.
- Latencia y throughput: no disponibles. La cabeza DSpark de decodificación especulativa está diseñada para acelerar la generación, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ember 1 | 462,49M (MoE, ~120M activos) | 256K | MIT | Hugging Face (safetensors + GGUF) | Arquitectura experimental DeepSeek-V4.1-Flash |
| Qwen2.5-0.5B | 494M (denso) | 32K | Apache 2.0 | Hugging Face, amplia integración | Denso, sin MoE ni contexto largo |
| SmolLM2-360M | 362M (denso) | 8K | Apache 2.0 | Hugging Face | Entrenado con más tokens, benchmarks públicos |
| Gemma 2 2B | 2,6B (denso) | 8K | Gemma license | Hugging Face | Mayor escala y rendimiento validado |

La comparación se basa en datos públicos de cada modelo; no se dispone de benchmarks de Ember 1 que permitan contrastar rendimiento directamente.

## Limitaciones y advertencias

- Modelo experimental entrenado solo con 1.000 millones de tokens, muy por debajo de los estándares de modelos de producción; la calidad esperada es limitada.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo elevado de alucinación por la escala reducida, pese al entrenamiento de rechazo fundamentado.
- El contexto de 256K es nominal; la calidad en ventanas muy largas no está validada con benchmarks.
- Requiere `trust_remote_code=True` por el código personalizado de la arquitectura `deepseek_v41`.
- Discrepancia entre los parámetros declarados en la model card (462,49M) y los del repo safetensors (528,68M); conviene verificar el conteo real antes de desplegar.
- Licencia MIT permite uso comercial, pero al ser un modelo experimental no se recomienda para producción sin evaluación propia.
- Sesgos no documentados; al entrenarse con destilación de profesores, puede heredar sesgos de esos modelos.
- El soporte de herramientas y agentes se basa en formatos específicos (DSML) que requieren adaptar el pipeline de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dihazkawsar/Ember-1
- Cuantizaciones GGUF: https://huggingface.co/dihazkawsar/Ember-1-GGUF
- Base preentrenada Stage-1: https://huggingface.co/dihazkawsar/Ember-1-Preview
