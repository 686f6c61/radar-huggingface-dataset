# hosseinhabibi2004/LFM3-1.7B-fa

## Resumen

LFM3-1.7B-fa es una adaptación al persa del modelo LiquidAI/LFM3-1.7B, desarrollada por el usuario independiente hosseinhabibi2004. El trabajo amplía el tokenizador original con 3.000 tokens persas, aplica preentrenamiento continuado sobre 40 millones de tokens y posteriormente encadena supervisión fina (SFT con LoRA r=32) y dos etapas de optimización GRPO centradas en llamadas a herramientas y en el cumplimiento de restricciones de instrucción en persa.

El modelo resuelve un problema concreto: los modelos pequeños de la familia LFM3 tienen una cobertura limitada del persa, y esta variante busca mejorar la fluidez, la gramática y el seguimiento de instrucciones en ese idioma sin renunciar al soporte de tool calling. Se trata de un modelo de 1.728.869.120 parámetros, sin modo de razonamiento (non-thinking), entrenado con `enable_thinking=False` y pensado para respuestas cortas y conversacionales.

Es relevante para quienes necesitan un modelo compacto que quepa en una GPU de 8 GB y que ofrezca tool calling en persa, un nicho poco cubierto por los modelos multilingües generalistas. La licencia es lfm1.0, la misma del modelo base, y el repositorio ocupa 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de LiquidAI), requiere `trust_remote_code=True` |
| Parametros totales | 1.728.869.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | fa (persa), en (inglés) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors, con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1.700 millones de parámetros. El proceso de adaptación consta de cinco etapas documentadas. Primero se amplía el tokenizador con los 3.000 tokens persas más frecuentes de un BPE entrenado sobre texto web persa, manteniendo intactos todos los identificadores originales (128.033 filas de embedding). Después se aplica preentrenamiento continuado sobre 40 millones de tokens que combinan FineWeb-2 fa, FineWeb2-HQ, Wikipedia en persa, noticias tecnológicas, PDFs educativos (FinePDFs-edu), relatos persas, replay de inglés y replay de chat persa.

La supervisión fina se realiza con LoRA r=32 sobre 18,1 millones de tokens en una época, mezclando Persian-SFT-102K, un conjunto de instrucciones persas con restricciones verificables por código, function calling en inglés de apigen, las filas de entrenamiento de `phone-assistant-tools-fa` (triplicadas) con respuestas persas para casos sin llamada y de aclaración, diálogos de herramientas en persa y replay de inglés. Finalmente se ejecutan dos etapas GRPO con LoRA: una centrada en tool calling (200 pasos × 32 respuestas, recompensa de coincidencia exacta) y otra en restricciones de instrucción persa (200 pasos × 32 respuestas, con comprobadores de código y puertas de parada, idioma y repetición). Todas las etapas se fusionaron en los pesos finales y el entrenamiento se ejecutó en una única GPU de 8 GB.

## Capacidades

- Generación de texto conversacional en persa e inglés, orientada a respuestas breves.
- Seguimiento de instrucciones con restricciones explícitas en persa (por ejemplo, límite de palabras o prohibición de comas), verificadas durante el entrenamiento con comprobadores de código.
- Tool calling y function calling con el formato `<tool_call><function=name><parameter=key>value</parameter></function></tool_call>`, que el tokenizador del repositorio sabe parsear.
- Estilo asistente telefónico: llamadas a herramientas, respuestas de aclaración y respuestas sin llamada.
- Capacidades multilingües limitadas a persa e inglés.
- No dispone de modo de razonamiento: es un modelo non-thinking y debe invocarse con `enable_thinking=False` en la plantilla de chat.
- No se documentan capacidades de visión, audio ni agentes multi-paso autónomos.

## Casos de uso

- Asistente telefónico en persa: el modelo fue entrenado específicamente con `phone-assistant-tools-fa` y GRPO sobre llamadas exactas, por lo que encaja en flujos de atención telefónica donde hay que decidir entre invocar una herramienta o pedir aclaración.
- Chatbot de atención al cliente en persa con respuestas cortas: la etapa GRPO de instrucciones reduce la longitud media de respuesta a 31 tokens, adecuada para interfaces conversacionales concisas.
- Cumplimiento de restricciones de formato en persa: útil para generar respuestas con límites de palabras, sin puntuación concreta o con estilo controlado, gracias al entrenamiento con restricciones verificables.
- Integración de function calling en pipelines: el tokenizador parsea las llamadas a herramientas, lo que permite conectarlo a APIs externas (clima, reservas, consultas) en aplicaciones persas.
- Prototipado en hardware modesto: al entrenarse en una GPU de 8 GB y tener 1,7 mil millones de parámetros, sirve para desarrollar y probar asistentes en equipos de consumo.
- Investigación sobre adaptación lingüística de modelos pequeños: el repositorio documenta todas las etapas (tokenizador, CPT, SFT, GRPO) con métricas por etapa, lo que lo hace útil como referencia metodológica.
- Generación de texto educativo o divulgativo breve en persa, con la advertencia de que el modelo puede afirmar datos incorrectos con seguridad.

## Benchmarks y rendimiento

Datos publicados en la model card, con decodificación greedy y tamaños de muestra pequeños:

| Metrica | LFM3-1.7B base | + CPT | + SFT | + GRPO tools | Este modelo |
|---|---:|---:|---:|---:|---:|
| bpb fa_web (menor es mejor) | 0.980 | 0.786 | 0.791 | 0.794 | 0.797 |
| bpb fa_wiki | 0.886 | 0.748 | 0.750 | 0.751 | 0.754 |
| bpb english | 0.764 | 0.750 | 0.750 | 0.752 | 0.753 |
| MultiBLiMP-fa gramática | 0.835 | 0.900 | 0.905 | 0.892 | 0.897 |
| MMLU-fa (n=300) | 0.347 | 0.367 | 0.353 | 0.327 | 0.383 |
| IF-fa, todas las restricciones (n=100) | 0.55 | 0.50 | 0.55 | 0.48 | 0.82 |
| tools test (n=100) | 0.33 | 0.12 | 0.45 | 0.53 | 0.54 |
| tools test_unseen (n=99) | 0.212 | 0.192 | 0.232 | 0.343 | 0.343 |
| assistant panel pass (n=24) | 0.667 | 0.542 | 0.542 | 0.583 | 0.583 |
| assistant mean tokens | 124 | 66 | 58 | 67 | 31 |

Las mejoras más claras se dan en el cumplimiento de restricciones persas (0,55 a 0,82) y en tool calling sobre conjuntos no vistos (0,212 a 0,343). El autor advierte que los tamaños de muestra son pequeños.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 3,5 GB de pesos, más overhead de activaciones y caché KV; el entrenamiento se completó en una GPU de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 ofrecen margen amplio para lotes mayores.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más (RTX 3060 Ti, 3070, 4060 Ti, 4070, etc.), y con cuantización en 4 bits en GPUs de 6 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado con `transformers==5.20.2`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el uso de código personalizado puede complicar su conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Se recomienda decodificación greedy o temperatura baja (`temperature=0.1`, `repetition_penalty=1.1` según `generation_config.json`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-fa (este) | 1.728.869.120 | no disponible | fa, en | lfm1.0 | Adaptación persa con tool calling y GRPO |
| LiquidAI/LFM3-1.7B (base) | ~1,7 B | no disponible | multilingüe (cobertura persa limitada) | lfm1.0 | Punto de partida; peor bpb persa y menos tool calling |
| Modelos persas pequeños de la comunidad | no disponible | no disponible | fa | variable | No se dispone de datos verificables en la información proporcionada |

No se han encontrado en la información disponible comparativas con otros modelos persas de tamaño similar con datos verificables.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo a menudo afirma datos incorrectos con seguridad; no debe usarse para consejo médico, legal, financiero ni en sistemas críticos para la seguridad.
- No ha recibido entrenamiento de seguridad ni alineación más allá del que tuviera el modelo base.
- Es un modelo non-thinking: hay que pasar `enable_thinking=False` a la plantilla de chat; de lo contrario el comportamiento puede degradarse.
- Es obligatorio usar el tokenizador del repositorio; cargar el tokenizador original de LFM3 produce resultados incorrectos en persa.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio.
- Cobertura lingüística limitada a persa e inglés; el resto de idiomas no está garantizado.
- Los benchmarks tienen tamaños de muestra pequeños (n entre 24 y 300), por lo que las cifras deben tomarse con cautela.
- Licencia lfm1.0: conviene revisar sus términos antes de un uso comercial.
- El rendimiento en tool calling sobre conjuntos no vistos (0,343) sigue siendo modesto para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hosseinhabibi2004/LFM3-1.7B-fa
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de herramientas telefónicas en persa: https://huggingface.co/datasets/hosseinhabibi2004/phone-assistant-tools-fa
- Dataset original de herramientas telefónicas: https://huggingface.co/datasets/LiquidAI/phone-assistant-tools
- Licencia: https://huggingface.co/hosseinhabibi2004/LFM3-1.7B-fa/blob/main/LICENSE
