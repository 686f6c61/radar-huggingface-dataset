# merterbak/Mert-Bilge-9B-Instruct-TR-GGUF

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR-GGUF es la versión cuantizada en formato GGUF del modelo Kıvılcım-Bilge-9B-Instruct-TR, un modelo de lenguaje de 9.031.693.312 parámetros especializado en turco y ajustado para instrucciones y conversación. Lo publica el usuario de Hugging Face merterbak como trabajo comunitario independiente y deriva del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM. La model card aclara explícitamente que este trabajo no está afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM.

El modelo resuelve el problema de disponer de un LLM de instrucciones en turco ejecutable en local con llama.cpp, Ollama y LM Studio. Se distribuye en cinco cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) que cubren desde 5,5 GB hasta 18,1 GB, lo que permite desplegarlo en GPU de consumo o en CPU. La licencia es la Bilge Community License 1.0, una licencia comunitaria con condiciones específicas que deben revisarse antes de cualquier uso comercial.

La relevancia actual del modelo radica en su enfoque monolingüe en turco y en su compatibilidad directa con el ecosistema GGUF, lo que facilita la integración en aplicaciones de chat y generación de texto en producción sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (5,5 GB), Q5_K_M (6,4 GB), Q6_K (7,4 GB), Q8_0 (9,6 GB), BF16 (18,1 GB) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | GGUF (pre-tokenizer `llama-bpe`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismos de atención, etc.), ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. La model card remite a la página del modelo base Kıvılcım-Bilge-9B-Instruct-TR para obtener información sobre los datos y el método de entrenamiento.

Lo que sí se documenta es que el modelo deriva de Bilge-9B-Base (TÜBİTAK BİLGEM) y que esta versión GGUF se ha convertido con llama.cpp. Los archivos se publican con el ajuste de pre-tokenizer `llama-bpe` para garantizar compatibilidad con las versiones actuales de LM Studio, Ollama y llama.cpp. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en turco con formato de instrucciones y conversación multi-turno.
- Ajuste específico para chat e instrucciones (etiquetas de rol conversacional).
- Compatible con el formato Jinja de plantillas de chat en llama.cpp (`--jinja`).
- Ejecución local mediante llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de visión, audio, tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede gestionar diálogos multi-turno en turco con una ventana de contexto configurable (los ejemplos usan 8192 tokens), adecuado para soporte en mercados turcohablantes.
- Generación de texto en local sin conexión: al ejecutarse con llama.cpp u Ollama, permite aplicaciones de escritorio o servidores internos que no pueden enviar datos a APIs externas.
- Prototipado rápido de aplicaciones de chat en turco: la disponibilidad de cuantizaciones desde 5,5 GB facilita probar el modelo en portátiles con GPU de consumo antes de escalar.
- Traducción y redacción asistida en turco: el ajuste de instrucciones permite tareas de resumen, reescritura y generación de contenido en turco.
- Integración en pipelines de generación de documentación o contenido editorial en turco, con control de temperatura (`temperature=0.6`, `top_p=0.9`) para salidas estables.
- Experimentación académica con modelos derivados de Bilge-9B-Base: sirve como punto de partida para fine-tuning o evaluación comparativa en tareas en turco.
- Despliegue en entornos con recursos limitados: la versión Q4_K_M (5,5 GB) permite inferencia en GPU de 8 GB o en CPU con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q4_K_M ~5,5 GB de pesos (más overhead de contexto y KV cache); Q5_K_M ~6,4 GB; Q6_K ~7,4 GB; Q8_0 ~9,6 GB; BF16 ~18,1 GB.
- GPU recomendadas: no se especifican en la documentación. Por tamaño de pesos, Q4_K_M y Q5_K_M caben en GPU de consumo de 8-12 GB; Q8_0 requiere ~12-16 GB; BF16 requiere ~24 GB (por ejemplo, A10G, RTX 3090/4090 o superiores).
- Cabe en GPU de consumo: sí, en las cuantizaciones Q4_K_M, Q5_K_M y Q6_K en tarjetas de 8-12 GB; Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), LM Studio; también compatible con cualquier herramienta que soporte GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo comparte categoría (LLM de ~9B en GGUF, orientado a instrucciones) con otros modelos de tamaño similar, pero no se han encontrado en la documentación cifras que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR-GGUF | 9,03B | no disponible | bilge-community-1.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo monolingüe en turco: no se documenta soporte para otros idiomas, por lo que su uso fuera del turco no está garantizado.
- Riesgo de alucinación: como todo LLM de 9B sin benchmarks publicados, no hay evidencia documentada de su fiabilidad en tareas de razonamiento o conocimiento factual.
- Licencia restrictiva: la Bilge Community License 1.0 incluye condiciones específicas (ver LICENSE, NOTICE y TRADEMARK.md); es obligatorio revisarlas antes de cualquier uso comercial o redistribución.
- Aviso de no afiliación: el autor declara que el modelo es un trabajo comunitario independiente y no está vinculado a TÜBİTAK ni a TÜBİTAK BİLGEM.
- Sensibilidad a parámetros de muestreo: la model card advierte de que un `repeat_penalty` superior a 1.0 puede degradar la salida de tablas y fórmulas.
- Contexto no documentado: la longitud máxima de contexto no se especifica; los ejemplos usan 8192 tokens, pero no se confirma como límite oficial.
- Sin datos de entrenamiento ni arquitectura: la ausencia de información sobre el dataset y la arquitectura limita la evaluación de sesgos y capacidades reales.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR-GGUF
- Modelo base (Instruct-TR): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge Community: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
