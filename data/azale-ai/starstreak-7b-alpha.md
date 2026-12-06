# azale-ai/Starstreak-7b-alpha

## Resumen

Starstreak-7B-α es un modelo de lenguaje de 7.241.732.096 parametros (aproximadamente 7,2 mil millones) obtenido mediante fine-tuning con QLoRA sobre HuggingFaceH4/zephyr-7b-alpha, que a su vez deriva de Mistral-7B. Lo desarrolla azale-ai (Hafidh Soekma Ardiansyah) y su objetivo es dotar de capacidades conversacionales en indonesio y en lenguas regionales de Indonesia (javanés, sundanés, malayo, entre otras) a un modelo base originalmente entrenado en ingles.

El modelo se publico en octubre de 2023 y se entreno sobre los datasets graelo/wikipedia y uonlp/CulturaX. Es relevante por su licencia CC0 1.0, que lo libera al dominio publico sin restricciones de uso comercial, y por cubrir un nicho linguistico poco atendido por los modelos multilingues generalistas: las lenguas tradicionales de Indonesia. La variante "α" (alpha) indica que se trata de la primera iteracion de la serie Starstreak.

Arquitectura transformer decoder-only heredada de Zephyr-7b-alpha (basada en Mistral-7B), con 7,2 mil millones de parametros densos y una ventana de contexto que, segun la familia base, se situa en torno a 32.768 tokens (no confirmado de forma explicita en la model card). El nombre "Starstreak" hace referencia al misil britanico de alta velocidad, una metafora del rendimiento que el autor atribuye al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B via Zephyr-7b-alpha) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita en la model card (la familia base Zephyr/Mistral soporta 32.768 tokens) |
| Tipos de cuantizacion | 4-bit (bitsandbytes, segun el ejemplo de la model card); fp16; otras cuantizaciones no documentadas |
| Idiomas soportados | en, id, jv, su, ms (tags de Hugging Face); la model card menciona ademas achinese, balines, banjar, basa banyumasan, bugines, gorontalo, madures, minangkabau, nias y tetum |
| Licencia | CC0 1.0 Universal (dominio publico) |
| Formato de pesos | safetensors, pytorch (transformers) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceH4/zephyr-7b-alpha, un transformer decoder-only de 7B parametros construido sobre Mistral-7B y ajustado con DPO (Direct Preference Optimization) por Hugging Face. Sobre esa base, azale-ai aplico fine-tuning con QLoRA, una tecnica de ajuste eficiente en parametros que congela los pesos originales y entrena adaptadores de bajo rango en 4 bits, lo que reduce drasticamente los requisitos de memoria durante el entrenamiento.

Los datos de entrenamiento provienen de dos fuentes: graelo/wikipedia y uonlp/CulturaX, orientadas a contenido enciclopedico y textual multilingue, con enfasis en indonesio y lenguas regionales. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo una fase adicional de RLHF o DPO tras el fine-tuning QLoRA. Tampoco se documentan innovaciones tecnicas propias mas alla de la adaptacion linguistica.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, indonesio y lenguas regionales de Indonesia.
- Razonamiento basico y respuesta a preguntas enciclopedicas, apoyado en el entrenamiento sobre Wikipedia y CulturaX.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system/user/assistant, heredado del formato de Zephyr.
- Capacidades multilingues limitadas a los idiomas listados; no se documenta soporte para castellano.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Generacion con decodificacion por muestreo (temperature, top_k, top_p) segun los ejemplos de la model card.

## Casos de uso

- Asistente conversacional en indonesio: el modelo puede mantener dialogos multi-turno en bahasa Indonesia y responder con un tono controlado mediante el mensaje de sistema, adecuado para prototipos de atencion al cliente en ese mercado.
- Preservacion de lenguas regionales: generacion y respuesta de texto en javanés, sundanés, malayo y otras lenguas tradicionales indonesias, util para proyectos de digitalizacion linguistica y educacion.
- Chatbot de consulta enciclopedica: al haberse entrenado sobre Wikipedia y CulturaX, puede responder preguntas factuales sobre cultura, historia y geografia de Indonesia en su idioma.
- Prototipado rapido en investigacion: su licencia CC0 permite experimentar sin restricciones legales, y su tamano de 7B con cuantizacion 4-bit facilita pruebas en una unica GPU.
- Generacion de contenido localizado: redaccion de textos, resumenes y respuestas en indonesio para webs o aplicaciones dirigidas a ese mercado.
- Base para fine-tuning posterior: al ser un modelo pequeno y de dominio publico, sirve como punto de partida para ajustes especificos en lenguas austronesias con QLoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14-16 GB en fp16 para los 7,2B parametros; alrededor de 5-6 GB con cuantizacion 4-bit (bitsandbytes), segun el ejemplo de la model card.
- GPU recomendadas: A100 o H100 para inferencia en fp16 con throughput alto; RTX 4090, RTX 3090 o RTX A6000 para fp16 en una sola tarjeta.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 8 GB o mas (por ejemplo RTX 3070/4060 Ti); en fp16 requiere 16 GB o mas (RTX 4080/4090).
- Opciones de despliegue: transformers con bitsandbytes (documentado), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Starstreak-7B-α | 7,2B | no disponible (base ~32k) | en, id, jv, su, ms | CC0 1.0 | Hugging Face |
| Zephyr-7b-alpha | 7,2B | 32.768 | principalmente en | MIT | Hugging Face |
| Mistral-7B | 7,2B | 32.768 | principalmente en | Apache 2.0 | Hugging Face |
| SeaLLM-7B (aprox.) | 7B | 4.096-8.192 | sudeste asiatico | no disponible | Hugging Face |

La ventaja diferencial de Starstreak-7B-α frente a Zephyr y Mistral es la cobertura de lenguas regionales indonesias y su licencia CC0, mas permisiva que MIT o Apache 2.0 en cuanto a restricciones de atribucion. Su desventaja es la falta de documentacion de benchmarks y de contexto explicito.

## Limitaciones y advertencias

- El idioma base del modelo es el ingles; el ajuste a indonesio y lenguas regionales puede degradar el rendimiento en ingles respecto al Zephyr original.
- La model card reconoce sesgos culturales y contextuales derivados de los datos de entrenamiento.
- Riesgo de alucinacion en preguntas factuales, especialmente fuera del dominio enciclopedico cubierto por Wikipedia y CulturaX.
- No se documenta la longitud de contexto efectiva; asumir la de la familia base sin verificacion puede provocar degradacion en contextos largos.
- No hay soporte documentado de tool calling, agentes ni vision, lo que limita su uso en pipelines agenticos.
- Aunque la licencia CC0 elimina restricciones de uso comercial, el modelo hereda posibles sesgos y limitaciones de Zephyr-7b-alpha, cuya licencia original era MIT; conviene revisar la procedencia de los datos de CulturaX.
- El modelo tiene muy poca traccion (50 descargas, 1 like) y no se ha actualizado su documentacion tecnicamente desde 2023, por lo que su mantenimiento no esta garantizado.
- No se han publicado evaluaciones independientes de calidad o seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/azale-ai/Starstreak-7b-alpha
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-alpha
- Dataset Wikipedia: https://huggingface.co/datasets/graelo/wikipedia
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Demo en Google Colab: https://colab.research.google.com/drive/1fn4WZMFeIiFH0h8auGgYBEugF0q0tKcL
- Demo en Hugging Face Space: https://huggingface.co/spaces/azale-ai/starstreak-chat
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
- Contacto: contact@azale.ai
