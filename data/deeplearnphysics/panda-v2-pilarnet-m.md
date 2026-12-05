# DeepLearnPhysics/panda-v2.pilarnet-m

## Resumen

panda-v2.pilarnet-m es un codificador (encoder) auto-supervisado para nubes de puntos en 3D, desarrollado por DeepLearnPhysics y entrenado sobre el conjunto de datos PILArNet-M de física de partículas, que simula eventos en una cámara de proyección temporal de argón líquido (LArTPC). No es un modelo de lenguaje: es un modelo de representación de sensores orientado a experimentos de física de altas energías y nuclear. Se distribuye a través de la librería pimm (particle-imaging-models), no mediante transformers.

El modelo aplica la técnica de auto-destilación Panda V2 (preentrenamiento auto-supervisado) sobre 1 millón de eventos simulados, durante 20 épocas (208.334 pasos con batch de 96). Los pesos publicados corresponden al codificador del profesor EMA (exponential moving average). Con 53.415.792 parámetros, produce una representación por punto de 1170 canales a partir de entradas de 4 características por punto.

Su relevancia radica en que ofrece un backbone preentrenado listo para tareas downstream de reconstrucción y clasificación en detectores de argón líquido, con checkpoints intermedios publicados cada 5.208 pasos, lo que permite estudiar la evolución del aprendizaje auto-supervisado a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador para nubes de puntos (point-cloud encoder) con auto-destilación Panda V2 y cadena de pooling; no se detalla la topología interna |
| Parametros totales | 53.415.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia de texto; opera sobre nubes de puntos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Canales de salida por punto | 1170 |
| Caracteristicas de entrada por punto | 4 |
| Libreria de carga | pimm |

## Arquitectura y entrenamiento

El modelo es un codificador de nubes de puntos entrenado con el método de auto-destilación Panda V2 (panda-ssl-v2m1), que combina un estudiante y un profesor EMA. Los pesos publicados corresponden al profesor EMA al final del preentrenamiento. La arquitectura interna del codificador no se detalla en la información disponible; la model card describe una jerarquía de etapas con pooling, donde la etapa más gruesa se obtiene con `point.upcast().feat`, devolviendo una fila por punto de entrada con 1170 canales.

El entrenamiento se realizó sobre 1 millón de eventos de PILArNet-M, simulados en una cámara de proyección temporal de argón líquido, durante 20 épocas (208.334 pasos con batch de 96). Se publican 40 snapshots etiquetados de `01-of-40` a `40-of-40`, correspondientes a intervalos de 5.208 pasos (aproximadamente 0,5 millones de eventos por snapshot). No se documentan en la información disponible detalles sobre composición exacta del dataset, uso de RLHF/DPO ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de representaciones auto-supervisadas de nubes de puntos 3D procedentes de simulaciones de detectores LArTPC.
- Generación de un vector de 1170 canales por cada punto de entrada, útil como entrada para cabezales downstream.
- Soporte de atención con FlashAttention, con alternativa `attention_backend="torch"` en GPUs sin FlashAttention.
- Carga de checkpoints intermedios mediante el parámetro `revision` (etiquetas `NN-of-40`).
- No es un modelo generativo de texto: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del dominio de nubes de puntos.

## Casos de uso

- Reconstrucción de trazas de partículas en LArTPC: usar el codificador para obtener representaciones por punto y alimentar un cabezal de segmentación o agrupación de hits, aprovechando que el modelo fue preentrenado sobre la misma simulación (PILArNet-M).
- Clasificación de eventos en física de neutrinos: extraer características por punto con `upcast().feat` y agregarlas para discriminar entre tipos de interacción en análisis de oscilación.
- Transferencia a detectores reales: inicializar un modelo downstream con los pesos preentrenados y hacer fine-tuning con datos experimentales, reduciendo la necesidad de etiquetas.
- Estudios de aprendizaje auto-supervisado: comparar snapshots `01-of-40` a `40-of-40` para analizar la dinámica de convergencia del profesor EMA.
- Detección de anomalías en datos de sensores: usar la representación aprendida para identificar eventos atípicos o ruido instrumental en flujos de simulación.
- Desarrollo de pipelines de imagen de partículas: integrar el codificador en la librería pimm como componente de un sistema mayor de reconstrucción y análisis, reutilizando las transformaciones de evaluación del config `instance-panda-v2m1-0a-lora.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 53,4 millones de parámetros, los pesos en FP32 ocupan aproximadamente 214 MB, por lo que la VRAM real dependerá del tamaño de la nube de puntos y del batch.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona el uso de CUDA y FlashAttention, con fallback a `attention_backend="torch"` en GPUs sin FlashAttention.
- Compatibilidad con GPU de consumo: probable por el reducido número de parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería pimm (carga con `pimm.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la familia Panda V2 de DeepLearnPhysics, pero no se detallan otras variantes (por ejemplo, otros tamaños o datasets) con sus parámetros y resultados. No disponible.

## Limitaciones y advertencias

- Modelo de dominio específico: entrenado exclusivamente sobre eventos simulados de PILArNet-M en LArTPC; su transferencia a otros detectores o a datos reales no está validada en la información disponible.
- No es un modelo de lenguaje ni multimodal general: no debe emplearse para tareas de texto, código o razonamiento.
- Riesgo de sesgo hacia la simulación: las representaciones pueden reflejar particularidades del generador de eventos simulado y degradarse en datos experimentales.
- No se documentan evaluaciones de robustez, calibración ni alucinación (concepto no aplicable a este tipo de modelo).
- Licencia cc-by-4.0: permite uso comercial con atribución; es necesario citar el paper y respetar los términos de la licencia.
- Dependencia de la librería pimm y de transformaciones de evaluación concretas; un preprocesado incorrecto de las 4 características por punto puede invalidar las representaciones.
- No se documentan limitaciones de contexto ni de idioma porque no aplican; tampoco se detallan restricciones adicionales para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2.pilarnet-m
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Paper (arXiv): https://arxiv.org/abs/2609.00611
- Dataset PILArNet-M: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
