# alinalabaz/microduck-tug-rating-v64

## Resumen

`alinalabaz/microduck-tug-rating-v64` es una política de control para robótica simulada, empaquetada como un único fichero ONNX y publicada por el usuario `alinalabaz`. Su propósito concreto es competir en la modalidad Tug of War de la Microduck Arena, un espacio de simulación de robots articulados de tipo microduck. No es un modelo de lenguaje ni un controlador para un robot físico: la propia model card advierte de forma explícita que es "simulation only" y que no debe usarse en hardware real.

La entrada combina dos comportamientos en un mismo fichero ONNX de 61 observaciones de entrada y 14 acciones de salida. Para los cinco combates de rating (bouts con semillas concretas) reproduce cintas de acciones en lazo abierto grabadas a partir de políticas de terceros, reconocidas por los ángulos articulares de la pose inicial. Para cualquier otro combate, incluidos todos los de copa con semilla aleatoria, actúa desde el primer paso mediante una red neuronal afinada con refuerzo contra el campo de la copa.

El interés de esta ficha es metodológico: muestra un flujo de trabajo de fusión y búsqueda local iterativa entre autores distintos que se reutilizan mutuamente las cintas y los pesos. Según la model card, la puntuación de rating alcanzada es de 169,010051 cm, frente a 169,010043 cm de su iteración anterior (`tug-rating-v63`) y 169,010048 cm de la entrada líder en el momento de la construcción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda empaquetada en ONNX; la model card indica que el afinado movió "las cuatro capas" y que el normalizador de observaciones no se modificó. Arquitectura interna (transformer, MLP, etc.) no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible; no es un modelo de contexto, sino una política de control por paso con 61 observaciones de entrada y 14 acciones de salida |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La política es un fichero ONNX de una sola pieza. Para los combates de rating, el modelo reconoce la pose inicial por los ángulos articulares y reproduce una cinta de acciones pregrabada, indexada por la acción emitida en el paso anterior. Para el resto de combates, especialmente los de copa, que arrancan de semillas aleatorias secretas, entra en juego la red afinada, que actúa desde el primer paso y no depende de cintas.

El entrenamiento de la red parte de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. Sobre esa base se aplicaron siete rondas consecutivas de afinado mediante aprendizaje por refuerzo contra el campo de la copa; esta entrada corresponde a la séptima ronda. El ajuste afectó a las cuatro capas con variaciones de peso pequeñas (ningún peso varió más de 0,09) y mantuvo intacto el normalizador de observaciones. No se indica número de tokens, ni datos de entrenamiento supervisado, ni uso de RLHF o DPO, que no aplican a este tipo de política.

Las cinco cintas de rating provienen de ejecuciones publicadas de otros autores y fueron mejoradas mediante búsqueda local iterada cooperativa. Las ganancias marginales son muy pequeñas, del orden de 0,00000 a 0,0001 cm.

| Cinta de rating | Resultado | Fuente |
|---|---|---|
| Semilla 1 | 169,07156 cm | `jrubiosainz/microduck-tug-r240-2748a5ec@f8ea62f7`, búsqueda local: +0,00000 cm |
| Semilla 2 | 169,12706 cm | `jrubiosainz/microduck-tug-r240-2748a5ec@f8ea62f7`, búsqueda local: +0,00000 cm |
| Semilla 3 | 168,82381 cm | `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0`, búsqueda local: +0,00000 cm |
| Semilla 4 | 169,46981 cm | `jrubiosainz/microduck-tug-r241-0ab46932@e1f27994`, búsqueda local: +0,00007 cm |
| Semilla 5 | 168,55801 cm | Recorte de la model card en el material disponible |

## Capacidades

- Control de robot simulado microduck en la modalidad Tug of War, con salida de 14 acciones a partir de 61 observaciones por paso.
- Reconocimiento de la pose inicial a partir de los ángulos articulares para seleccionar la cinta de acciones correspondiente en los combates de rating.
- Reproducción en lazo abierto de cinco cintas de acciones, una por semilla de rating.
- Política reactiva por red neuronal para combates genéricos, incluidos los de copa con semilla aleatoria, sin depender de cintas.
- Comportamiento espejo con `tug-rating-v63` en los combates de copa: la model card afirma que la red subyacente es idéntica "answer for answer".
- No dispone de generación de texto, razonamiento lingüístico, visión, audio, tool calling, capacidades agénticas ni multilingüismo.

## Casos de uso

- Competición en la Microduck Arena (Tug of War): la entrada está diseñada como participante, con puntuación de rating de 169,010051 cm y comportamiento diferenciado entre combates de rating y combates de copa.
- Evaluación comparativa de políticas de control en robótica simulada: permite medir frente a `tug-rating-v63`, `jrubiosainz/microduck-tug-r243 search remix` y el resto de entradas del espacio.
- Reproducción de experimentos de búsqueda local sobre cintas: las cinco cintas documentadas con su fuente y su ganancia permiten trazar de dónde sale cada micra de mejora.
- Investigación en afinado por refuerzo con bases heredadas: sirve como ejemplo de siete rondas de RL sobre un modelo base ajeno (`rumezhak/microduck-tug-cup7-tug14-search-own`) con modificación acotada de pesos.
- Pruebas de integración de un modelo ONNX de 61 entradas y 14 salidas en un bucle de simulación: útil para validar un pipeline de inferencia ONNX con estados entre pasos, dado que la acción anterior indexa el siguiente paso de la cinta.
- Estudio de la dinámica de fusión y búsqueda cooperativa entre autores: las entradas de `DenRakEiw`, `jrubiosainz`, `rumezhak` y `alinalabaz` forman una cadena de remezclas cuyos efectos se pueden reproducir.
- Referencia negativa de uso responsable: la model card deja explícito que no es un controlador de robot real, lo que resulta útil como ejemplo de delimitación de alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la puntuación de rating en la arena de simulación y los resultados por semilla de las cinco cintas:

| Metrica | Valor |
|---|---|
| Rating global | 169,010051 cm |
| Cinta semilla 1 | 169,07156 cm |
| Cinta semilla 2 | 169,12706 cm |
| Cinta semilla 3 | 168,82381 cm |
| Cinta semilla 4 | 169,46981 cm |
| Cinta semilla 5 | 168,55801 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y los pesos están en un único fichero ONNX, pero no se especifica el tamaño del fichero. Al tratarse de un modelo con 61 entradas y 14 salidas y afinado de cuatro capas, cabría esperar un consumo mínimo, aunque la cifra no está publicada.
- GPU recomendadas: no disponible. La model card no cita hardware de referencia.
- ¿Cabe en GPU de consumo? Plasticidad alta por tamaño aparente del repositorio (0,0 GB), pero sin confirmación documental.
- Opciones de despliegue: ONNX Runtime, dado que el formato de pesos es ONNX y la librería declarada es `microduck`. La model card también menciona ejecuciones previas en ROCm en los modelos base, lo que sugiere compatibilidad con GPU AMD y, presumiblemente, CUDA vía ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Rating reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v64` | ONNX, microduck-policy | 61 / 14 | 169,010051 cm | No disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v63` | ONNX, microduck-policy | No disponible | 169,010043 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r243` (search remix) | microduck-tug | No disponible | 169,010048 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r240-2748a5ec` | microduck-tug | No disponible | 169,07156 cm (semilla 1) | No disponible | Hugging Face |

Nota: los datos de los modelos comparables proceden únicamente de la model card de esta entrada y pueden estar incompletos.

## Limitaciones y advertencias

- Ámbito estrictamente simulado: la model card indica "Simulation only" y "Not a controller for a real robot". No debe emplearse en hardware físico.
- Sin licencia declarada en la información disponible: no se puede asumir permiso de uso comercial ni de redistribución; conviene consultar al autor antes de un uso productivo.
- Desconocimiento de la arquitectura interna y del tamaño real del fichero ONNX, lo que impide estimar memoria y latencia con rigor.
- Las cintas de rating son en lazo abierto y dependen de reconocer la pose inicial y de la acción previa; cualquier desviación en la trayectoria de la simulación o cambio en la condición inicial puede invalidar la reproducción.
- Las mejoras de búsqueda local son marginales (de 0,00000 a 0,0001 cm sobre las cintas heredadas), por lo que su contribución práctica es casi indistinguible.
- Riesgo de dependencia de cadena: la política depende de pesos y cintas de `rumezhak`, `DenRakEiw` y `jrubiosainz`; un cambio de revisión o un problema de trazabilidad en los modelos base afecta directamente a este modelo.
- La model card está recortada en el material disponible (falta parte de la tabla, incluida la fuente de la cinta de la semilla 5), por lo que la procedencia completa no se puede verificar.
- No hay documentación de sesgos ni de fallos conocidos en condiciones fuera de las semillas probadas; los combates de copa usan semillas aleatorias secretas, así que el rendimiento fuera del conjunto de rating no está garantizado más allá de lo afirmado por el autor.
- En inferencia hay que respetar el orden de pasos y no reiniciar cintas en mitad de un combate de copa, porque el modelo cambia de comportamiento según el tipo de combate detectado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v64
- Microduck Arena (espacio de Hugging Face): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de origen: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de cintas de rating: https://huggingface.co/jrubiosainz/microduck-tug-r240-2748a5ec
- Fuente de cintas de rating: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Fuente de cintas de rating: https://huggingface.co/jrubiosainz/microduck-tug-r241-0ab46932
