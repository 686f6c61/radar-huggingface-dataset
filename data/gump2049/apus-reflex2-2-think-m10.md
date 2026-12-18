# gump2049/APUS-Reflex2.2-Think-M10

## Resumen

APUS-Reflex2.2-Think-M10 es un paquete de despliegue ("serving package") publicado por el usuario gump2049 sobre el modelo base apus-ailab/APUS_Reflex2.2. No es un modelo entrenado desde cero, sino un ajuste fino (finetune) del base orientado a dos funciones: generación de texto conversacional y un servicio de decisión adaptativo independiente, etiquetado por el autor como "decision-model" y "decision-index". El paquete se distribuye con librería vLLM y pesos en safetensors, con un tamaño de repositorio de 55,1 GB.

Su relevancia radica en la propuesta de un flujo de decisión en dos etapas: un lector congelado puntúa las opciones candidatas y, ante peticiones inciertas, un enrutador puede reordenar las opciones, generar un borrador corto y releerlo antes de decidir si lo utiliza. El autor reporta un índice público de 74,45 y un índice bruto de 80,55 en el conjunto de evaluación público 0.3, ejecutado con el motor nativo de un solo proceso y el preset `leaderboard_fast`.

El modelo declara soporte para inglés y chino, licencia Apache 2.0 y una arquitectura de texto etiquetada como `qwen3_5_text` en los metadatos de Hugging Face. El repositorio tiene un volumen de descargas muy bajo (25) y fecha de creación en diciembre de 2026, por lo que se trata de una publicación reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (etiqueta `qwen3_5_text` en metadatos); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros de Hugging Face no está verificado y el autor no lo declara) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (usado en el ejemplo de despliegue con vLLM); no se detallan otras variantes |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 55,1 GB) |
| Modelo base | apus-ailab/APUS_Reflex2.2 |
| Libreria de despliegue | vLLM |
| Pipeline | text-generation |
| Tamano del repositorio | 55,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5_text` en los metadatos de Hugging Face, que sugiere una familia de transformer de texto tipo Qwen. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo es un finetune del base apus-ailab/APUS_Reflex2.2, según los tags `base_model:finetune`.

La innovación técnica destacable es el servicio de decisión adaptativo, que opera con un lector congelado (el modelo base) para puntuar opciones candidatas. El flujo descrito por el autor es: petición -> lector -> enrutador -> primera respuesta; y, en caso de incertidumbre, el enrutador puede (a) comprobar opciones reordenadas, o (b) generar un borrador corto, releerlo y aplicar una comprobación de consistencia antes de decidir si lo usa. El generador fusionado (merged generator) por sí solo ofrece únicamente continuación de texto. El servicio de decisión requiere tanto los pesos fusionados de este repositorio como acceso al modelo base congelado en una revisión concreta.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Servicio de decisión adaptativo con puntuación de opciones mediante un lector congelado.
- Reordenación de opciones candidatas para reducir sesgo de posición en preguntas inciertas.
- Generación de borradores cortos con relectura y comprobación de consistencia antes de adoptarlos.
- Modo "think" implícito en el nombre del modelo (etiquetas think mencionadas en la denominación), orientado a razonamiento antes de responder.
- Despliegue mediante vLLM con cuantización FP8 y caché de prefijos.
- Soporte de servicio en una GPU o en dos GPU (componente de lectura y componente de generación separados).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Evaluación de sistemas de decisión: el paquete permite reproducir el índice público 0.3 (74,45) con el preset `leaderboard_fast` y el motor nativo de un solo proceso, sirviendo como referencia para comparar rutas de inferencia alternativas.
- Clasificación y selección entre opciones múltiples: el lector congelado puntúa candidatos y el enrutador reordena opciones cuando la confianza es baja, útil en tareas de pregunta de opción múltiple o enrutamiento de intenciones.
- Asistentes conversacionales bilingües inglés-chino: el modelo declara soporte para ambos idiomas y pipeline conversacional, adecuado para atención al usuario en mercados que requieran los dos idiomas.
- Generación de borradores con verificación: en flujos donde la precisión importa, el patrón borrador-relectura-consistencia permite descartar respuestas inconsistentes antes de mostrarlas.
- Despliegue en infraestructura con vLLM: el ejemplo de servicio con `--quantization fp8 --enable-prefix-caching` facilita integrar el modelo en pilas de inferencia existentes basadas en vLLM.
- Servicio en dos GPU: cuando se dispone de dos GPU compatibles, el componente de lectura y el de generación pueden separarse (`--readout-device cuda:0` y `--vllm-cuda-visible-devices 1`), lo que permite escalar la parte de generación de forma independiente.
- Investigación sobre inferencia adaptativa: el flujo de decisión documentado (lector, enrutador, reordenación, borrador, relectura) sirve como banco de pruebas para estudiar el coste en latencia frente a la ganancia en precisión.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Indice publico (public index) | 74,45 | Conjunto público 0.3, motor nativo de un solo proceso, preset `leaderboard_fast` |
| Indice bruto (raw index) | 80,55 | Mismas condiciones |
| Rendimiento privado Full | No disponible | Evaluado por los mantenedores del leaderboard por separado |

El autor advierte que los servicios de despliegue incluidos en el repositorio usan rutas de inferencia distintas a la del motor nativo empleado en la evaluación, por lo que la precisión y la latencia pueden variar respecto a las cifras reportadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 55,1 GB en safetensors y el ejemplo de despliegue usa cuantización FP8, pero el recuento de parámetros no está verificado y el autor no declara el tamaño del modelo, por lo que no se puede estimar con rigor.
- GPU recomendadas: no especificadas por el autor. El despliegue requiere un entorno Linux con CUDA y una build compatible de vLLM.
- Cabe en GPU de consumo: no determinado; dado el tamaño del repositorio (55,1 GB) y la necesidad de cargar además el modelo base congelado para el servicio de decisión, es poco probable que quepa en GPU de consumo de gama media.
- Opciones de despliegue: vLLM (`vllm serve . --served-model-name APUS-Reflex2.2-Think-M10 --quantization fp8 --enable-prefix-caching`), servicio de decisión con `deploy.sh --preset unified_champion`, y servicio opcional en dos GPU con `serve.py --readout-device cuda:0 --vllm-cuda-visible-devices 1 --vllm-gpu-mem 0.85`.
- Requisito adicional: el servicio de decisión necesita acceso al modelo base congelado apus-ailab/APUS_Reflex2.2 en la revisión `867cc8c050de230c6529c43bbe63f948db802040`, o una copia local indicada mediante `BASE_MODEL_DIR`.
- Latencia y throughput: no disponibles. El autor indica que la latencia puede diferir entre rutas de inferencia.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: el autor no publica parámetros, contexto ni resultados de benchmarks estándar, y no se identifican en la información proporcionada modelos directamente comparables de la misma categoría (servicios de decisión adaptativos con lector congelado). Como referencia estructural, el modelo se apoya en el base apus-ailab/APUS_Reflex2.2, del que hereda la arquitectura de texto; cualquier comparación con modelos de la familia Qwen o con otros sistemas de decisión requeriría datos que no están disponibles.

| Modelo | Parametros | Contexto | Indice publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS-Reflex2.2-Think-M10 | No disponible | No disponible | 74,45 (publico 0.3) | Apache 2.0 | Hugging Face, vLLM |
| apus-ailab/APUS_Reflex2.2 (base) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parámetros de Hugging Face no está verificado y el autor no declara el tamaño del modelo; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- El servicio de decisión requiere cargar tanto los pesos fusionados como el modelo base congelado, lo que duplica los requisitos de almacenamiento y memoria respecto a un despliegue de solo generación.
- Las cifras de evaluación (74,45 y 80,55) corresponden al motor nativo de un solo proceso con el preset `leaderboard_fast`; los servicios incluidos usan otras rutas de inferencia y pueden ofrecer precisión y latencia distintas.
- El rendimiento en el conjunto privado Full lo evalúan los mantenedores del leaderboard por separado y no está disponible.
- Solo se declaran inglés y chino como idiomas soportados; no hay información sobre cobertura de otros idiomas.
- No se documentan capacidades de tool calling, function calling, visión ni audio.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse `LICENSE` y `THIRD_PARTY_NOTICES` del repositorio para las atribuciones de terceros.
- El repositorio tiene muy poca tracción (25 descargas, 0 likes) y es reciente, por lo que no existe validación independiente de la comunidad.
- El autor recomienda usar el servicio solo en loopback para pruebas locales y establecer `APUS_TOKEN` de forma privada en servidor y cliente.
- No se especifican sesgos conocidos ni tasas de alucinación; al ser un finetune de un base con datos de entrenamiento no documentados, el riesgo de alucinación no puede acotarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex2.2-Think-M10
- Paquete de decisión independiente: https://huggingface.co/gump2049/APUS-Reflex-2.2-Think
- Guía de evaluación (dataset): https://huggingface.co/datasets/gump2049/APUS-Reflex-2.2-Think-Eval
- Modelo base: https://huggingface.co/apus-ailab/APUS_Reflex2.2
- Revisión concreta del base congelado: https://huggingface.co/apus-ailab/APUS_Reflex2.2/tree/867cc8c050de230c6529c43bbe63f948db802040
- Diagrama de flujo de decisión (archivo del repo): `assets/reflex22-think-m10-architecture.mmd`
