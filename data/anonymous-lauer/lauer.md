# anonymous-LaUER/LaUER

## Resumen

LaUER es un modelo de investigación multimodal desarrollado por el equipo anónimo LaUER que aprende una representación fusionada de señal de electrocardiograma (ECG) e imagen para la detección e interpretación de enfermedades cardiovasculares, apoyándose en lenguaje clínico. El modelo combina tres modalidades (señal ECG, imagen del ECG y texto clínico) y se entrena de forma acumulativa en tres etapas de granularidad semántica creciente: alineamiento señal-imagen-texto (SGL), fusión y trazabilidad guiada por consulta (CGL) y generación autoregresiva de informes y explicaciones (TGL).

El repositorio publicado contiene únicamente los checkpoints de pesos (3,6 GB en formato PyTorch `.pt`) junto con sus ficheros YAML de configuración emparejados, no el código de entrenamiento ni los logs originales. Es relevante ahora como artefacto de investigación reproducible para la comunidad de informática médica que trabaja en modelos multimodales aplicados a ECG, aunque carece de licencia declarada, benchmarks publicados y documentación de uso más allá del repositorio de código en GitHub.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni la arquitectura interna más allá de que se apoya en los codificadores de texto congelados MedCPT (Article Encoder y Query Encoder) del NCBI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal señal-imagen-texto; usa codificadores MedCPT congelados para texto; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch `.pt`) |
| Idiomas soportados | no disponible (el texto clínico se procesa vía MedCPT, orientado a inglés médico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (checkpoints), con ficheros YAML de configuración emparejados |

## Arquitectura y entrenamiento

LaUER es un modelo multimodal que fusiona tres modalidades: señal de ECG (probablemente registros tipo `.mat`), imagen del ECG (`.png`) y texto clínico. El texto se procesa mediante los codificadores MedCPT Article Encoder y Query Encoder del NCBI, que se mantienen congelados y deben descargarse por separado en el directorio `weights/`. El entrenamiento es acumulativo en tres etapas: SGL (Semantic Granularity Learning), que alinea señal, imagen y texto clínico; SGL_CGL (Concept Granularity Learning), que añade fusión señal-imagen, matching y trazabilidad guiada por consulta; y SGL_CGL_TGL (Token Granularity Learning), que incorpora generación autoregresiva de informes y explicaciones.

Los checkpoints publicados se organizan por semilla de entrenamiento (por ejemplo `seed42`, `seed20260915`), y el fichero `checkpoints.json` documenta la ruta del checkpoint, el YAML emparejado, la semilla y la época de cada artefacto. La variante `_o` del checkpoint CGL de la semilla `seed20260915` dispone de su propio YAML. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica explícitamente que los logs y métricas de entrenamiento originales no forman parte del release.

## Capacidades

- Detección de enfermedades a partir de señal de ECG e imagen de ECG.
- Alineamiento multimodal señal-imagen-texto clínico (etapa SGL).
- Fusión señal-imagen con matching y trazabilidad guiada por consulta (etapa CGL).
- Generación autoregresiva de informes clínicos y explicaciones (etapa TGL).
- Evaluación zero-shot mediante `python -m zeroshot.run_experiments` con el checkpoint y YAML emparejados.
- Integración con codificadores de texto médico MedCPT (Article y Query Encoder) para el procesamiento del lenguaje clínico.
- No se documentan capacidades de tool calling, function calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en detección automática de patologías cardiacas: el modelo permite evaluar en zero-shot la capacidad de identificar enfermedades a partir de pares señal-imagen de ECG, útil para replicar experimentos académicos.
- Generación de informes clínicos de ECG: la etapa TGL produce descripciones autoregresivas del trazado, aprovechable como línea base en sistemas de asistencia al diagnóstico.
- Explicabilidad de predicciones: la trazabilidad guiada por consulta de la etapa CGL permite estudiar qué regiones de la señal o imagen sustentan una decisión, relevante en auditoría de modelos médicos.
- Búsqueda y recuperación multimodal de ECG: el alineamiento señal-imagen-texto (SGL) sirve para prototipos de recuperación de registros similares a partir de una consulta en lenguaje clínico.
- Benchmarking de modelos multimodales médicos: los checkpoints por semilla permiten reproducir experimentos y comparar variantes de granularidad en un pipeline de evaluación controlado.
- Formación e investigación docente: el repositorio con YAML emparejados y verificación SHA256 facilita el estudio de arquitecturas multimodales aplicadas a señales biomédicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los logs y métricas de entrenamiento originales quedan fuera del release.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 3,6 GB, por lo que la inferencia probablemente requiere al menos una GPU con 8-16 GB de VRAM para cargar checkpoints y codificadores MedCPT, aunque no se confirma.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `--device cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del release es plausible en GPUs de 16 GB o más, pero no está documentado.
- Opciones de despliegue: el autor proporciona `inference.py` y `zeroshot.run_experiments` en el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo multimodal médico).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (modelos multimodales de ECG). Los modelos comparables habituales en la literatura (por ejemplo, enfoques de ECG-texto o ECG-imagen) no aparecen referenciados en la información proporcionada, y no se han publicado métricas de LaUER que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LaUER | no disponible | no disponible | no disponible | Checkpoints en HF, código en GitHub |
| Alternativas multimodales ECG | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara explícitamente que son "research artifacts" y que los logs y métricas originales no forman parte del release.
- Sin licencia declarada: no se especifican condiciones de uso comercial, lo que impide su adopción en producción sin aclaración previa del autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Dependencia de pesos externos: requiere descargar los codificadores MedCPT del NCBI, con sus propias condiciones de uso.
- Riesgo de alucinación en la generación de informes (etapa TGL): no se documentan mecanismos de mitigación ni evaluación de fidelidad clínica.
- Idiomas: el texto clínico se procesa vía MedCPT, orientado a inglés médico; no se declara soporte multilingüe.
- Sin información sobre sesgos demográficos o de adquisición de ECG, aspecto crítico en aplicaciones clínicas.
- No apto para uso clínico directo: no hay validación regulatoria ni estudios prospectivos documentados.
- Repositorio con 0 descargas y 0 likes: ecosistema de validación por la comunidad inexistente en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/anonymous-LaUER/LaUER
- Código y instrucciones de uso: https://github.com/anonymous-LaUER/LaUER_main
- MedCPT Article Encoder: https://huggingface.co/ncbi/MedCPT-Article-Encoder
- MedCPT Query Encoder: https://huggingface.co/ncbi/MedCPT-Query-Encoder
