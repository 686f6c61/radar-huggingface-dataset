# mradermacher/Lino-01-Qwen3-4B-Instruct-2507-GGUF

## Resumen

Lino-01-Qwen3-4B-Instruct-2507-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generadas por mradermacher a partir del modelo `lino-watch/Lino-01-Qwen3-4B-Instruct-2507`, una variante "abliterated" (sin censura) derivada a su vez de Qwen3-4B-Instruct-2507. El modelo base cuenta con 4.022.468.096 parámetros (~4B) y está pensado para generación de texto conversacional en inglés.

El interés de esta publicación reside en ofrecer 12 cuantizaciones GGUF listas para uso con llama.cpp y motores compatibles, desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que permite desplegar el modelo en GPUs de consumo o incluso en CPU. Al tratarse de una versión abliterated, los rechazos del modelo original ante peticiones sensibles se han reducido, algo relevante para quienes necesitan un modelo local sin restricciones de contenido.

La licencia declarada es Apache 2.0, heredada del modelo Qwen3-4B-Instruct-2507 original, lo que facilita su uso comercial. La ficha de Hugging Face no documenta detalles de entrenamiento, idiomas adicionales ni benchmarks, por lo que buena parte de las especificaciones aparecen como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507; no se detalla en la model card) |
| Parámetros totales | 4.022.468.096 (~4B) según metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del repositorio GGUF |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | Inglés (etiqueta `language: en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones; el modelo original está en formato HF/transformers) |

Tamaños por cuantización (según la model card):

| Cuantización | Tamaño (GB) | Notas |
|---|---:|---|
| Q2_K | 1,8 | |
| Q3_K_S | 2,0 | |
| Q3_K_M | 2,2 | Calidad inferior |
| Q3_K_L | 2,3 | |
| IQ4_XS | 2,4 | |
| Q4_K_S | 2,5 | Rápida, recomendada |
| Q4_K_M | 2,6 | Rápida, recomendada |
| Q5_K_S | 2,9 | |
| Q5_K_M | 3,0 | |
| Q6_K | 3,4 | Calidad muy buena |
| Q8_0 | 4,4 | Rápida, mejor calidad |
| f16 | 8,2 | 16 bpw, sobredimensionada |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura ni el proceso de entrenamiento del modelo. La información disponible indica que se trata de una cuantización estática (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) del modelo `lino-watch/Lino-01-Qwen3-4B-Instruct-2507`, que a su vez deriva de Qwen3-4B-Instruct-2507 y ha sido modificado con técnicas de abliteration para eliminar los mecanismos de rechazo del modelo original (etiquetas `heretic`, `abliterated`, `uncensored`, `decensored`).

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste supervisado adicionales sobre la versión Qwen3. Tampoco se documentan innovaciones técnicas concretas más allá de la propia abliteration. El número total de parámetros (4.022.468.096) procede de los metadatos del Hub y coincide con el modelo base Qwen3-4B.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Conversaciones multi-turno mediante plantilla de chat del modelo base Qwen3-4B-Instruct-2507.
- El comportamiento con respecto a contenido sensible difiere del Qwen3 original debido a la abliteration: menor probabilidad de rechazo ante peticiones que el modelo base declina.
- Razonamiento, generación de código, matemáticas y tool calling: no se documenta explícitamente en la model card del repositorio GGUF; se heredarían teóricamente de Qwen3-4B-Instruct-2507, aunque no se verifican ni se detallan.
- Capacidades de agente y multi-step reasoning: no disponibles en la información proporcionada.
- Multilingüismo: la model card solo declara inglés (`language: en`).
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. Al derivar de la variante Instruct-2507 de Qwen3, no se indica soporte de las etiquetas think.

## Casos de uso

- Inferencia local en equipos de consumo: la cuantización Q4_K_M (2,6 GB) permite ejecutar el modelo en GPUs con 4-6 GB de VRAM usando llama.cpp u Ollama, adecuada para desarrollo offline.
- Prototipado de chatbots personales en inglés: el formato GGUF y la plantilla conversacional permiten montar un asistente conversacional multi-turno en local sin depender de APIs externas.
- Investigación sobre comportamiento de modelos abliterated: útil para estudiar cómo la eliminación de mecanismos de rechazo afecta a la tasa de rechazos, la calidad de respuesta y los sesgos antes y después de la abliteration.
- Pruebas de red-teaming controladas: evaluación de adherencia a políticas de seguridad en despliegues locales donde el operador quiere medir qué peticiones acepta o rechaza el modelo.
- Generación de texto en entornos con recursos limitados: la cuantización Q2_K (1,8 GB) permite ejecutar el modelo incluso en CPU o en GPUs integradas para tareas de baja latencia crítica como clasificación o resumen.
- Experimentación con cuantizaciones IQ frente a K-quants: la disponibilidad de IQ4_XS junto con Q4_K_S y Q4_K_M facilita comparar calidad (perplejidad) y velocidad en pipelines de evaluación.
- Despliegue en edge o en portátiles: Q3_K_S y Q3_K_M (2,0-2,2 GB) caben en sistemas con poca memoria y permiten asistentes de texto en local sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona una gráfica externa de perplejidad de ikawrakow donde se comparan tipos de cuantización, sin valores numéricos asociados al modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el overhead de contexto. Para Q4_K_M (2,6 GB), entre 3 y 4 GB de VRAM con contextos cortos; para Q8_0 (4,4 GB), entre 5 y 6 GB; para f16 (8,2 GB), más de 8 GB.
- GPU recomendadas:
  - f16: A100, H100, RTX 4090, RTX A6000.
  - Q8_0: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, RTX A5000.
  - Q5/Q6: GPUs con 4-8 GB de VRAM (RTX 3050 8 GB, RTX 3060, GTX 1660 Ti).
  - Q4_K_M / Q4_K_S: GPUs de 4 GB en adelante, incluidas GTX 1650, RTX 3050 6 GB o GPUs integradas con memoria compartida.
  - Q2_K / Q3: CPU con 2-4 GB de RAM libre o GPUs integradas.
- Cabida en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual con cuantizaciones Q4 en adelante; f16 requiere GPUs de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, Jan y cualquier runtime GGUF compatible; también es posible servir mediante vLLM, TGI o llama-cpp-python. El modelo base puede cargarse en transformers con safetensors, aunque este repositorio solo contiene GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Con 4B parámetros y Q4_K_M, en una RTX 4090 suele superarse el centenar de tokens por segundo, pero no hay datos oficiales en la model card para confirmarlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---:|---|---|
| Lino-01-Qwen3-4B-Instruct-2507-GGUF (este repo) | ~4B | No disponible | Apache 2.0 | Cuantizaciones estáticas GGUF de la variante abliterated; solo inglés |
| lino-watch/Lino-01-Qwen3-4B-Instruct-2507 | ~4B | No disponible en esta información | Apache 2.0 | Modelo base en formato HF del que derivan estas cuantizaciones |
| mradermacher/Lino-01-Qwen3-4B-Instruct-2507-i1-GGUF | ~4B | No disponible | Apache 2.0 | Cuantizaciones con imatrix/weighted del mismo modelo base (referenciado en la card) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en esta información | Apache 2.0 | Modelo original de Alibaba, con filtros de seguridad activos |

No se ofrecen comparativas de rendimiento con otros modelos porque la model card no publica benchmarks.

## Limitaciones y advertencias

- La abliteration reduce los mecanismos de rechazo del modelo original, por lo que puede producir contenido sensible, sesgado o inapropiado ante peticiones que el Qwen3 original rechazaría. No debe desplegarse en aplicaciones orientadas al usuario final sin filtros adicionales.
- Riesgo de alucinación: inherente a un modelo de 4B; no hay evaluación documentada de tasas de alucinación en esta model card.
- Idioma: la model card solo declara inglés (`language: en`); la calidad en castellano u otros idiomas no está verificada y puede degradarse notablemente.
- Contexto: la longitud de contexto máxima no se indica en la model card del repositorio GGUF, por lo que debe consultarse en el modelo base `lino-watch/Lino-01-Qwen3-4B-Instruct-2507` o en Qwen3-4B-Instruct-2507 antes de desplegar conversaciones largas.
- Licencia: Apache 2.0 declarada, con enlace a la licencia de Qwen3-4B-Instruct-2507; no se documentan restricciones adicionales en la model card, pero conviene revisar la licencia original de Qwen por si existieran condiciones de uso aceptable.
- El repositorio pesa 36,4 GB por incluir todas las cuantizaciones; en un uso real solo debe descargarse el archivo GGUF correspondiente.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma apreciable según las notas del autor ("lower quality" para Q3_K_M); para producción se recomienda Q4_K_M o superior.
- No hay información sobre sesgos conocidos del modelo abliterated ni sobre su comportamiento específico en tareas de seguridad; cualquier despliegue en producción debería ir precedido de una evaluación propia.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/mradermacher/Lino-01-Qwen3-4B-Instruct-2507-GGUF)
- [Modelo base lino-watch/Lino-01-Qwen3-4B-Instruct-2507](https://huggingface.co/lino-watch/Lino-01-Qwen3-4B-Instruct-2507)
- [Cuantizaciones i1 (imatrix) del mismo modelo](https://huggingface.co/mradermacher/Lino-01-Qwen3-4B-Instruct-2507-i1-GGUF)
- [Página de resumen de cuantizaciones del autor](https://hf.tst.eu/model#Lino-01-Qwen3-4B-Instruct-2507-GGUF)
- [Licencia de Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE)
- [README de referencia de TheBloke sobre archivos GGUF](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Gráfica de perplejidad de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas de Artefact2 sobre cuantizaciones GGUF](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Repositorio de peticiones de cuantización de mradermacher](https://huggingface.co/mradermacher/model_requests)
