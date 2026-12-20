# cal-data-audit/anagram-detector

## Resumen

Anagram Detector es un modelo de clasificacion de autoria desarrollado por cal-data-audit que etiqueta pasajes de prosa en ingles como humanos, asistidos por IA o generados por IA, y emite un veredicto a nivel de documento: Human, Mixed o AI. El modelo se distribuye en formato safetensors a traves de Hugging Face, con un repositorio de 4,7 GB, y esta disenado para ejecutarse en CPU sin necesidad de GPU.

El checkpoint por defecto es Ettin 400M (revision `2026-11-28-400m-ettin_research`), con una alternativa Qwen 0.8B (`2026-11-28-0.8b-qwen3.5_research`). La herramienta puntua el texto localmente, imprime el veredicto acompanado de pasajes etiquetados y admite salida JSON con puntuaciones y offsets de caracteres. Su relevancia actual radica en la creciente necesidad de auditar contenido textual frente a la generacion automatica, aunque el propio autor advierte que las estimaciones no pueden establecer autoria de forma concluyente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints basados en Ettin 400M y Qwen 0.8B) |
| Parametros totales | 400M (checkpoint por defecto, Ettin 400M); 0.8B (checkpoint Qwen 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de autoria que puntua pasajes de prosa en ingles y agrega los resultados a nivel de documento. Se ofrecen dos checkpoints: uno basado en Ettin 400M (por defecto) y otro basado en Qwen 0.8B, seleccionables mediante el parametro `--revision`. Cada model card de checkpoint lista los generadores utilizados durante el entrenamiento.

El pipeline de inferencia incluye un modelo de identificacion de idioma que se descarga en la primera ejecucion. La puntuacion se realiza localmente. El modelo asigna a cada segmento una etiqueta (`human`, `AA` para asistido por IA, `AG` para generado por IA, `na` para texto excluido) y calcula `weighted_ai_fraction`, que cuenta cada caracter generado por IA como uno y cada caracter asistido por IA como medio, dividiendo por el numero de caracteres evaluados. El veredicto es Human con un 10% o menos, AI con un 80% o mas, y Mixed en el rango intermedio. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion de autoria de pasajes de prosa en ingles (humano, asistido por IA, generado por IA).
- Veredicto agregado a nivel de documento (Human, Mixed, AI).
- Puntuacion local en CPU sin requerir GPU.
- Salida en formato JSON con veredicto, puntuaciones y offsets de caracteres mediante `--json`.
- Etiquetado por segmentos con marcas `human`, `AA`, `AG` y `na`.
- Identificacion automatica de idioma como paso previo (descarga un modelo de language identification).
- Seleccion de checkpoint mediante `--revision` (Ettin 400M o Qwen 0.8B).
- Requiere un minimo de 50 palabras de prosa en ingles en UTF-8 para puntuar un archivo.

## Casos de uso

- Auditoria editorial de articulos: el modelo puntua un archivo de texto de al menos 50 palabras y devuelve un veredicto Human, Mixed o AI junto con los pasajes sospechosos, util para revisiones editoriales previas a publicacion.
- Deteccion de contenido generado en plataformas educativas: integrado en un pipeline que procesa entregas de alumnos en ingles, permite senalar documentos con alta proporcion de texto generado por IA para revision humana posterior.
- Control de calidad en generacion de contenido asistida: al distinguir texto asistido (`AA`) de generado (`AG`), permite auditar cuanto contenido de un documento procede de herramientas de IA frente a redaccion humana.
- Analisis forense de documentos: la salida JSON con offsets de caracteres permite localizar exactamente que fragmentos de un texto han sido marcados como generados o asistidos por IA.
- Monitorizacion de repositorios de texto: ejecutado en CPU, puede procesar lotes de documentos en servidores sin GPU para auditar corpus de gran volumen.
- Investigacion sobre deteccion de autoria: los datasets de entrenamiento, benchmark y corpus fuente publicados por el autor permiten reproducir y evaluar el comportamiento del detector en estudios academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el flujo documentado ejecuta el modelo con `--device cpu`, por lo que no requiere GPU.
- Tamano del repositorio: 4,7 GB, aunque la descarga inicial puede omitir los pesos LFS con `GIT_LFS_SKIP_SMUDGE=1` y descargarlos despues.
- Checkpoints: Ettin 400M (por defecto) y Qwen 0.8B; el segundo es de mayor tamano y previsiblemente requiere mas memoria, aunque no se especifican cifras.
- Entorno: Python 3.12 mediante `uv`, con dependencias instaladas con backend CPU (`--torch-backend cpu`).
- Opciones de despliegue: el repositorio incluye `inference.py` para ejecucion local; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El propio autor advierte de que las estimaciones no pueden establecer autoria de forma concluyente.
- Solo soporta ingles; el pipeline incluye identificacion de idioma y omite archivos que no cumplen los requisitos.
- Requiere un minimo de 50 palabras de prosa en ingles en UTF-8 para puntuar un archivo.
- La licencia no esta disponible, por lo que no puede confirmarse si se permite el uso comercial.
- Los umbrales del veredicto (10% para Human, 80% para AI) son heuristicos y pueden producir clasificaciones erroneas en textos mixtos o atipicos.
- No se dispone de informacion sobre sesgos, tasa de alucinacion ni evaluacion de robustez frente a adversariales.
- El modelo depende de un modelo auxiliar de identificacion de idioma que se descarga en la primera ejecucion, lo que anade una dependencia externa.
- No se documentan resultados de benchmarks que permitan calibrar su fiabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cal-data-audit/anagram-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/cal-data-audit/anagram-training
- Benchmark: https://huggingface.co/datasets/cal-data-audit/anagram-bench
- Corpus fuente: https://huggingface.co/datasets/cal-data-audit/anagram-corpus
- Informe de investigacion: https://anagram.cal-data-audit.org/
- Checkpoint Ettin 400M: https://huggingface.co/cal-data-audit/anagram-detector/blob/2026-11-28-400m-ettin_research/README.md
- Checkpoint Qwen 0.8B: https://huggingface.co/cal-data-audit/anagram-detector/blob/2026-11-28-0.8b-qwen3.5_research/README.md
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
