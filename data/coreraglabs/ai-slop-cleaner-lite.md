# CoreRAGLabs/ai-slop-cleaner-lite

## Resumen

AI Slop Cleaner Lite es la versión open source de un motor de limpieza de datasets diseñado por CoreRAGLabs para eliminar texto de baja calidad, repetitivo y generado por IA (lo que el autor denomina "AI slop") de corpus destinados a fine-tuning, pre-training y bases de conocimiento RAG. No se trata de un modelo de lenguaje entrenado, sino de una utilidad basada en reglas heurísticas distribuidas como script Python (`slop_cleaner_lite.py`) que se ejecuta localmente sin dependencias externas.

La versión Lite incluida en este repositorio aplica un filtro de 12 patrones heurísticos y clichés para descartar fragmentos de texto sospechosos de ser relleno generado automáticamente. La versión Enterprise de pago (49 USD, distribuida como contenedor Docker con FastAPI) añade puntuación de perplejidad mediante un LLM (Qwen2.5-7B o personalizado), cálculo de "burstiness" según Goh-Barabási, caché LRU de perplejidad y telemetría de ahorro de tokens.

El interés de esta ficha es limitado desde el punto de vista de evaluación de modelos: el repositorio no contiene pesos, no publica arquitectura de red neuronal ni benchmarks, y su relevancia práctica se circunscribe a pipelines de curación de datos. Se documenta aquí por rigor, indicando explícitamente qué datos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; script Python con filtros heurísticos (12 patrones en la versión Lite) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible; la versión Enterprise declara motor multilingüe EN/TR, la Lite no especifica idiomas |
| Licencia | MIT |
| Formato de pesos | No disponible; se distribuye como script Python (`slop_cleaner_lite.py`) |

## Arquitectura y entrenamiento

El componente Lite no emplea aprendizaje automático. Es un script Python sin dependencias externas que aplica coincidencia de patrones y heurísticas sobre texto plano para detectar clichés y fórmulas repetitivas típicas de la generación automática. No hay fases de entrenamiento, RLHF, DPO ni dataset de entrenamiento asociado, porque no existe un modelo de parámetros.

La versión Enterprise, no incluida en este repositorio, incorpora componentes estadísticos y de modelo: puntuación de perplejidad calculada con un LLM (por defecto Qwen2.5-7B o uno personalizado), medida de burstiness mediante varianza en ventana deslizante según el enfoque de Goh y Barabási, y una caché LRU para sostener throughput alto con latencia baja. Estos componentes no están disponibles en la versión Lite ni se documentan sus detalles de implementación en la model card.

## Capacidades

- Filtrado heurístico de texto: detección de 12 patrones de clichés y fórmulas de relleno en la versión Lite.
- Procesamiento de ficheros de texto plano: acepta un `.txt` de entrada y genera `cleaned_dataset.txt`.
- Procesamiento de cadenas de texto directas desde línea de comandos.
- Ejecución local sin dependencias: cero llamadas a servicios externos, lo que encaja con requisitos de soberanía del dato.
- Demo integrada de ejemplo para validación rápida.
- En la versión Enterprise (no incluida): puntuación de perplejidad, burstiness, caché LRU, telemetría de ahorro en USD y API FastAPI en Docker.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso, al no ser un modelo generativo.

## Casos de uso

- Curación de datasets de fine-tuning: pasar un corpus `.txt` por el script para descartar fragmentos con clichés antes de alimentar un pipeline de entrenamiento, reduciendo ruido y coste de tokens.
- Limpieza previa de bases de conocimiento RAG: eliminar párrafos de relleno generados por IA que degradan la recuperación y la calidad de las respuestas del generador.
- Preprocesado en pipelines de datos on-premise: al no requerir red ni dependencias, puede ejecutarse en entornos aislados donde el dato no puede salir del servidor.
- Filtrado rápido de grandes volúmenes de texto scrapeado: la simplicidad heurística permite procesar ficheros grandes con bajo coste computacional, como paso previo a filtros más caros.
- Validación de calidad en CI/CD de datasets: integrar el script como paso de verificación que falla si la proporción de texto marcado como slop supera un umbral.
- Evaluación comparativa de la versión Lite frente a la Enterprise: usar la Lite como línea base heurística para justificar la adopción del motor de pago con perplejidad y burstiness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la versión Lite es un script Python sin modelo neuronal y no requiere GPU.
- GPU recomendadas: ninguna para la versión Lite. La versión Enterprise, al usar Qwen2.5-7B para perplejidad, requeriría GPU con VRAM suficiente para un modelo de 7B (estimación orientativa: 14-16 GB en FP16, 5-6 GB en cuantización de 4 bits), aunque el autor no publica requisitos oficiales.
- Cabe en cualquier CPU para la versión Lite; el coste depende del tamaño del fichero de entrada.
- Opciones de despliegue: ejecución directa con `python slop_cleaner_lite.py`; la versión Enterprise se distribuye como Docker con FastAPI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables con especificaciones verificables; las herramientas de filtrado de datasets (por ejemplo, clasificadores de calidad basados en modelos) no se detallan aquí por falta de datos objetivos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse como sustituto de un LLM.
- La versión Lite solo aplica 12 patrones heurísticos; su capacidad de detección es limitada frente a la versión Enterprise con perplejidad y burstiness.
- No se especifican los idiomas cubiertos por la versión Lite; la Enterprise declara EN/TR, por lo que el soporte para castellano no está garantizado.
- Riesgo de falsos positivos: los filtros por patrones pueden descartar texto legítimo que coincida con fórmulas comunes.
- La model card contiene marcadores de plantilla sin sustituir (enlace de Gumroad y de GitHub incompletos), lo que impide verificar la fuente y el soporte del proyecto.
- El repositorio no incluye pesos ni código de la versión Enterprise; solo el script Lite.
- Licencia MIT para la versión Lite, lo que permite uso comercial de ese componente; las condiciones de la versión Enterprise dependen de la licencia de Gumroad, no documentada aquí.
- Sin benchmarks ni métricas publicadas: no es posible evaluar su eficacia de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/CoreRAGLabs/ai-slop-cleaner-lite
- GitHub (enlace incompleto en la model card): https://github.com
- Versión Enterprise en Gumroad: https://coreraglabs.gumroad.com/l/ai-slop-cleaner
