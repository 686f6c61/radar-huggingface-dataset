# LZYYuBai/furina-4b

## Resumen

furina-4b es una cuantización en formato GGUF publicada por el usuario LZYYuBai, derivada del modelo base Qwen/Qwen3.5-4B de Alibaba Qwen. Está pensada para su uso con llama.cpp en aplicaciones de chat y roleplay en chino (zh), con etiquetas que la declaran compatible con endpoints y con el ecosistema llama.cpp. El repositorio tiene 7,2 GB y los metadatos del Hub indican 4.205.751.296 parámetros en los pesos completos.

La ficha es relevante porque documenta una variante comunitaria y cuantizada de un modelo de la familia Qwen3.5 orientada a conversación, con licencia mitnc-1.0 y acceso restringido (gated) que obliga a aceptar condiciones en Hugging Face antes de descargar. Al tratarse de una publicación de bajo perfil (11 descargas, 4 likes en el momento de la consulta), la información técnica disponible es limitada y muchos datos no están publicados.

El modelo es monolingüe declarado en chino según las etiquetas del Hub, lo que restringe su uso directo en castellano u otros idiomas sin una evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-4B; el Hub no detalla capa ni tipo de atención) |
| Parámetros totales | 4.205.751.296 (metadatos de pesos completos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (cuantizaciones específicas no detalladas en la información disponible) |
| Idiomas soportados | chino (zh) |
| Licencia | mitnc-1.0 (etiqueta `license:other` en el Hub) |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

No hay información publicada en el repositorio sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Lo único que se puede afirmar es que el modelo deriva de Qwen/Qwen3.5-4B, por lo que hereda la arquitectura y el entrenamiento de dicho modelo base, del que no se incluyen detalles en esta información.

El ajuste posterior (si lo hubo) está orientado a roleplay y chat según las etiquetas del Hub, pero no se documentan los datos ni el procedimiento de cuantización empleado con llama.cpp. Tampoco se describen innovaciones técnicas como decodificación especulativa, atención lineal o modo de razonamiento.

## Capacidades

- Generación de texto conversacional en chino, orientada a chat y roleplay.
- Soporte de conversaciones multi-turno (según la etiqueta `conversational`).
- Compatibilidad con endpoints y con el formato GGUF, lo que permite ejecución en llama.cpp.
- Capacidad de roleplay (etiqueta explícita en el Hub).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no documentadas: el campo de idiomas solo declara chino.

## Casos de uso

- Asistentes de chat en chino: el modelo está etiquetado como conversacional y puede mantener diálogos multi-turno; su tamaño de ~4,2 mil millones de parámetros permite ejecutarlo en hardware de consumo con cuantización GGUF.
- Personajes de roleplay y bots de entretenimiento: la etiqueta `roleplay` indica ajuste específico para interpretación de personajes, adecuado para demos interactivas.
- Prototipado local con llama.cpp: al ser GGUF y estar pensado para llama.cpp, permite pruebas rápidas en portátiles o estaciones de trabajo sin GPU dedicada.
- Integración en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere despliegue tras una API estilo OpenAI en entornos de desarrollo.
- Evaluación de modelos de la familia Qwen3.5 cuantizados: útil para comparar el impacto de la cuantización en calidad conversacional frente al modelo base.
- Aplicaciones educativas o de investigación en PLN en chino: como objeto de estudio de ajustes comunitarios sobre modelos Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 7,2 GB, lo que sugiere cuantizaciones de 8 bits o inferiores y posibles variantes múltiples; el detalle por fichero no está disponible.
- VRAM estimada: no disponible de forma oficial; con ~4,2 mil millones de parámetros, las cuantizaciones de 4 bits suelen ocupar alrededor de 2,5-3 GB y las de 8 bits en torno a 4,5-5 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- GPU de consumo: plausible en tarjetas con 8 GB o más de VRAM según la cuantización; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (declarado en la librería del Hub), y potencialmente servidores compatibles con GGUF; vLLM, TGI, Ollama u otros no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| furina-4b (LZYYuBai) | 4.205.751.296 | no disponible | zh | mitnc-1.0 | GGUF | Gated |
| Qwen/Qwen3.5-4B (base) | ~4B (referencia) | no disponible | no disponible | no disponible | no disponible | Público en Hub |
| Otras cuantizaciones GGUF de Qwen3.5-4B | ~4B | no disponible | no disponible | no disponible | GGUF | no disponible |

No hay modelos comparables adicionales identificados en la información proporcionada; las comparaciones de rendimiento no pueden establecerse sin benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; en modelos de ~4B orientados a roleplay el riesgo suele ser apreciable, pero no hay evaluación publicada.
- Idioma: solo chino declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia: mitnc-1.0 con etiqueta `license:other`; deben revisarse las condiciones exactas antes de uso comercial.
- Acceso restringido (gated): requiere solicitud y aceptación de condiciones en Hugging Face, lo que puede impedir la descarga automatizada en pipelines.
- Perfil comunitario: 11 descargas y 4 likes en la fecha de consulta; sin mantenimiento garantizado ni documentación técnica extensa.
- Contexto y cuantizaciones: longitud de contexto no documentada, lo que limita el diseño de aplicaciones que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/LZYYuBai/furina-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
