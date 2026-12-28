# alinalabaz/microduck-tug-rating-v107

## Resumen

`microduck-tug-rating-v107` es una política de control entrenada para la competición **Tug of War** de la Microduck Arena, un entorno de simulación de robótica impulsado por la comunidad en torno al robot Microduck de Pollen Robotics. Lo publica el usuario de Hugging Face `alinalabaz` y se distribuye como un único archivo ONNX que mapea 61 observaciones de entrada a 14 acciones de salida.

El modelo no es un modelo de lenguaje ni un controlador para un robot físico: la propia model card indica explícitamente que es "solo para simulación" y "no es un controlador para un robot real". Su propósito es maximizar la puntuación de arrastre (medida en centímetros) en la modalidad de rating de la arena, compitiendo contra el resto de políticas publicadas en la comunidad.

La versión v107 corresponde a una actualización diaria de la tabla de rating del 28 de diciembre de 2026. Se trata de un *remix*: las cinco contiendas de rating parten de una política de `jrubiosainz` (`tug-r632 search remix`) y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v106`, por lo que en una contienda de copa se comporta exactamente igual que aquella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal (red de 4 capas según la model card) en formato ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (sin ventana de contexto: 61 observaciones de entrada, 14 acciones de salida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es una red neuronal compuesta por cuatro capas que recibe un vector de 61 observaciones y produce 14 acciones. Según la model card, esta versión se obtuvo mediante un ajuste fino con aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez derivaba de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`). La red de `tug-rating-v7` a `tug-rating-v19` corresponde a la primera de esas siete ejecuciones y esta versión es la séptima.

El ajuste fino desplazó las cuatro capas ligeramente (ningún peso se movió más de 0,09) y mantuvo intacto el normalizador de observaciones. Además del archivo ONNX, el modelo incluye cinco cintas de acciones en lazo abierto (las "cinco contiendas de rating"), cada una heredada de contiendas publicadas por `jrubiosainz` y mejoradas alternativamente por búsqueda local del autor y de `DenRakEiw`. La puntuación de rating declarada es de **169,180073 cm**, con una ganancia de la búsqueda local del autor de entre 0,00000 y 0,0001 cm respecto a cada fuente.

## Capacidades

- Producción de 14 acciones de control robótico a partir de 61 observaciones en formato ONNX.
- Reproducción de cinco cintas de acciones en lazo abierto para las contiendas de la modalidad de rating.
- Fusión (*merge*) de políticas de la comunidad para heredar habilidades de arrastre entrenadas en entornos previos.
- Participación en la modalidad de copa mediante la red ajustada por refuerzo.
- Integración con la librería `microduck` (declarada como `library_name`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de la tabla de rating de la Microduck Arena: el modelo sirve para medir la puntuación de arrastre (169,180073 cm) en las cinco contiendas de rating y compararla con la de `tug-rating-v106` (169,179908 cm) y con el líder al construirse (`tug-r632 search remix`, 169,180068 cm).
- Participación en contiendas de copa: al compartir la red exacta de `tug-rating-v106`, puede usarse como referencia reproducible en un *bout* de copa sin cambios de comportamiento.
- Línea base para la búsqueda local de políticas: al desplazar los pesos menos de 0,09 por capa, es un punto de partida controlado para experimentar con nuevos ajustes y medir ganancias marginales en centímetros.
- Estudio de fusiones de modelos en robótica: las dependencias declaradas (*merge* sobre decenas de políticas de `DenRakEiw`, `jrubiosainz` y `rumezhak`) lo convierten en un caso de estudio de agregación de políticas de la comunidad.
- Validación de despliegue ONNX en entornos simulados: el archivo único permite probar la carga y la inferencia en el simulador de la arena antes de integrar políticas más complejas.
- Trazabilidad de experimentos: la model card documenta el origen de cada contienda y la ganancia de la búsqueda local, útil para auditar el historial de mejoras de la clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único indicador de rendimiento es la puntuación de rating en la Microduck Arena:

| Metrica | Valor |
|---|---|
| Rating en la arena (cm) | 169,180073 |
| Comparativa: `tug-rating-v106` | 169,179908 |
| Comparativa: `tug-r632 search remix` | 169,180068 |
| Ganancia de la búsqueda local sobre la fuente | 0,00000 – 0,0001 cm |
| Ejecuciones de RL para afinar la red | 7 |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el modelo es un único archivo ONNX de política de cuatro capas.
- GPU recomendadas: no disponible; por el tamaño del modelo puede ejecutarse sin acelerador dedicado.
- Compatibilidad con GPU de consumo: no disponible explícitamente, pero dado que la red tiene cuatro capas y entrada de 61 valores, es razonable esperar que quepa en cualquier GPU de consumo o incluso en CPU.
- Opciones de despliegue: la librería declarada es `microduck`; el formato de pesos es ONNX, por lo que puede ejecutarse con los *runtimes* estándar de ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v107` | Política ONNX, remix de `r632` | 169,180073 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v106` | Política ONNX | 169,179908 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r632` (*search remix*) | Política de la arena | 169,180068 | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base del ajuste RL | No disponible | No disponible | Hugging Face |

Todas las alternativas pertenecen al mismo ecosistema Microduck Arena y comparten familia de arquitectura de política; la comparativa se limita a puntuación de rating y procedencia, ya que no hay datos de parámetros ni de contexto para ninguna.

## Limitaciones y advertencias

- Solo apto para simulación; no debe utilizarse como controlador de un robot físico.
- En contiendas de copa el comportamiento es idéntico al de `tug-rating-v106`, por lo que no aporta mejora funcional en esa modalidad.
- La mejora de rating sobre la fuente es mínima (del orden de 0,0001 cm), dentro del ruido de la medida a efectos prácticos.
- Licencia no especificada: no se puede asumir uso comercial ni redistribución de la política.
- Idiomas y sesgos: no aplicable, no es un modelo de lenguaje.
- No hay información sobre parámetros, cuantizaciones, hardware mínimo ni latencia.
- El repositorio declara 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación fuera de la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v107
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
