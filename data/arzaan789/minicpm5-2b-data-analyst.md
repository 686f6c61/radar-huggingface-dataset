# arzaan789/minicpm5-2b-data-analyst

## Resumen

MiniCPM5 2B Data Analyst es un fine-tune de LoRA sobre el modelo base openbmb/MiniCPM5-2B-Base, publicado por el usuario arzaan789 en Hugging Face. El ajuste se ha orientado a tareas de análisis de datos: generación de consultas SQL, código de Pandas e interpretaciones breves de resultados tabulares. El autor lo presenta como un piloto de fine-tune, no como una versión optimizada para benchmarks.

El modelo cuenta con unos 2.516.756.480 parámetros según los metadatos del Hub y se distribuye en formatos safetensors y GGUF, con una cuantización Q4_K_M incluida en el repositorio. Está licenciado bajo Apache 2.0 y el repositorio ocupa 6,6 GB. Su relevancia actual radica en la posibilidad de ejecutarlo en local en hardware modesto (el autor lo entrenó en un Apple M2 con 8 GB de memoria unificada), orientado a flujos de análisis de datos asistido por LLM.

No se indican idiomas soportados ni longitud de contexto en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del modelo base; detalles no disponibles) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M incluida; safetensors completos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de LoRA (rank 16) sobre MiniCPM5-2B-Base, aplicado mediante ajuste supervisado (SFT) y fusionado posteriormente en los pesos originales. El conjunto de datos de entrenamiento es sintético, generado a partir de plantillas y de un tamaño reducido, con muestras que cubren SQL, código de Pandas e interpretación de resultados.

Según la model card, todo el proceso se ejecutó en un Apple M2 con 8 GB de memoria unificada. El autor describe el resultado como un piloto de fine-tune y no como un release optimizado para benchmarks, y no realiza afirmaciones de rendimiento. Las cuantizaciones GGUF se generaron con llama.cpp.

## Capacidades

- Generación de texto conversacional orientada a análisis de datos.
- Generación de consultas SQL a partir de instrucciones en lenguaje natural.
- Generación de código de Pandas para manipulación de datos tabulares.
- Interpretaciones breves de resultados tabulares.
- Ejecución local en hardware con memoria reducida gracias a la cuantización Q4_K_M.
- Compatible con Ollama y llama.cpp.
- Capacidades multilingües: no disponibles (los idiomas no están especificados).

## Casos de uso

- Asistencia a analistas de datos: el modelo traduce preguntas en lenguaje natural a consultas SQL ejecutables sobre esquemas tabulares, agilizando la exploración de bases de datos.
- Generación de scripts de Pandas: útil para crear código de limpieza, agregación y transformación de DataFrames dentro de notebooks o pipelines de análisis.
- Interpretación automática de resultados: el modelo resume brevemente la salida de consultas o tablas para incluirlas en informes o resúmenes ejecutivos.
- Ejecución local en portátiles con Apple Silicon: al incluir GGUF Q4_K_M y estar entrenado en un M2 de 8 GB, es desplegable en equipos de desarrollo sin GPU dedicada.
- Prototipado de asistentes de BI: puede integrarse en prototipos de chat que ayuden a construir consultas sobre un data warehouse.
- Educación y formación en SQL y Pandas: sirve como apoyo para generar ejemplos de consultas y explicar resultados tabulares en contexto docente.

No consta soporte verificado de tool calling, agentes multi-paso, visión, audio ni otras capacidades especiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no realiza afirmaciones de rendimiento y que se trata de un piloto de fine-tune.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB con cuantización Q4_K_M para un modelo de ~2,5B parámetros; ~5 GB en safetensors en fp16.
- GPU recomendadas: modelos de 2,5B caben en GPU consumer como RTX 3060, RTX 4060 o superiores; también en Apple Silicon con 8 GB de memoria unificada según el propio autor.
- Cabe en GPU consumer: sí, incluida la mayoría de tarjetas con 4 GB o más en cuantización Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/minicpm5-2b-data-analyst`), llama.cpp (`./llama-cli -m model-q4_k_m.gguf`) y cualquier stack compatible con GGUF; los safetensors pueden servirse con TGI o vLLM si el modelo base lo admite.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| arzaan789/minicpm5-2b-data-analyst | ~2,5B | no disponible | Apache 2.0 | Fine-tune LoRA para análisis de datos |
| openbmb/MiniCPM5-2B-Base | ~2,5B | no disponible | Apache 2.0 | Modelo base sin ajuste específico |
| Otros asistentes de análisis de datos locales | no disponible | no disponible | no disponible | No se dispone de comparativas verificadas |

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeño, sintético y generado por plantillas: puede generalizar peor que modelos entrenados con datos reales.
- El autor lo describe como piloto de fine-tune; no se recomienda asumir rendimiento competitivo frente a modelos más grandes o ajustados con datasets reales.
- Riesgo de alucinación en consultas SQL o código de Pandas no validado: conviene verificar la ejecución antes de usar en producción.
- Idiomas y longitud de contexto no especificados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus cuantizaciones pueden tener condiciones adicionales que conviene revisar.
- Sin benchmarks publicados ni evaluaciones independientes; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/arzaan789/minicpm5-2b-data-analyst
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-Base
