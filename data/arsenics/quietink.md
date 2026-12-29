# arsenics/quietink

## Resumen

QuietInk es un conjunto de 21 checkpoints publicados por el usuario arsenics en Hugging Face el 25 de diciembre de 2026, concebidos como material de replicación de un estudio sobre detección de tinta en papiros carbonizados de Herculano escaneados mediante tomografía computerizada (CT) en el marco del Vesuvius Challenge. No es un modelo de lenguaje, sino un conjunto de modelos de visión (segmentación de tinta en parches CT de papiro) derivados por ajuste fino de dos modelos base: Argus V3 (ruiconte/argus-v3) y Reader V3 (domenicor046/reader-v3).

La pregunta experimental es si entrenar el detector con los reversos en blanco de las hojas de papiro (capas en orden inverso, etiquetadas como "sin tinta") reduce la tinta falsa en el lado escrito. El resultado publicado por el autor es negativo: en las configuraciones probadas, la tinta falsa empeoró 2,1 puntos porcentuales respecto a Argus V3 y 8,0 puntos respecto a Reader V3 cuando la mitad de cada lote se componía de reversos en blanco. Ninguno de los 21 checkpoints supera a su modelo de partida en promedio, y el propio autor advierte explícitamente de que no deben usarse para leer rollos.

El repositorio ocupa 2,9 GB y se distribuye con licencia MIT. El código, las reglas de evaluación y todas las puntuaciones están en el repositorio GitHub del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints de segmentación de tinta sobre parches CT; formato compatible con Argus V3 y Reader V3: 17 capas a ~9 um, parches de 256 px) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de imagen/volumen CT, salida de máscara de tinta) |
| Licencia | MIT |
| Formato de pesos | Checkpoints `.pth` con diccionario de claves `model`, `config` y `step` |

## Arquitectura y entrenamiento

Los checkpoints mantienen el formato de Argus V3 y Reader V3: 17 capas a aproximadamente 9 micrómetros de resolución efectiva y parches de entrada de 256 píxeles. No se detalla en la información disponible la arquitectura interna exacta (tipo de red, número de parámetros ni diseño de cabezales), por lo que no puede confirmarse si se trata de una CNN, un transformer de visión o una arquitectura híbrida.

Hay dos familias de checkpoints. La familia derivada de Argus V3 (15 ficheros) se entrenó durante 1.000 pasos a partir de Argus V3 con tres semillas por configuración: `backs00` como control sin reversos, `backs10`, `backs25` y `backs50` con ese porcentaje de cada lote compuesto por reversos en blanco, y `deep-backs` con dos reversos adicionales por lote procedentes de otras localizaciones y leídos más lejos de la tinta. La familia derivada de Reader V3 (6 ficheros) repite la comparación sin reversos frente a 50% de reversos con tres semillas cada una, en 1.000 pasos a 256 px, con una receta próxima a la de broekzak pero no idéntica.

La métrica principal es la tinta falsa: porcentaje de papiro etiquetado como en blanco que se marca al nivel que recupera el 80% de la tinta etiquetada (menor es mejor; ocho pasadas de evaluación). Los etiquetados de entrenamiento son de Domenico Russo y los escaneos del Vesuvius Challenge. Las ventanas de test de PHerc. 306B y 846B provienen del OneSheet Bench de praysimanjuntak, con etiquetas de vincentl065; ningún modelo se entrenó con ellas.

## Capacidades

- Segmentación binaria de tinta sobre parches CT de papiro (entrada de imagen/volumen, salida de máscara).
- Inferencia en parches de 256 píxeles con la herramienta `quietink.read`, que acepta un fichero `.zarr` y un checkpoint `.pth` y devuelve una imagen de tinta.
- Evaluación reproducible a nivel de hoja completa (PHerc. 841, 1447, 306B y 846B) mediante la métrica de tinta falsa al 80% de recuperación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión general ni multilingüismo.

## Casos de uso

- Replicación del experimento de QuietInk: cargar cualquiera de los 21 checkpoints junto con el código de github.com/Ammar-S-Malik/QuietInk y reproducir las puntuaciones de tinta falsa sobre las cinco hojas de test y sobre las ventanas del OneSheet Bench.
- Auditoría metodológica de entrenamiento con negativos: usar el control `backs00` frente a `backs10`, `backs25`, `backs50` y `deep-backs` para comprobar si añadir reversos en blanco degrada la precisión en las condiciones descritas.
- Análisis de varianza entre semillas: los tres ficheros por configuración permiten estimar la dispersión de la métrica (por ejemplo, `backs50` en Argus V3 abarca de 27,8% a 29,0% en las cinco hojas de test).
- Investigación sobre detección de tinta en el Vesuvius Challenge: utilizar los checkpoints como línea base secundaria para comparar recetas de entrenamiento, siempre teniendo presente que ninguno supera a Argus V3 ni a Reader V3.
- Validación de tuberías de inferencia sobre ficheros Zarr de tomografía: el comando `python -m quietink.read` sirve para verificar el formato de entrada y salida antes de integrar modelos propios.
- Análisis de sensibilidad al desbalance de positivos por lote: sustituir parte de los parches escritos por reversos reduce la proporción de positivos (con 50% de reversos, 4 parches escritos en lugar de 8 por lote), y estos checkpoints permiten medir el efecto.

## Benchmarks y rendimiento

Los datos son porcentaje de tinta falsa (menor es mejor), en dos conjuntos de test. Las referencias de partida son Argus V3 (25,7% / 8,4%) y Reader V3 (28,2% / 11,1%).

| Checkpoint | Cinco hojas de test (PHerc. 841, 1447) | PHerc. 306B y 846B |
|---|---|---|
| Argus V3 (referencia) | 25,7% | 8,4% |
| `backs00-seed0` | 26,5% | 9,3% |
| `backs00-seed1` | 26,3% | 9,6% |
| `backs00-seed2` | 26,0% | 10,3% |
| `backs10-seed0` | 26,3% | 9,1% |
| `backs10-seed1` | 26,7% | 9,7% |
| `backs10-seed2` | 25,8% | 9,0% |
| `backs25-seed0` | 26,9% | 9,9% |
| `backs25-seed1` | 27,2% | 10,2% |
| `backs25-seed2` | 26,3% | 9,3% |
| `backs50-seed0` | 28,2% | 9,7% |
| `backs50-seed1` | 29,0% | 12,6% |
| `backs50-seed2` | 27,8% | 10,4% |
| `deep-backs-seed0` | 26,5% | 9,6% |
| `deep-backs-seed1` | 26,0% | 9,3% |
| `deep-backs-seed2` | 26,2% | 10,1% |
| Reader V3 (referencia) | 28,2% | 11,1% |
| `reader-v3-backs00-seed0` | 31,2% | 15,6% |
| `reader-v3-backs00-seed1` | 28,7% | 14,6% |
| `reader-v3-backs00-seed2` | 31,6% | 17,1% |
| `reader-v3-backs50-seed0` | 38,8% | 19,8% |
| `reader-v3-backs50-seed1` | 37,2% | 20,9% |
| `reader-v3-backs50-seed2` | 39,7% | 20,6% |

Resumen del autor: con la mitad de cada lote compuesto por reversos en blanco, la tinta falsa subió 2,1 puntos (rango del 95%: 1,0 a 3,3) respecto a Argus V3 y 8,0 puntos (5,4 a 11,1) respecto a Reader V3. Asimismo, el entrenamiento adicional empeoró a los modelos derivados de Reader V3 incluso sin reversos.

## Requisitos de hardware

- No se dispone de cifras de VRAM ni de throughput proporcionadas por el autor.
- El repositorio completo ocupa 2,9 GB, lo que sugiere checkpoints individuales de tamaño moderado, pero no hay desglose por fichero en la información disponible.
- No se especifican GPU recomendadas ni se confirma compatibilidad con GPU de consumo.
- Despliegue: la única vía documentada es la herramienta Python del proyecto (`python -m quietink.read sheet.zarr --model backs00-seed0.pth --out ink.png`), que carga los `.pth` con el diccionario `model`, `config`, `step`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son modelos de visión sobre CT, no de lenguaje).

## Comparativa con modelos similares

| Modelo | Tipo | Tinta falsa (5 hojas) | Tinta falsa (306B, 846B) | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Argus V3 (ruiconte) | Detección de tinta en CT de papiro | 25,7% | 8,4% | No disponible en la información | Lectura de rollos; referencia a batir |
| Reader V3 (domenicor046) | Detección de tinta en CT de papiro | 28,2% | 11,1% | No disponible en la información | Lectura de rollos; referencia a batir |
| QuietInk (familia `backs00`–`backs50`) | Detección de tinta, ajuste fino | 25,8%–29,0% | 9,0%–12,6% | MIT | Replicación del estudio |
| `reader-v3-backs50` | Detección de tinta, ajuste fino | 37,2%–39,7% | 19,8%–20,9% | MIT | Replicación del estudio (negativo) |

Ningún checkpoint de QuietInk supera a Argus V3 ni a Reader V3 en promedio. El mejor resultado de la familia Argus (`backs10-seed2`, 25,8% / 9,0%) queda prácticamente empatado con Argus V3 en las cinco hojas de test, pero empeora en PHerc. 306B y 846B (9,0% frente a 8,4%).

## Limitaciones y advertencias

- El autor indica explícitamente: "Do not use these to read scrolls". Ninguno de los 21 modelos supera a su modelo de partida en promedio.
- Todos los checkpoints están sobreajustados en la dirección del experimento: el mejor caso apenas iguala a Argus V3 y el peor degrada la tinta falsa hasta 39,7%.
- Las hojas de test ya se habían utilizado en evaluaciones previas, por lo que las puntuaciones no son estrictamente de generalización.
- Parte del deterioro observado con 50% de reversos puede deberse a la reducción de parches escritos por lote (de 8 a 4), no necesariamente al uso de reversos en sí.
- No se detalla en la información disponible la arquitectura interna, el número de parámetros ni el tipo de cuantización, lo que limita la portabilidad fuera del formato `.pth` documentado.
- Cualquier uso comercial está cubierto por la licencia MIT del repositorio, pero se limita a la licencia de los ficheros publicados; las licencias de los modelos base no se indican en la información proporcionada.
- El repositorio no tiene descargas ni likes en el momento de la consulta, y se publicó dos días antes.

## Enlaces

- Hugging Face: https://huggingface.co/arsenics/quietink
- Código, reglas y puntuaciones: https://github.com/Ammar-S-Malik/QuietInk
- Modelo base Argus V3: https://huggingface.co/ruiconte/argus-v3
- Modelo base Reader V3: https://huggingface.co/domenicor046/reader-v3
- Idea de entrenar con reversos en blanco (broekzak): https://huggingface.co/broekzak/reader-v3-DR_SL_5050
- Vesuvius Challenge (escaneos): no disponible en la información proporcionada (solo se menciona por nombre)
