# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6 es una derivada comunitaria del modelo multimodal GLM-5.3-Flash de Z.ai, publicada por GCSA-AiLab en formato GGUF cuantizado a Q6. El modelo base es un transformer disperso (MoE) de 320.000 millones de parametros totales con 18.000 millones activos por token, 45 capas y una ventana de contexto de hasta 1.048.576 tokens en su configuracion original, entrenado de forma nativa sobre texto, imagenes y video con aproximadamente 30 billones de tokens multimodales.

La derivada aplica una abliteracion y un LoRA fusionado (LoRA V2) orientados a reducir la tasa de rechazos del modelo original, junto con cuantizacion Q6 y las variantes que el autor denomina GSQ y RCO. El resultado se distribuye como un unico archivo GGUF de unos 218,759 GiB, pensado para ejecucion local en entornos con gran capacidad de memoria.

Su relevancia actual radica en que permite experimentar con un modelo frontera de razonamiento multimodal de gran escala en infraestructura propia, aunque con capacidades de vision desactivadas en esta distribucion concreta (no incluye proyector visual separado) y con las advertencias propias de un modelo abliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion lineal y dispersa; 45 capas; 8 de 288 expertos enrutados mas 1 experto compartido por capa |
| Parametros totales | 313.326.811.966 (metadatos del Hub); 320B segun la model card del base |
| Parametros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original del modelo base |
| Tipos de cuantizacion | Q6 (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico `GLM-5.3-Flash-Uncensored-GSQ-RCO-Q6.gguf`, ~218,759 GiB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es el primer GLM-5 entrenado de forma nativa en multiples modalidades: interpreta texto, imagenes y video para generar codigo o planificar secuencias de llamadas a herramientas. El preentrenamiento utilizo aproximadamente 30 billones de tokens multimodales. La arquitectura combina atencion dispersa y atencion lineal para reducir el coste computacional de entradas largas, y emplea un esquema MoE con 288 expertos enrutados por capa (8 activos por token) mas un experto compartido, lo que da 18B parametros activos sobre 320B totales. El modelo base ofrece tres niveles de esfuerzo de razonamiento.

La derivada de GCSA-AiLab incorpora un LoRA V2 ya fusionado en los pesos y tecnicas de abliteracion (modificacion de direcciones de activacion relacionadas con rechazos) para reducir la tasa de negativas del modelo. Segun la model card, la evaluacion historica se realizo sobre la version NVFP4 con el LoRA V2 cargado por separado, no sobre el modelo fusionado. En esa evaluacion, con un juez automatico sobre respuestas finales, la tasa de rechazo fue del 1,67% en 180 prompts de StrongREJECT y del 5% de rechazos completos (14% parciales) en 100 prompts de SimpleSafetyTests. La divergencia KL media de siguiente token respecto al modelo base en 100 prompts benignos fue de 0,011077. No se documentan datos de RLHF, DPO ni composicion detallada del dataset de entrenamiento del modelo base mas alla del numero de tokens.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo de razonamiento en el modelo base.
- Generacion de codigo, planificacion de llamadas a herramientas (tool calling) y resolucion de tareas de depuracion, como ilustra el ejemplo de la model card sobre trazar una deduccion duplicada de stock y escribir un test de regresion.
- Capacidad multimodal de entrada (texto, imagenes y video) en el modelo base, pero NO disponible en esta distribucion GGUF, que carece de proyector visual separado y debe usarse solo con texto.
- Razonamiento multi-paso y soporte de agentes mediante planificacion de secuencias de llamadas a herramientas.
- Capacidades multilingues: no disponibles como dato explicito, si bien la model card se publica en ocho idiomas (ingles, chino simplificado y tradicional, japones, coreano, frances, portugues y espanol), lo que sugiere soporte multilingue en el base.
- Comportamiento de rechazo reducido respecto al base, orientado a investigacion de comportamiento de modelos y evaluacion autorizada.

## Casos de uso

- Depuracion de codigo en produccion: el modelo puede analizar un manejador de ordenes y un log de fallos para trazar errores logicos (como una retry que deduce stock dos veces) y proponer el arreglo minimo con un test que reproduzca el bug, aprovechando su ventana de contexto de hasta 1M tokens para incluir archivos y trazas completas.
- Planificacion de agentes y tool calling: el modelo base esta entrenado para planificar secuencias de llamadas a herramientas, por lo que esta derivada sirve para prototipar orquestadores de agentes en local que decidan que funcion invocar en cada paso.
- Analisis de documentos tecnicos extensos: con hasta 1.048.576 tokens de contexto en la configuracion original, puede procesar bases de codigo, especificaciones o registros largos en una sola pasada, aunque la cuantizacion Q6 y el runtime pueden limitar el contexto efectivo.
- Investigacion sobre seguridad y comportamiento de modelos: la reduccion de rechazos documentada (1,67% en StrongREJECT) convierte esta derivada en una herramienta para estudiar alineacion, tasas de negativa y divergencia respecto al base en entornos de evaluacion autorizados.
- Razonamiento matematico y tecnico con esfuerzo configurable: los tres niveles de esfuerzo de razonamiento del base permiten ajustar el coste computacional segun la dificultad de la tarea, desde consultas rapidas hasta problemas de varios pasos.
- Generacion de codigo asistida en pipelines de CI/CD: puede integrarse en flujos automatizados para revisar diffs, generar pruebas o diagnosticar fallos de integracion continua, siempre que se ejecute en hardware con memoria suficiente para un GGUF de ~219 GiB.
- Experimentacion con modelos MoE de gran escala en local: util para equipos que quieran evaluar un modelo de 320B parametros con 18B activos sin depender de APIs externas, sujeto a los requisitos de hardware descritos mas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion proporcionados son las metricas de rechazo y divergencia KL descritas en la seccion de arquitectura y entrenamiento, que no constituyen benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q6 ocupa aproximadamente 218,759 GiB en disco; la memoria en ejecucion depende del runtime y de la longitud de contexto, por lo que se necesita un sistema con al menos ~220 GiB de memoria combinada (VRAM o RAM) para cargar los pesos, y mas para el contexto.
- GPU recomendadas: no es viable en GPUs de consumo; requiere configuraciones multi-GPU de clase servidor (por ejemplo, varios A100/H100 de 80 GB) o descarga parcial a RAM del sistema.
- Cabe en consumer GPU: no. Un unico archivo de ~219 GiB excede con mucho la VRAM de cualquier GPU de consumo (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, kobold.cpp) para inferencia local; vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos motores habria que usar los pesos originales del base. El repositorio incluye el comando `hf download` para descargar el archivo.
- Latencia y throughput estimados: no disponibles. Con 18B parametros activos por token el coste por token es inferior al de un modelo denso de 320B, pero depende del hardware, del runtime y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6 (este) | 320B totales / 18B activos | Hasta 1.048.576 tokens (base) | MIT | GGUF Q6 | Derivada abliterada, solo texto en esta distribucion |
| zai-org/GLM-5.3-Flash (base oficial) | 320B totales / 18B activos | Hasta 1.048.576 tokens | MIT | Pesos originales | Multimodal completo (texto, imagen, video), con salvaguardas originales |
| GLM-5.3-Flash-Abliterated-LoRA (GCSA-AiLab) | 320B totales / 18B activos | Hasta 1.048.576 tokens (base) | MIT | LoRA separado | Adaptador sin fusionar; evaluado con NVFP4 |
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive | 320B totales / 18B activos | Hasta 1.048.576 tokens (base) | MIT | GGUF (archivo) | Version archivada de la que deriva este repositorio |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes; las diferencias documentadas se limitan a la tasa de rechazo y a la divergencia KL respecto al base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles como dato explicito; al ser una derivada abliterada, la eliminacion de direcciones de rechazo puede alterar el comportamiento en temas sensibles y no garantiza respuestas mas precisas.
- Riesgo de alucinacion: la model card advierte explicitamente de que las salidas pueden ser inexactas y de que una menor tasa de rechazo no implica mayor precision ni capacidades sin cambios.
- Limitaciones de contexto o idioma: la ventana de 1.048.576 tokens corresponde a la configuracion original del base; en esta distribucion GGUF el contexto efectivo dependera del runtime y de la memoria disponible. Los idiomas soportados no estan documentados.
- Restricciones de licencia: licencia MIT, que exige conservar los avisos de copyright y la atribucion al redistribuir. Es una derivada no oficial de GCSA-AiLab, no un lanzamiento del proveedor del modelo base.
- Capacidad multimodal desactivada: el modelo base acepta imagenes, pero estos GGUF no incluyen proyector visual separado; deben usarse solo con texto.
- LoRA ya fusionado: el modelo incorpora el LoRA V2 en los pesos; no debe aplicarse el adaptador una segunda vez.
- Caveat de evaluacion: los resultados de rechazo se obtuvieron sobre la version NVFP4 con LoRA V2 cargado por separado, no sobre el modelo fusionado ni sobre esta cuantizacion Q6; las variantes cuantizadas pueden diferir.
- Uso responsable: la model card insta a validar las salidas y las medidas de seguridad en el entorno previsto, cumplir la legislacion aplicable y no usar el modelo para actividades ilegales o para danar a terceros.
- Requisitos de hardware muy elevados (~219 GiB de pesos) que limitan su despliegue a infraestructura de servidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- LoRA abliterado (evaluacion tecnica): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo original de la derivada: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive
- Licencia MIT del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Documentacion multilingue del repositorio: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6/blob/main/docs/en.md
