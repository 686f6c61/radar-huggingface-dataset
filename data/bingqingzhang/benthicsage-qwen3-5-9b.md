# bingqingzhang/BenthicSage-Qwen3.5-9B

## Resumen

BenthicSage-Qwen3.5-9B es un modelo de visión-lenguaje especializado en el análisis de imágenes bentónicas de arrecifes de coral. Lo desarrolla bingqingzhang y se obtiene mediante un ajuste fino supervisado del modelo base Qwen/Qwen3.5-9B sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con el esquema de clasificación CATAMI v1.4 que cubre seis tareas de monitorización bentónica. El modelo resuelve el problema de que los modelos generalistas de visión-lenguaje apenas han aprendido la nomenclatura CATAMI: sin ajuste, el modelo base rara vez devuelve rutas de etiquetas válidas.

El modelo tiene 9.409.813.744 parámetros totales en precisión bf16 (pesos fusionados) y se distribuye en formato safetensors para la librería transformers, con un tamaño de repositorio de 18,8 GB. Es relevante para la comunidad de ecología marina porque convierte una tarea tradicionalmente manual (identificación de hábitats, cobertura bentónica, presencia de organismos, detección de fauna, salud de corales e identificación de corales) en un flujo de preguntas y respuestas sobre imágenes con respuestas estructuradas en JSON.

El modelo está pensado para inferencia en un solo turno de usuario, con la imagen primero y el texto de la petición después, decodificación greedy y el modo de razonamiento desactivado. Su licencia Apache-2.0 facilita el uso comercial, aunque los datos de entrenamiento conservan sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) basado en Qwen3.5; ajuste LoRA sobre capas lineales del modelo de lenguaje y del codificador visual |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | hasta 10.240 tokens en entrenamiento; servicio con `--max-model-len 20480` |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos bf16 fusionados) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con codificador visual y modelo de lenguaje, y se ajusta con LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo congelado el proyector. El entrenamiento usa el split de entrenamiento de Benthic-VLBench con 42.526 peticiones (peticiones de cobertura bentónica y peticiones agrupadas con varias preguntas), durante 3 épocas, con tasa de aprendizaje 1e-4, schedule coseno, 3 % de warm-up, batch global de 32 sobre 2 GPUs, precisión bf16 y semilla 42. El framework empleado es LLaMA-Factory (configuración `configs/train/vlb_q35_9b.yaml`).

Las imágenes de entrada se reducen a un máximo de 524.288 píxeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento desactivado durante el entrenamiento. Las respuestas se expresan como etiquetas del esquema CATAMI v1.4, de modo que las seis tareas se formulan como preguntas con respuesta estructurada (por ejemplo, JSON con `present: true` o `present: false`). No se menciona en la información disponible el uso de RLHF o DPO; el método descrito es ajuste fino supervisado con LoRA.

## Capacidades

- Generación de texto e imagen-texto: responde preguntas sobre imágenes de arrecifes y fondos bentónicos.
- Identificación de hábitats bentónicos según el esquema CATAMI.
- Estimación de cobertura bentónica en nivel mayor y nivel fino.
- Detección de presencia de organismos (organism occurrence) con respuestas booleanas o estructuradas.
- Detección de fauna con localización (F1 a IoU 0,5) y recuento de individuos.
- Evaluación de salud de corales (estado de salud y forma) e identificación de género de coral.
- Salida estructurada en JSON para integrarse en pipelines automatizados.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- El modo de razonamiento (etiquetas think) está desactivado por diseño en el uso recomendado.

## Casos de uso

- Monitorización de arrecifes a gran escala: el modelo clasifica hábitats bentónicos con una precisión de 0,818 en el test de Benthic-VLBench, lo que permite procesar lotes de imágenes de transectos y sustituir parte del etiquetado manual.
- Estimación de cobertura bentónica: con precisión de 0,792 en nivel mayor y 0,480 en nivel fino, sirve para informes periódicos de cobertura de coral y sustrato en programas de seguimiento.
- Detección de presencia de organismos: con balanced accuracy de 0,860, puede usarse para cribar imágenes y priorizar las que requieren revisión humana.
- Detección y recuento de fauna: con F1 de 0,303 a IoU 0,5 y MAE de recuento de 0,651, es útil como primer filtro en estudios de abundancia de peces e invertebrados.
- Evaluación de salud de corales: con macro-F1 de 0,854 en estado de salud y 0,873 en forma, permite detectar episodios de blanqueamiento o enfermedad en campañas de campo.
- Identificación de géneros de coral: con precisión de 0,701 y macro-F1 de 0,638, apoya la caracterización taxonómica en inventarios de biodiversidad.
- Integración en pipelines de investigación: al servirse con vLLM y una API compatible con OpenAI, se puede conectar a cuadernos de análisis o a sistemas de gestión de datos marinos para etiquetar automáticamente colecciones de imágenes.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95 %, 10.000 remuestreos):

| Tarea | Metrica | BenthicSage | Modelo base zero-shot |
|---|---|---|---|
| Identificación de hábitat | accuracy | 0,818 [0,782; 0,852] | 0,006 [0,000; 0,015] |
| Identificación de hábitat | macro-F1 | 0,828 [0,786; 0,866] | 0,027 [0,000; 0,069] |
| Cobertura bentónica | accuracy, nivel mayor | 0,792 [0,750; 0,828] | 0,000 [0,000; 0,000] |
| Cobertura bentónica | accuracy, nivel fino | 0,480 [0,404; 0,559] | 0,000 [0,000; 0,000] |
| Cobertura bentónica | macro-F1, nivel mayor | 0,507 [0,467; 0,543] | 0,000 [0,000; 0,000] |
| Cobertura bentónica | macro-F1, nivel fino | 0,321 [0,285; 0,352] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,860 [0,828; 0,891] | 0,696 [0,661; 0,729] |
| Presencia de organismos | macro-F1 | 0,852 [0,795; 0,880] | 0,621 [0,549; 0,670] |
| Detección de fauna | F1 a IoU 0,5 | 0,303 [0,236; 0,381] | 0,225 [0,165; 0,293] |
| Detección de fauna | MAE de recuento (menor es mejor) | 0,651 [0,509; 0,818] | 0,970 [0,776; 1,202] |
| Salud de corales | macro-F1 de estado de salud | 0,854 [0,817; 0,883] | 0,210 [0,180; 0,241] |
| Salud de corales | accuracy de forma | 0,873 [0,822; 0,920] | 0,004 [0,000; 0,015] |
| Identificación de corales | accuracy de género | 0,701 [0,626; 0,775] | 0,188 [0,126; 0,253] |
| Identificación de corales | macro-F1 de género | 0,638 [0,539; 0,724] | 0,141 [0,096; 0,184] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,4 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 18,8 GB, por lo que se necesita una GPU con al menos 24 GB de memoria para bf16 sin cuantizar.
- GPU recomendadas: el entrenamiento se realizó con 2 GPUs; para servicio se recomienda una GPU de clase profesional (A100, H100, L40S) por la carga del codificador visual y la ventana de contexto de hasta 20.480 tokens.
- GPU de consumo: una RTX 4090 (24 GB) podría alojar los pesos bf16 ajustados, aunque la cuantización a 8 o 4 bits no está documentada en la información disponible.
- Opciones de despliegue: vLLM 0.27.1 con `--served-model-name benthicsage --max-model-len 20480 --limit-mm-per-prompt '{"image":1}' --trust-remote-code`; también es compatible con transformers. No se documentan opciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage-Qwen3.5-9B | 9,4 B | hasta 20.480 tokens en servicio | Visión-lenguaje especializado en bentos y CATAMI | Apache-2.0 | Hugging Face (51 descargas) |
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | Visión-lenguaje generalista | Apache-2.0 (según modelo base) | Hugging Face |
| Otros modelos de la colección BenthicSage | no disponible | no disponible | Variantes del mismo ajuste sobre distintas bases | Apache-2.0 | Colección en Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La precisión en cobertura bentónica de nivel fino es baja (0,480 de accuracy y 0,321 de macro-F1), por lo que no es fiable para clasificaciones taxonómicas detalladas sin revisión humana.
- La detección de fauna tiene un F1 moderado (0,303 a IoU 0,5); puede haber falsos positivos y errores de localización.
- Riesgo de alucinación: el modelo puede devolver rutas CATAMI plausibles pero incorrectas, especialmente en imágenes fuera de la distribución de entrenamiento.
- Está diseñado para un único turno con una sola imagen por petición y modo de razonamiento desactivado; usos conversacionales multi-turno no están validados.
- El ajuste se realizó sobre un benchmark concreto (Benthic-VLBench); el rendimiento en otras regiones, condiciones de iluminación o esquemas taxonómicos puede degradarse.
- Aunque la licencia del modelo es Apache-2.0, los datos de entrenamiento conservan sus propias licencias, lo que puede afectar a la redistribución o al uso comercial de derivados.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera del benchmark.
- La fecha de creación del repositorio (2026-12-03) y el número reducido de descargas (51) indican que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Repositorio de código: https://github.com/bingqingzhang/BenthicSage
- Colección de modelos BenthicSage: https://huggingface.co/collections/bingqingzhang/benthicsage-6b13726ddf931a582625944a
- Paper: pendiente de enlace según la model card
