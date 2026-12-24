# cyttic/exp42-ctc-real-aug-k3p-seed44

## Resumen

`exp42-ctc-real-aug-k3p-seed44` es un checkpoint experimental de reconocimiento de texto manuscrito (HWR) publicado por el usuario `cyttic`. Se trata de un modelo tipo ViT (Vision Transformer) con cabeza CTC, entrenado desde cero ("finetune from scratch") sobre 83 líneas reales del dataset Pinkas y con aumento de datos activado durante el entrenamiento. El identificador interno del run es `vit_real_aug_k3p_s44` (semilla 44) y forma parte del piloto `exp42` del autor.

El modelo resuelve un problema muy concreto: la transcripción de líneas manuscritas procedentes de documentos históricos del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Su relevancia es acotada: es un artefacto de investigación con 87.279.756 parámetros de pesos completos y 0,3 GB de repositorio, pensado para reproducir un experimento concreto y no para uso general en producción.

Los resultados reportados por el autor son modestos: sobre 3 páginas de desarrollo (108 líneas, contraste extendido y decodificación greedy) obtiene un CER de 0,3546 y un WER de 0,8562. La licencia CC-BY-NC-SA-4.0 impide explícitamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto manuscrito en línea |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un ViT (Vision Transformer) que procesa imágenes de líneas manuscritas y produce una secuencia de caracteres mediante decoding CTC (Connectionist Temporal Classification), lo que evita la necesidad de segmentar previamente los caracteres o las palabras. El checkpoint corresponde al run `vit_real_aug_k3p_s44`: semilla 44, entrenamiento desde cero y "k3p", que probablemente indica el número de páginas adaptadas (3 páginas del dataset Pinkas, según la model card).

El entrenamiento utiliza 83 líneas reales del Pinkas Dataset con aumento de datos activado a través de `exp42_pinkas/pinkas_augment.py`. El dataset Pinkas (Rabaev et al., Zenodo 2019, CC-BY-4.0) contiene textos manuscritos históricos, por lo que el modelo está especializado en escrituras antiguas. No se dispone de información sobre número de tokens, técnica de optimización, RLHF/DPO o innovaciones tipo decodificación especulativa o atención lineal. No se ha informado de validación formal, ablation ni comparación con baselines.

## Capacidades

- Reconocimiento de texto manuscrito (image-to-text) en imágenes de líneas.
- Decodificación CTC que evita la alineación manual caractere-a-píxel.
- Especialización en documentos históricos del Pinkas Dataset (manuscrito antiguo).
- Robustez parcial frente a variaciones mediante el pipeline de aumento de datos `pinkas_augment.py`.
- No tiene capacidades de generación de texto libre, razonamiento, visión general, tool calling, agentes, thinking mode ni multilingüismo generalizado.
- Sin soporte documentado de function calling, tool use ni uso en pipelines de RAG.

## Casos de uso

- Transcripción de líneas manuscritas en archivos históricos: el modelo puede recibir recortes de líneas del Pinkas Dataset y devolver la secuencia de caracteres correspondiente, lo que ya fue validado en el conjunto de desarrollo (CER 0,3546 / WER 0,8562).
- Investigación reproducible en HWR: sirve como baseline experimental con semilla fija (44) y pipeline de aumento de datos reproducible para comparar arquitecturas ViT-CTC o estrategias de adaptación por páginas.
- Preprocesado de corpus culturales y bibliotecas digitales: transcripción asistida de manuscritos digitalizados para indexación posterior, aunque con revisión humana obligatoria dada la tasa de error elevada.
- Generación de datos etiquetados: las predicciones del modelo (`dev_predictions.tsv`) pueden usarse como pseudoetiquetas para entrenar o calentar otros sistemas de OCR, siempre dentro de la licencia no comercial.
- Experimentos de adaptación de dominio: el balanceo `k3p` (3 páginas adaptadas) permite estudiar el efecto del número de páginas de adaptación en el rendimiento del receptor CTC.
- Estudio de estrategias de aumento de datos: el script `pinkas_augment.py` permite variar y evaluar transformaciones de imagen orientadas a manuscritos históricos en un entorno controlado.
- Comparativa de decodificación: permite evaluar decoding greedy frente a búsqueda (beam, lexicon) sobre un conjunto de desarrollo conocido.

## Benchmarks y rendimiento

El autor reporta resultados sobre 3 páginas de desarrollo (108 líneas, contraste extendido, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (test/dev) | 0,3546 |
| WER (test/dev) | 0,8562 |

No se han publicado resultados de benchmarks comparables (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se reportan comparativas frente a otros sistemas de HWR sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32 sobre pesos de ~87M): aproximadamente 0,4–0,5 GB, más el pico de activación para la imagen de entrada, que puede estar en torno a 1–2 GB según la resolución de la línea.
- GPU recomendadas: cualquier GPU moderna con >= 4 GB de VRAM para inferencia, incluida una RTX 3060 / RTX 4090; no requiere GPU de datacenter (A100/H100).
- Cabe con holgura en consumer GPU; también en CPU, aunque la latencia será mayor para procesar líneas en lote.
- Opciones de despliegue: `transformers`, `safetensors` directamente, código Python propio para el pipeline ViT+CTC. No hay integración publicada con vLLM, llama.cpp, Ollama ni TGI (son sistemas orientados a LLM y este modelo es seq2seq de imagen a texto con CTC).
- Latencia y throughput: no disponibles; con 87M de parámetros y una sola línea por inferencia, se espera que cualquier GPU consumer procese decenas de líneas por segundo, pero no se ha publicado medición específica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-real-aug-k3p-seed44 | 87,3M | no disponible | CER 0,3546 / WER 0,8562 (dev 108 líneas) | CC-BY-NC-SA-4.0 | Hugging Face |
| Otros checkpoints ViT-CTC para HWR | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos OCR comerciales (p.ej., servicios cloud) | no disponible | no disponible | no disponible | propietario | comercial |

No se dispone de datos públicos en la información proporcionada para construir una comparativa cuantitativa con alternativas concretas de la misma categoría. Las alternativas típicas de OCR manuscrito (motores comerciales, modelos HTRTS, Kraken) no están documentadas en la ficha del autor y no se han contrastado aquí.

## Limitaciones y advertencias

- Es un modelo experimental de un piloto (`exp42`) con pocas iteraciones y evaluación muy limitada (3 páginas, 108 líneas, decodificación greedy). Los resultados no son representativos de un conjunto de prueba amplio.
- El CER de 0,3546 y el WER de 0,8562 son elevados para uso en producción; cualquier aplicación requerirá supervisión humana o post-procesado intensivo.
- El entrenamiento se hizo con 83 líneas reales de 3 páginas adaptadas; el riesgo de sobreajuste al estilo concreto de esas páginas y de ese manuscrito es alto. El rendimiento fuera de dominio no se ha medido.
- El aumento de datos `pinkas_augment.py` está activado en entrenamiento, pero no se documenta su efecto ni ablations que justifiquen su uso en otros dominios.
- La licencia CC-BY-NC-SA-4.0 prohíbe explícitamente el uso comercial y exige mantener la misma licencia (share-alike) en obras derivadas; hay que atribuir correctamente a `cyttic` y a los autores del Pinkas Dataset.
- El dataset Pinkas (Zenodo 2019, CC-BY-4.0) debe seguir citado; las reglas de atribución del dataset deben verificarse antes de redistribuir derivados.
- No hay información sobre sesgos, idiomas o alfabetos: es probable que la escritura soportada sea exclusivamente aquella del Pinkas Dataset (manuscrito histórico hebreo/otro según la fuente), pero no está documentado en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido clásico (no es un LLM), pero sí hay riesgo de introducir caracteres erróneos o suprimirlos en la salida CTC, especialmente en líneas con bajo contraste o ruido.
- Pipeline de Hugging Face marcado como "no disponible": la integración automática con `AutoModel` puede no ser directa y es necesario revisar `results.json` y `dev_predictions.tsv` para reproducir la evaluación.
- Idoneidad muy limitada fuera de este dominio: el modelo no sirve para OCR general, texto impreso, ni tareas de visión más allá de la línea manuscrita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-k3p-seed44
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): referencia citada en la model card; el enlace directo no aparece en la información proporcionada.
- Script de aumento de datos `exp42_pinkas/pinkas_augment.py`: citado en la model card, sin URL en la información disponible.
- Archivos del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv` y train log, disponibles en la página del modelo.
