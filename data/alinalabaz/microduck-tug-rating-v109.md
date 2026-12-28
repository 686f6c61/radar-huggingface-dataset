# alinalabaz/microduck-tug-rating-v109

## Resumen

`alinalabaz/microduck-tug-rating-v109` es una política neuronal preentrenada para el escenario "Tug of War" del Microduck Arena, una arena de simulación para robots Microduck promovida por Pollen Robotics. El modelo es un remix de una larga cadena de políticas publicadas por la comunidad (jrubiosainz, DenRakEiw, rumezhak y el propio autor), combinadas mediante fusiones y búsqueda local iterativa. No es un modelo de lenguaje ni un controlador para un robot real, sino un fichero ONNX de una red pequeña (cuatro capas) que mapea 61 observaciones a 14 acciones.

La versión v109 destaca por ser una actualización diaria de la tabla de clasificación (*rating refresh*) del 2026-12-28. En las cinco rondas de rating que evalúa, obtiene 169,180279 cm, apenas 28 nanómetros por encima de la mejor política publicada en el momento de su construcción (jrubiosainz `tug-r644 search remix`, con 169,180278 cm) y 28 μm por encima de su propia versión anterior (`tug-rating-v108`, 169,180251 cm). La red subyacente es idéntica a la de v108 "respuesta por respuesta", por lo que en un combate de copa se comporta exactamente igual.

Su relevancia es acotada: no aporta capacidades generales, sino evidencia de un ciclo comunitario de mejora continua (fine-tuning por refuerzo contra el campo de la copa, fusiones de políticas y búsqueda local) con ganancias marginales medibles al sub-milímetro en la métrica de tracción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de 4 capas, exportada a ONNX (entrada 61 observaciones, salida 14 acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de política, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La política es una red de cuatro capas que produce 14 acciones a partir de un vector de 61 observaciones. Ha sido construida como *merge* de decenas de políticas comunitarias (etiqueta `base_model_relation: merge`, con más de 90 modelos base listados en la ficha). En concreto, las cinco rondas de rating parten de los combates publicados de jrubiosainz, mejorados alternativamente por la búsqueda local del autor y la de DenRakEiw.

El bloque de combate de copa proviene de un *fine-tuning* por aprendizaje por refuerzo ejecutado en siete rondas consecutivas contra el campo de la copa, arrancando desde `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak). Esta v109 corresponde a la séptima ronda iniciada desde `tug-rating-v7` a `tug-rating-v19`. El ajuste modificó las cuatro capas, sin alterar ningún peso en más de 0,09, y dejó intacto el normalizador de observaciones. No se documentan volúmenes de entrenamiento, composición del dataset ni procesos de RLHF/DPO (fuera de alcance en esta categoría).

## Capacidades

- Control de política en simulación: genera 14 acciones continuas a partir de 61 observaciones para el entorno Tug of War de Microduck Arena.
- Ejecución en formato ONNX, consumible por el framework `microduck`.
- Comportamiento de combate de copa idéntico al de `tug-rating-v108` (misma red subyacente).
- Participación en ranking de *rating* del Arena con métrica de tracción en centímetros.
- No dispone de generación de texto, código, razonamiento, visión, tool calling, agentes, multilingüismo ni capacidades multimedia.
- No es un controlador desplegable en un robot físico: la propia ficha declara "Simulation only".

## Casos de uso

- Investigación en políticas de control continuo: servir como punto de partida o referencia para experimentos de RL y fusión de políticas en entornos de robótica simulada, dado que la的红 cadena de modelos base documenta todas las iteraciones.
- Competiciones del Microduck Arena: inscribir la política en el espacio Tug of War para medir su puntuación frente al campo de la copa y comparar con el ranking vigente.
- Estudio de ciclos de mejora iterativa: analizar cómo ganancias del orden de 0,0001 cm por ronda se acumulan a lo largo de cientos de versiones, con trazabilidad completa en las etiquetas `base_model`.
- Reproducción de resultados: cargar el ONNX y ejecutar los cinco combates de rating con la semilla 1 para verificar el valor de 169,180279 cm.
- Integración en pipelines de evaluación automatizada: el formato ONNX de un único fichero facilita incorporar la política como benchmark en un sistema de testeo de políticas de robots simulados.
- Base para *fine-tuning* propio: al tratarse de un merge con linaje documentado, un investigador puede continuar el refinamiento por refuerzo desde esta política sin partir de cero.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating (5 combates, semilla 1) | 169,180279 cm |
| Rating de la version anterior (tug-rating-v108) | 169,180251 cm |
| Rating del lider al construirse (jrubiosainz tug-r644 search remix) | 169,180278 cm |
| Ganancia de busqueda local sobre combates base | 0,00000 a 0,0001 cm |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje. La única métrica reportada es la de rating en el Microduck Arena.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo es un único ONNX de red de 4 capas, por lo que la inferencia es trivial (orden de kilobytes/megabytes) y cabría en CPU.
- GPU recomendadas: no disponibles; no requiere GPU para ejecutarse, aunque el tag `base_model` incluye modelos con sufijo `rocm` de otro autor, sin que la ficha especifique requisitos.
- Compatibilidad con GPU consumer: previsiblemente sí, incluidas GTX/RTX de gama baja y CPU, pero no está confirmado en la documentación.
- Despliegue: ONNX Runtime (framework `microduck`). vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v109 | Politica ONNX | 169,180279 | ONNX | no disponible | Hugging Face, 0 descargas |
| jrubiosainz/microduck-tug-r644 (search remix) | Politica ONNX | 169,180278 | ONNX | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v108 | Politica ONNX | 169,180251 | ONNX | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Politica ONNX (base) | no disponible | ONNX | no disponible | Hugging Face |

Los cuatro pertenecen a la misma categoría de políticas de Tug of War del Microduck Arena. No hay datos de parámetros, contexto ni licencia para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- Simulación únicamente: la ficha advierte explícitamente de que no es un controlador para un robot real.
- Licencia no declarada: sin licencia publicada, el uso comercial es incierto y debe consultarse al autor antes de cualquier aplicación productiva.
- Sin idiomas ni capacidades generales: no es un LLM y no debe evaluarse con métricas de lenguaje o razonamiento.
- Ganancia marginal: la mejora sobre `tug-rating-v108` es de 28 nanómetros en la métrica, y sobre el líder del arena de 1 nanómetro; la red subyacente es idéntica a la de v108, por lo que en combate de copa no aporta diferencia.
- Alta dependencia del linaje: el comportamiento hereda las características de decenas de modelos base de terceros (jrubiosainz, DenRakEiw, rumezhak), cuyos licencias también son desconocidas.
- Documentación mínima: la model card está truncada y no detalla hiperparámetros, porcentajes de victoria ni número de parámetros.
- Riesgo de sobreajuste a la semilla de rating 1: los valores se reportan para esa semilla concreta y no hay evaluación estadística con múltiples semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v109
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (combate de copa): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base original de la cadena de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Líder del ranking citado: https://huggingface.co/jrubiosainz/microduck-tug-r644-6ed19d80
