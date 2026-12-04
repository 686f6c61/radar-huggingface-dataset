# fotiecodes/Turaco-gem-mt-en-wes

## Resumen

Turaco-gem-mt-en-wes es un modelo especializado en traduccion automatica de ingles (`en`) a pidgin camerunes (`wes`), desarrollado por Turaco Research sobre el modelo multimodal google/translategemma-4b-it. Forma parte de la familia Turaco, una iniciativa centrada en modelos de traduccion para lenguas africanas de bajos recursos. El ajuste se realizo mediante LoRA supervisado en BF16 sobre un corpus paralelo limpio de aproximadamente 25.000 pares de frases, y anade el codigo de idioma `wes` a la plantilla de chat nativa de TranslateGemma.

El modelo conserva la arquitectura multimodal del base (componentes de vision congelados, unos 4.300 millones de parametros en los pesos publicados) pero esta configurado con una ventana de contexto de solo 768 tokens y un maximo de 512 tokens durante el entrenamiento, lo que lo orienta a traduccion de segmentos cortos mas que a documentos largos. Segun la evaluacion interna del autor, es el mejor modelo de la familia Turaco hasta la fecha, aunque los propios autores advierten que las metricas provienen de un diagnostico de mismo corpus y no de un benchmark externo.

Su relevancia actual radica en cubrir un par de lenguas practicamente ausente en los sistemas comerciales, con un checkpoint abierto bajo terminos Gemma. No obstante, su alcance es acotado: direccion unica, corpus estrecho y ausencia de evaluacion externa verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base TranslateGemma 4B, familia Gemma 3); ajuste LoRA sobre el modelo completo |
| Parametros totales | 4.300.079.472 (pesos safetensors); clase base de aproximadamente 5B incluyendo componentes de vision |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens configurados; secuencia maxima de entrenamiento de 512 tokens |
| Tipos de cuantizacion | BF16 en el checkpoint principal; GGUF disponible en el repo; carga 4-bit via Unsloth recomendada para GPUs solo float16 (T4) |
| Idiomas soportados | Ingles (`en`) y pidgin camerunes (`wes`); direccion unica en → wes |
| Licencia | Gemma Terms of Use (uso comercial permitido sujeto a dichos terminos); no es Apache ni MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/translategemma-4b-it (revision `10042cb0e6e7fdce748996a71dc3dc432a4e0c89`), un transformer multimodal de la familia Gemma 3 orientado a traduccion, con torre de vision y capacidades image-text-to-text. El ajuste se realizo con LoRA supervisado en BF16 con rango 32 y alpha 32, sobre hardware NVIDIA A100-SXM4 de 40 GB. Las capas de vision se congelaron y no se evaluaron para pidgin camerunes.

Los datos provienen del dataset ya limpio `turaco-research/Turaco-NLLB-mt-en-wes-cleaned-dataset` (revision `b95e28f77b36200d7be67a49513457d9c1f1696e`), con 25.158 filas de entrenamiento, 1.335 de validacion y 1.354 de test. La configuracion incluye 2 epocas, learning rate 1e-4, micro-batch de 8 con acumulacion de gradiente de 4 (batch efectivo 32), optimizador adamw_torch_fused, scheduler coseno, perdida solo sobre la respuesta (response-only loss) y semilla determinista 42. La innovacion tecnica principal es la extension de la plantilla de chat de TranslateGemma: se anade `wes: Cameroon Pidgin` al mapeo de codigos de idioma y se preserva el prompt de traduccion de Google; el `chat_template.jinja` parcheado se incluye en el repositorio.

## Capacidades

- Traduccion de texto de ingles a pidgin camerunes en un unico sentido, con preservacion declarada de significado y tono.
- Generacion de texto conversacional en formato chat mediante la plantilla de TranslateGemma.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta especializado en traduccion.
- Capacidades multilingues limitadas al par en → wes; no se documenta cobertura de otros idiomas.
- Capacidades de vision: la arquitectura base las soporta, pero la traduccion de imagenes a pidgin camerunes no fue entrenada ni evaluada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Borradores de traduccion revisados en → wes: el modelo genera una primera version que un hablante nativo revisa, adecuado por su entrenamiento especifico en el par y su bajo coste frente a traductores comerciales.
- Localizacion de interfaces y contenidos de producto para el mercado camerunes: traduccion de cadenas cortas de UI, avisos y textos de marketing dentro del limite de contexto de 768 tokens.
- Investigacion en traduccion automatica de bajos recursos: el checkpoint y el dataset limpio permiten reproducir experimentos y servir de linea base para otros pares de lenguas africanas.
- Prototipado de sistemas de traduccion en produccion: el formato GGUF y la compatibilidad con text-generation-inference y endpoints facilitan despliegues rapidos para validar viabilidad antes de invertir en modelos mayores.
- Subtitulado y transcripcion de contenido audiovisual: traduccion de segmentos cortos de subtitulos ingleses a pidgin camerunes, donde la longitud de cada unidad encaja con la ventana del modelo.
- Atencion al cliente en contextos informales: traduccion de respuestas de soporte del ingles al pidgin para usuarios cameruneses, siempre con revision humana por tratarse de un dominio sensible.
- Enriquecimiento de corpus y anotacion asistida: generacion de traducciones candidatas para ampliar datasets paralelos, con filtrado posterior mediante metricas como chrF++ o TER.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre 1.354 ejemplos de test del mismo corpus (diagnostico de mismo origen, no benchmark externo):

| Metrica | Valor |
|---|---|
| chrF++ | 43,09 |
| SacreBLEU | 25,54 |
| TER | 71,18 |
| Copia de la fuente | 0,00 % |
| Salida vacia | 2,66 % |
| Ratio de longitud | 0,977 |

Los resultados de TuracoBench v1 y la revision por hablantes nativos estan pendientes. Los autores no describen el checkpoint como estado del arte hasta disponer de esas evaluaciones.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9-10 GB para los 4.300 millones de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en 4-bit: aproximadamente 3-4 GB, viable en GPUs de consumo.
- GPUs recomendadas: A100 40 GB para entrenamiento o inferencia de referencia; H100 para alto throughput; RTX 4090 y RTX 3090 para inferencia en BF16 o 4-bit.
- GPUs de consumo: cabe en tarjetas con 8 GB o mas en cuantizacion 4-bit; en T4 y otras GPUs solo float16 se recomienda la carga 4-bit de Unsloth.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp y Ollama mediante los pesos GGUF, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en Hugging Face).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Turaco-gem-mt-en-wes | 4,3B | 768 tokens | en → wes | Gemma Terms | Ajuste LoRA especifico; chrF++ 43,09 interno |
| google/translategemma-4b-it | ~5B (con vision) | No disponible | Multilingue amplio | Gemma Terms | Modelo base sin ajuste para wes; referencia de partida |
| NLLB-200 (variantes) | 600M-54B | 512 tokens | 200 idiomas, incluido wes | CC-BY-NC (segun variante) | Traduccion multilingue generica; el dataset Turaco deriva de NLLB |
| Modelos MT comerciales (p. ej. Google Translate) | No disponible | No disponible | Amplio | Propietaria | Cobertura de wes limitada o inexistente; sin pesos abiertos |

La comparacion con modelos de proposito general no es directa: Turaco esta especializado en un unico par de lenguas y no compite en tareas generales de razonamiento o codigo.

## Limitaciones y advertencias

- El corpus de entrenamiento es estrecho, ruidoso y sesgado a un dominio concreto, lo que puede producir traducciones poco naturales fuera de ese registro.
- El pidgin camerunes presenta variacion regional, dialectal y ortografica valida; el modelo puede imponer una variante concreta.
- Riesgo de copiar el texto ingles, omitir contenido, anadir informacion no soportada o abusar de frases familiares del dominio de entrenamiento.
- El codigo `wes` no estaba en el mapeo original de la plantilla de chat de TranslateGemma; la extension es un parche del autor.
- La traduccion de imagenes a pidgin camerunes no fue entrenada ni evaluada.
- Las metricas internas provienen del mismo corpus de origen y pueden sobreestimar la calidad real.
- No debe usarse como traductor unico en contextos medicos, legales, de emergencia, inmigracion o financieros.
- Licencia Gemma Terms of Use: el uso comercial esta permitido pero sujeto a restricciones y a la Gemma Prohibited Use Policy; no es un modelo Apache ni MIT. Aplican ademas los terminos del dataset de forma separada.
- El codigo del proyecto y los pesos tienen licencias distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fotiecodes/Turaco-gem-mt-en-wes
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/turaco-research/Turaco-NLLB-mt-en-wes-cleaned-dataset
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Paper referenciado (arXiv 2601.09012): https://arxiv.org/abs/2601.09012
- Repositorio de referencia en la model card: https://huggingface.co/turaco-research/Turaco-gem-mt-en-wes
