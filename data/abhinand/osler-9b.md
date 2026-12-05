# abhinand/Osler-9B

## Resumen

Osler-9B es un modelo médico y clínico de decisión desarrollado por abhinand, publicado bajo licencia Apache-2.0. No es un modelo generativo: se trata de un modelo "System One" de una sola pasada que, dada una situación clínica (una nota de historia clínica electrónica, un informe de alta, un registro de ensayo clínico, una ficha de medicamento de la FDA o una pregunta médica) junto con preguntas tipadas, devuelve probabilidades calibradas para cada opción ofrecida en un único prefill, sin generar texto libre.

El modelo se construye a partir de Qwen/Qwen3.5-9B (vía vllm-sr/d3-flash) con LoRA de atención (r=32) fusionado y una cabeza de lectura FP32 de códigos de opción de dimensión [255, 4096]. Soporta tres tipos de pregunta: `choice` sobre 2-255 opciones, `noul` (sí/no) y `score` sobre 2-10 niveles ordenados. Incorpora calibración por tipo de pregunta integrada que se aplica automáticamente al cargar con `trust_remote_code=True`.

Su relevancia radica en que ocupa la frontera de Pareto eficiencia-precisión en la suite de evaluación MedDecide: encabeza el ranking global de 14 modelos con un macro de 5 conjuntos de 0.7801, es el mejor calibrado (ECE 0.0229) y ofrece latencias de 33,7 ms con 17,3 GB de VRAM, superando a modelos de hasta 26B parámetros en tareas de documentación clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3_5Model con LoRA de atención fusionado y cabeza de lectura de códigos de opción [255, 4096] |
| Parámetros totales | 8.392.695.024 (8,39B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, shards), con cabeza de lectura en FP32 |

## Arquitectura y entrenamiento

Osler-9B es un modelo derivado de Qwen3.5-9B mediante ajuste fino con LoRA de atención (rango 32) posteriormente fusionado en los pesos base. La innovación clave es la eliminación del `lm_head` generativo y su sustitución por una cabeza de lectura de códigos de opción de 255 vías, lo que convierte la tarea de decisión clínica en una clasificación de opciones en una sola pasada de prefill. El modelo no puede generar texto libre por arquitectura.

Incluye calibración por tipo de pregunta integrada en el checkpoint (`choice: 1.5274`, `noul: 2.3185`, `score: 1.7035`) que se aplica automáticamente al cargar con `AutoModel.from_pretrained(..., trust_remote_code=True)`. El modelo base es vllm-sr/d3-flash (revisión 67e03e1bc157961c582ee7c6a35d9b15fada3dec, Apache-2.0), construido sobre Qwen/Qwen3.5-9B. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Se referencia el paper arXiv:2611.39842 para la metodología completa.

## Capacidades

- Clasificación clínica calibrada: devuelve probabilidades para cada opción ofrecida en una sola pasada de prefill.
- Preguntas de elección (`choice`) sobre 2 a 255 opciones, sin el límite habitual de 10 opciones.
- Preguntas de sí/no (`noul`) con probabilidad calibrada.
- Preguntas de puntuación (`score`) sobre 2 a 10 niveles ordenados.
- Abstención calibrada: umbral de confianza único que permite alcanzar el 98,2 % de precisión al 80 % de cobertura en documentación clínica (99,8 % al 50 %).
- Procesamiento de estados clínicos heterogéneos: notas de EHR, informes de alta, registros de ensayos clínicos, fichas de medicamentos de la FDA y preguntas médicas.
- No generativo: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: limitadas al inglés.
- Calibración integrada por tipo de pregunta aplicada automáticamente.

## Casos de uso

- Triage de documentación de urgencias: dado un informe de alta o nota de EHR, el modelo evalúa en una sola pasada si la documentación respalda un diagnóstico de shock séptico (pregunta `noul`) y selecciona el síndrome de mayor gravedad documentado entre las opciones ofrecidas (`choice`), con latencia de 33,7 ms.
- Verificación de codificación clínica: comprobar si una nota clínica justifica un código o diagnóstico concreto, usando preguntas `noul` calibradas y un umbral de confianza para derivar casos ambiguos a revisión humana.
- Evaluación de criterios de inclusión en ensayos clínicos: dado un registro de paciente y los criterios del ensayo, plantear preguntas `choice` o `noul` para determinar elegibilidad con probabilidades calibradas.
- Puntuación de gravedad y fuerza de evidencia: usar preguntas `score` sobre escalas ordenadas (por ejemplo, fuerza de evidencia de sepsis de "ninguna" a "definitiva") para cuantificar la solidez de los indicadores clínicos documentados.
- Clasificación de fichas de medicamentos de la FDA: extraer decisiones sobre indicaciones, contraindicaciones o interacciones planteando preguntas tipadas sobre el texto del etiquetado.
- Filtrado de alta confianza en pipelines de datos clínicos: aplicar el umbral de confianza integrado para procesar automáticamente el 80 % de los casos con un 98,2 % de precisión y enrutar el resto a revisión experta.
- Evaluación comparativa de decisiones clínicas: integrar el modelo en la suite MedDecide-Bench para medir calibración y precisión frente a otros modelos en paneles externos y exámenes médicos.

## Benchmarks y rendimiento

Resultados publicados en la model card (suite MedDecide, 14 modelos evaluados):

| Benchmark | Osler-9B | pplx-27B | elephant-1 |
|---|---|---|---|
| Macro 5 conjuntos | 0,7801 | 0,7600 | 0,7261 |
| Fresh Tier-2 (post-cutoff) | 0,9008 | no disponible | no disponible |
| EHR y documentación clínica | 0,8375 | 0,7415 (+9,6 pts) | 0,6776 (+15,9 pts) |
| Panel externo (7 datasets) | 0,5927 | no disponible | no disponible |
| Exámenes médicos | 0,7322 | no disponible | no disponible |
| MedNLI independiente | 0,8917 | 0,8748 | 0,8713 |
| General Medical QA | 0,7419 | no disponible | no disponible |
| ECE (calibración, panel externo) | 0,0229 | 0,1131 | 0,0873 |
| Latencia | 33,7 ms | 91,0 ms | 75,4 ms |
| VRAM | 17,3 GB | 52,9 GB | no disponible |
| Parámetros | 8,39B | 26,09B | 8,95B |

## Requisitos de hardware

- VRAM estimada: 17,3 GB para inferencia en BF16 según la model card.
- GPU recomendadas: A100, H100 o GPUs con al menos 24 GB de VRAM (RTX 3090, RTX 4090) para BF16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en BF16; en GPUs de 16 GB requeriría cuantización, no documentada para este checkpoint.
- Opciones de despliegue: transformers >= 5.0.0 con `trust_remote_code=True`; se incluye `d3_runtime` y `d3_server.py`; kernels opcionales `flash-linear-attention` en CUDA. Compatible con endpoints según tags.
- Latencia: 33,7 ms por consulta; 2,7 veces menor que pplx-27B y 2,2 veces menor que elephant-1.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Latencia | VRAM | Macro 5 conjuntos | ECE | Licencia |
|---|---|---|---|---|---|---|
| Osler-9B | 8,39B | 33,7 ms | 17,3 GB | 0,7801 | 0,0229 | Apache-2.0 |
| Osler-4B | 4,55B | 26,5 ms | 9,6 GB | 0,7530 | 0,0374 | Apache-2.0 |
| pplx-27B | 26,09B | 91,0 ms | 52,9 GB | 0,7600 | 0,1131 | no disponible |
| elephant-1 | 8,95B | 75,4 ms | no disponible | 0,7261 | 0,0873 | no disponible |

Osler-9B supera en macro a modelos de hasta 26B parámetros con una latencia 2,7 veces menor y un tercio de la VRAM, y ofrece la mejor calibración del conjunto evaluado.

## Limitaciones y advertencias

- Modelo no generativo: no puede producir texto libre, ejecutar tool calling ni razonar en múltiples pasos.
- Solo inglés: no soporta otros idiomas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos clínicos puede heredar sesgos de población y de codificación médica.
- Riesgo de alucinación: al ser un clasificador calibrado sobre opciones, el riesgo se traslada a una confianza mal calibrada en dominios fuera de distribución; se recomienda usar el umbral de confianza y validación externa.
- Longitud de contexto: no disponible; estados clínicos muy largos pueden truncarse.
- Uso clínico: no debe emplearse como sustituto del juicio clínico profesional; es una herramienta de apoyo a la decisión.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre idoneidad clínica.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de desplegar en producción.
- Dependencia de transformers >= 5.0.0 y de la revisión concreta del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinand/Osler-9B
- Paper: https://arxiv.org/abs/2611.39842
- Página del proyecto: https://abhinand5.github.io/MedDecide
- Leaderboard: https://huggingface.co/spaces/abhinand/MedDecide-Leaderboard
- Dataset de evaluación: https://huggingface.co/datasets/abhinand/MedDecide-Bench
- GitHub: https://github.com/abhinand5/MedDecide
- Ejemplos clínicos: https://github.com/abhinand5/MedDecide/blob/main/docs/examples.md
- Osler-4B: https://huggingface.co/abhinand/Osler-4B
- Colección HF: https://huggingface.co/collections/abhinand/osler-calibrated-medical-decision-models-6b0af4d7e2e7a5eed75e3619
- Modelo base: https://huggingface.co/vllm-sr/d3-flash
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
