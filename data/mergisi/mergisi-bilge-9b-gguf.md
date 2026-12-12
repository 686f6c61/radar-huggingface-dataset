# mergisi/mergisi-Bilge-9B-GGUF

## Resumen

mergisi-Bilge-9B-GGUF es una cuantización no oficial en formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación tecnológica del estado turco). La conversión la firma el usuario independiente mergisi, autor de la aplicación OnDevice LLM, y no está afiliada ni respaldada por TÜBİTAK. El modelo original es un transformer decoder-only de 9.031.693.312 parámetros (aproximadamente 9B), entrenado para generación de texto en turco e inglés.

Se trata de un modelo base, no ajustado para seguir instrucciones de chat: continúa texto y puede producir información errónea o inventada. Su interés práctico radica en que la cuantización Q3_K_S reduce el peso a 4,12 GB, lo que permite ejecutarlo en hardware muy limitado, incluido un iPhone 15 Pro a unos 3-6 tokens por segundo en una compilación de prueba de la app del autor. Es, por tanto, una opción orientada a inferencia en dispositivo (on-device) para turco, no un modelo de propósito general para producción en servidor.

La relevancia actual es doble: por un lado, muestra el ecosistema de modelos abiertos turcos impulsado desde instituciones públicas; por otro, ilustra las limitaciones de las cuantizaciones agresivas (Q3) y de los modelos base sin alineación, que requieren prompting por few-shot y no admiten plantilla de chat estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base de lenguaje); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_S (capa de salida en Q6_K, tensores 1-D en F32); única variante publicada |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Bilge Community License 1.0 (TÜBİTAK Bilge Community License 1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo original es un transformer decoder-only de aproximadamente 9B parámetros, pero no detalla la arquitectura interna (número de capas, dimensión oculta, tipo de atención, uso de RoPE o GQA), el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del modelo base no se incluye en la información proporcionada, por lo que estos datos deben consultarse en BILGEM-AI/Bilge-9B-base.

La conversión a GGUF se realizó con llama.cpp (commit 7bc9394, parcheado localmente para escribir Q3_K_S directamente) a partir de los pesos en BF16, sin fine-tuning posterior. Un detalle técnico relevante: el campo `tokenizer.ggml.pre` se fijó a `ufakzeka`, el pre-tokenizador más cercano disponible en llama.cpp estándar. Esto cambia el tratamiento de los dígitos: el original agrupa de tres en tres (`1923` → `192`, `3`) y esta conversión los separa uno a uno (`1`, `9`, `2`, `3`). Se requiere una versión reciente de llama.cpp para cargar el modelo correctamente.

## Capacidades

- Generación de texto por continuación (completion) en turco e inglés; no es un modelo instruct.
- Razonamiento y conocimiento general limitados por su condición de modelo base y por la cuantización Q3_K_S.
- Capacidad de mantener un formato de pregunta-respuesta si se le proporcionan ejemplos few-shot en el prompt (por ejemplo, pares `Soru:` / `Cevap:`).
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso orientado a agentes.
- Capacidades multilingües limitadas a turco e inglés.
- No dispone de modo thinking, visión ni audio.
- Ejecución en dispositivo móvil (probada en iPhone 15 Pro mediante OnDevice LLM).

## Casos de uso

- Generación de texto en turco en dispositivos móviles: el tamaño de 4,12 GB en Q3_K_S permite ejecutar el modelo en un iPhone 15 Pro a 3-6 tokens por segundo, útil para borradores o respuestas cortas sin conexión.
- Asistentes de texto sin conexión en turco: con prompting few-shot se pueden obtener respuestas breves (mensajes de cumpleaños, sugerencias de recetas, explicaciones sencillas) en entornos sin red.
- Autocompletado y continuación de texto editorial: al ser un modelo base, encaja en tareas de continuación de párrafos y generación de borradores en turco donde no se requiere seguir instrucciones estrictas.
- Experimentación educativa con modelos abiertos turcos: sirve para estudiar el comportamiento de un modelo de 9B cuantizado a Q3 y comparar el efecto de la cuantización en la calidad del texto.
- Prototipado de aplicaciones on-device: desarrolladores que quieran validar pipelines de llama.cpp en móvil antes de invertir en modelos mayores o en infraestructura de servidor.
- Generación de contenido de formato libre con ejemplos: mediante plantillas few-shot se pueden producir respuestas con estructura fija (pregunta-respuesta, listas cortas) sin necesidad de fine-tuning.
- Investigación sobre tokenización: el cambio de pre-tokenizador (`ufakzeka`) y el distinto tratamiento de dígitos lo convierten en un caso práctico para estudiar el impacto de la tokenización en la calidad de la generación numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una velocidad de inferencia de aproximadamente 3-6 tokens por segundo en un iPhone 15 Pro con una compilación de prueba de OnDevice LLM, sin métricas de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,5-5 GB con la cuantización Q3_K_S (pesos de 4,12 GB más overhead de contexto y caché KV); el contexto efectivo depende de la longitud configurada, no especificada.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutar la cuantización Q3_K_S; para mayor comodidad, 8 GB o más.
- Cabe en GPU consumer: sí, en tarjetas con al menos 6 GB de VRAM; también en CPU y en dispositivos móviles (probado en iPhone 15 Pro).
- Opciones de despliegue: llama.cpp (recomendado, requiere versión reciente), llama-completion para completion puro, y cualquier frontend compatible con GGUF. La model card no menciona soporte verificado en Ollama, vLLM o TGI.
- Latencia y throughput: aproximadamente 3-6 tokens por segundo en iPhone 15 Pro según el autor; no se han publicado cifras para GPU o CPU de escritorio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparación rigurosa con alternativas. A continuación se indica lo que se conoce y lo que no:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mergisi-Bilge-9B-GGUF (este) | 9,03B | No disponible | Bilge Community 1.0 | GGUF Q3_K_S | Modelo base, turco e inglés, cuantización no oficial |
| BILGEM-AI/Bilge-9B-base | 9,03B | No disponible | Bilge Community 1.0 | Safetensors (BF16) | Modelo original del que deriva esta conversión |
| Alternativas de 7-9B en turco | No disponible | No disponible | No disponible | No disponible | No se dispone de información verificable en la documentación proporcionada |

No se han identificado en la información disponible modelos comparables de la misma categoría (modelos base turcos de 7-9B) con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de chat de forma fiable y puede generar información errónea o inventada; la propia model card lo advierte.
- La cuantización Q3_K_S es agresiva y puede degradar la calidad del texto respecto a los pesos BF16 originales; no se han publicado evaluaciones comparativas.
- El pre-tokenizador sustituido (`ufakzeka`) altera el tratamiento de los dígitos y puede afectar a la generación de números, fechas y cantidades.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar casos de uso con documentos largos.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está documentado y no debería asumirse.
- La licencia Bilge Community 1.0 es una licencia comunitaria con condiciones específicas (véanse LICENSE, NOTICE y TRADEMARK.md); es imprescindible revisarla antes de cualquier uso comercial, ya que puede incluir restricciones de atribución o de uso de marca.
- Esta conversión es no oficial y no está afiliada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM; el autor de la conversión es un tercero independiente.
- El soporte en la app publicada OnDevice LLM no está garantizado para este modelo: el autor indica que la compilación de prueba lo ejecuta, pero la versión publicada aún no lo soporta.
- No hay soporte nativo de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- Riesgo de sesgos: no se documenta la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de género, políticos o culturales.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mergisi/mergisi-Bilge-9B-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- App OnDevice LLM: https://apps.apple.com/app/id6761696880
- Sitio web de OnDevice LLM: https://ondevicellm.app/
- Repositorio de llama.cpp (requerido para la inferencia): https://github.com/ggml-org/llama.cpp
