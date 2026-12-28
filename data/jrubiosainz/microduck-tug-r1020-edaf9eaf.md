# jrubiosainz/microduck-tug-r1020-edaf9eaf

## Resumen

`microduck-tug-r1020-edaf9eaf` es una política de control entrenada para la prueba de Tug of War de la Microduck Arena, un entorno de simulación robótica publicado por Pollen Robotics en Hugging Face Spaces. El modelo lo publica el usuario `jrubiosainz` como entrada de una arena competitiva en la que políticas pequeñas compiten por distancia recorrida en un tirón de guerra simulado.

Se trata de un modelo de tipo policy exportado en formato ONNX, etiquetado con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: es un controlador entrenado por búsqueda sobre políticas previas de la comunidad. La model card indica explícitamente que es solo para simulación y que no sirve como controlador de un robot real.

Su relevancia actual es de nicho: documenta un flujo de trabajo de mejora iterativa por búsqueda y fusión de políticas dentro de una arena abierta, con evidencia de reproducibilidad en dos procesos Linux x86_64 independientes. El repositorio pesa 0,0 GB y no registra descargas ni likes en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política entrenada para control robótico en simulación; arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica a una política de control) |
| Tipos de cuantizacion | No disponible (pesos exportados en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible para este repositorio; las fuentes base declaran en su mayoría ninguna licencia, salvo el trabajo de `alexhegit`, que es Apache-2.0 |
| Formato de pesos | ONNX (SHA-256 de la política: `edaf9eafa0988afa4e2587b93bbd5b96f7fbb3342e2590a629070754ec3feb6c`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que sí documenta es el procedimiento de construcción: es un remix con trabajo propio sobre políticas publicadas por la comunidad. Cada combate de rating parte del mejor combate publicado para esa semilla y la búsqueda del autor modifica unas pocas acciones cerca del final del combate; esas modificaciones se reproducen con el código propio de la Arena y se conservan solo si la puntuación mejora. Las primeras 26 acciones de cada combate quedan intactas.

Los cinco combates de rating reportados son los siguientes:

| Combate de rating | cm | Origen y aportación propia |
|---|---|---|
| Semilla 1 | 169,71931 | Parte de `tug-rating-v123` de alinalabaz (169,71912 cm); la búsqueda añade 0,000197 cm |
| Semilla 2 | 169,23400 | Parte de `tug-rating-v66` de alinalabaz (169,13251 cm); la búsqueda añade 0,101489 cm |
| Semilla 3 | 170,01645 | Parte de `tug-rating-v155` de alinalabaz (170,01645 cm); sin cambios |
| Semilla 4 | 170,30984 | Parte de `tug-rating-v116` de alinalabaz (169,47455 cm); la búsqueda añade 0,835288 cm |
| Semilla 5 | 169,32176 | Parte de `tug-rating-v150` de alinalabaz (169,32176 cm); sin cambios |

La media de los cinco combates es 169,720272 cm. El resto de combates, incluidos todos los de copa, se juegan con la red del modelo `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste propio.

## Capacidades

- Ejecución de una política de control en el entorno simulado de Tug of War de la Microduck Arena.
- Reproducción determinista: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) dieron los mismos cinco resultados y la misma traza.
- Exportación en ONNX, lista para inferencia con ONNX Runtime.
- Participación en combates de copa mediante la red del modelo base `microduck-tug-cup8-a66-g66-centre`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia en el Tug of War para medir la distancia media (169,720272 cm en cinco semillas) frente a otras políticas publicadas.
- Reproducción de resultados de simulación: con MuJoCo 3.10.0, numpy 2.4.1 y ONNX Runtime 1.24.4 se puede replicar exactamente la traza documentada, útil para verificar pipelines de evaluación.
- Investigación sobre búsqueda local de acciones: el método de modificar solo las acciones finales de un combate y conservar el cambio si mejora la puntuación es replicable sobre otras políticas de la Arena.
- Experimentos de fusión de políticas: las 20 referencias en `base_model` con relación `merge` documentan un caso real de agregación de políticas de múltiples autores.
- Integración en una pipeline de evaluación de controladores: el formato ONNX permite cargar la política en un runner propio con ONNX Runtime sin depender de un framework de entrenamiento.
- Punto de partida para nuevos remixes: otros autores pueden partir de esta política y aplicar búsqueda sobre las semillas 2 y 4, que son las que aún muestran margen de mejora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las distancias del combate de rating en la Arena:

| Semilla | Distancia (cm) | Incremento respecto al origen (cm) |
|---|---|---|
| 1 | 169,71931 | +0,000197 |
| 2 | 169,23400 | +0,101489 |
| 3 | 170,01645 | 0 |
| 4 | 170,30984 | +0,835288 |
| 5 | 169,32176 | 0 |
| Media | 169,720272 | — |

## Requisitos de hardware

- No hay datos publicados de VRAM, latencia ni throughput.
- El entorno de ejecución validado es CPU Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, ejecutado en el runner 5 de la Arena.
- Al estar exportado en ONNX, puede ejecutarse en CPU sin GPU dedicada; no se especifican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime; no hay indicios de soporte con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- El tamaño del repositorio es 0,0 GB, lo que sugiere un artefacto muy pequeño, aunque no hay cifra exacta de parámetros.

## Comparativa con modelos similares

| Modelo | Papel | Distancia de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1020-edaf9eaf` | Política de rating remezclada | Media 169,720272 cm en 5 semillas | No disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Fuente de la semilla 1 | 169,71912 cm | No disponible | Público en Hugging Face |
| `alinalabaz/microduck-tug-rating-v116` | Fuente de la semilla 4 | 169,47455 cm | No disponible | Público en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Red usada en los combates de copa | No disponible | No disponible | Público en Hugging Face |

El modelo base de la cadena de fusión es `DenRakEiw/microduck-songkran-duck-tug14`, y la rama de copa pasa por `rumezhak/microduck-tug-cup7-tug14-search-own`. No hay datos de arquitectura ni de parámetros para ninguno de ellos en la información proporcionada, por lo que la comparación se limita a resultados de la Arena y disponibilidad.

## Limitaciones y advertencias

- Es un modelo solo para simulación: la model card advierte de que no es un controlador para un robot real.
- No se declara licencia para este repositorio. La mayoría de las fuentes base tampoco declaran licencia; el trabajo de `alexhegit` es Apache-2.0 y su texto de licencia se incluye en el repositorio.
- El autor indica que no se pidió permiso a los autores de las fuentes y que no se relicencia su trabajo; si algún autor se opone, pide abrir una discusión en el repositorio.
- La mejora sobre las políticas de origen es mínima en некоторых semillas (0 cm en las semillas 3 y 5; 0,000197 cm en la semilla 1) y solo se modifica un número reducido de acciones al final del combate.
- El repositorio no registra descargas ni likes, y el tamaño se muestra como 0,0 GB, lo que puede indicar un artefacto incompleto o metadatos sin actualizar.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque el modelo no es de lenguaje natural.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta estimar su coste en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1020-edaf9eaf
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente primitiva de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuentes de rating de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v66, https://huggingface.co/alinalabaz/microduck-tug-rating-v155, https://huggingface.co/alinalabaz/microduck-tug-rating-v116, https://huggingface.co/alinalabaz/microduck-tug-rating-v150
