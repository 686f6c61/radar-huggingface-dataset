# krazyjakee/gandalf

## Resumen

Gandalf 0.0.16 es un modelo de clasificación de texto orientado a moderación de políticas semánticas en local, desarrollado por el usuario krazyjakee. Se presenta como un trabajador ("worker") completo en Python que evalúa si un mensaje incumple una de 30 políticas semánticas predefinidas, combinando un cross-encoder afinado, modelos de frases y cabezas de clasificación a nivel de oración. Su objetivo es ofrecer moderación de contenido ejecutable sin depender de servicios externos, pensada para investigación y despliegue local.

El modelo se construye sobre cross-encoder/nli-deberta-v3-xsmall como base modificada, con 70.830.337 parámetros totales y un tamaño de repositorio de 0,5 GB. Según la model card, alcanza un 60,06 % de consecución del objetivo en el benchmark de investigación all-40 del sitio e2em.org, aunque ese resultado incluye las reglas híbridas en Rust del proyecto y no solo el modelo. El autor advierte explícitamente de que la métrica no es una estimación de fiabilidad en producción.

La relevancia actual del modelo es limitada y muy específica: es un artefacto de investigación con licencia pendiente de resolver, solo en inglés y con 6 descargas en el momento de la consulta. Resulta útil como referencia para quien investigue moderación local basada en cross-encoders y políticas semánticas, pero no como componente listo para producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v3-xsmall, combinado con modelos de frases (all-MiniLM-L6-v2) y cabezas de clasificación por oración |
| Parametros totales | 70.830.337 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | gandalf-research-preview-source-terms-pending (términos de investigación; sin licencia de reutilización ni autorización comercial) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura combina un cross-encoder derivado de cross-encoder/nli-deberta-v3-xsmall, un modelo de embeddings de frases congelado basado en all-MiniLM-L6-v2 y cabezas de clasificación a nivel de oración. El trabajador en Python integra estos componentes junto con umbrales congelados definidos en `preset.json`, de modo que la decisión final no depende de un único clasificador sino de la combinación de cross-encoder, modelos de frases y cabezas de oración. El autor insiste en conservar todos los activos del modelo porque el worker los usa conjuntamente.

La procedencia de los datos de entrenamiento incluye NVIDIA Aegis 2.0 (CC-BY-4.0), el Dynamically Generated Hate Speech Dataset de Vidgen et al. (2021, CC-BY-4.0), Jigsaw Toxic Comment (dataset CC0 con texto de Wikipedia bajo CC-BY-SA-3.0), puntuaciones de un profesor Shieldstral y ejemplos escritos por el proyecto y revisados por modelo. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. El autor declara que la revisión de fuentes y de las salidas del profesor sigue incompleta.

## Capacidades

- Clasificación de texto para moderación: evalúa mensajes frente a 30 políticas semánticas predefinidas y emite una puntuación JSON.
- Detección de incumplimiento de políticas concretas, como amenazas de daño, mediante el cross-encoder y los umbrales congelados.
- Ejecución local: el repositorio incluye el worker completo en Python, ejecutable con `python3 preset_backend.py --model-path .`.
- Emisión de un registro de disponibilidad ("readiness record") seguido de la puntuación JSON.
- Soporte de inferencia por línea de comandos con entrada JSON que incluye mensaje y política.
- Capacidades multilingües: no disponibles; el modelo solo declara inglés.
- Tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponibles.

## Casos de uso

- Moderación local de comunidades pequeñas: el worker evalúa mensajes contra políticas como amenazas de daño y devuelve una puntuación JSON, lo que permite integrarlo en un bot de moderación sin enviar contenido a servicios externos.
- Investigación sobre clasificación de políticas semánticas: sirve para reproducir el benchmark all-40 del proyecto y estudiar el comportamiento de cross-encoders combinados con cabezas de oración.
- Filtrado previo en pipelines de datos: puede puntuar grandes lotes de mensajes etiquetados para descartar contenido que incumpla una política concreta antes de un análisis posterior.
- Evaluación comparativa de bases DeBERTa-v3-xsmall: al estar construido sobre un cross-encoder NLI pequeño, resulta útil como referencia para medir cuánto aporta el ajuste fino frente a la base original.
- Docencia y experimentación con moderación basada en reglas y modelos: la combinación de umbrales congelados en `preset.json` y modelos neuronales permite ilustrar arquitecturas híbridas de moderación.
- Pruebas de concepto de moderación en entornos air-gapped: al ejecutarse en local con 0,5 GB de repositorio, puede desplegarse en máquinas sin acceso a internet para validar flujos de moderación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| All-40 research benchmark (e2em.org) | 60,06 % de consecución del objetivo | Incluye las reglas híbridas en Rust del proyecto, no solo el modelo; el autor advierte que no es una estimación de fiabilidad en producción |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 70,8 millones de parámetros y un repositorio de 0,5 GB, la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas actuales, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: el worker propio en Python (`preset_backend.py`) con `transformers`; el tag `text-embeddings-inference` sugiere compatibilidad con TEI, pero no se detalla. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gandalf 0.0.16 | 70,8 M | No disponible | Moderación de políticas semánticas | Términos de investigación pendientes | Hugging Face, 6 descargas |
| cross-encoder/nli-deberta-v3-xsmall | No disponible | No disponible | Inferencia de lenguaje natural (NLI) | Apache-2.0 | Hugging Face |
| all-MiniLM-L6-v2 | No disponible | No disponible | Embeddings de frases | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia sin resolver: no se concede licencia de reutilización ni autorización de uso comercial; los términos de investigación y no comerciales de las fuentes heredadas siguen pendientes.
- Solo inglés: no hay soporte declarado para otros idiomas.
- El 60,06 % del benchmark all-40 incluye las reglas híbridas en Rust del proyecto y se basa en evidencias etiquetadas por modelo y expuestas repetidamente; el autor advierte que no es una estimación de fiabilidad en producción.
- La revisión de fuentes y de las salidas del profesor Shieldstral está incompleta, lo que añade incertidumbre sobre la calidad y los sesgos del entrenamiento.
- Riesgo de alucinación y sesgos: no documentados explícitamente; al entrenarse con datasets de toxicidad y hate speech, puede heredar sesgos de esas fuentes.
- Longitud de contexto no especificada, lo que impide evaluar su comportamiento con mensajes largos.
- El modelo base modificado y el modelo de frases congelado declaran Apache-2.0, pero esa licencia no se extiende automáticamente al modelo derivado.
- Uso en producción desaconsejado por el propio autor hasta que se resuelvan los términos y la revisión de procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/krazyjakee/gandalf
- Benchmark de investigación: https://e2em.org/research.html
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-xsmall
- Modelo de frases: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dynamically Generated Hate Speech Dataset: https://github.com/bvidgen/Dynamically-Generated-Hate-Speech-Dataset
- Términos del modelo: https://huggingface.co/krazyjakee/gandalf/blob/main/README.md#terms
