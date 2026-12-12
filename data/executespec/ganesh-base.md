# Executespec/ganesh-base

## Resumen

`ganesh-base` es un modelo de lenguaje causal de tipo transformer denso con 360.763.392 parámetros (360,8M), desarrollado por Navneet Prabhakar bajo la organización Executespec. Su característica principal es que se ha entrenado íntegramente desde cero (inicialización aleatoria, sin pesos heredados de otros modelos open-weight) sobre 13.550 millones de tokens, lo que lo convierte en un ejercicio de entrenamiento de un modelo fundacional compacto y reproducible.

El modelo está pensado como checkpoint base limpio para fine-tuning supervisado posterior en dominios especializados, como asistentes de enseñanza o tutores aumentados con herramientas. Incorpora etiquetas especiales para chat, razonamiento y tool calling, así como soporte para MCP (Model Context Protocol), lo que sugiere un enfoque orientado a agentes ligeros.

Con 4096 tokens de contexto, embeddings atados y una arquitectura GQA de proporción 4:1, es relevante para quienes investigan el entrenamiento de modelos pequeños desde cero y quieren una base con licencia Apache 2.0 sin dependencias de pesos de terceros. No obstante, se trata de un checkpoint base sin SFT, no de un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only), SwiGLU, GQA 4:1, QK-RMSNorm, RoPE |
| Parametros totales | 360.763.392 (360,8M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (`rope_theta = 100000.0`) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `safetensors`, repo de 2,9 GB) |

## Arquitectura y entrenamiento

`ganesh-base` es un transformer causal decoder-only con `d_model` de 1024, 24 capas, 16 cabezas de atencion y 4 cabezas KV (GQA con proporcion 4:1), dimension FFN de 3584 con activacion SwiGLU y embeddings atados (`tie_embeddings = True`, que representan el 90,7% de los pesos activos no-embedding). El vocabulario es de 32768 tokens, construido sobre `climbmix_32k.tiktoken` mas 9 tokens especiales de chat, pensamiento y herramientas. El contexto maximo es de 4096 tokens con RoPE y `rope_theta = 100000.0`.

El entrenamiento se realizo desde cero sobre 13.550 millones de tokens, con inicializacion aleatoria y cero parametros heredados. Emplea FlashAttention-2 causal nativo por segmento, con aislamiento de documentos y reinicio intra-documento de RoPE en cada `<|bos|>`. La model card no documenta fases de RLHF ni DPO, ni la composicion detallada del dataset. La loss de validacion de preentrenamiento reportada es 1,7238.

## Capacidades

- Generacion de texto causal en ingles con contexto de hasta 4096 tokens.
- Razonamiento conversacional multi-turno: la evaluacion interna reporta 73,7% de acierto por turno (140/190) y 11/40 dialogos completos de 4-5 turnos.
- Retencion de contexto: 80,0% de acierto en pruebas de 5 turnos.
- Chat de ensenanza: 94,0% de acierto por turno en la evaluacion de cuatro pilares.
- Matematicas basicas y aritmetica con formato BODMAS (tag `bodmas`), con errores en algebra aislada y problemas de palabras.
- Tool calling y soporte de MCP (Model Context Protocol), con etiquetas especiales dedicadas; el modelo falla en esquemas de herramientas no vistos.
- Etiquetas especiales de chat, pensamiento y herramientas (etiquetas think incluidas en el vocabulario).
- Capacidades multilingues: no disponibles; solo ingles.

## Casos de uso

- Fine-tuning supervisado para asistentes de ensenanza: el modelo parte de un checkpoint base limpio con buen rendimiento en chat de ensenanza (94,0% por turno), lo que lo hace adecuado como punto de partida para SFT en dominios educativos.
- Investigacion en entrenamiento desde cero: al no heredar pesos de terceros, sirve como referencia reproducible para estudiar el efecto de la escala de tokens (13,55B) en modelos de ~360M.
- Prototipos de agentes con tool calling: sus etiquetas especiales de herramientas y MCP permiten experimentar con pipelines de llamadas a funciones en entornos controlados, siempre que los esquemas sean vistos durante el fine-tuning.
- Tutoria conversacional multi-turno: su retencion de contexto del 80,0% en 5 turnos permite construir dialogos de soporte educativo acotados, aunque requiere validacion previa.
- Base para destilacion o preentrenamiento de dominio: al ser un base checkpoint, puede continuarse el preentrenamiento con corpus especializados (legal, medico, tecnico) antes del SFT.
- Evaluacion de tecnicas de atencion eficiente: el uso de FlashAttention-2 con aislamiento de documentos y reinicio de RoPE intra-documento lo hace util para estudiar estas variantes en modelos pequenos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Precision por turno (4 pilares, multi-turno no visto) | 73,7% (140/190) | 0 pasos de SFT |
| Dialogos completos 4-5 turnos | 11/40 | Evaluacion estricta |
| Chat de ensenanza (por turno) | 94,0% | Subconjunto de los 4 pilares |
| Retencion de contexto 5 turnos | 80,0% | Subconjunto de los 4 pilares |
| Loss de validacion de preentrenamiento | 1,7238 | Sobre 13,55B tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,72 GB solo para pesos (360,8M parametros); con overhead de activaciones y cache KV para 4096 tokens, el consumo realista ronda 1,5-2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 y similares; tambien en Apple Silicon via MPS (la model card usa `device="mps"`).
- Opciones de despliegue: el autor publica un runtime propio en `github.com/navneetprabhakar/inference` (clases `GaneshLM` y `GaneshTokenizer`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ganesh-base | 360,8M | 4096 | Apache 2.0 | Hugging Face | Entrenado desde cero, 13,55B tokens, solo ingles |
| SmolLM2-360M (Hugging Face) | ~360M | 8192 | Apache 2.0 | Hugging Face | Entrenado sobre billones de tokens, multilingue parcial, con SFT/DPO disponibles |
| Qwen2.5-0.5B (Alibaba) | ~494M | 32768 | Apache 2.0 | Hugging Face | Contexto largo, multilingue, ampliamente evaluado |
| TinyLlama-1.1B | ~1,1B | 2048 | Apache 2.0 | Hugging Face | Entrenado sobre 3T tokens, con variantes SFT |

Los datos de los modelos comparables proceden de conocimiento general y no de la informacion proporcionada; conviene verificarlos antes de usarlos en una decision.

## Limitaciones y advertencias

- Es un checkpoint base sin SFT: no es un asistente de produccion y falla en algebra aislada, problemas de palabras, recuerdo factico cotidiano bajo distraccion y esquemas de herramientas no vistos.
- Riesgo de alucinacion elevado en conocimiento factico, dado su tamano y escala de entrenamiento.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sesgos conocidos: la model card no documenta evaluaciones de sesgo ni de seguridad; al entrenarse desde cero, los sesgos del corpus son desconocidos.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a las notas de licencia de los datasets de origen en la documentacion del repositorio; conviene revisarlas.
- Sin soporte documentado para cuantizacion GGUF ni para motores de inferencia estandar (vLLM, TGI), lo que limita su despliegue en produccion.
- Repositorio con 0 descargas y 0 likes: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Executespec/ganesh-base
- Organizacion Executespec: https://huggingface.co/Executespec
- Codigo y runtime de inferencia: https://github.com/navneetprabhakar/inference
