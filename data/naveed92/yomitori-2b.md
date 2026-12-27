# naveed92/yomitori-2b

## Resumen

Yomitori-2B es un modelo especializado en extracción de información estructurada a partir de páginas web en japonés. Desarrollado por el usuario naveed92, se trata de Qwen/Qwen3.5-2B (solo la parte de texto) con un adaptador LoRA de rango 16 fusionado, entrenado sobre 7.828 páginas web japonesas etiquetadas de doce tipos distintos. Recibe como entrada un HTML limpio y un JSON Schema, y devuelve un objeto JSON con un valor por campo, usando `null` para los campos que la página no declara.

El modelo resuelve el problema de convertir páginas web japonesas no estructuradas en datos estructurados fiables sin necesidad de reglas de scraping específicas por sitio. Es relevante porque alcanza un 93,6 % de valores declarados correctos, solo un 0,9 % de valores inventados y un 99,5 % de JSON válido sobre el conjunto de desarrollo de 444 páginas, métricas que lo sitúan como alternativa práctica a pipelines de extracción heurística.

La arquitectura subyacente es la de Qwen3.5-2B (transformador con decoder autorregresivo, ~2B parámetros, gestión de contexto no especificada en la información disponible), con soporte exclusivo para japonés como idioma de entrada y schemas con nombres de campo en inglés o japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador autorregresivo (decoder-only), base Qwen/Qwen3.5-2B, adaptador LoRA rango 16 fusionado |
| Parámetros totales | ≈2B (base Qwen3.5-2B; adaptador LoRA con 14,5 millones de pesos entrenados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ejemplo de servidor llama.cpp con `-c 8192`; no se especifica el contexto nativo) |
| Tipos de cuantización | 16-bit (FP16), Q8_0, Q4_K_M (GGUF en llama.cpp v1.2.0) |
| Idiomas soportados | Japonés (páginas web); schemas con nombres de campo en inglés o japonés |
| Licencia | Apache 2.0 (idéntica al modelo base) |
| Formato de pesos | Safetensors (modelo mergado, FP16), LoRA adapter (PEFT), GGUF (16-bit, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, del que se utiliza únicamente la parte textual, y añade un adaptador LoRA de rango 16 con 14,5 millones de pesos entrenados. El adaptador se ha fusionado en el modelo base en float16. El entrenamiento se realizó sobre 7.828 páginas web japonesas etiquetadas de doce tipos de página, con el objetivo de mapear HTML limpio y un JSON Schema a una salida JSON conforme al esquema.

Los datos de entrenamiento se limpiaron con la función `clean_html` del repositorio del proyecto (aún no público), que elimina scripts, estilos, navegación y atributos. El modelo se entrenó con un prompt fijo (mensaje de sistema y formato de usuario concretos) y con decodificación greedy, sin muestreo, hasta un máximo de 800 tokens nuevos. El bloque de razonamiento permanece desactivado: el modelo se entrenó con la respuesta abriendo en un bloque de razonamiento vacío, y ni el modelo publicado ni los ficheros GGUF permiten activar el modo de pensamiento. No se menciona uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Extracción de campos estructurados desde páginas web japonesas limpias según un JSON Schema proporcionado por el usuario.
- Generación de JSON válido conforme al esquema en más del 99 % de los casos (99,5 % en transformers, 99,8 % en GGUF).
- Manejo explícito de valores ausentes: devuelve `null` para los campos no declarados en la página.
- Interpretación de descripciones de campo en inglés o japonés para decidir la forma y el significado de cada valor.
- Normalización de formatos (por ejemplo, fechas a YYYY-MM-DD cuando la descripción del esquema lo indica).
- Soporte de tipos de campo: strings, enteros y arrays de strings; no se entrenó con objetos anidados.
- Conversación multi-turno mediante chat template (orientado al prompt de extracción).
- No dispone de tool calling, capacidades de agente, visión ni audio descritas.
- Modo de pensamiento desactivado de forma permanente (etiquetas think vacías en la respuesta).
- Uso directo con `transformers` (requiere versión que soporte Qwen3.5, probado con 5.27.1) y con llama.cpp v1.2.0 o posterior.

## Casos de uso

- Extracción de datos de páginas corporativas japonesas: dada una página de «会社概要» y un esquema con nombre, fecha de constitución y número de empleados, el modelo devuelve el JSON con los valores encontrados y `null` en los ausentes, sin reglas de scraping por sitio, gracias a la precisión del 93,6 % en valores declarados.
- Normalización de fichas de producto en comercio electrónico japonés: se pasa el HTML limpio de una ficha y un esquema con precio, SKU y disponibilidad; el modelo devuelve los campos normalizados, y los valores no presentes en la página quedan como `null`, evitando inventar datos.
- Ingesta de documentos regulatorios y administrativos nipones: el modelo permite convertir páginas de organismos públicos a JSON conforme a un esquema de compliance, con un 0,9 % de valores inventados, lo que reduce la necesidad de revisión manual.
- Pipeline de datos para investigación de mercado: procesamiento por lotes de miles de páginas japonesas con un esquema común para construir un corpus tabular, usando la versión GGUF Q8_0 (2,01 GB) en servidores llama.cpp con la misma precisión que el modelo original.
- Despliegue en entorno con recursos limitados: la versión Q4_K_M (1,29 GB) mantiene un 92,6 % de valores correctos y un 99,8 % de JSON válido, adecuada para ejecutar extracción en una GPU de consumo o en CPU con llama-server.
- Integración con LLM más grandes como extractor previo: el modelo puede actuar como paso de limpieza y estructuración sobre HTML japonés antes de pasar el JSON resultante a un modelo de razonamiento superior, reduciendo tokens de entrada.
- Extracción en entornos con requisitos de privacidad: al ser un modelo de 2B parámetros con licencia Apache 2.0, puede ejecutarse en infraestructura propia sin depender de APIs externas, cumpliendo requisitos de soberanía de datos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo de 444 páginas (decodificación greedy, máximo 800 tokens nuevos; GGUF con ajustes por defecto del servidor de llama.cpp):

| Fichero | Tamaño | Valores declarados correctos | Valores incorrectos | Valores omitidos | Valores inventados | JSON válido |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Adaptador (transformers) | — | 93,6 % | 4,1 % | 2,4 % | 0,9 % | 99,5 % |
| 16-bit | 3,78 GB | 93,5 % | 4,1 % | 2,4 % | 0,9 % | 99,5 % |
| Q8_0 | 2,01 GB | 93,6 % | 4,1 % | 2,4 % | 1,0 % | 99,8 % |
| Q4_K_M | 1,29 GB | 92,6 % | 4,9 % | 2,5 % | 0,8 % | 99,8 % |

Las métricas se calculan sobre los campos del esquema de cada página. Los ficheros 16-bit y Q8_0 igualan el rendimiento del modelo; Q4_K_M acierta aproximadamente un punto porcentual menos de valores declarados. No se han publicado resultados sobre el conjunto de test (marcado como TODO en la model card) ni sobre benchmarks generales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,8 GB para FP16, ~2,0 GB para Q8_0 y ~1,3 GB para Q4_K_M (tamaños de fichero de los GGUF publicados).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; GPU de consumo como RTX 3060, RTX 4060 o RTX 4090 funcionan sin problemas, así como A100, H100 o L4 en entornos de servidor.
- Compatibilidad con GPU de consumo: sí, en todas las cuantizaciones publicadas, incluidas GPUs de gama media con 4-6 GB de VRAM usando Q4_K_M o Q8_0.
- Opciones de despliegue: `transformers` (modelo mergado o base + LoRA con PEFT), llama.cpp v1.2.0 o superior con `llama-server` (necesario para los GGUF; versiones anteriores pueden no reconocer la arquitectura).
- Latencia y throughput: no disponibles. La decodificación recomendada es greedy con `temperature=0` y como máximo 800 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yomitori-2B | ≈2B | No disponible | Extracción JSON de páginas web japonesas | Apache 2.0 | Hugging Face (modelo mergado, LoRA, GGUF) |
| Qwen/Qwen3.5-2B (base) | ≈2B | No disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| Yomitori-2B LoRA (adaptador) | 14,5M entrenados | No disponible | Misma especialización sobre Qwen3.5-2B | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de extracción estructurada de japonés.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en japonés; su rendimiento en otros idiomas no está documentado.
- Solo procesa HTML ya limpio con `clean_html`; HTML en bruto es más largo y se aleja de la distribución de entrenamiento, lo que previsiblemente degrada la precisión.
- El JSON de salida sigue el esquema en más del 99 % de los casos, pero no en el 100 %: en producción hay que validar la salida.
- El esquema debe respetar el formato de entrenamiento: cada campo como `[type, "null"]` con descripción, todos requeridos, sin objetos anidados y listas como arrays de strings. Las descripciones de campo son determinantes para el resultado.
- El modo de pensamiento debe permanecer desactivado. Con el modelo base y el adaptador no se debe pasar `enable_thinking=True`; los ficheros GGUF llevan un chat template que impide activarlo.
- Riesgo de alucinación cuantificado en un 0,9 % (transformers) y 0,8-1,0 % (GGUF) de valores inventados sobre el conjunto de desarrollo; se recomienda revisión en dominios sensibles.
- Los resultados mostrados corresponden al conjunto de desarrollo; no se han publicado métricas sobre el conjunto de test.
- Requiere una versión de `transformers` compatible con Qwen3.5 (probado con 5.27.1) y, para los GGUF, llama.cpp v1.2.0 o posterior.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- La model card contiene avisos de borrador (TODO) indicando que aún falta completar la tabla de resultados en el test set y el repositorio del proyecto; el código de entrenamiento no está público todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naveed92/yomitori-2b
- Adaptador LoRA: https://huggingface.co/naveed92/yomitori-2b-lora
- Ficheros GGUF: https://huggingface.co/naveed92/yomitori-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto (pendiente de publicar): https://github.com/naveed92/ja-llm-post-training
- README en japonés: https://huggingface.co/naveed92/yomitori-2b/blob/main/README_ja.md
