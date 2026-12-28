# Lucasgitguy-co/Crev-0.5B

## Resumen

Crev 0.5B es un modelo multimodal de decisión desarrollado por Lucasgitguy-co (usuario de Hugging Face) que responde preguntas cerradas —sí/no, elección múltiple, puntuaciones numéricas y localización de cajas— sobre texto, capturas de pantalla, documentos y fotogramas de vídeo en un único forward pass. A diferencia de un modelo generativo, no produce texto libre: devuelve probabilidades calibradas para cada primitiva de decisión.

Técnicamente es un ensamblaje de tres modelos base congelados —SmolVLM2-500M-Video-Instruct para visión, multilingual-e5-small para intenciones y atributos de comentarios, y DistilBERT-MNLI para entailment— sobre los que se añaden seis cabezas entrenadas de 3,0 millones de parámetros (12 MB). El sistema completo suma 647.801.617 parámetros.

Su relevancia radica en el enfoque: en lugar de pedir a un LLM que genere una respuesta y parsearla, expone la incertidumbre directamente como distribución de probabilidad, con calibración ajustada sobre un split separado. Está publicado con licencia MIT y entrenado en GPUs gratuitas de Kaggle (T4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de tres modelos congelados (SmolVLM2-500M-Video-Instruct, multilingual-e5-small, DistilBERT-MNLI) más seis cabezas de decisión entrenadas de 3,0M de parámetros |
| Parametros totales | 647.801.617 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica ejecución en FP16 en los benchmarks) |
| Idiomas soportados | Inglés (etiqueta `en`); evaluación de intenciones MASSIVE en 11 idiomas |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (librería `pytorch`, dependencia de `safetensors`) |

## Arquitectura y entrenamiento

Crev combina tres backbones congelados con seis cabezas entrenadas que actúan como clasificadores de decisión. SmolVLM2 500M procesa imágenes y fotogramas de vídeo; multilingual-e5-small gestiona intenciones y atributos de comentarios; y DistilBERT-MNLI resuelve entailment. Las cabezas (3,0M parámetros, 12 MB) cubren distintos readouts según el formato de la pregunta: `intent`, `nli`, `finance`, `route`, `attribute`, `proxy`, `vision`, `action`, `motion` y `general`.

El entrenamiento se realizó en dos GPUs T4 gratuitas de Kaggle, con un split de calibración separado. Los datasets empleados incluyen AmazonScience/massive, google/civil_comments, anespo28/fincalc-nli, timm/imet-open-access y RedCatTeam/Roboarm-v1. La calibración redujo el ECE de elección múltiple de 0,0236 a 0,0136, aunque en sí/no quedó prácticamente igual (0,02009 → 0,02012). No se documenta uso de RLHF ni DPO.

## Capacidades

- Decisión sí/no con probabilidad calibrada (`noul`).
- Elección múltiple entre opciones con distribución de probabilidades y confianza (`choice`).
- Puntuación numérica con niveles discretos y valor esperado (`score`).
- Localización de cajas delimitadoras en coordenadas normalizadas (0–1) con probabilidad de presencia (`box`).
- Clasificación de intenciones sobre 60 nombres MASSIVE.
- Entailment NLI (entailment, neutral, contradiction).
- Verificación de afirmaciones financieras con análisis de cifras.
- Enrutado de acciones sobre árboles de accesibilidad (formato `[id] role name` y opciones `click <id>`).
- Atributos de contenido: toxicidad, insulto, amenaza y otros clasificadores sí/no.
- Procesamiento de imágenes y fotogramas de vídeo vía SmolVLM2.
- Todas las salidas son probabilidades, no texto generado.

## Casos de uso

- **Enrutado de acciones en agentes GUI**: dada una accesibilidad tree, el modelo selecciona el control `click <id>` con su probabilidad. El readout `route` obtuvo 100% de acierto en el panel de árboles de accesibilidad generados, lo que lo hace adecuado para agentes de navegación determinista en entornos controlados.
- **Moderación de contenido**: el readout `attribute` responde sí/no por categoría (toxicidad, insulto, amenaza) sobre comentarios. Evaluado sobre OpenAI moderation con 91,38% de acierto y AUROC 0,79, encaja en pipelines de filtrado previo donde se necesite una señal de confianza por categoría.
- **Detección de intenciones en asistentes conversacionales**: con las 60 etiquetas MASSIVE obtuvo 83,30% sobre 32.201 preguntas en 11 idiomas. Útil como clasificador rápido de intención antes de derivar a un modelo generativo.
- **Verificación de afirmaciones financieras**: el readout `finance` alcanzó 93,70% en 4.000 claims de FinCalc, aplicable a sistemas de conformidad que necesiten validar cálculos o cifras en documentos.
- **Localización de elementos en capturas**: el readout `box` responde dónde aparece un objetivo con coordenadas normalizadas. En 480 cajas presentes obtuvo IoU medio de 0,996, aunque el autor advierte que el entrenamiento se hizo sobre escenas generadas.
- **Clasificación de catálogo museístico**: iMet museum catalog classes con 45,99% en 1.533 preguntas; sirve como base para clasificación asistida donde no se requiera precisión alta, pero no para producción crítica.
- **Predicción de acciones sobre robot simulado**: Roboarm gripper prediction con 52,38% en 63 preguntas; apenas por encima del azar, por lo que solo es viable como prueba de concepto.

## Benchmarks y rendimiento

Panel de elección múltiple emparejado (test held-out, 50.286 preguntas en 40.300 estados, FP16 en dos T4):

| Dominio | Preguntas | Crev 0.5B | OpenJev 0.8B | OpenJev 2B |
|---|---:|---:|---:|---:|
| General | 560 | 83,75% | 46,61% | 65,54% |
| GUI | 360 | 100,00% | 67,78% | 88,06% |
| Documents | 4.303 | 92,68% | 51,50% | 53,94% |
| Streams | 423 | 92,91% | 56,50% | 65,72% |

Por fuente de test:

| Fuente | Preguntas | Acierto |
|---|---:|---:|
| MASSIVE intents (11 idiomas) | 32.201 | 83,30% |
| FinCalc financial claims | 4.000 | 93,70% |
| OpenAI moderation (sí/no por categoría) | 9.249 | 91,38% (AUROC 0,79) |
| Escenas generadas, cuatro primitivas | 2.880 | 93,44% elección, 99,79% sí/no y score, 100% box |
| Accessibility trees generados | 360 | 100,00% |
| iMet museum catalog classes | 1.533 | 45,99% |
| Roboarm gripper prediction | 63 | 52,38% |

El autor advierte que este panel está construido con sus propios formatos de tarea y que OpenJev se evaluó zero-shot, mientras que Crev recibió supervisión sobre ejemplos del mismo tipo. Por tanto, la tabla debe leerse como "Crev es mejor en estas tareas", no como una comparación de calidad global. Calibración ajustada: ECE de elección múltiple de 0,0236 a 0,0136; sí/no de 0,02009 a 0,02012.

## Requisitos de hardware

- VRAM estimada: el ensamblaje pesa 647,8M de parámetros; en FP16 ronda 1,3 GB de pesos más overhead de activaciones de SmolVLM2-500M (no se publica cifra exacta).
- GPU recomendadas: el autor entrenó y evaluó en NVIDIA T4 (16 GB); cualquier GPU con al menos 2–4 GB de VRAM libre en FP16 es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier NVIDIA reciente (GTX 16xx en adelante), Apple Silicon vía MPS y CPU.
- Despliegue: el autor proporciona un script `crev.py` en Python que selecciona CUDA, MPS o CPU automáticamente, con variable `CREV_DEVICE` para forzarlo. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Referencia |
|---|---|---|---|---|---|
| Crev 0.5B | 647,8M (3,0M entrenados) | No disponible | Decisiones calibradas (sí/no, choice, score, box) | MIT | Modelo analizado |
| OpenJev 0.8B | 0,8B | No disponible | Decisiones (comparativa del autor) | No disponible | [Hugging Face](https://huggingface.co/AlexWortega/openjev) |
| OpenJev 2B | 2B | No disponible | Decisiones (comparativa del autor) | No disponible | [Hugging Face](https://huggingface.co/AlexWortega/openjev) |
| SmolVLM2-500M-Video-Instruct | 500M | No disponible | Generación multimodal/vídeo | No disponible | Base congelada de Crev |

Crev se beneficia de entrenamiento supervisado sobre los formatos de evaluación, mientras OpenJev se evalúa zero-shot, por lo que la comparativa no es estrictamente homogénea.

## Limitaciones y advertencias

- **Alcance estrecho**: el autor es explícito en que el modelo está entrenado para formatos concretos de pregunta. Preguntado "Where is the save button?" sobre una imagen en blanco, devuelve una caja con `presence` 0,996. No debe usarse fuera de los formatos documentados.
- **Capacidades débiles documentadas**: iMet museum catalog classes 45,99% y Roboarm 52,38% (prácticamente azar). El vision head aprendió códigos numéricos en escenas generadas, no en imágenes naturales.
- **Calibración parcial**: aunque la calibración mejora elección múltiple (ECE 0,0236 → 0,0136), en sí/no empeora ligeramente (0,02009 → 0,02012) y también en los slices de documentos. El autor reconoce que no se cumple plenamente su gate de publicación en estos puntos.
- **Streams sí/no**: 119 de 120 frente a 120 de 120 de OpenJev 0.8B.
- **Idioma**: etiqueta `en`; aunque se evalúa MASSIVE en 11 idiomas, no hay garantía de rendimiento fuera del inglés en el resto de readouts.
- **Datos de entrenamiento no completamente públicos**: no se detallan composición ni número total de tokens.
- **Contexto**: no se especifica la longitud máxima soportada.
- **Licencia**: MIT para Crev; los tres modelos base tienen sus propias licencias que deben verificarse por separado antes de uso comercial.
- **Salida probabilística, no texto**: no es un LLM generativo; no sirve para tareas de generación abierta.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Crev-0.5B
- Repositorio de código: https://github.com/Gitguy268/crev
- Resultados V3: https://github.com/Gitguy268/crev/blob/main/docs/V3_RESULTS.md
- Auditoría de pares: https://github.com/Gitguy268/crev/blob/main/evals/v3-audit.json
- Modelo base (visión): https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Modelo base (intenciones): https://huggingface.co/intfloat/multilingual-e5-small
- Modelo base (NLI): https://huggingface.co/kweinmeister/distilbert-mnli
- Comparativa citada: https://huggingface.co/AlexWortega/openjev
- Datasets: https://huggingface.co/datasets/AmazonScience/massive, https://huggingface.co/datasets/google/civil_comments, https://huggingface.co/datasets/anespo28/fincalc-nli, https://huggingface.co/datasets/timm/imet-open-access, https://huggingface.co/datasets/RedCatTeam/Roboarm-v1
