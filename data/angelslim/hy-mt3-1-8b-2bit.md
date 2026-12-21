# AngelSlim/Hy-MT3-1.8B-2bit

## Resumen

Hy-MT3-1.8B-2bit es un checkpoint QDQ (quantize-dequantize) en BF16 publicado por AngelSlim que contiene los pesos del modelo de traducción multilingüe Tencent Hy-MT3-1.8B ya cuantizados a 2 bits por peso y almacenados de nuevo en BF16. El modelo base, Hy-MT3, es la tercera generación de la familia de modelos de traducción multilingüe de Tencent, con 1.8B de parámetros en arquitectura densa HunYuanDenseV1 y soporte para 102 idiomas (38 heredados de Hy-MT2 y 64 nuevos).

La relevancia de este repositorio es práctica: permite desplegar un modelo de traducción de 1.8B en entornos con recursos muy limitados, ya que los pesos reales empaquetados a 2 bits ocupan aproximadamente una cuarta parte que el BF16 original. El modelo está pensado para traducción automática de calidad en dispositivos de borde y entornos con poca VRAM, manteniendo una degradación controlada respecto al modelo original.

El checkpoint se distribuye bajo licencia Apache 2.0 y está orientado a inferencia mediante llama.cpp con el tipo de cuantización `Q2_0C`, que requiere una rama específica (PR #19357) aún no fusionada en el maestro de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1ForCausalLM (`hunyuan_v1_dense`), transformer denso de 32 capas |
| Parametros totales | 1.791.080.448 (~1.8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits por peso (esquema uniforme de 4 niveles centrado en cero, familia SEQ / `Q2_0C`); checkpoint almacenado en BF16 |
| Idiomas soportados | 102 idiomas (38 heredados de Hy-MT2 y 64 nuevos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, checkpoint QDQ); GGUF real empaquetado en `AngelSlim/Hy-MT3-1.8B-2bit-GGUF` |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B emplea la arquitectura `HunYuanDenseV1ForCausalLM`, un transformer denso con 32 capas, dimensión oculta de 2048, 16 cabezas de atención y 4 cabezas KV (GQA con ratio 4:1), y un vocabulario de 120.818 tokens. No es un modelo MoE: todos los parámetros están activos en cada paso de inferencia. La familia Hy-MT3 incluye variantes de 1.8B, 7B y 30B-A3B-MoE, y este repositorio corresponde a la variante más pequeña.

El checkpoint de este repositorio no es un modelo entrenado desde cero, sino una cuantización post-entrenamiento de AngelSlim sobre los pesos BF16 de `tencent/Hy-MT3-1.8B`. Cada peso ha sido restringido a uno de cuatro niveles uniformes centrados en cero {-1.5, -0.5, 0.5, 1.5} multiplicados por una escala por bloque, lo que equivale a 2 bits por peso. Los pesos resultantes se almacenan de nuevo en BF16 para facilitar su conversión a GGUF mediante llama.cpp. El autor verificó empíricamente que el empaquetado real en `Q2_0C` reproduce el tamaño esperado y genera traducciones coherentes y correctas. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados ni si hubo etapas de RLHF o DPO.

## Capacidades

- Traducción automática multilingüe entre 102 idiomas, incluyendo 33 idiomas heredados de Hy-MT2 (chino, inglés, español, francés, alemán, italiano, portugués, vietnamita, malayo, indonesio, jemer, birmano, persa, gujarati, urdu, entre otros) y 64 idiomas nuevos, además de 5 dialectos y lenguas minoritarias chinas.
- Traducción con instrucciones (IFMTBench), es decir, traducción guiada por prompts con requisitos específicos de estilo o formato.
- Generación de texto general en el marco de un modelo causal de lenguaje.
- Soporte de plantilla de chat (`chat_template.jinja`) para formatear conversaciones.
- No se ha documentado soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio en la información disponible.
- No se ha documentado un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Traducción en dispositivos de borde: el modelo empaquetado a 2 bits ocupa aproximadamente 0.5 GB, lo que permite ejecutar traducción multilingüe en Raspberry Pi, móviles o portátiles sin GPU dedicada mediante llama.cpp con `-ngl 0`.
- Traducción de documentación técnica en pipelines de CI/CD: integrar el modelo en un script que traduzca ficheros Markdown o cadenas de recursos antes de cada release, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones.
- Atención al cliente multilingüe: desplegar traducción en tiempo real de mensajes de usuarios en 102 idiomas en un servidor modesto, reduciendo costes frente a APIs externas.
- Localización de contenido para comunidades minoritarias: el modelo cubre 5 dialectos y lenguas minoritarias chinas y 64 idiomas nuevos, lo que lo hace adecuado para proyectos de preservación lingüística o localización de contenidos hacia idiomas de bajos recursos.
- Traducción de correos y mensajes en aplicaciones de escritorio: al caber en memoria RAM convencional, puede embeberse en clientes de correo o mensajería para traducción offline sin enviar datos a la nube.
- Evaluación de cuantizaciones extremas: este checkpoint sirve como referencia para investigadores que comparan la degradación de calidad entre BF16, Q8, Q4_K_M y 2 bits en tareas de traducción, usando los benchmarks publicados en la model card.
- Traducción por lotes en entornos con GPU de gama baja: con una RTX 3060 o similar, el modelo puede procesar grandes volúmenes de segmentos en paralelo con un consumo de VRAM mínimo.

## Benchmarks y rendimiento

La model card publica resultados comparativos entre variantes de cuantización del mismo modelo base:

| Variante | FLORES-200 | NewLang | WMT26 | Minority | Translation | IFMTBench |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B bf16 | 82.15 | 73.21 | 70.39 | 60.88 | 71.66 | 68.34 |
| Hy-MT3-1.8B Q8 | 82.00 | 73.26 | 70.42 | 60.60 | 71.57 | 66.74 |
| Hy-MT3-1.8B Q4_K_M | 81.10 | 70.94 | 68.83 | 58.35 | 69.81 | 66.01 |
| Hy-MT3-1.8B 2bit (este repo) | 80.12 | 64.08 | 67.42 | 63.68 | 68.86 | 60.96 |
| Hy-MT3-1.8B 1.25bit | 80.06 | 63.08 | 67.11 | 62.74 | 68.25 | no disponible |

La variante de 2 bits pierde aproximadamente 2 puntos en FLORES-200 respecto a BF16, 9 puntos en NewLang y 7 puntos en IFMTBench, pero mejora ligeramente en Minority (63.68 frente a 60.88). Los datos de referencia del gráfico de la model card provienen del informe técnico de Hy-MT3 (tabla 2, columna GEMBA XX<=>XX de 33 idiomas y todos los pares).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos reales empaquetados a 2 bits ocupan aproximadamente 0.45-0.5 GB; con overhead de contexto y buffers de llama.cpp, el consumo total se sitúa en torno a 0.6-0.8 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; el modelo está diseñado para funcionar incluso en CPU con `-ngl 0`.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090) e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp con el tipo de cuantización `Q2_0C` (requiere la rama del PR #19357 o el GGUF ya empaquetado en `AngelSlim/Hy-MT3-1.8B-2bit-GGUF`). No se ha documentado soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor sugiere usar `llama-bench` para medirlos.
- Aceleración: el PR #19357 incluye aceleración KleidiAI SME2/dotprod en Arm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B bf16 | ~1.8B | no disponible | Apache 2.0 | Hugging Face (tencent/Hy-MT3-1.8B) | Referencia de calidad; ~3.6 GB en BF16 |
| Hy-MT3-1.8B Q8 | ~1.8B | no disponible | Apache 2.0 | Hugging Face | Degradación mínima; ~1.8 GB |
| Hy-MT3-1.8B Q4_K_M | ~1.8B | no disponible | Apache 2.0 | Hugging Face | Compromiso calidad/tamaño; ~1 GB |
| Hy-MT3-1.8B 2bit (este repo) | ~1.8B | no disponible | Apache 2.0 | Hugging Face (AngelSlim) | ~0.5 GB empaquetado; pérdida notable en NewLang e IFMTBench |
| Hy-MT3-1.8B 1.25bit | ~1.8B | no disponible | Apache 2.0 | Hugging Face (AngelSlim) | Aún más comprimido; sin datos de IFMTBench |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits produce una degradación medible: aproximadamente 2 puntos en FLORES-200, 9 puntos en NewLang y 7 puntos en IFMTBench respecto al modelo BF16. Para aplicaciones donde la calidad de traducción sea crítica, se recomienda usar Q8 o BF16.
- El checkpoint almacena pesos BF16 que ya han sido cuantizados-decuantizados; no es un modelo entrenado desde cero y no debe usarse para fine-tuning sin tener en cuenta este sesgo de cuantización.
- Para ejecutar el modelo es necesario compilar llama.cpp con el PR #19357, que no está fusionado en el maestro; el GGUF preempaquetado en `AngelSlim/Hy-MT3-1.8B-2bit-GGUF` evita este paso pero puede tener menor aceleración.
- No se ha documentado la longitud de contexto máxima del modelo, lo que limita su uso en documentos muy largos sin validación previa.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación en traducción ni comportamiento en idiomas de bajos recursos más allá de las métricas agregadas.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero se recomienda revisar los términos del modelo base original en `tencent/Hy-MT3-1.8B`.
- La plantilla de chat no incluye un prompt de sistema por defecto; el autor recomienda los parámetros de muestreo `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit
- GGUF empaquetado: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe técnico (arXiv): https://arxiv.org/abs/2611.27673
- GitHub de Hy-MT3: https://github.com/Tencent-Hunyuan/Hy-MT3
- GitHub de AngelSlim: https://github.com/Tencent/AngelSlim/tree/main
- PR de llama.cpp con Q2_0C: https://github.com/ggml-org/llama.cpp/pull/19357
- Sitio oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
