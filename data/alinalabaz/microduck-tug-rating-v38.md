# alinalabaz/microduck-tug-rating-v38

## Resumen

`alinalabaz/microduck-tug-rating-v38` es una política de control para robótica simulada publicada en Hugging Face, destinada al torneo Tug of War de la arena Microduck (pollen-robotics/microduck-arena). No es un modelo de lenguaje ni un controlador para un robot real: es un único archivo ONNX de una red de cuatro capas que recibe 61 observaciones y emite 14 acciones, pensado para ejecutarse en simulación.

El modelo combina dos comportamientos: para los cinco combates de rating reproduce cintas de acción en bucle abierto grabadas a partir de entradas de terceros (fundamentalmente de DenRakEiw y jrubiosainz) y mejoradas con búsqueda local propia; para cualquier otro combate, incluidos los de copa, ejecuta la red neuronal afinada.

Su relevancia ahora es competitiva, no técnica en sentido amplio: la tarjeta declara una puntuación de rating de 169,006953 cm, ligeramente por encima de las 169,006948 cm de `tug-rating-v37` y de las 169,006950 cm de `git-pull-force-v17j-169006`, que lideraba en el momento de la construcción. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas en formato ONNX (arquitectura exacta no disponible); política de control con memoria de un paso (keyed on the previous action) para las cintas de rating |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; 61 observaciones de entrada y 14 acciones de salida |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX (archivo único) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| Relacion con el modelo base | merge (22 modelos base listados) |

## Arquitectura y entrenamiento

La red tiene cuatro capas y un normalizador de observaciones. Las capas ocultas y la escala de observación proceden de `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68`, y la última capa más la media del normalizador fueron reajustadas por rumezhak en `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd`, que es el punto de partida declarado. Sobre ese punto de partida, el autor aplicó siete ejecuciones de ajuste fino con aprendizaje por refuerzo contra el campo de la copa, en serie; el mayor cambio en cualquier peso fue de 0,088 y el cambio típico de 0,01. El normalizador de observaciones no se modificó.

Los cinco combates de rating no usan la red: son cintas de acción en bucle abierto. La política detecta el inicio de un combate de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Cada cinta se grabó de una entrada publicada y se mejoró con búsqueda local: semilla 1 desde `DenRakEiw/microduck-git-pull-force-v17g-169006@f40493f7` con ganancia de +0,00121 cm; semilla 2 desde `DenRakEiw/microduck-git-pull-force-v17b-169006@a880221b` con ganancia de +0,00000 cm; semilla 3 desde `jrubiosainz/microduck-tug-r27-8ad6477d@09609730` con +0,00000 cm; semilla 4 desde `jrubiosainz/microduck-tug-r40-770a457e@d7bc3d7f` con +0,00001 cm; y semilla 5 desde `DenRakEiw/microduck-git-pull-force-v17j-169006@7247ebdd` con +0,00001 cm. Las puntuaciones resultantes por semilla son 169,05816 cm, 169,12675 cm, 168,82380 cm, 169,46829 cm y 168,55776 cm. En combates de copa la semilla es aleatoria y secreta, por lo que ninguna cinta llega a dispararse.

## Capacidades

- Control de política en simulación para el Tug of War de Microduck Arena, con 61 entradas de observación y 14 salidas de acción.
- Reproducción determinista de cinco cintas de acción en bucle abierto para los combates de rating, con reconocimiento de la pose inicial y anclaje en la acción anterior.
- Ejecución de la red afinada desde el primer paso en cualquier otro combate, incluidos los de copa con semilla aleatoria.
- Ajuste fino por aprendizaje por refuerzo en siete ejecuciones sucesivas contra el campo de la copa.
- Mejora de cintas mediante búsqueda local en HPC (ganancias registradas entre 0,00000 y 0,00121 cm).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe: es un modelo de robótica.
- No es un controlador para un robot real; su tarjeta lo restringe explícitamente a simulación.

## Casos de uso

- Evaluación comparativa en la arena: ejecutar el modelo en Microduck Arena para obtener su puntuación de rating (169,006953 cm) y comparar contra entradas de la misma liga, como `tug-rating-v37` o `git-pull-force-v17j-169006`, con diferencias de milésimas de centímetro.
- Referencia base para nuevos remixes: otros participantes pueden partir de esta política como punto de partida y aplicar sus propios ciclos de búsqueda local o de ajuste por refuerzo, igual que el autor hizo con `tug-cup7-tug14-search-own`.
- Combates de copa con semilla secreta: al no activarse las cintas en ese escenario, sirve para medir la calidad de la red afinada frente a la del repertorio memorizado, aislando el efecto de las cintas grabadas.
- Integración en un pipeline de generación de políticas: el archivo ONNX único simplifica la carga y la inferencia dentro de un harness de evaluación automatizado, sin dependencias de tokenizadores ni de pesos fragmentados.
- Estudio de la contribución del ajuste por refuerzo: la tarjeta documenta el tamaño de los cambios por peso (máximo 0,088, típico 0,01) y permite analizar cuánto se gana en un campo de copa manteniendo intacto el normalizador de observaciones.
- Análisis de linaje de políticas: la tabla "What is whose" permite reconstruir la procedencia de cada cinta y de cada capa, útil para investigar atribución y trayectorias de mejora en una liga colaborativa.
- Prototipado de bajo coste: el repositorio ocupa 0,0 GB y un único ONNX, lo que permite ejecutarlo en contenedores pequeños o en entornos de CI sin aprovisionar GPU.

## Benchmarks y rendimiento

La tarjeta no publica resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K y similares); el único indicador es la puntuación del torneo. Se presentan los datos de rating disponibles.

| Metrica | Valor |
|---|---|
| Rating agregado | 169,006953 cm |
| Comparativa `tug-rating-v37` | 169,006948 cm |
| Comparativa `git-pull-force-v17j-169006` (lider al construir) | 169,006950 cm |
| Cinto, semilla 1 | 169,05816 cm |
| Cinto, semilla 2 | 169,12675 cm |
| Cinto, semilla 3 | 168,82380 cm |
| Cinto, semilla 4 | 169,46829 cm |
| Cinto, semilla 5 | 168,55776 cm |

## Requisitos de hardware

- Inferencia con un único archivo ONNX de cuatro capas y 61 entradas; no requiere GPU para ejecutarse y es viable en CPU.
- VRAM y parametros: no disponibles; el tamano del repositorio declarado es 0,0 GB, coherente con una red de cuatro capas de pocas decenas de miles de pesos, aunque el dato exacto no se publica.
- GPU recomendadas: no disponibles para este modelo; por tamano, cualquier GPU consumer sirve y cabría incluso en aceleradores integrados.
- Opciones de despliegue: runtime ONNX dentro del harness de Microduck Arena; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el modelo ejecuta una inferencia por paso de simulación con 61 entradas y 14 salidas.

## Comparativa con modelos similares

| Modelo | Tipo de politica | Rating / puntuacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v38` | Cintas para rating + red afinada de cuatro capas para copa | 169,006953 cm | No disponible | Pública en HF (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v37` | Red equivalente ("answer for answer") | 169,006948 cm | No disponible | Publicado en HF |
| `DenRakEiw/microduck-git-pull-force-v17j-169006` | Entrada de rating con red propia | 169,006950 cm | No disponible | Publicado en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd` | Punto de partida de la red de copa | No disponible | No disponible | Publicado en HF |
| `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` | Mejores cintas propias en semillas 4 y 5 que las anteriores, no usadas aqui | No disponible | No disponible | Publicado en HF |

## Limitaciones y advertencias

- Uso restringido a simulación: la tarjeta indica expresamente que no es un controlador para un robot real. Aplicarlo en hardware físico no está validado y puede provocar daños o comportamiento inseguro.
- Licencia no disponible: aunque el modelo se distribuye en un repositorio público de Hugging Face, no hay licencia declarada, por lo que no puede confirmarse el marco de uso comercial o de redistribución.
- Riesgo de sobreajuste al harness: las cinco cintas son bucle abierto y dependen de reconocer la pose inicial y de la acción anterior; fuera de esos escenarios o con variaciones en la discretización, la reproducción puede degradarse.
- Las cintas no se activan en combates de copa, donde la semilla es aleatoria y secreta; la política depende entonces por completo de la red afinada, cuyo rendimiento fuera del campo de la copa no está documentado.
- Dependencia de linaje: la red hereda capas ocultas de DenRakEiw y de rumezhak y las cintas provienen de terceros; la atribución y la trazabilidad descansan en las tarjetas enlazadas y no en un registro verificable independiente.
- Variabilidad mínima: la mejora declarada frente a `tug-rating-v37` es de 0,000005 cm, lo que sitúa la diferencia en el orden del redondeo y del ruido de evaluación.
- Sin datos de idiomas, cuantización, parámetros ni benchmarks estándar; no es interpretable como un modelo de propósito general.
- No hay información sobre sesgos ni sobre alucinación aplicable en el sentido de los modelos de lenguaje; el riesgo relevante es la transferencia fallida a entornos de simulación distintos del harness original.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v38
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base (revision mencionada): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own/tree/916771bdb7e9273f943ec581f8b6783e2aa2d125
- `DenRakEiw/microduck-git-pull-force-v17j-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17j-169006
- `DenRakEiw/microduck-git-pull-force-v17g-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006
- `DenRakEiw/microduck-git-pull-force-v17b-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `jrubiosainz/microduck-tug-r27-8ad6477d`: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- `jrubiosainz/microduck-tug-r40-770a457e`: https://huggingface.co/jrubiosainz/microduck-tug-r40-770a457e
- `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- `alinalabaz/microduck-tug-rating-v37` (referencia comparativa citada en la tarjeta): https://huggingface.co/alinalabaz/microduck-tug-rating-v37
