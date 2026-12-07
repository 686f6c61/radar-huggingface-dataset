# AiRukua/kilat-small-150M-instruct

## Resumen

Kilat Small 150M MoE Instruct es un modelo de lenguaje conversacional de pequeno tamano desarrollado por Abdul Wahid Rukua (AiRukua). Se trata de la version post-entrenada del modelo base Kilat2.0-150M-MoE-Base, preentrenado desde cero sobre 10.000 millones de tokens de FineWeb-Edu. El modelo resuelve el problema de disponer de un asistente conversacional capaz de ejecutarse en hardware muy modesto, con solo 151,5 millones de parametros totales y 66,5 millones activos por token.

La arquitectura Kilat v2.0 Macro-Synergy combina tres innovaciones: un 50% de atencion con decaimiento exponencial global de coste O(1), un 50% de atencion latente MLA (Multi-head Latent Attention) y una capa MoE estilo DeepSeekMoE con Top-2 de 8 expertos mas uno compartido. El resultado es un modelo de aproximadamente 303 MB en BF16 con una cache KV 12 veces menor que la atencion multi-cabeza estandar (3,01 MB con N=2048 y B=1 en BF16).

Su relevancia actual radica en que demuestra que tecnicas de arquitectura eficiente propias de modelos grandes (MLA, MoE disperso, atencion sub-cuadratica) pueden aplicarse a escala de 150M de parametros, obteniendo un modelo alineado mediante SFT con NEFTune y DPO regularizado (RPO-DPO) que cabe en cualquier GPU de consumo e incluso en CPU. Esta orientado exclusivamente al idioma ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 50% atencion con decaimiento exponencial global O(1) + 50% atencion latente MLA, con capas MoE DeepSeekMoE Top-2/8 + 1 compartido |
| Parametros totales | 151.467.204 (151,5M) |
| Parametros activos | 66,5M por token |
| Longitud de contexto | no disponible (la model card menciona cache KV a N=2048, sin fijar contexto maximo oficial) |
| Tipos de cuantizacion | no disponible (pesos nativos en BF16; el repo no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Kilat v2.0 Macro-Synergy, un diseno hibrido que reparte la computacion de atencion entre dos mecanismos: por un lado, atencion con decaimiento exponencial global de complejidad O(1) respecto a la longitud de secuencia, que mantiene un estado recurrente compacto; por otro, atencion latente MLA (Multi-head Latent Attention), que comprime las claves y valores en un espacio latente de baja dimension. Esta combinacion reduce drasticamente la cache KV (12 veces menor que MHA estandar) y habilita inferencia con memoria muy contenida. Las capas de alimentacion hacia delante usan un esquema Mixture-of-Experts estilo DeepSeekMoE con 8 expertos enrutados, activacion Top-2 y un experto compartido adicional, de modo que solo 66,5M de los 151,5M de parametros se activan por token.

El preentrenamiento se realizo desde cero sobre 10.000 millones de tokens del dataset FineWeb-Edu. La fase de post-entrenamiento consta de dos etapas: primero un ajuste supervisado (SFT) con formato ChatML y la tecnica NEFTune (ruido en los embeddings durante el entrenamiento para mejorar la generalizacion conversacional), usando los datasets smol-smoltalk y everyday-conversations-llama3.1-2k; despues, una alineacion por preferencias con DPO regularizado (RPO-DPO) sobre ultrafeedback-binarized. El token de fin de secuencia es `<|im_end|>` (id 50258), preconfigurado en el `config.json` y en la configuracion de generacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles con formato ChatML.
- Razonamiento basico y explicaciones sencillas (el ejemplo de la model card incluye explicar la gravedad en dos frases).
- Conversacion con identidad definida (asistente llamado Kilat, creado por Abdul Wahid Rukua).
- Generacion con streaming mediante `TextStreamer` de transformers.
- Soporte de plantilla de chat via `apply_chat_template`.
- Inferencia con cache activada (`use_cache=True`) que aprovecha el estado de decaimiento global y la cache latente MLA.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional embebido: el modelo puede gestionar dialogos multi-turno con historial en formato ChatML y un consumo de memoria minimo (unos 303 MB en BF16), lo que lo hace adecuado para integrarse en aplicaciones de escritorio o moviles sin GPU dedicada.
- Prototipado rapido de chatbots: gracias a su tamano y a la compatibilidad con `transformers` y `apply_chat_template`, sirve para validar pipelines de conversacion completos antes de escalar a modelos mayores.
- Educacion y demos interactivas: puede responder preguntas sencillas de ciencia o cultura general en ingles, util para demos de IA en entornos con hardware limitado (portatiles, Raspberry Pi con suficiente RAM, CPU).
- Generacion de respuestas en entornos de bajos recursos: su cache KV de 3,01 MB a 2048 tokens permite servir muchas conversaciones concurrentes en una sola GPU de consumo o incluso en CPU con latencia aceptable.
- Filtrado y clasificacion ligera de texto: puede emplearse como generador de respuestas cortas o reformulaciones en pipelines de procesamiento de lenguaje natural donde el coste por inferencia es critico.
- Investigacion en arquitecturas eficientes: sirve como banco de pruebas reproducible para estudiar el comportamiento de MLA, decaimiento global y MoE disperso a escala pequena, con pesos abiertos y licencia permisiva.
- Base para fine-tuning especifico de dominio: al ser Apache 2.0 y tener solo 151,5M de parametros, es viable reentrenarlo o ajustarlo en una unica GPU para tareas concretas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 303 MB en BF16 para los pesos; en FP32 alrededor de 600 MB. La cache KV es de 3,01 MB con N=2048 y B=1 en BF16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona en GTX 1050 Ti, RTX 3050, RTX 4090, A100 o H100 sin problema. Tambien es viable en CPU.
- Cabe en cualquier GPU de consumo e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` y transformers >= 4.46.0), con soporte de `TextStreamer` para streaming. No se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El uso de `use_cache=True` esta recomendado por el autor para aprovechar el estado O(1) y la cache latente.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|---|
| Kilat Small 150M MoE Instruct | 151,5M | 66,5M | no disponible | Apache 2.0 | en | Hibrido MLA + decaimiento global + MoE |
| SmolLM2-135M-Instruct | 135M | 135M (denso) | 8K (aprox., segun model card publica) | Apache 2.0 | en (multilingue parcial) | Denso, sin MoE |
| Qwen2.5-0.5B-Instruct | 494M | 494M (denso) | 32K | Apache 2.0 | multilingue | Mayor capacidad, mas recursos |

La comparativa con SmolLM2 y Qwen2.5 se ofrece como referencia de categoria por tamano; no se dispone de resultados de benchmarks del modelo Kilat que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Modelo de 151,5M de parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparacion con modelos de mayor escala; propenso a errores en tareas complejas.
- Riesgo de alucinacion elevado en preguntas factuales, especialmente fuera de dominios vistos en FineWeb-Edu.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Entrenado sobre 10.000 millones de tokens, un volumen reducido que limita la cobertura de conocimiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.
- La longitud maxima de contexto no esta especificada oficialmente; la cache KV se ejemplifica a 2048 tokens, pero no se confirma el limite real.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad del modelo en produccion debe validarse con evaluaciones propias antes de desplegarlo.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/kilat-small-150M-instruct
- Modelo base: https://huggingface.co/AiRukua/kilat-small-150M
- Modelo base preentrenado (MoE): https://huggingface.co/AiRukua/Kilat2.0-150M-MoE-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset ultrafeedback-binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
