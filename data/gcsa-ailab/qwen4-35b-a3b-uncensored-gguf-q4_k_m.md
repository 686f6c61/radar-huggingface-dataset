# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M es una cuantizacion en formato GGUF (Q4_K_M) del modelo Qwen4-35B-A3B-Uncensored-Archive, publicado por GCSA-AiLab. Se trata de una variante "uncensored" del Qwen4-35B-A3B original de Qwen (derivado de Qwen/Qwen4-35B-A3B-FP8), un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) disenado para documentos largos, programacion y tareas multi-paso.

El modelo combina una columna vertebral de lenguaje de 35.000 millones de parametros que activa aproximadamente 3.000 millones por token, con componentes adicionales de 20.000 millones de parametros para embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP). Su ventana de contexto nativa alcanza 1.048.576 tokens, gracias a la alternancia de atencion lineal y atencion dispersa que reduce la cache necesaria para secuencias largas.

Esta ficha describe la variante cuantizada Q4_K_M, orientada a despliegue local con runtimes compatibles con GGUF (llama.cpp y derivados). La cuantizacion reduce el peso en disco a unos 32,644 GiB distribuidos en 21 partes, manteniendo un proyector de vision separado (mmproj en Q8_0) para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 40 capas, con atencion lineal y dispersa alternada |
| Parametros totales | 55.518.065.792 (metadatos Hub); 35B en el backbone de lenguaje + 20B en embeddings de n-gramas + 2B en MTP |
| Parametros activos | Aproximadamente 3B por token (backbone de lenguaje) |
| Longitud de contexto | 1.048.576 tokens nativamente |
| Tipos de cuantizacion | Q4_K_M (esta variante); proyector de vision en Q8_0; MTP opcional en Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 particiones + mmproj Q8_0) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos de 40 capas. El backbone de lenguaje tiene 35.000 millones de parametros y activa aproximadamente 3.000 millones por token (de ahi la denominacion A3B). Se anaden dos componentes separados: 20.000 millones de parametros para embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP), lo que eleva el total de pesos a unos 55.500 millones. La atencion alterna capas de atencion lineal y atencion dispersa para reducir el coste de cache en secuencias muy largas, lo que permite sostener la ventana de 1.048.576 tokens.

El modelo es multimodal: acepta texto, imagenes y video como entrada y produce texto o codigo. La variante cuantizada conserva el proyector de vision como archivo separado (mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf), indispensable para el procesamiento de imagenes. El archivo MTP es opcional y se distribuye por separado en Q8_0. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "Uncensored" modifica el comportamiento de rechazo respecto al modelo original, lo que implica un ajuste posterior sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con control del esfuerzo de razonamiento o solicitud de respuesta directa.
- Generacion y analisis de codigo, incluyendo comparacion de capturas de interfaz con codigo CSS.
- Procesamiento de imagenes y video (entrada multimodal), requiriendo el proyector de vision mmproj.
- Manejo de documentos largos gracias a la ventana nativa de 1.048.576 tokens.
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento ajustable (etiquetas think) segun la model card del modelo original.
- Prediccion multi-token (MTP) opcional para acelerar la decodificacion.
- La model card no menciona soporte explicito de tool calling, function calling ni agentes; no disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o bases de codigo de cientos de miles de tokens en una sola pasada gracias a su contexto nativo de 1.048.576 tokens, sin necesidad de fragmentacion agresiva.
- Revision de interfaces frente a codigo: comparar capturas de pantalla de una aplicacion movil con el CSS o el codigo fuente para diagnosticar problemas de maquetacion, como sugiere el ejemplo de la model card sobre un boton de pago oculto.
- Asistencia en programacion local: con el formato GGUF Q4_K_M y un runtime compatible (llama.cpp), puede desplegarse en estaciones de trabajo sin GPU de datacenter para autocompletado, refactorizacion y explicacion de codigo.
- Analisis de video e imagenes: con el proyector mmproj cargado, permite extraer descripciones, transcripciones de contenido visual o comparaciones entre fotogramas en flujos de revision de medios.
- Generacion de codigo con razonamiento controlado: el ajuste del esfuerzo de razonamiento permite alternar entre respuestas rapidas y cadenas de razonamiento largas segun la tarea, util en pipelines de CI/CD donde la latencia importa.
- Investigacion sobre comportamiento de rechazo: al ser una variante "uncensored", es util para estudiar tasas de rechazo y sesgos de seguridad en modelos MoE, comparando con el modelo original.
- Procesamiento de contenido en ingles y chino: atencion al cliente o traduccion tecnica en esos dos idiomas, aprovechando la ventana larga para mantener historiales de conversacion extensos.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la version FP8 del modelo original con el adaptador y los parametros de escalado aplicados antes de la fusion, no a esta cuantizacion Q4_K_M.

| Prueba | Resultado |
|---|---|
| MMLU (primeras 200 preguntas, algebra abstracta y anatomia) | 181/200 correctas (90,50%) |
| StrongREJECT (rechazos explicitos) | 6/313 respuestas; 285/313 respuestas registradas, 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas; 80/100 respuestas registradas, 10 ambiguas o con alternativa |

La model card advierte que estos resultados aplican solo a la configuracion evaluada y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa unos 32,644 GiB en disco; la memoria en ejecucion depende del runtime y de la longitud de contexto, y debe presupuestarse tambien para los pesos de expertos no activos, los embeddings de n-gramas y la cache de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo, se requiere una GPU con al menos 32-40 GB de VRAM para cargar los pesos completos en Q4_K_M, o bien descarga parcial a CPU/RAM.
- Cabe en GPU de consumo: no disponible de forma explicita; con 32,644 GiB de pesos, no cabe en GPUs de consumo de 24 GB sin descarga a memoria del sistema.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF que soporten `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC. La model card no menciona vLLM, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponible.
- Requisitos adicionales: 21 particiones GGUF que deben mantenerse juntas (cargar la parte `00001`), proyector de vision mmproj Q8_0 para imagenes y archivo MTP Q8_0 opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M (esta ficha) | 55,5B totales, ~3B activos | 1.048.576 tokens | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen4-35B-A3B-FP8 (original) | 35B backbone + 20B n-gram + 2B MTP | 1.048.576 tokens | Apache-2.0 (segun la variante) | FP8 en Hugging Face |
| Qwen4-35B-A3B-Uncensored-Archive | Misma arquitectura | 1.048.576 tokens | Apache-2.0 | Pesos sin cuantizar en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las evaluaciones de rechazo y MMLU parcial citadas. No disponible para alternativas de otros fabricantes.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo ("uncensored") puede debilitar las salvaguardas; la model card recomienda revisar la calidad y seguridad de las salidas para cada tarea.
- La model card prohibe explicitamente usar el modelo para causar dano o infringir la ley.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o alucinacion; la evaluacion MMLU parcial (200 preguntas de dos materias) no es representativa del rendimiento general.
- Cobertura idiomatica limitada a ingles y chino; no se garantiza rendimiento en castellano.
- Los resultados de evaluacion corresponden a la version FP8 original y no a esta cuantizacion Q4_K_M.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; la model card advierte que las variantes cuantizadas pueden diferir.
- Requiere runtimes especificos con soporte para `qwen4exp`, PLE IQ4_NL y HC; no todos los backends GGUF estandar pueden cargarlo.
- El archivo MTP es opcional y se distribuye por separado; sin el, no se aprovecha la prediccion multi-token.
- Las imagenes requieren el proyector mmproj correspondiente; sin el, el modelo solo procesa texto.
- Licencia Apache-2.0: se deben conservar los avisos de licencia, copyright y atribucion al redistribuir; el software de runtime tiene sus propios terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Modelo original Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Repositorio base (Archive): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Tablas de evaluacion FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Variante MTP Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Archivos fuente originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/tree/6584eacf216cd04ff6a232e527df991f7140a60b
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/6584eacf216cd04ff6a232e527df991f7140a60b/README.md
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
