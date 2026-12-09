# AuroraSystem/Nelary-1.0-Magnesium-3B-GGUF-iMatrix

## Resumen

Nelary-1.0-Magnesium-3B-GGUF-iMatrix es una distribución de pesos cuantizados en formato GGUF del modelo multimodal AuroraSystem/Nelary-1.0-Magnesium-3B, desarrollado por Aurora System. Se trata de un modelo de 3.429.006.336 parámetros (aproximadamente 3,4 mil millones) construido sobre la familia Mistral 3 / Ministral con capacidades de visión (pipeline image-text-to-text), afinado específicamente para escritura literaria, escritura científica y diálogo en inglés y ruso.

El valor diferencial de esta publicación no reside en el modelo base, sino en el proceso de cuantización: los pesos de texto se han cuantizado con una matriz de importancia (importance matrix) recogida mediante `llama-imatrix` sobre 220 fragmentos de calibración (~512 tokens cada uno) de prosa rusa e inglesa de Aurora. Según el autor, esto mejora la calidad en anchos de bits bajos respecto a la cuantización convencional, lo que resulta relevante para desplegar un modelo multimodal de 3B en hardware de consumo.

La relevancia práctica es doble: por un lado, ofrece variantes desde IQ3_XXS (1,45 GB) hasta Q8_0 (3,65 GB), permitiendo ejecutar el modelo en GPUs de gama media o incluso en CPU; por otro, mantiene la licencia Apache 2.0 heredada del modelo base, lo que facilita su uso comercial. El proyector de visión no se incluye en este repositorio y debe obtenerse del repositorio GGUF original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Mistral 3 / Ministral), con proyector de visión independiente |
| Parametros totales | 3.429.006.336 (~3,4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, IQ4_NL, Q4_0, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (todas con importance matrix) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales del modelo base en BF16 |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo pertenece a la familia Mistral 3 / Ministral (etiquetas `mistral3`, `ministral`) y que es multimodal con pipeline image-text-to-text, lo que implica un transformer de lenguaje más un proyector de visión que mapea representaciones de imagen al espacio de tokens del modelo. El repositorio no detalla la arquitectura interna (número de capas, dimensiones, mecanismos de atención), por lo que esos datos se consideran no disponibles.

Respecto al entrenamiento, la model card no especifica el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Sí indica que el modelo base está "tuned for literary and scientific writing as well as dialogue", es decir, afinado para escritura literaria, científica y conversación. La innovación técnica destacable de esta publicación concreta es el uso de una importance matrix de `llama-imatrix` para la cuantización: se recogieron 220 fragmentos de calibración (~512 tokens) de prosa rusa e inglesa, y la perplejidad de calibración del modelo F16 resultante es de 4,875. La cuantización se realizó desde los pesos BF16 del modelo afinado con `llama-quantize --imatrix`.

## Capacidades

- Generación de texto en inglés y ruso, con especial énfasis en prosa literaria y escritura científica.
- Conversación multi-turno orientada a diálogo.
- Comprensión de imágenes (image-text-to-text) mediante el proyector de visión `mmproj-Nelary-1.0-Magnesium-3B-f16.gguf`, que debe obtenerse del repositorio GGUF del modelo base.
- Descripción y análisis de imágenes en el contexto de tareas de escritura (por ejemplo, describir una escena a partir de una fotografía).
- Capacidad bilingüe inglés-ruso, útil para traducción asistida y generación de contenido en ambos idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Escritura literaria asistida: el modelo está afinado específicamente para prosa creativa, por lo que puede generar relatos, descripciones de escenas y diálogos con estilo consistente, partiendo de una premisa o de una imagen de referencia.
- Redacción científica y técnica: adecuado para borradores de secciones, resúmenes de artículos y reformulación de texto técnico en inglés o ruso, gracias a su ajuste específico en escritura científica.
- Descripción de imágenes para accesibilidad: con el proyector de visión, puede generar descripciones textuales de fotografías o ilustraciones en inglés y ruso, útiles para alt-text o narración asistida.
- Atención al cliente bilingüe: al soportar diálogo multi-turno en inglés y ruso, puede gestionar conversaciones de soporte en ambos idiomas; la ventana de contexto no está documentada, por lo que conviene validar la longitud máxima antes de desplegarlo.
- Generación de contenido editorial bilingüe: redacción de artículos, boletines o publicaciones para audiencias angloparlantes y rusoparlantes con un único modelo, reduciendo la infraestructura necesaria.
- Despliegue en hardware modesto: las variantes IQ3_XXS (1,45 GB) e IQ4_XS (1,96 GB) permiten ejecutar el modelo en GPUs de consumo o en CPU mediante llama.cpp, lo que lo hace apto para prototipos locales, entornos sin GPU dedicada o aplicaciones de escritorio.
- Prototipado de asistentes multimodales: al combinar visión y generación de texto en un paquete GGUF ligero, sirve para validar pipelines de image-text-to-text antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclaman cifras de benchmark por cuantización y que solo se ha verificado la carga y la generación. El único dato numérico de calidad es la perplejidad de calibración del modelo F16: 4,875.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto): aproximadamente 1,5 GB con IQ3_XXS, ~2,0 GB con IQ4_XS o Q4_K_M, ~2,5 GB con Q5_K_M, ~2,8 GB con Q6_K y ~3,7 GB con Q8_0.
- El proyector de visión (`mmproj-...-f16.gguf`) añade VRAM adicional; su tamaño no está especificado en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores permiten ejecutar Q8_0 con holgura. En entornos profesionales, A100 o H100 no son necesarias para este tamaño, pero pueden usarse para servir muchas instancias en paralelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM para cuantizaciones Q3/Q4; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y otros runners compatibles con GGUF. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Nelary-1.0-Magnesium-3B (esta ficha) | ~3,4B | no disponible | Sí | en, ru | Apache 2.0 | GGUF |
| Mistral 7B Instruct | ~7,2B | no disponible en esta ficha | No | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-VL-3B | ~3B | no disponible en esta ficha | Sí | multilingüe | Apache 2.0 (según versión) | safetensors, GGUF |
| Llama 3.2 3B Instruct | ~3,2B | no disponible en esta ficha | No (la variante 11B sí) | multilingüe | Llama Community License | safetensors, GGUF |

La comparación se limita a categorías generales; no se dispone de datos de rendimiento comparativo publicados para este modelo. La ventaja principal de Nelary-1.0-Magnesium-3B frente a alternativas es su ajuste específico para ruso e inglés y su naturaleza multimodal en un tamaño de 3B, junto con la licencia Apache 2.0.

## Limitaciones y advertencias

- La calidad de escritura es subjetiva y el modelo puede producir errores factuales; no se han publicado evaluaciones cuantitativas de fidelidad.
- El modelo no está alineado en seguridad más allá de sus datos de entrenamiento, según declara el propio autor; no debe desplegarse en producción orientada al público sin capas adicionales de moderación.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado principalmente con prosa rusa e inglesa, es probable que tenga un sesgo cultural hacia esos contextos, pero no se documenta.
- Limitaciones de idioma: solo se declaran inglés y ruso; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada: conviene validar empíricamente el límite antes de usarlo en tareas de contexto largo.
- El proyector de visión no está incluido en este repositorio; sin él, las capacidades multimodales no funcionan.
- Las cuantizaciones de muy baja precisión (IQ3_XXS, IQ3_XS) pueden degradar la calidad; el autor solo ha verificado carga y generación, no calidad por cuantización.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B-GGUF-iMatrix
- Modelo base: https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B
- Repositorio GGUF del modelo base (contiene el proyector de visión): https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/AuroraSystem
- Repositorio de llama.cpp (herramienta de cuantización e inferencia): https://github.com/ggml-org/llama.cpp
