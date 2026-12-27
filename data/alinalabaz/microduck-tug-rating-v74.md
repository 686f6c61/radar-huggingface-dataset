# alinalabaz/microduck-tug-rating-v74

## Resumen

`alinalabaz/microduck-tug-rating-v74` es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face, pensada exclusivamente como participante en la competición Tug of War del espacio Microduck Arena. Se distribuye como un único archivo ONNX cuya interfaz es de 61 observaciones de entrada y 14 acciones de salida, con librería `microduck` y pipeline `robotics`.

El modelo es un remix de una larga cadena de políticas desarrolladas por varios autores de la comunidad (DenRakEiw, jrubiosainz, rumezhak y alinalabaz), combinando tapes de acciones en bucle abierto para los cinco combates de rating con una red neuronal afinada por aprendizaje por refuerzo para el resto de combates. Su relevancia es acotada: no es un modelo de lenguaje ni un controlador utilizable en robots reales, sino un artefacto de investigación lúdica sobre optimización iterativa de políticas en un entorno simulado.

El modelo no tiene model card extendida, no publica licencia, idiomas ni parámetros y su repositorio ocupa 0.0 GB. Toda la información disponible proviene de la propia model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (4 capas según la model card) exportada a ONNX, con tablas de acciones en bucle abierto para los combates de rating |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo secuencial con contexto: 61 observaciones de entrada, 14 acciones de salida) |
| Tipos de cuantizacion | No disponible (distribución en ONNX) |
| Idiomas soportados | No disponibles (no aplica, modelo de control robótico) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto contiene dos componentes: cinco tapes de acciones en bucle abierto correspondientes a los cinco combates de rating (el modelo reconoce el inicio de un combate de rating a partir de los ángulos articulares de la pose inicial y reproduce el tape asociado, indexado por la acción emitida en el paso anterior), y una red neuronal de cuatro capas que actúa desde el primer paso en cualquier otro combate, incluidos todos los de copa.

La red se obtiene partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`. Sobre esa base se aplicaron siete ejecuciones consecutivas de ajuste fino por aprendizaje por refuerzo contra el campo de la copa; la versión v74 es la séptima. El ajuste modificó las cuatro capas con cambios en los pesos inferiores a 0.09 y dejó intacto el normalizador de observaciones. Los tapes de rating se grabaron de ejecuciones previas de `jrubiosainz/microduck-tug-r389-c3a38652` y se mejoraron ligeramente mediante búsqueda local (mejoras declaradas de entre 0.00000 y 0.00001 cm).

## Capacidades

- Control de política en un entorno robótico simulado del espacio Microduck Arena (Tug of War).
- Reconocimiento del tipo de combate a partir de la pose inicial y reproducción de tapes de acciones para los combates de rating.
- Política neuronal de 61 entradas y 14 salidas para el resto de combates.
- Ejecución en formato ONNX, sin dependencias de framework de aprendizaje profundo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- El propio autor declara explícitamente que es solo para simulación y que no es un controlador para un robot real.

## Casos de uso

- Participación en combates de rating dentro de Microduck Arena: el modelo reproduce los cinco tapes de rating optimizados y obtiene una puntuación declarada de 169.018638 cm, ligeramente superior a la de `tug-rating-v73` (169.018601 cm) y a la de `tug-r389 search remix` (169.018637 cm).
- Participación en combates de copa de Microduck Arena: la red neuronal de 61 entradas y 14 salidas se activa desde el primer paso, dado que los combates de copa parten de una semilla aleatoria secreta y los tapes nunca se disparan.
- Investigación sobre optimización iterativa de políticas: sirve como caso de estudio de cómo una comunidad de autores encadena remixes y ajustes por refuerzo sobre una misma política base registrando ganancias del orden de 0.00001 cm.
- Experimentación con búsqueda local sobre tapes de acciones: el modelo documenta la mejora marginal obtenida al aplicar búsqueda local a tapes ya publicados por otro autor.
- Evaluación de la reproducibilidad de artefactos: el modelo cita revisiones y ejecuciones concretas de cada política base, permitiendo auditar la cadena de procedencia.
- Referencia educativa sobre políticas en bucle abierto frente a políticas reactivas: la model card contrasta explícitamente el comportamiento por tapes con el comportamiento de la red neuronal según el tipo de combate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Sí se publica una única métrica de resultado de competición: puntuación de rating de 169.018638 cm, frente a 169.018601 cm de `tug-rating-v73` y 169.018637 cm de `tug-r389 search remix`. Las mejoras por búsqueda local declaradas sobre los tapes oscilan entre 0.00000 y 0.00001 cm.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 0.0 GB y el formato es ONNX, por lo que es previsiblemente ejecutable en CPU, aunque no se confirma.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no confirmada, aunque por el tamaño del repositorio (0.0 GB) y el uso de ONNX es plausible en cualquier máquina; no hay datos oficiales.
- Opciones de despliegue: librería `microduck`; ejecución de ONNX a través de los entornos compatibles con ONNX Runtime, sin que la model card detalle comandos ni contenedores concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rating) | Licencia | Formato |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v74` | No disponible | No aplica | 169.018638 cm | No disponible | ONNX |
| `alinalabaz/microduck-tug-rating-v73` | No disponible | No aplica | 169.018601 cm | No disponible | ONNX |
| `jrubiosainz/microduck-tug-r389-c3a38652` | No disponible | No aplica | 169.018637 cm | No disponible | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que el modelo no es un controlador para un robot real.
- Licencia no disponible: no puede confirmarse si se permite uso comercial, redistribución o modificación.
- Ausencia de model card técnica completa: no hay datos de parámetros, contexto, cuantización ni idiomas.
- Dependencia fuerte del entorno concreto de Microduck Arena: el comportamiento de los tapes depende de reconocer la pose inicial de los combates de rating, y la red solo se ha afinado contra el campo de la copa.
- Mejoras marginales: las ganancias sobre modelos previos son del orden de 0.00001 cm, por lo que la superioridad práctica frente a `tug-rating-v73` o `tug-r389` es mínima y debe interpretarse con cautela.
- Riesgo de sobreajuste al campo de la copa tras siete ejecuciones consecutivas de ajuste por refuerzo.
- Riesgo de alucinación no aplica, ya que no es un modelo generativo.
- Sin datos de sesgos, idiomas ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v74
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado en la model card: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r389-c3a38652
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
