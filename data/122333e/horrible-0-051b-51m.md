# 122333e/horrible-0.051B-51M

## Resumen

`122333e/horrible-0.051B-51M` es un modelo de lenguaje de 51,5 millones de parámetros (51.475.968 pesos completos según los metadatos del Hub) publicado por el usuario 122333e bajo licencia Apache 2.0. Se distribuye en formato GGUF con `library_name: gguf` y bajo el pipeline de generación de texto, y su model card indica que se entrenó con menos de 2.000 millones de tokens. El autor lo etiqueta explícitamente con el descriptor "bad" y admite en la propia ficha que un modelo comparable de SupraLabs entrenado con 20.000 millones de tokens obtiene puntuaciones mejores, por lo que se trata de un experimento de bajo presupuesto de cómputo más que de un modelo de producción.

El interés práctico es doble: por un lado, sirve como referencia reproducible de qué rendimiento cabe esperar de un transformer pequeño entrenado con un presupuesto de tokens muy reducido (menos de 2B), y por otro es un caso útil para estudiar el suelo de calidad en tareas de generación de texto y conversación a nivel de decenas de millones de parámetros. El modelo está etiquetado solo para inglés (`en`), aunque el campo de idiomas del Hub figura como no disponible.

La relevancia actual es acotada: sus 304 descargas y 2 likes reflejan una adopción mínima, y el propio autor no lo recomienda frente a alternativas del mismo rango de tamaño. Es un artefacto útil para pruebas de cuantización, benchmarks de juguete y experimentos sobre el efecto de la mezcla de datasets SFT en modelos diminutos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (tipo exacto no disponible) |
| Parámetros totales | 51.475.968 (51,48 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF y ONNX; variantes concretas de cuantización no disponibles |
| Idiomas soportados | Inglés (`en` en la model card; campo de idiomas del Hub no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y ONNX (tamaño del repositorio: 0,6 GB) |

Datos adicionales: pipeline `text-generation`, etiqueta `endpoints_compatible`, etiqueta `not-for-all-adherents` implícita en `not-for-all-adverses` añadida por el autor, y soporte de despliegue en Ollama mediante una versión publicada en `ollama.com/122333e/50mmodel`.

## Arquitectura y entrenamiento

La información disponible no detalla el número de capas, dimensiones de atención ni si se emplearon técnicas como atención lineal, decodificación especulativa o mezclas de expertos; solo se conoce el recuento total de parámetros (51,5 M) y que el entrenamiento consumió menos de 2.000 millones de tokens. La model card enlaza varias decenas de datasets de dominio público utilizados para el entrenamiento, lo que indica una fase pre-entrenamiento sobre datos generales seguida de una fase de instrucción y conversación.

Los datasets citados por el autor son: `HuggingFaceFW/fineweb-edu`, `wikimedia/wikipedia`, `HuggingFaceTB/cosmopedia`, `HuggingFaceTB/finemath`, `sentence-transformers/natural-questions`, `mandarjoshi/trivia_qa`, `openai/gsm8k`, `meta-math/MetaMathQA`, `allenai/sciq`, `HuggingFaceTB/smoltalk`, `HuggingFaceH4/ultrachat_200k`, `HuggingFaceTB/everyday-conversations-llama3.1-2k`, `HuggingFaceH4/no_robots`, `teknium/OpenHermes-2.5`, `Open-Orca/SlimOrca`, `mlabonne/FineTome-100k`, `databricks/databricks-dolly-15k`, `yahma/alpaca-cleaned`, `garage-bAInd/Open-Platypus`, `allenai/tulu-3-sft-mixture`, `WizardLMTeam/WizardLM_evol_instruct_V2_196k`, `HuggingFaceH4/ultrafeedback_binarized`, `Magpie-Align/Magpie-Pro-300K-Filtered`, `LDJnr/Capybara` y `Open-Orca/OpenOrca`. La ausencia de detalle sobre hiperparámetros, número de épocas, tokenizador, secuencia de entrenamiento o uso de RLHF/DPO más allá de la presencia de datasets como `ultrafeedback_binarized` impide reconstruir el procedimiento exacto.

## Capacidades

- Generación de texto en inglés a partir de instrucciones y diálogo conversacional de un solo turno o pocos turnos.
- Razonamiento básico y respuesta a preguntas de conocimiento general, medido en los benchmarks publicados por el autor (BLiMP, SciQ, ARC easy, PIQA, HellaSwag).
- Aritmética elemental y problemas matemáticos de primaria, al haberse incluido `gsm8k`, `meta-math/MetaMathQA` y `HuggingFaceTB/finemath` en el entrenamiento.
- Conversación multi-turno en formato chat (la model card incluye un ejemplo de chat "cherry picked").
- Ejecución local en entornos muy limitados mediante GGUF (llama.cpp, Ollama) y exportación a ONNX.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Pruebas de humo en pipelines de despliegue local: con 51,5 M de parámetros y un GGUF de ~0,1 GB en cuantización de 4 bits, sirve para validar instalaciones de llama.cpp, Ollama o servidores OpenAI-compatible antes de pasar a modelos mayores.
- Investigación sobre leyes de escalado con presupuestos mínimos: el modelo permite comparar directamente el efecto de entrenar con menos de 2B tokens frente a un modelo del mismo tamaño entrenado con 20B (Supra-50M-Base), lo que resulta útil en estudios académicos sobre eficiencia de dados.
- Experimentos de destilación o ajuste fino (SFT/DPO) a muy bajo coste: el modelo cabe en una sola GPU de consumo, de modo que se puede reentrenar o adaptar en minutos para comprobar recetas de datos antes de aplicarlas a modelos de mayor tamaño.
- Generación de texto para aplicaciones de juguete y prototipos de interfaz: chatbots de demostración, generación de descripciones cortas o completado de texto en herramientas internas donde la calidad no es crítica.
- Banco de pruebas de cuantización y exportación: al ofrecer ONNX y GGUF, se puede usar para validar conversores, comprobar precisión frente a FP16 y medir degradación de calidad en tareas como BLiMP o PIQA.
- Evaluación de riesgos y seguridad en modelos pequeños: útil para estudiar cómo se comportan modelos con presupuestos de entrenamiento reducidos en cuanto a alucinación, toxicidad o adherencia a instrucciones, por ejemplo en ejercicios de red teaming académico sobre las etiquetas `not-for-all-audiences` y `bad` que acompañan al modelo.

## Benchmarks y rendimiento

El autor publica resultados propios en la model card para la versión FP16 y los compara con `SupraLabs/Supra-50M-Base` (50M de parámetros, entrenado con 20B tokens).

| Benchmark | 122333e/horrible-0.051B-51M (FP16) | Supra-50M-Base |
|---|---|---|
| BLiMP | 73,2 % | 76,3 % |
| SciQ | 66,7 % | 77,2 % |
| ARC easy | 42,4 % | 52,0 % |
| PIQA | 60,8 % | 62,0 % |
| HellaSwag | 27,5 % | 32,0 % |

Estas cifras son las únicas disponibles; corresponden a la versión FP16, no a las variantes GGUF u ONNX, y no se han publicado otros benchmarks (MMLU, GSM8K, HumanEval, etc.).

## Requisitos de hardware

- VRAM para inferencia en FP16: aproximadamente 0,1 GB de pesos más el overhead de activaciones; cabe con holgura en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) y hasta en CPU.
- GGUF de 4 bits: los pesos ocupan del orden de 0,03–0,05 GB, por lo que el modelo se ejecuta en Raspberry Pi, móviles y máquinas sin GPU.
- GPU recomendadas: innecesarias; cualquier GPU con más de 1 GB de VRAM es suficiente. A efectos comparativos, un modelo de 51 M es 100 veces menor que un 7B típico.
- Opciones de despliegue: llama.cpp, Ollama (el autor publica una versión en `ollama.com/122333e/50mmodel`), OnnxRuntime por la exportación ONNX disponible, y cualquier servidor compatible con la API de OpenAI si se envuelve sobre llama.cpp. No hay constancia de soporte en vLLM o TGI.
- Latencia y throughput: no disponibles; por tamaño se esperan decenas de miles de tokens por segundo en CPU moderna, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (HellaSwag / ARC easy / SciQ) | Disponibilidad |
|---|---|---|---|---|---|
| `122333e/horrible-0.051B-51M` | 51,5 M | No disponible | Apache 2.0 | 27,5 % / 42,4 % / 66,7 % | GGUF, ONNX, Ollama |
| `SupraLabs/Supra-50M-Base` | ~50 M | No disponible | No disponible | 32,0 % / 52,0 % / 77,2 % | Hugging Face |
| Pythia-70M (referencia habitual, datos no en la información proporcionada) | 70 M | 2.048 tokens (referencia externa) | Apache 2.0 | No disponible | Hugging Face |

La comparativa directa con `Supra-50M-Base` es la única con cifras de la información proporcionada: el modelo de SupraLabs supera a `horrible-0.051B-51M` en los cinco benchmarks reportados, con diferencias de hasta 10,5 puntos en SciQ y 9,6 puntos en ARC easy, a cambio de consumir 10 veces más tokens de entrenamiento.

## Limitaciones y advertencias

- Calidad intrínsecamente baja por diseño: el autor lo etiqueta como "bad" y admire que la versión entrenada con 10 veces más tokens lo supera en todos los benchmarks, con HellaSwag al 27,5 % (cerca del azar en un test de cuatro opciones).
- Alto riesgo de alucinación: con 51,5 M de parámetros y menos de 2B tokens, la cobertura factual y la coherencia a largo plazo son muy limitadas; la propia model card advierte de que el ejemplo de chat mostrado está seleccionado a mano ("cherry picked").
- Idiomas: el modelo se entrena solo en inglés; el campo de idiomas del Hub está vacío, por lo que no hay garantía de comportamiento en castellano ni en otras lenguas.
- Ventana de contexto: no documentada; los modelos de este tamaño suelen tener límites cortos (decenas a cientos de tokens), y no hay datos publicados.
- Licencia: Apache 2.0 permite uso comercial y redistribución siempre que se conserve el aviso de licencia y la atribución; no obstante, el modelo lleva las etiquetas `not-for-all-audiences` y `not-for-all-adherentes` de la Hub, que advierten de contenido inapropiado en el entrenamiento o en las salidas.
- Producción: no se recomienda su uso en sistemas con usuarios reales sin filtros de salida y sin revisión humana; el modelo no está diseñado para tareas de alta fiabilidad.
- Sesgos: no hay evaluación de sesgos ni de toxicidad publicada; los datasets empleados (`OpenHermes-2.5`, `OpenOrca`, `Magpie`, etc.) presentan sesgos documentados en la literatura, y a esta escala pueden amplificarse.
- La versión GGUF u ONNX puede degradar el rendimiento respecto a la FP16 evaluada; no se han publicado comparativas entre formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/122333e/horrible-0.051B-51M
- Versión en Ollama: https://ollama.com/122333e/50mmodel
- Modelo de referencia de SupraLabs: https://huggingface.co/SupraLabs/Supra-50M-Base
- Imagen de ejemplo de chat incluida en la model card: https://cdn-uploads.huggingface.co/production/uploads/683a1bafcd9194b03aacf83d/6HOTs6539npA_gXhDRKUz.png
