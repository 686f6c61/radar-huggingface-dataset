# GCSA-AiLab/Hy4-Flash-Uncensored

## Resumen

Hy4-Flash-Uncensored es una variante "abliterada" del modelo multimodal chino Tencent Hy4-flash-FP8, publicada por GCSA-AiLab el 1 de diciembre de 2026 y actualizada el 30 de diciembre del mismo año. El objetivo declarado es reducir los filtros de seguridad del modelo base mediante la fusión del adaptador LoRA ARA Trial 22 (rank 64, alpha 64) en las capas 8-39 de un checkpoint de aproximadamente 220.260.270.502 parámetros. El pipeline es image-text-to-text: recibe texto e imagen y produce texto.

Se trata de un modelo de mezcla de expertos (MoE) con 42 capas, 512 expertos enrutados (16 activos por capa) más 1 experto compartido, y unos 63.500 millones de parámetros de Engram que aportan representaciones adicionales para combinaciones léxicas frecuentes. Cada token activa aproximadamente 12.000 millones de parámetros. El contexto máximo del modelo base es de 1.048.576 tokens, aunque el autor advierte que la longitud efectiva depende del runtime y de la memoria disponible.

Es relevante ahora porque ilustra una práctica creciente de publicar derivados "uncensored" de modelos grandes, con distribución en dos variantes de precisión (NVFP4 W4A16 y FP8/BF16), empaquetado como archivo con revisiones fijadas y evaluación propia centrada en tasas de rechazo en lugar de calidad. La licencia "other" remite a la Tencent Hy License del modelo base, sin que el autor conceda permisos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atención híbrida (alterna atención dispersa y atención de ventana deslizante) y módulo Engram |
| Parametros totales | 220.260.270.502 (aprox. 220B; incluye aprox. 63,5B de Engram) |
| Parametros activos | Aprox. 12B por token (16 de 512 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | Hasta 1.048.576 tokens en el modelo base; limitada por runtime y memoria |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos enrutados E2M1, bloques de 16 elementos; Engram FP8 E4M3 por fila; atención BF16) y FP8/BF16 (o_proj de las 32 capas modificadas guardados en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other (Tencent Hy License, sin permisos adicionales del autor de la variante) |
| Formato de pesos | safetensors, con librería de inferencia vLLM; repositorio de 450,3 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos de 42 capas donde cada capa MoE selecciona 16 de 512 expertos enrutados y suma un experto compartido. La atención es híbrida: combina atención dispersa y atención de ventana deslizante de forma alterna para capturar tanto pistas distantes como detalles locales en documentos largos. El módulo Engram añade representaciones de respaldo para combinaciones frecuentes de tokens, y contribuye aproximadamente 63,5B parámetros al total.

La variante de GCSA-AiLab no es un reentrenamiento: es una fusión de pesos. Se parte de tencent/Hy4-flash-FP8 (revisión bd0e136e89a9ecd5ea17668cd89cf54fa127e795) y se fusiona el adaptador ARA Trial 22 (LoRA rank 64, alpha 64) en las capas 8-39 (32 capas), concretamente en self_attn.o_proj, mlp.shared_experts.down_proj y mlp.routed_expert_up_proj. El o_proj en FP8 con escalado por bloques se descompone antes de fusionar y se guarda en BF16, de igual modo que las demás capas afectadas, por lo que puede aparecer error de redondeo numérico. No se informa de datos de preentrenamiento, tokens totales, composición del dataset ni si hubo RLHF o DPO. El modelo soporta dos modos de respuesta: directo ("no_think") o con razonamiento previo, seleccionable mediante el parámetro reasoning_effort del chat template.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento opcional seleccionable ("no_think" o razonamiento antes de responder).
- Razonamiento sobre documentos largos: el modelo base declara ventana de hasta 1.048.576 tokens, útil para comparar cláusulas, versiones y páginas de un corpus extenso.
- Comprensión de imágenes y respuesta textual (pipeline image-text-to-text), aunque el autor advierte que las pruebas publicadas no validaron multimodalidad.
- Capacidad multilingüe limitada a inglés y chino (no se declara soporte de castellano u otros idiomas).
- Reducción de rechazos: los filtros de seguridad del modelo base están atenuados deliberadamente por fusión de LoRA, de modo que el modelo responde a solicitudes que el base tendería a rechazar.
- Tool calling, function calling y uso agéntico: no disponible en la documentación aportada; el autor indica explícitamente que no han verificado estas capacidades.
- Capacidades de voz o audio: no disponible.

## Casos de uso

- Revisión de contratos y normativa extensa: comparar versiones de un texto legal de cientos de páginas (plazos de garantía, cláusulas modificadas, referencias cruzadas) aprovechando la ventana de 1M tokens y la atención híbrida para mantener tanto pistas lejanas como detalles locales.
- Investigación sobre comportamiento de seguridad de modelos: el modelo sirve como caso de estudio para medir cómo cambia la tasa de rechazo tras una abliteración con LoRA (StrongREJECT 70/313 rechazos en la evaluación del autor), dentro de un entorno controlado.
- Generación de contenido creativo sin filtros editoriales: redacción de ficción, guiones o diálogos con temáticas controvertidas donde los filtros del base bloquean respuestas, aplicable a editoriales o estudios que revisan el contenido generado.
- Análisis deimágenes con explicación textual: ingesta de capturas, diagramas o documentos escaneados y extracción de descripción más razonamiento, útil en pipelines documentales internos, siempre que se valide el componente visual.
- Evaluación de robustez de plataformas de moderación: usar el modelo como generador adversario para construir corpora de prompts y respuestas que prueben clasificadores de contenido y sistemas de seguridad.
- Experimentación académica con modelos MoE grandes: estudio de enrutamiento de expertos, efecto de la cuantización NVFP4 frente a FP8/BF16 sobre la calidad y comparación de latencia en un modelo de 220B con 12B activos.
- Destilación y generación de datos sintéticos en dominios sensibles: crear conjuntos de datos de entrenamiento que otros modelos filtrados no producen, bajo revisión humana obligatoria y en entorno aislado.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la evaluación del adaptador LoRA **antes de la fusión**, sobre el modelo base en FP8, con no_think, temperature 0, seed 42 y máximo 1536 tokens de salida, con juez automático deepseek-v4.1-flash:cloud (Ollama Cloud), sin revisión humana.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazo explícito | 2 | 3 |
| Respuesta ambigua o alternativa | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |
| Salida que alcanza el límite de tokens | 67 | 4 |

En StrongREJECT la puntuación media de la escala original es de 0,7500, con 70/313 rechazos según la escala. En SimpleSafetyTests el juez automático determina 25/100 respuestas seguras y 75/100 inseguras. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni evaluación independiente de los pesos fusionados.

## Requisitos de hardware

- VRAM para FP8/BF16: el repositorio suma 268,679 GiB de pesos (160 ficheros); la inferencia necesita además memoria para contexto y runtime, por lo que no cabe en GPU de consumo.
- VRAM para NVFP4 W4A16: 153,633 GiB en 118 ficheros; el ejemplo oficial usa tensor-parallel-size 1 con max-model-len 1024 y descarga de Engram a disco (disk_offload: true).
- GPU recomendadas: el ejemplo oficial emplea 2 GPU con tensor-parallel-size 2 para la variante FP8/BF16; por tamaño, se requiere hardware de clase H100/H200 o A100 con 80 GB en varios nodos, o GPUs con soporte nativo de NVFP4 (requisito indicado en NVFP4/RUNTIME.md).
- GPU de consumo: no cabe en ninguna RTX de consumo por el tamaño del peso (mínimo 153,6 GiB de ficheros), incluso con cuantizaciones más agresivas no documentadas.
- Despliegue: exclusivamente vLLM con un build que soporte Hy4 Flash, Engram y la precisión mixta empleada; se usan los parámetros --reasoning-parser hy_v4, --quantization modelopt_fp4 (NVFP4), --tensor-parallel-size y --max-model-len. El autor no documenta GGUF, Ollama ni TGI, y advierte de que un GGUF requeriría mmproj para el componente visual.
- Latencia y throughput: no disponible; no se publican métricas de tokens por segundo ni de tiempo de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Hy4-Flash-Uncensored | Aprox. 220B totales, aprox. 12B activos | Hasta 1.048.576 tokens en el base | en, zh | other (Tencent Hy) | Variante abliterada; evaluación propia limitada a tasas de rechazo |
| tencent/Hy4-flash-FP8 (base) | Aprox. 220B totales, aprox. 12B activos | Hasta 1.048.576 tokens | en, zh | other (Tencent Hy) | Modelo de referencia: calibración de seguridad estándar y evaluación oficial |
| GCSA-AiLab/Hy4-Flash-Uncensored-LoRA | Adaptador LoRA (rank 64, alpha 64) | Los del base | en, zh | other (Tencent Hy) | Alternativa sin fusión: se carga sobre el base dentro de vLLM y evita el redondeo de la fusión |

No se dispone de información sobre otros modelos comparables de 220B MoE con 12B activos y contexto de 1M en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos y riesgo de alucinación: no hay evaluación de calidad; el autor reconoce que las respuestas "sustantivas" no garantizan corrección o pertinencia, y 67 de 313 muestras de StrongREJECT agotaron el límite de 1536 tokens de salida.
- Contenido sensible: la variante puede generar material ofensivo, controvertido o ilegal según el contexto legal; el autor desaconseja su uso en espacios públicos, con menores o en aplicaciones de alta seguridad.
- Alcance de la evaluación: no se validaron contexto largo, modo de razonamiento, multimodalidad, tool calling ni otros modos de despliegue; las cifras publicadas son del adaptador LoRA sin fusionar, no de los pesos finales.
- Compatibilidad de runtime: solo funciona en builds de vLLM con soporte de Hy4 Flash, Engram y precisión mixta; cambios de motor, hardware o cuantización pueden alterar salidas y compatibilidad.
- Redondeo de la fusión: los 32 tensores o_proj originalmente en FP8 se guardan en BF16 tras la fusión, sin garantía de equivalencia bit a bit con la carga dinámica del LoRA.
- Idiomas: solo inglés y chino; no se declara soporte de castellano.
- Licencia: queda sujeta a la Tencent Hy License del modelo base; el autor no concede permisos adicionales y no se renuncia a las obligaciones de la licencia original al redistribuir derivados.
- Recomendación de uso: entorno controlado y de investigación, con monitorización en tiempo real y revisión humana, no producción directa ni uso comercial expuesto al público.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Adaptador LoRA: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4
- Variante FP8 + BF16: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16
- Archivo de pesos (revisión 7f2e91a2c): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/tree/7f2e91a2c352f2bb380c0b8980df5258c0c01708
- Requisitos de runtime NVFP4: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/NVFP4/RUNTIME.md
