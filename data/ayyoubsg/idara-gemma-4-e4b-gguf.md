# ayyoubsg/idara-gemma-4-e4b-GGUF

## Resumen

IDARA Gemma 4 E4B GGUF es una cuantización en formato GGUF de un modelo derivado de Gemma 4 E4B (variante instruct) de Google DeepMind, publicado por el usuario ayyoubsg en Hugging Face. El modelo ha sido ajustado mediante QLoRA para especializarse en selección de herramientas (tool calling) sobre un conjunto de 107 herramientas de un asistente de escritorio denominado IDARA, con peticiones en árabe, darija marroquí (en grafía árabe o latina), francés e inglés.

El repositorio incluye un archivo GGUF cuantizado en Q4_K_M de 5,3 GB y un archivo mmproj de 1,0 GB que habilita el procesamiento de imágenes. Los metadatos del Hub reportan 7.518.069.290 parámetros en los pesos completos y un tamaño total de repositorio de 6,3 GB. La relevancia del modelo reside en su especialización funcional para un asistente de escritorio multilingüe y en su empaquetado listo para ejecutarse con herramientas como Ollama o llama.cpp.

La licencia es Apache-2.0, heredada del modelo base. El modelo fue entrenado exclusivamente con ejemplos sintéticos generados por un modelo abierto (Gemma 4 26B-A4B), sin datos de conversaciones ni archivos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B) |
| Parámetros totales | 7.518.069.290 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (archivo publicado) |
| Idiomas soportados | árabe (ar), darija marroquí (ary), francés (fr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo + archivo mmproj para imágenes) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B instruct de Google DeepMind y se ha ajustado con QLoRA mediante Unsloth sobre 5.582 ejemplos sintéticos generados por Gemma 4 26B-A4B. El objetivo del ajuste es que el modelo seleccione correctamente la herramienta adecuada entre un catálogo de 107 herramientas del asistente de escritorio IDARA, incluyendo la opción de no invocar ninguna herramienta cuando la petición no lo requiere.

El repositorio distribuye el modelo completo en un único archivo GGUF cuantizado en Q4_K_M, junto con un archivo mmproj que conserva la capacidad de visión. No se dispone de información detallada sobre la configuración arquitectónica interna, el número total de tokens de entrenamiento ni la composición completa del dataset. No se menciona el uso de RLHF o DPO.

## Capacidades

- Selección e invocación de herramientas (tool calling / function calling) entre un catálogo de 107 herramientas del asistente IDARA.
- Detección de peticiones que no requieren ninguna herramienta (responde sin invocarla).
- Comprensión multilingüe de peticiones en árabe, darija marroquí (árabe o alfabeto latino), francés e inglés.
- Procesamiento de imágenes mediante el archivo mmproj incluido (la model card indica que no se han medido resultados de visión en este archivo).
- Generación de texto conversacional, heredada del modelo base Gemma 4 E4B instruct.
- Encaje con flujos de agentes de un solo paso: el modelo identifica la herramienta, pero la ejecución corre a cargo del programa anfitrión.

## Casos de uso

- Asistente de escritorio con control de herramientas: el modelo recibe peticiones del usuario en cualquiera de los cuatro idiomas y devuelve la herramienta apropiada del catálogo de 107, integrándose en el orquestador de IDARA que ejecuta la acción.
- Atención en darija marroquí: permite gestionar interacciones en una variante dialectal poco cubierta por modelos generalistas, tanto en grafía árabe como latina.
- Enrutado de intenciones en un pipeline de automatización: dado un mensaje del usuario, el modelo decide si corresponde invocar una herramienta y cuál, antes de pasar el control a la lógica de negocio.
- Despliegue local en equipos de usuario final: al estar en GGUF Q4_K_M (5,3 GB), puede ejecutarse en portátiles o estaciones de trabajo sin GPU de gama alta mediante Ollama o llama.cpp.
- Integración con herramientas de visión ligeras: el archivo mmproj permite habilitar la parte visual del modelo base para peticiones que incluyan imágenes, aunque su rendimiento en este aspecto no ha sido medido.
- Prototipado multilingüe de agentes: como base para desarrolladores que quieran ampliar o reemplazar el catálogo de herramientas y reentrenar el adaptador LoRA original.
- Evaluación comparativa de especialización: sirve como referencia para estudiar cómo un adaptador QLoRA sobre un modelo pequeño mejora la precisión de selección de herramientas frente al modelo base sin ajuste (0/107 frente a 89/107 en el conjunto de prueba del autor).

## Benchmarks y rendimiento

La model card reporta un examen propio consistente en 107 peticiones que requieren herramienta (una por herramienta) y 8 mensajes que no requieren ninguna, sin mostrar la lista de herramientas al modelo:

| Modelo | Herramienta correcta | Sin herramienta cuando no se necesita |
|---|---|---|
| Gemma 4 E4B sin ajustar | 0 / 107 | 8 / 8 |
| Adaptador antes de reducirlo | 98 / 107 | 7 / 8 |
| Este archivo Q4_K_M | 89 / 107 | 7 / 8 |

Con la lista de herramientas visible, el adaptador eligió la herramienta correcta 107/107 (frente a 92 del modelo base). Este dato no se volvió a medir sobre el archivo Q4_K_M. No se han medido capacidades de visión, conocimiento general ni escritura.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El archivo Q4_K_M ocupa 5,3 GB; sumando el mmproj (1,0 GB) el conjunto ocupa unos 6,3 GB en disco.
- VRAM estimada para inferencia solo de texto con Q4_K_M: alrededor de 6-7 GB, incluyendo overhead de contexto y caché KV.
- VRAM estimada con el mmproj habilitado: alrededor de 7-8 GB en función del tamaño de imagen y del contexto.
- GPU recomendadas: cabe en GPUs de consumo como RTX 4060 Ti (16 GB), RTX 4070, RTX 4090; también en A100, H100 o L40S para servir con mayor throughput.
- Opciones de despliegue: llama.cpp, Ollama (etiquetado como ollama en el repo), servidores GGUF compatibles con la API de Ollama/LM Studio y servidores GGUF con mmproj para visión.
- Latencia y throughput estimados: no disponible; dependen de la GPU y de la cuantización activa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayyoubsg/idara-gemma-4-e4b-GGUF (este) | 7.518.069.290 | no disponible | Tool calling sobre 107 herramientas en ar/ary/fr/en, cuantizado Q4_K_M con mmproj | Apache-2.0 | GGUF en Hugging Face, 0 descargas, 0 likes |
| unsloth/gemma-4-E4B-it (base) | no disponible en la información | no disponible | Modelo instruct generalista Gemma 4 E4B | Apache-2.0 | Hugging Face |
| ayyoubsg/idara-gemma-4-e4b-lora | no disponible | no disponible | Adaptador LoRA de este proyecto | Apache-2.0 | Hugging Face |
| Gemma 4 26B-A4B (generador del dataset) | no disponible | no disponible | Modelo abierto más grande usado para generar ejemplos | Apache-2.0 | Hugging Face |

No se dispone de comparación numérica con otros modelos de tool calling de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo identifica la herramienta; la ejecución corre a cargo del programa anfitrión.
- Sin la lista de herramientas visible, el modelo falla aproximadamente 1 de cada 6 veces (17 de 107 en el examen reportado): puede elegir una herramienta incorrecta o inventar un nombre.
- Se recomienda mostrar siempre la lista de herramientas y solicitar confirmación al usuario antes de acciones destructivas o de envío.
- La medición de precisión 107/107 con lista visible se realizó sobre el adaptador y no se ha repetido sobre el archivo Q4_K_M publicado.
- No se han medido capacidades de visión, conocimiento general ni escritura sobre este archivo.
- La cuantización Q4_K_M implica pérdida de precisión frente a pesos completos; no se ha cuantificado la degradación en el examen propio más allá del dato 89/107 frente a 98/107.
- El entrenamiento se realizó con 5.582 ejemplos sintéticos, por lo que pueden aparecer sesgos del modelo generador (Gemma 4 26B-A4B) y de la distribución de ejemplos inventados.
- El modelo está especializado en un catálogo concreto de 107 herramientas de IDARA: su rendimiento fuera de ese conjunto no ha sido validado.
- Licencia Apache-2.0, por lo que el uso comercial está permitido siempre que se respeten las condiciones de la licencia.
- El repositorio presenta 0 descargas y 0 likes, lo que indica escasa validación comunitaria en el momento de la consulta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ayyoubsg/idara-gemma-4-e4b-GGUF
- Adaptador LoRA de origen: https://huggingface.co/ayyoubsg/idara-gemma-4-e4b-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Modelo Gemma 4 de Google DeepMind: no disponible
