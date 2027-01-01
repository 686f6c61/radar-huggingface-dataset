# infers-ai/duplexjev-4b-para-liveturn-plans

## Resumen

`infers-ai/duplexjev-4b-para-liveturn-plans` no es un modelo de pesos, sino un repositorio de planes de optimización de inferencia específicos por hardware para el modelo `duplexjev-4b-para-liveturn`, cuyos pesos se distribuyen por separado. Lo publica la organización `infers-ai` bajo licencia MIT y su contenido consiste en ficheros `plan.json` con configuraciones de ejecución afinadas para dispositivos concretos.

El repositorio incluye, de momento, un único plan público dirigido a Metal en Apple M4 Pro, con mediciones del editor que reportan una reducción del tiempo mediano de 1644,27 ms a 789,54 ms (aceleración de 2,08×) y del P95 de 1659,32 ms a 808,21 ms sobre una ronda pública completa de peticiones de benchmark. El material es relevante para desarrolladores que despliegan el modelo base en hardware Apple y buscan planes de ejecución reproducibles en lugar de ajustes ad hoc.

La información disponible no describe la arquitectura, el tamaño efectivo ni el contexto del modelo subyacente; el sufijo "4b" del nombre sugiere 4 mil millones de parámetros, pero no se confirma en la model card. Cualquier evaluación del modelo debe complementarse con la documentación del repositorio de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del modelo sugiere 4B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (los pesos se distribuyen en un repositorio separado; este repositorio contiene planes `plan.json`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo `duplexjev-4b-para-liveturn` ni sobre sus datos de entrenamiento en la información disponible. El repositorio documenta únicamente planes de optimización de inferencia: configuraciones por dispositivo, con ficheros JSON versionados (por ejemplo, `plans/metal/apple-m4-pro/plan.json`), generados o validados por el editor.

El formato de la model card (`infers-plan-card:v1`) indica que estos planes se aplican sobre el runtime de inferencia del modelo y que el editor recomienda revisar el código nativo antes de aplicarlos. El plan publicado para Metal en Apple M4 Pro reporta tiempos medianos y P95 antes y después de la optimización sobre la misma carga de trabajo.

## Capacidades

- El repositorio no describe capacidades funcionales del modelo; solo proporciona planes de ejecución optimizados.
- Rendimiento medido en Apple M4 Pro con Metal: mediana de 1644,27 ms en línea base frente a 789,54 ms con el plan aplicado (2,08×); P95 de 1659,32 ms frente a 808,21 ms.
- Aplicación de planes por hardware mediante ficheros `plan.json` versionados en el repositorio.
- Compatibilidad con el runtime nativo del modelo `duplexjev-4b-para-liveturn` (no se especifica cuál).
- Generación de texto, razonamiento, código, tool calling, agentes o multimodalidad: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Despliegue en Mac con Apple Silicon: aplicar `plans/metal/apple-m4-pro/plan.json` en un servicio de inferencia local sobre M4 Pro para reducir la latencia mediana a la mitad (de ~1,64 s a ~0,79 s por petición en la ronda pública de referencia).
- Servicios de inferencia con SLA de latencia: usar los valores P95 publicados (808,21 ms con plan frente a 1659,32 ms en línea base) para dimensionar timeouts y colas en entornos Metal.
- Integración en pipelines de CI de rendimiento: ejecutar la ronda pública de benchmark del repositorio como test de regresión y comparar medianas y P95 entre versiones de plan.
- Evaluación de proveedores de runtime: comparar el rendimiento del modelo con y sin plan en el mismo dispositivo para decidir si conviene adoptar el runtime nativo.
- Reproducibilidad de experimentos: fijar la versión del `plan.json` junto a la del repositorio de pesos para garantizar comparaciones homogéneas entre despliegues.
- Auditoría de código antes de producción: revisar el código nativo y las modificaciones que aplica el plan, tal como recomienda el editor, antes de habilitarlo en un entorno con datos sensibles.

## Benchmarks y rendimiento

Datos publicados por el editor para el plan de Metal en Apple M4 Pro (tiempos en milisegundos; la ronda pública completa incluye todas las peticiones públicas del benchmark):

| Dispositivo | Benchmark | Mediana linea base (ms) | Mediana con plan (ms) | P95 linea base (ms) | P95 con plan (ms) | Aceleracion |
|---|---|---:|---:|---:|---:|---:|
| Apple M4 Pro | Ronda publica completa | 1644,27 | 789,54 | 1659,32 | 808,21 | 2,08× |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del repositorio de pesos de `duplexjev-4b-para-liveturn`).
- GPU recomendadas: Apple M4 Pro es el único dispositivo con plan y mediciones publicadas; el resto, no disponible.
- Cabe en GPU de consumo: hay un plan para Apple M4 Pro (SoC de consumo de gama alta); no se indica compatibilidad con otras GPU de consumo.
- Opciones de despliegue: runtime nativo del modelo con planes `plan.json` por dispositivo; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 789,54 ms y P95 de 808,21 ms con plan en Apple M4 Pro sobre la ronda pública completa; throughput no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni métricas de calidad del modelo subyacente.

## Limitaciones y advertencias

- Este repositorio no contiene pesos del modelo: no es desplegable por sí solo y requiere obtener `duplexjev-4b-para-liveturn` por separado.
- Existe un único plan publicado (Metal, Apple M4 Pro); no hay planes para CUDA, ROCm ni otros dispositivos.
- Las mediciones de rendimiento son del editor y corresponden a una carga de trabajo concreta (ronda pública de benchmark); pueden no trasladarse a otras cargas, lotes o longitudes de secuencia.
- El editor recomienda revisar el código nativo antes de aplicar un plan; aplicar configuraciones no auditadas en producción entraña riesgo.
- Los planes `plan.json` pueden quedar obsoletos si cambia el runtime o el modelo; no se indica política de versionado ni compatibilidad.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; las condiciones de los pesos del modelo subyacente deben verificarse en su propio repositorio.
- Sesgos, riesgo de alucinación y limitaciones de idioma o contexto del modelo subyacente: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infers-ai/duplexjev-4b-para-liveturn-plans
- Plan Metal para Apple M4 Pro: https://huggingface.co/infers-ai/duplexjev-4b-para-liveturn-plans/blob/main/plans/metal/apple-m4-pro/plan.json
- Repositorio de pesos del modelo `duplexjev-4b-para-liveturn`: no disponible en la información proporcionada.
