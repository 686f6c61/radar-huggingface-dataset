# arzaan789/lfm2.5-1.2b-data-analyst

## Resumen
LFM2.5 1.2B Data Analyst es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-1.2B-Base, orientado a tareas de análisis de datos: generación de consultas SQL, código de Pandas e interpretaciones breves de resultados tabulares. Lo publica el usuario arzaan789 en Hugging Face y se distribuye con un total de 1.170.340.608 parámetros de pesos completos, en formatos safetensors y GGUF (Q4_K_M incluido en el repositorio, de 3,1 GB).

El ajuste se realizó con LoRA (rango 16) sobre un conjunto de datos sintético y generado por plantillas, cubriendo SQL, Pandas e interpretación de resultados, y posteriormente fusionado en los pesos del modelo base. El autor indica explícitamente que se trata de un piloto y no de un lanzamiento ajustado por benchmarks, por lo que no hay métricas publicadas.

Su relevancia radica en su tamaño reducido (1,2 B parámetros) y su disponibilidad en GGUF, lo que permite ejecutarlo en local en hardware modesto, incluidos equipos Apple Silicon con memoria unificada limitada, y desplegarlo con Ollama o llama.cpp sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de LiquidAI; detalles no incluidos en la información proporcionada) |
| Parametros totales | 1.170.340.608 (~1,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (incluido en el repositorio); safetensors |
| Idiomas soportados | no disponible |
| Licencia | LFM Open Licence v1.0 (etiqueta Hub: other, license_name: lfm1.0) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo es un derivado del modelo base LiquidAI/LFM2.5-1.2B-Base con 1.170.340.608 parámetros. La información publicada no detalla la arquitectura interna del modelo base, por lo que no se puede confirmar si es un transformer denso, híbrido u otra variante.

El ajuste se llevó a cabo con LoRA de rango 16 sobre un conjunto de datos sintético generado a partir de plantillas, con ejemplos de SQL, código Pandas e interpretación de resultados tabulares. Los adaptadores se fusionaron en los pesos del modelo base. El autor indica que el entrenamiento se realizó en un Apple M2 con 8 GB de memoria unificada, que el conjunto de datos es pequeño y sintético y que no se hizo ajuste guiado por benchmarks. Los archivos GGUF del repositorio se generaron con llama.cpp.

## Capacidades
- Generación de consultas SQL a partir de descripciones en lenguaje natural.
- Generación de código de análisis de datos con Pandas.
- Redacción de interpretaciones breves de resultados tabulares.
- Generación de texto conversacional y de uso general heredada del modelo base.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Ejecución en local con Ollama y llama.cpp mediante los archivos GGUF.
- No se documentan capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Generación de SQL en pipelines de análisis: el modelo puede traducir preguntas en lenguaje natural sobre una tabla a consultas SQL, como primer borrador que luego se valida manualmente, gracias a su ajuste específico en esa tarea y a su tamaño reducido, que permite ejecutarlo junto al resto de la herramienta.
- Prototipado de notebooks con Pandas: el usuario describe una operación (agrupación, limpieza, agregación) y el modelo devuelve el código Pandas correspondiente, útil en entornos de ciencia de datos con poca latencia y sin conexión a la nube.
- Resúmenes automáticos de resultados tabulares: a partir de una salida de consulta o de un DataFrame agregado, el modelo produce una interpretación breve para insertar en informes o en una interfaz de business intelligence.
- Asistente local para analistas en portátiles Apple Silicon: al distribuirse en GGUF y haberse entrenado en un M2 de 8 GB, cabe en equipos de consumo y permite consultas sin enviar datos a servicios externos.
- Integración en documentación técnica y wikis internas: el modelo puede responder preguntas sobre esquemas de datos y generar ejemplos de consultas SQL o de código Pandas para incluir en guías de uso.
- Automatización de tareas de ETL asistida: generación de fragmentos de código de transformación y de comprobaciones sobre columnas, pensado para revisión humana en pipelines de datos.
- Evaluación comparativa de fine-tunes pequeños: como ejemplo reproducible de un ajuste LoRA con presupuesto de hardware muy bajo (M2 de 8 GB), sirve de referencia para estudiar el coste y las limitaciones de fine-tunes sintéticos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que no se hacen afirmaciones sobre benchmarks y que el modelo es un piloto sin ajuste orientado a métricas.

## Requisitos de hardware
- VRAM estimada: para pesos completos en safetensors de ~1,2 B parámetros, en torno a 2,5-3 GB en FP16/BF16 (estimación a partir del tamaño de parámetros, no publicada por el autor); con GGUF Q4_K_M, aproximadamente 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar la versión Q4_K_M; para pesos completos se recomienda una GPU con 4-8 GB. No se han publicado pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060 y superiores con la cuantización Q4_K_M; también en Apple Silicon con 8 GB de memoria unificada, ya que el autor entrenó la serie en un M2 de 8 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/lfm2.5-1.2b-data-analyst`), llama.cpp (archivo GGUF Q4_K_M), y cualquier runtime que cargue safetensors, como transformers. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arzaan789/lfm2.5-1.2b-data-analyst | ~1,2 B | no disponible | LFM Open Licence v1.0 | Hugging Face (safetensors y GGUF) | Fine-tune LoRA de LiquidAI/LFM2.5-1.2B-Base para SQL, Pandas e interpretación de resultados; sin benchmarks publicados |
| LiquidAI/LFM2.5-1.2B-Base | ~1,2 B | no disponible | LFM Open Licence v1.0 | Hugging Face | Modelo base; capacidades generales sin especialización declarada en análisis de datos |
| Otros fine-tunes de ~1-1,5 B en Hugging Face | no disponible | no disponible | variable | Hugging Face | Categoría heterogénea; no se dispone de datos concretos de comparación en la información proporcionada |

No se dispone de datos de benchmarks ni de detalles de contexto para realizar una comparación cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias
- El autor declara que el conjunto de entrenamiento es pequeño, sintético y generado por plantillas, por lo que el comportamiento puede ser frágil ante esquemas de datos y consultas no representados en esa plantilla.
- Es un piloto y no se han publicado benchmarks; no debe asumirse equivalencia de calidad con modelos ajustados para lanzamiento.
- Riesgo de alucinación en nombres de tablas, columnas, funciones SQL o de Pandas, especialmente fuera del dominio del conjunto sintético.
- No se han documentado idiomas soportados; el entrenamiento descrito se atribuye a tareas de SQL, Pandas e interpretación de resultados, sin información sobre cobertura multilingüe.
- La licencia LFM Open Licence v1.0 no es una licencia permisiva estándar (Apache 2.0, MIT); es necesario revisar los términos de la licencia del modelo base antes de cualquier uso comercial.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no debe emplearse en esos escenarios sin evaluación previa.
- El contexto máximo no se ha publicado; no se recomienda asumir ventanas largas para análisis de documentos extensos.
- El repositorio se publicó recientemente y no registra descargas ni valoraciones, por lo que no existen señales de comunidad sobre su calidad.
- Al ser un derivado del modelo base, cualquier restricción o sesgo heredado de LiquidAI/LFM2.5-1.2B-Base aplica también a este ajuste.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/arzaan789/lfm2.5-1.2b-data-analyst
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Licencia (archivo LICENSE del modelo base): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
