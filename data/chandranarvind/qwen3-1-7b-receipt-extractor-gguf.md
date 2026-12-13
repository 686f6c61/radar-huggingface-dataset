# chandranarvind/qwen3-1.7b-receipt-extractor-GGUF

## Resumen

Qwen3-1.7B receipt extractor (GGUF) es una compilación cuantizada del ajuste fino `chandranarvind/qwen3-1.7b-receipt-extractor`, desarrollado por el mismo autor sobre la base `unsloth/Qwen3-1.7B`. El modelo resuelve una tarea muy concreta: convertir el texto OCR de un ticket de compra en JSON estructurado con líneas de artículo, subtotal, impuestos y total. Su relevancia radica en que permite ejecutar la extracción de forma completamente local en hardware de consumo, sin GPU ni API externa, lo que facilita el cumplimiento de requisitos de privacidad en el tratamiento de datos financieros.

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de 1.720.574.976 parámetros. El ajuste se realizó mediante LoRA (QLoRA, rango 16, 2 épocas) sobre 800 tickets del dataset CORD v2, y posteriormente se fusionó en los pesos base y se exportó a GGUF en tres niveles de cuantización (Q8_0, Q4_K_M y Q2_K). El autor recomienda Q4_K_M (1,11 GB), que alcanza 0,91 de exactitud total en 100 tickets de test retenidos, con un 100 % de JSON válido y unos 1,28 s por ticket en un MacBook con Apple Silicon.

La ficha se centra en el artefacto GGUF, que es el que se distribuye en este repositorio, aunque se menciona el adaptador original en GPU cuando aporta contexto sobre el rendimiento. El modelo está pensado exclusivamente para extracción de tickets a partir de texto OCR, no para visión directa ni para tareas generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B), ajuste fino con LoRA/QLoRA |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el benchmark usa `num_ctx` de 4096) |
| Tipos de cuantización | Q8_0, Q4_K_M, Q2_K |
| Idiomas soportados | en, id (según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el adaptador original) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1,7 mil millones de parámetros. Sobre esa base se aplicó un ajuste QLoRA con rango 16 durante 2 épocas sobre 800 tickets del dataset `naver-clova-ix/cord-v2`, utilizando la librería Unsloth. El adaptador resultante se fusionó en los pesos base de 16 bits y se exportó a GGUF en tres niveles de cuantización: Q8_0 (1,83 GB), Q4_K_M (1,11 GB) y Q2_K (0,78 GB).

El autor documenta un hallazgo técnico relevante: el adaptador original en GPU alcanza 0,97 de exactitud total, mientras que las builds GGUF usables se quedan en 0,90-0,91. Dado que Q8_0 y Q4_K_M puntúan igual, el autor descarta que la caída se deba a la cuantización de 4 bits y la atribuye a la ruta de exportación: el adaptador se entrenó sobre una base cuantizada a 4 bits (QLoRA) y se fusionó en pesos de 16 bits, por lo que los pesos fusionados difieren de aquellos contra los que se entrenó el adaptador. Como posibles correcciones se apuntan la fusión sobre los pesos base desquantizados a 4 bits o el entrenamiento sobre una base de 16 bits con LoRA estándar. No se documentan innovaciones como decodificación especulativa ni atención lineal.

## Capacidades

- Extracción de texto de tickets a JSON estructurado con las claves `items` (nombre, cantidad, precio), `subtotal`, `tax` y `total`.
- Salida en JSON válido: 100 % de JSON válido en las builds Q8_0 y Q4_K_M sobre el conjunto de test de 100 tickets.
- Manejo de valores nulos: rellena con `null` los campos ausentes en el ticket.
- Normalización de precios: interpreta números planos en la divisa del ticket (por ejemplo, 60.000 se trata como 60000).
- Modo thinking desactivable: el autor recomienda desactivar el razonamiento (`think: false` / `enable_thinking=False`) y usar decodificación greedy con temperatura 0.
- Idiomas: inglés e indonesio según la model card.
- No soporta visión: consume texto OCR, no imágenes de tickets.
- No se documenta soporte de tool calling, agentes ni multi-step reasoning más allá de la tarea de extracción.

## Casos de uso

- Extracción de tickets en dispositivos locales: procesar el texto OCR de un ticket en un portátil con Ollama y obtener JSON estructurado sin enviar datos financieros a ningún servicio externo, gracias a la build Q4_K_M de 1,11 GB y su ejecución offline.
- Contabilidad personal y gestión de gastos: integrar el modelo en una aplicación de escritorio que lea tickets escaneados y genere registros de gasto con líneas de artículo, subtotal, impuestos y total listos para exportar.
- Automatización de notas de gastos en pymes: desplegar el modelo en un equipo de oficina sin GPU para convertir lotes de tickets en JSON y alimentar una hoja de cálculo o un ERP, con un coste de inferencia nulo y sin dependencia de la nube.
- Cumplimiento y privacidad de datos: escenarios donde la normativa impide enviar información de compras a terceros; el modelo permite mantener todo el procesamiento en la máquina del usuario.
- Prototipado rápido de pipelines de document AI: usar la build GGUF con llama-cpp-python para validar la extracción de tickets antes de invertir en infraestructura GPU, con la misma interfaz de prompt que el adaptador original.
- Aplicaciones móviles o embebidas con llama.cpp: al ser un GGUF de 1,11 GB, puede integrarse en entornos con recursos limitados para extracción de tickets en el propio dispositivo, con latencias de alrededor de 1,3 s por ticket en Apple Silicon.
- Procesamiento por lotes en CPU: con 96 tokens/s en Q4_K_M, un equipo sin GPU puede procesar colas de tickets de forma secuencial con un rendimiento aceptable para volúmenes moderados.

## Benchmarks y rendimiento

Resultados del autor sobre 100 tickets de test retenidos de CORD v2, medidos en un MacBook Pro con Apple Silicon y Ollama, con temperatura 0, `num_ctx` 4096 y `num_predict` 512:

| Archivo | Tamaño | Total | Subtotal | Tax | Item-name F1 | JSON válido | s/ticket | tokens/s |
|---|---|---|---|---|---|---|---|---|
| Q8_0 | 1,83 GB | 0,90 | 0,93 | 0,97 | 0,852 | 100 % | 1,84 | 65 |
| Q4_K_M (recomendado) | 1,11 GB | 0,91 | 0,92 | 0,97 | 0,832 | 100 % | 1,28 | 96 |
| Q2_K | 0,78 GB | 0,00 | 0,00 | 0,00 | 0,000 | 0 % | 5,23 | 101 |

Comparación entre artefactos con el mismo conjunto de test y prompt:

| Artefacto | Total | Item-name F1 |
|---|---|---|
| Adaptador LoRA en GPU | 0,97 | 0,869 |
| GGUF Q8_0 en MacBook | 0,90 | 0,852 |
| GGUF Q4_K_M en MacBook | 0,91 | 0,832 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; la build Q4_K_M ocupa 1,11 GB en disco y puede ejecutarse en RAM. La Q8_0 ocupa 1,83 GB y la Q2_K 0,78 GB (aunque esta última es inutilizable).
- GPU recomendadas: no necesarias. El adaptador original en GPU alcanza 0,97 de exactitud, pero la build GGUF está pensada para CPU y Apple Silicon.
- Compatibilidad con GPU de consumo: el modelo cabe holgadamente en cualquier GPU de consumo con más de 2 GB de VRAM (por ejemplo, RTX 3060 o superiores), aunque el caso de uso principal es la ejecución en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/chandranarvind/qwen3-1.7b-receipt-extractor-GGUF:Q4_K_M`), llama-cpp-python y llama.cpp. El repositorio incluye un `Modelfile` con Q4_K_M y temperatura 0.
- Latencia y throughput: aproximadamente 1,28 s por ticket y 96 tokens/s con Q4_K_M en Apple Silicon; 1,84 s y 65 tokens/s con Q8_0. No se dispone de datos de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B receipt extractor (GGUF Q4_K_M) | 1,72 B | no disponible | 0,91 total, 100 % JSON válido | Apache 2.0 | Hugging Face, Ollama |
| qwen3-1.7b-receipt-extractor (adaptador GPU) | 1,72 B | no disponible | 0,97 total | Apache 2.0 | Hugging Face |
| qwen3-vl-2b-receipt-extractor | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| qwen3-1.7b-receipt-distilled-haiku | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa texto OCR de tickets; no acepta imágenes directamente. Requiere un paso previo de OCR.
- La exactitud desplegada (0,91) es inferior a la del adaptador original en GPU (0,97); el autor recomienda re-evaluar cualquier build sobre datos propios antes de usarla en producción.
- La cuantización Q2_K es inutilizable: 0/100 JSON válidos y 12 bucles infinitos en el benchmark del autor.
- El modelo está especializado en una única tarea; no es adecuado para generación de texto general, razonamiento ni código.
- Idiomas limitados a inglés e indonesio según la model card; no se documenta soporte de español.
- Riesgo de alucinación en campos ausentes o ilegibles del ticket; el prompt de entrenamiento indica usar `null`, pero no hay garantía en todos los casos.
- Es necesario usar exactamente el formato de prompt de entrenamiento y desactivar el modo thinking para reproducir los resultados del benchmark.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Qwen3 y del dataset CORD v2.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá del conjunto de test de CORD v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor-GGUF
- Adaptador original en GPU: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor
- Modelo destilado Haiku: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-distilled-haiku
- Modelo con visión: https://huggingface.co/chandranarvind/qwen3-vl-2b-receipt-extractor
- Repositorio con código y script de benchmark: https://github.com/chandranarvind/receipt-extraction-slm
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Modelo base Qwen3-1.7B (Unsloth): https://huggingface.co/unsloth/Qwen3-1.7B
