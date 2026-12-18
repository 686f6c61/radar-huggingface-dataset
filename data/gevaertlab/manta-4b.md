# gevaertlab/MANTA-4B

## Resumen

MANTA-4B (Medical Answers, Natively from Text And images) es un modelo de decisión multimodal desarrollado por el Gevaert Lab del Departamento de Medicina Computacional de la Universidad de Stanford. A diferencia de un LLM generativo convencional, MANTA-4B no produce texto: recibe un caso clínico (texto o JSON), imágenes médicas opcionales y entre 1 y 64 preguntas con sus opciones de respuesta, y devuelve en un único forward pass una probabilidad calibrada para cada opción de cada pregunta.

El modelo parte del backbone vision-lenguaje Qwen3.5-4B, al que se añade una cabeza de decisión entrenada desde cero y se adaptan de forma end-to-end tanto la torre de lenguaje como la de visión mediante un entrenamiento multi-etapa orientado a la calibración de probabilidades. El checkpoint almacena 5,3 mil millones de parámetros en BF16 (tres shards safetensors, 10,6 GB), con una ventana de prompt de hasta 4.096 tokens y un consumo de VRAM de aproximadamente 16 GB en una sola GPU.

Su relevancia actual radica en el rendimiento declarado en tareas de decisión médica: 85,3 % de exactitud en MANTA-Bench medical (puesto 2 de 20 modelos de decisión, solo por detrás de MANTA-27B) y 86,1 % en 6.700 preguntas clínicas, por delante de modelos propietarios como Gemini 3.8 Flash (76,0 %) o Claude Sonnet 5.5 (74,6 %), con una latencia mediana de 68 ms por petición en una H100. Se distribuye bajo licencia Apache 2.0 y está orientado a investigación, no a uso clínico directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-lenguaje Qwen3.5-4B adaptado + cabeza de decisión nueva entrenada desde cero |
| Parametros totales | 5.287.287.300 (5,3B almacenados; el embedding de salida es una copia almacenada del embedding de entrada atado del backbone) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 4.096 tokens de prompt |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (con licencia del modelo base Qwen3.5-4B en `LICENSE_base_model`) |
| Formato de pesos | Safetensors (BF16, 3 shards, 10,6 GB; sha256 en `SHA256SUMS`) |

## Arquitectura y entrenamiento

MANTA-4B es un modelo de decisión, no un generador de texto. Sobre el backbone multimodal Qwen3.5-4B se añade una cabeza de decisión entrenada desde cero que puntúa directamente cada opción de respuesta, en lugar de generar tokens. Tanto la torre de lenguaje como la torre de visión se adaptan end-to-end en un proceso de entrenamiento multi-etapa diseñado específicamente para producir probabilidades de opción calibradas. El modelo acepta hasta 64 preguntas con sus opciones en un solo forward pass y devuelve una probabilidad por opción.

El entrenamiento utilizó aproximadamente 8,5 millones de peticiones de decisión, de las cuales el 68 % son médicas (texto e imágenes), con unas 600 horas de GPU H100 de pasos de entrenamiento. Las modalidades de entrada son imagen y texto: las señales fisiológicas se renderizan como imágenes, los volúmenes 3D de TC y RM se emplean como cortes 2D y los vídeos médicos como fotogramas individuales. No se detalla en la información disponible si hubo RLHF o DPO, ni la composición exacta del dataset más allá del porcentaje médico.

## Capacidades

- Clasificación y decisión sobre opciones múltiples: devuelve una probabilidad calibrada por cada opción de cada pregunta (hasta 64 preguntas por petición).
- Entrada multimodal: texto clínico (caso en texto o JSON) e imágenes médicas opcionales en la misma petición.
- Procesamiento de imagen médica: radiología (radiografía de tórax, radiografía digital, mamografía, ortopantomografía dental), tomografía computarizada (convencional, con contraste, micro-CT) y otras modalidades citadas en la model card.
- Patología y texto clínico: la model card incluye etiquetas de patología y clinical-text.
- Calibración de probabilidades: ECE-15 de 0,028 en los conjuntos de test in-domain.
- No genera texto: la salida es exclusivamente un vector de probabilidades por opción.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje asistido sobre casos clínicos estructurados: se envía un caso en JSON con antecedentes, hallazgos y una batería de preguntas con opciones; MANTA-4B devuelve probabilidades calibradas por opción en una sola pasada, lo que permite ordenar hipótesis por probabilidad y aplicar umbrales de derivación a revisión humana.
- Apoyo a lectura de radiología: para una radiografía de tórax o una mamografía, el modelo puntúa opciones de hallazgos o categorías diagnósticas; su calibración (ECE-15 de 0,028) permite usar las probabilidades directamente en flujos de priorización de estudios.
- Evaluación de exámenes médicos y bancos de preguntas: con 76,1 % de media en MedQA, MedMCQA, PubMedQA y HEAD-QA, sirve para validar ítems de evaluación, estimar dificultad de preguntas o construir líneas base en investigación educativa médica.
- Investigación en patología computacional: combinando texto clínico e imágenes de patología, el modelo puede puntuar opciones de clasificación en estudios retrospectivos, siempre con validación independiente y revisión clínica.
- Sistemas de segunda opinión en pipelines de investigación: al ejecutarse en unos 16 GB de VRAM con 68 ms de latencia mediana por petición en H100, puede desplegarse como servicio de scoring dentro de un pipeline de análisis por lotes de casos y comparar sus probabilidades con las de otros modelos de decisión.
- Filtrado y priorización de literatura o informes clínicos: usando la entrada de texto, el modelo puede clasificar resúmenes o informes contra opciones predefinidas (relevancia, categoría diagnóstica, nivel de evidencia) para reducir el volumen que revisa un especialista.
- Benchmarking interno de modelos médicos: al devolver probabilidades calibradas y admitir hasta 64 preguntas por petición, es adecuado como referencia local para comparar con APIs propietarias en conjuntos de evaluación propios.

## Benchmarks y rendimiento

| Benchmark | MANTA-4B | MANTA-27B | Mejor no-MANTA citado | Otros modelos citados |
|---|---|---|---|---|
| MANTA-Bench medical (exactitud) | 85,3 % (puesto 2 de 20) | 86,0 % | liquid-d1-ultra 71,0 % | — |
| Decisiones clínicas (6.700 preguntas) | 86,1 % | no disponible | — | Gemini 3.8 Flash 76,0 %; Claude Sonnet 5.5 74,6 %; GPT-6 Luna (chat) 62,4 %; MedGemma 27B (local) 52,3 % |
| Media de los 6 grupos de la tabla resumen (modelos open-weight) | 71,4 % (puesto 4 de 11) | 76,1 % | mammoth-1 75,5 %; pplx-decider-v1.2 72,9 % | — |
| Medical QA (MedQA, MedMCQA, PubMedQA, HEAD-QA) | 76,1 % de media (puesto 20 de 27) | no disponible | — | — |
| Calibración ECE-15 (test in-domain) | 0,028 | no disponible | — | — |
| Latencia mediana por petición (H100, batch 1) | 68 ms | 148 ms | — | — |

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB en una sola GPU para inferencia en BF16.
- GPU recomendadas: H100 (latencia medida de 68 ms por petición con batch 1); cualquier GPU con 16 GB o más de memoria debería poder alojar el checkpoint en BF16, aunque no se documentan mediciones en otras tarjetas.
- GPU de consumo: el tamaño de 16 GB queda fuera de las tarjetas de consumo de 8-12 GB; encajaría en tarjetas de 16 GB o más (por ejemplo, gama de 16 GB), pero no hay datos publicados de rendimiento en ellas.
- Opciones de despliegue: la model card indica `transformers` con `custom_code`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo las herramientas orientadas a generación de texto no aplican directamente.
- Latencia y throughput: latencia mediana de 68 ms por petición en H100 a batch 1; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | MANTA-Bench medical | VRAM | Licencia |
|---|---|---|---|---|---|---|
| MANTA-4B | Qwen3.5-4B | 5,3B almacenados | 4.096 tokens de prompt | 85,3 % | ~16 GB | Apache 2.0 |
| MANTA-27B | Qwen3.8-27B | no disponible | no disponible | 86,0 % | ~60 GB | no disponible en la información |
| MedGemma 27B | no disponible | 27B (según nombre) | no disponible | 52,3 % en decisiones clínicas | no disponible | no disponible en la información |
| liquid-d1-ultra | no disponible | no disponible | no disponible | 71,0 % | no disponible | no disponible en la información |

Entre los modelos open-weight comparados en la model card, MANTA-4B ocupa el puesto 4 de 11 por media de exactitud (71,4 %), por detrás de MANTA-27B (76,1 %), mammoth-1 (75,5 %) y pplx-decider-v1.2 (72,9 %), y es primero junto a MANTA-27B en decisiones médicas. Frente a modelos propietarios de propósito general, supera a Gemini 3.8 Flash, Claude Sonnet 5.5 y GPT-6 Luna en el conjunto de 6.700 decisiones clínicas, aunque estos se evalúan en modo chat y no como modelos de decisión dedicados.

## Limitaciones y advertencias

- Modelo de investigación, no dispositivo médico: la model card advierte explícitamente de que no debe usarse para diagnóstico, tratamiento ni ninguna decisión sobre pacientes sin validación independiente en datos propios y revisión por clínicos cualificados.
- No genera texto: no sirve para respuestas abiertas, resúmenes ni diálogo; solo puntúa opciones predefinidas.
- Solo inglés: el soporte multilingüe no está documentado.
- Ventana de contexto limitada a 4.096 tokens de prompt, lo que restringe casos clínicos muy extensos o baterías de preguntas con mucho texto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de probabilidades mal calibradas fuera de dominio: la calibración reportada (ECE-15 de 0,028) es en conjuntos de test in-domain.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento mayoritariamente médico (68 %) y en inglés puede limitar su comportamiento en otros dominios o poblaciones.
- Restricciones de licencia: Apache 2.0 para el modelo, pero debe respetarse además la licencia del modelo base Qwen3.5-4B incluida en `LICENSE_base_model`.
- Requiere `custom_code` en `transformers`, lo que implica confiar en código remoto del repositorio al cargar el modelo.
- El checkpoint almacena una copia del embedding de salida atado del backbone, por lo que el recuento de 5,3B parámetros incluye pesos redundantes respecto al backbone de 4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gevaertlab/MANTA-4B
- MANTA-27B: https://huggingface.co/gevaertlab/MANTA-27B
- Paper (arXiv): https://arxiv.org/abs/2612.23439
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
