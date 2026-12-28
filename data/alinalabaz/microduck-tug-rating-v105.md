# alinalabaz/microduck-tug-rating-v105

## Resumen

`alinalabaz/microduck-tug-rating-v105` es una política de control para robots simulados publicada en Hugging Face dentro del ecosistema Microduck, orientada a la modalidad de Tug of War de la Microduck Arena. El modelo lo desarrolla el usuario `alinalabaz` y se distribuye como un único archivo ONNX que recibe 61 observaciones y produce 14 acciones, pensado para ejecutarse en el simulador de la arena y no en un robot físico.

Se trata de un remix construido a partir de decenas de políticas publicadas por otros autores (`jrubiosainz`, `DenRakEiw`, `rumezhak`), combinadas mediante operaciones de merge. La política de rating, que gestiona los combates de calificación, es una red afinada con aprendizaje por refuerzo en siete ejecuciones sucesivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. Además, el archivo incorpora cinco "bouts" de calificación en bucle abierto (tapes de acciones) que se reproducen cuando la política detecta una pose inicial concreta.

Su relevancia es acotada pero clara: muestra un flujo de trabajo de iteración competitiva sobre políticas robóticas simuladas, con refrescos diarios de rating y ganancias marginales medidas en centímetros (del orden de 0,0001 cm). El tamaño del repositorio es de 0,0 GB y no se dispone de información sobre arquitectura interna, número de parámetros ni licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal exportada a ONNX; 61 observaciones de entrada, 14 acciones de salida) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (política de control, sin ventana de contexto de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (archivo único) |

## Arquitectura y entrenamiento

La información disponible describe la política como un archivo ONNX único con 61 entradas de observación y 14 salidas de acción. La red subyacente es la de `tug-rating-v104`, "respuesta por respuesta", según indica el autor, y fue afinada con aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas. El autor señala que el afinado movió las cuatro capas "un poco" (ningún peso en más de 0,09) y que el normalizador de observaciones permanece intacto. No se detallan la topología de capas, el número de parámetros, el optimizador ni la composición del conjunto de datos de entrenamiento.

El componente de rating funciona de forma distinta: son cinco "bouts" en bucle abierto (tapes de acciones) que la política reproduce cuando reconoce el inicio de un combate de calificación a partir de los ángulos articulares de la pose inicial. Los bouts de los seeds 1 y 4 parten del remix de búsqueda de `jrubiosainz` (`tug-r618 search remix`), y el resto proviene de bouts publicados por otros autores, mejorados en turnos sucesivos por la búsqueda local del autor y por la de `DenRakEiw`. Los bouts han sido refinados por búsqueda local con ganancias declaradas de entre 0,00000 y 0,0001 cm.

## Capacidades

- Control robótico simulado en la modalidad Tug of War de la Microduck Arena (pipeline `robotics`).
- Reconocimiento de poses iniciales de combate de calificación a partir de los ángulos articulares y reproducción del tape correspondiente.
- Política de control reactiva: 61 observaciones de entrada, 14 acciones de salida.
- Ejecución en formato ONNX, apta para inferencia en entornos con runtime ONNX.
- Capacidad de remix y composición a partir de políticas de terceros mediante merges.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo: es un modelo de política motriz.

## Casos de uso

- Competición en la Microduck Arena: servir como política competidora en la modalidad Tug of War, donde el archivo se carga y la política decide los 14 comandos de acción a partir de las 61 observaciones del entorno.
- Evaluación comparativa de políticas simuladas: comparar el rating obtenido (169,179860 cm) con el de otros participantes como `tug-rating-v104` (169,179796 cm) o el remix de `jrubiosainz` (169,179854 cm) para medir la ganancia del remix.
- Investigación en optimización de políticas por búsqueda local: usar los cinco bouts y las ganancias declaradas como referencia reproducible de un proceso de mejora iterativa entre autores.
- Experimentación con flujos de remix distribuido: estudiar el linaje de merges a partir de las decenas de modelos base listados en los metadatos, útil para investigar cómo se combinan políticas afines.
- Simulación de control articular: emplear la política para generar trayectorias de acción en 14 dimensiones en entornos con observaciones de 61 dimensiones.
- Benchmarking de inferencia ONNX en robótica: medir el coste de ejecución de una política compacta en formato ONNX integrada en un bucle de simulación.
- Docencia en robótica de simulación: ilustrar el ciclo de entrenamiento por refuerzo, exportación a ONNX y calificación en arena sin necesidad de hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el formato habitual (MMLU, HumanEval, GSM8K, etc.), ya que el modelo es una política robótica y no un modelo de lenguaje. La única métrica publicada es el rating en Tug of War:

| Métrica | Valor |
|---|---|
| Rating de la política | 169,179860 cm |
| `alinalabaz/microduck-tug-rating-v104` | 169,179796 cm |
| `jrubiosainz/microduck-tug-r618 search remix` | 169,179854 cm |

El autor indica que, "respuesta por respuesta", la red subyacente coincide con la de `tug-rating-v104`, por lo que en un combate de copa este archivo juega exactamente igual que aquel.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0,0 GB y no se detallan tamaños de archivo ni parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio (0,0 GB) y el formato ONNX, es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: runtime de ONNX; la librería declarada es `microduck`.
- Latencia y throughput: no disponibles.
- Restricción explícita: el modelo es solo para simulación y no es un controlador para un robot real.

## Comparativa con modelos similares

| Modelo | Tipo | Rating Tug of War | Formato | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v105` | Política de rating (remix) | 169,179860 cm | ONNX | no disponible |
| `alinalabaz/microduck-tug-rating-v104` | Política de rating | 169,179796 cm | ONNX | no disponible |
| `jrubiosainz/microduck-tug-r618 search remix` | Política de búsqueda | 169,179854 cm | no disponible | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de copa (base de entrenamiento) | no disponible | no disponible | no disponible |

Las diferencias de rating entre los tres primeros son del orden de 0,0001 cm, lo que indica que las ganancias de la búsqueda local son marginales en esta escala.

## Limitaciones y advertencias

- Solo simulación: no está pensado como controlador para un robot real, tal como advierte el autor.
- Licencia no disponible: no consta la licencia, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Dependencia fuerte de los modelos base: es un remix de decenas de políticas de terceros; las condiciones de esos modelos base no están recogidas en la información disponible.
- Especialización extrema: solo opera en la modalidad Tug of War de la Microduck Arena; no es aplicable a otras tareas robóticas ni a tareas de lenguaje.
- Sin datos técnicos de entrenamiento: no se publican topología, hiperparámetros ni composición de datos, lo que limita la reproducibilidad.
- La política de rating funciona mediante reproducción de tapes en bucle abierto disparada por reconocimiento de pose inicial; cualquier variación en la pose inicial o en el entorno simulado puede degradar el comportamiento.
- Riesgo de sobreajuste al campo de la copa y a las condiciones concretas del simulador con el que se entrenó.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v105
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado (búsqueda): https://huggingface.co/jrubiosainz/microduck-tug-r618
- Modelo base de entrenamiento de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
