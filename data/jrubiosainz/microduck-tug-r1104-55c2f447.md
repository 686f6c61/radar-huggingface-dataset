# jrubiosainz/microduck-tug-r1104-55c2f447

## Resumen
`jrubiosainz/microduck-tug-r1104-55c2f447` es una política de control para robótica simulada publicada en Hugging Face dentro del ecosistema Microduck, orientada a la competición Microduck Arena y, en concreto, a la prueba Tug of War. El repositorio lo mantiene el usuario jrubiosainz y se distribuye con la librería `microduck` y el pipeline `robotics`. No es un modelo de lenguaje: es una política entrenada para simulador y la propia model card advierte explícitamente de que no sirve como controlador de un robot real.

Técnicamente es un remix de múltiples políticas publicadas por otros autores del ecosistema Microduck (alinalabaz, DenRakEiw, rumezhak, jrubiosainz y alexhegit, entre otros). El repositorio declara 20 modelos base con relación `merge` y el autor documenta una búsqueda propia sobre unas pocas acciones al final de cada asalto. El peso político se distribuye en formato ONNX (etiqueta `onnx`) dentro de un repositorio de 0.0 GB, sin ficha técnica de arquitectura ni hiperparámetros.

Su relevancia actual es acotada: interesa a quienes investigan políticas de control aprendido en simulación, a participantes de la Microduck Arena y a desarrolladores que quieran evaluar técnicas de búsqueda y fusión de políticas sobre entornos MuJoCo con coste de cómputo mínimo en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación; se distribuye como ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la card indica que las fuentes distintas de Apache-2.0 no declaran licencia) |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Pipeline | `robotics` |
| SHA-256 de la política | `55c2f4475cf95b6d584fa325a297bc514ec2701e6f2788b3fcdf8fc04a4e8ec4` |
| Entorno de inferencia | MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1 |

## Arquitectura y entrenamiento

No se publica en la información disponible la topología de la red (capas, anchos, función de activación ni espacio de observación/acción). Lo que sí se detalla es el procedimiento de construcción: es un modelo resultante de una fusión (`base_model_relation: merge`) sobre 20 políticas base publicadas por distintos autores. El autor describe el método como una búsqueda local sobre las acciones finales de cada asalto: las primeras 26 acciones de cada asalto no se tocan, y solo se modifican unas pocas acciones cerca del final; cada modificación se reproduce con el código propio de la Arena y se conserva únicamente si mejora la puntuación.

El entrenamiento del componente principal (los asaltos de copa) no lo realiza este repositorio: se juega con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste menor del autor. No se mencionan datos de entrenamiento, número de tokens, RLHF, DPO ni innovaciones de decodificación (no aplican en este dominio).

La evidencia de reproducibilidad se declara con dos procesos independientes en Linux x86_64 sobre el runner 5 de la Arena, que obtuvieron los mismos cinco resultados y la misma traza, documentado en `x86-replay-receipt.json`.

## Capacidades

- Ejecución de política de control en el entorno simulado Tug of War de Microduck Arena.
- Producción de acciones de control a partir de observaciones del simulador (sin detalles del espacio de observación en la información disponible).
- Participación en "rating bouts" sobre cinco semillas documentadas, además de los asaltos de copa gestionados por la red de `cup8-a66-g66-centre`.
- Inferencia sobre ONNX Runtime en CPU x86_64 (validado en Linux x86_64 con MuJoCo 3.10.0).
- Reproducibilidad verificada con hash SHA-256 de la política y trazas registradas.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo "thinking": no es un modelo de lenguaje.
- Cualquier capacidad adicional más allá de la política de simulación descrita no está disponible.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo puede registrarse directamente en la competición del Space de pollen-robotics y ejecutar los cinco asaltos de rating solo, sin entrenar, gracias a que el repositorio documenta las puntuaciones esperadas (media 169.723319 cm).
- Banco de pruebas de búsqueda local sobre políticas: sirve como caso reproducible para medir cuánto mejora una búsqueda sobre acciones terminales de un asalto (el autor reporta incrementos de 0.000197 cm y 0.009644 cm en dos semillas y ningún cambio en otras tres).
- Fusi\u00f3n y remix de modelos dentro de pipelines de investigación: con 20 modelos base declarados y relación `merge`, el repositorio es un ejemplo practico de composición de políticas procedentes de distintos autores y de trazabilidad de créditos.
- Reproducibilidad y auditoría de artefactos en robots simulados: el SHA-256 de la política y el recibo de replay en dos procesos independientes permiten comprobar la igualdad bit a bit de resultados y trazas, útil para pipelines de CI que validan artefactos.
- Inferencia ligera en CPU sin GPU: al estar en ONNX y haberse probado en runner con numpy 2.4.1 y ONNX Runtime 1.24.4, encaja en entornos de evaluación sin acelerador.
- Comparativas de hipótesis de control: al estar construido sobre políticas ya publicadas, puede utilizarse como punto de partida para aislar el efecto de cambios mínimos en la trayectoria final de un asalto.
- Docencia sobre créditos y licenciamiento en modelos derivados: la card detalla fuente por fuente la procedencia y la ausencia de licencia en buena parte de los modelos base, lo que lo convierte en un caso útil para estudiar obligaciones de atribución.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las puntuaciones (en centímetros) de los cinco asaltos de rating publicados en la model card. No se han publicado resultados de benchmarks en la información disponible.

| Asalto | Puntuación (cm) | Origen del asalto | Aportación de esta búsqueda |
|---|---|---|---|
| Seed 1 | 169.71931 | `alinalabaz/tug-rating-v123` (169.71912 cm) | +0.000197 cm |
| Seed 2 | 169.23400 | `jrubiosainz/tug-r806-21fea38e` (169.23400 cm) | 0 cm (sin cambios) |
| Seed 3 | 170.01998 | `alinalabaz/tug-rating-v166` (170.01998 cm) | 0 cm (sin cambios) |
| Seed 4 | 170.32154 | `alinalabaz/tug-rating-v157` (170.31189 cm) | +0.009644 cm |
| Seed 5 | 169.32176 | `alinalabaz/tug-rating-v150` (169.32176 cm) | 0 cm (sin cambios) |
| Media | 169.723319 | | |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio reporta 0.0 GB de tamaño y se ejecuta en inferencia CPU con ONNX Runtime, por lo que la huella de memoria es reducida.
- GPU recomendadas: no se indica ninguna; la evidencia de ejecución reportada es en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de acelerador.
- Cabe en GPU de consumo: no se concreta, si bien la ejecución validada en CPU permite deducir que no requiere tarjeta gráfica.
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4) sobre MuJoCo 3.10.0; la librería declarada es `microduck` y el entorno de referencia es el runner de Microduck Arena.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto o parámetros | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1104-55c2f447` | Política de control ONNX (rating Tug of War) | no disponible | Media 169.723319 cm en los 5 asaltos de rating | no disponible | Repo 0.0 GB, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v166` | Política base | no disponible | Asalto seed 3: 170.01998 cm | no disponible | Modelo base declarado |
| `alinalabaz/microduck-tug-rating-v123` | Política base | no disponible | Asalto seed 1: 169.71912 cm | no disponible | Modelo base declarado |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política base | no disponible | Asalto seed 2: 169.23400 cm | no disponible | Modelo base declarado |
| `alinalabaz/microduck-tug-rating-v157` | Política base | no disponible | Asalto seed 4: 170.31189 cm | no disponible | Modelo base declarado |
| `alinalabaz/microduck-tug-rating-v150` | Política base | no disponible | Asalto seed 5: 169.32176 cm | no disponible | Modelo base declarado |

No hay datos de arquitectura, parámetros ni licencia para ninguno de los modelos listados en la información proporcionada, por lo que la comparativa se limita a las puntuaciones publicadas y a la procedencia.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la card afirma que no es un controlador para un robot real. Aplicarlo en hardware no cuenta con validación.
- Licencia indeterminada: los modelos base distintos del trabajo de alexhegit (Apache-2.0) no declaran licencia, y el repositorio advierte de que no se re-licencia su trabajo ni se pidió permiso a los autores. El uso comercial queda sujeto a revisión legal propia.
- Créditos y objeciones: el autor invita a abrir una discusión si algún autor de los modelos fuente se opone, lo que refleja que la atribución no está cerrada con consentimiento explícito.
- Mejoras marginales y no generales: la búsqueda solo reporta cambios en 2 de los 5 asaltos y con incrementos de 0.000197 cm y 0.009644 cm; el resto de asaltos no cambia respecto a sus fuentes.
- Sesgo de origen: al derivar de una cadena de fine-tunings y fusiones de terceros, hereda las características y posibles defectos de esas políticas, sin evaluación independiente disponible.
- Alcance de la evaluación: solo hay resultados para cinco semillas de rating; no se documentan métricas en otros entornos ni robustez ante variaciones de parámetros físicos.
- Riesgo de sobreajuste al entorno de la Arena: el procedimiento de búsqueda selecciona acciones reproduciéndolas con el código de la Arena, por lo que las ganancias pueden no transferir fuera de ese simulador.
- Idiomas, contexto y sesgos de lenguaje: no aplican, ya que no es un modelo de lenguaje; estos apartados no están disponibles.
- Repositorio con 0 descargas y 0 likes: no existe evidencia de uso comunitario ni mantenimiento más allá del commit inicial.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1104-55c2f447
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
