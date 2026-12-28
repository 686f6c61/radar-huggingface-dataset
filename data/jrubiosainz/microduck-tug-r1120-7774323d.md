# jrubiosainz/microduck-tug-r1120-7774323d

## Resumen

`jrubiosainz/microduck-tug-r1120-7774323d` es una política de control para robótica publicada por el usuario de Hugging Face jrubiosainz, etiquetada con el pipeline `robotics` y la librería `microduck`. Se trata de una entrada para la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics, y no de un controlador para un robot físico. El modelo se exporta en formato ONNX y se evalua dentro del simulador MuJoCo del propio banco de pruebas.

Su relevancia radica en que es un ejemplo de "remix": no entrena desde cero, sino que fusiona y ajusta políticas ya publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit) y aplica una búsqueda local sobre las acciones finales de cada combate. El resultado declarado es una media de 169,723544 cm en cinco bouts semilla, con modificaciones de apenas centésimas de centímetro respecto a los modelos de origen. No se dispone de datos sobre arquitectura interna, número de parámetros, tamaño de contexto ni idiomas, por lo que las especificaciones de esta ficha quedan en su mayoría sin cubrir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política exportada en ONNX para simulación robótica) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia y que las obras de terceros no se relicencian) |
| Formato de pesos | ONNX |
| Biblioteca | microduck |
| Tarea declarada | robotics (Microduck Arena, Tug of War) |
| SHA-256 de la política | `7774323dbcc099ea0a810e1f217afa8c91843386326f18b5e966f8c2962f44f4` |
| Tamaño del repositorio | 0,0 GB |
| Modelos base | 20 revisiones fusionadas (relación `merge`) |

## Arquitectura y entrenamiento

No hay información pública en la model card sobre la arquitectura de la red (número de capas, dimensiones, tipo de capa) ni sobre el procedimiento de entrenamiento. Lo que sí se describe es el proceso de construcción por fusión: el modelo parte de 20 políticas publicadas, con revolución de cada una, y combina sus salidas. Concretamente, los bouts de evaluación con semilla comienzan desde el mejor bout publicado por otro autor (por ejemplo, `tug-rating-v123` de alinalabaz o `tug-r806-21fea38e` de jrubiosainz), y el resto de bouts (todos los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, basada a su vez en `songkran-duck-tug14` de DenRakEiw.

La innovación técnica declarada es una búsqueda local sobre las acciones cercanas al final de cada bout: se modifican unas pocas acciones finales, se replica el combate con el código oficial de la Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada bout no se tocan. La ganancia obtenida respecto a los bouts de origen es muy pequeña (0,000197 cm en la semilla 1, 0,010753 cm en la semilla 4) y nula en las semillas 2, 3 y 5.

## Capacidades

- Control de políticas robóticas dentro del entorno de simulación Microduck Arena (Tug of War).
- Ejecución de hasta cinco combates con semillas predefinidas (semillas 1 a 5), con resultados reproducibles.
- Búsqueda local sobre secuencias de acciones: modificación de las acciones finales de un bout y selección por puntuación.
- Exportación en ONNX compatible con ONNX Runtime 1.24.4 sobre Linux x86_64.
- Reproducibilidad verificada: dos procesos independentes del runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- No se declaran capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multilingüe, ya que esta entrada no es un modelo de lenguaje generativo.

## Casos de uso

- Evaluación comparativa de políticas en simulación: el modelo permite comparar la ganancia marginal de una búsqueda local frente al bout de origen, congelando las primeras 26 acciones y midiendo la diferencia en centímetros.
- Línea base para futuras fusiones: al publicar bases, créditos y SHA-256, sirve como referencia reproducible para medir si un nuevo remix supera la media de 169,723544 cm.
- Validación de reproducibilidad de entornos: el registro de dos ejecuciones independientes con las mismas versiones de numpy, MuJoCo y ONNX Runtime permite auditar que la computación de la Arena es determinista.
- Investigación en búsqueda local sobre políticas preentrenadas: muestra un protocolo concreto (modificar acciones finales, replicar con el código oficial, conservar solo si mejora) aplicable a otros entornos de control.
- Organización de torneos de la Microduck Arena: el modelo actúa como participante válido con resultados detallados por semilla y trazas disponibles.
- Estudio de estrategias de fusión de modelos (model merging): la relación `merge` con 20 bases documenta un caso extremo de composición de políticas y sus límites (ganancias de centésimas).
- Auditoría de atribución y licencias: la model card indica que las fuentes no declaran licencia salvo el trabajo de alexhegit (Apache-2.0), lo que sirve como ejemplo de documentación de procedencia en modelos derivados.

## Benchmarks y rendimiento

| Bout | Resultado (cm) | Fuente del bout inicial | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Semilla 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912) | +0,000197 |
| Semilla 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` (169,23400) | sin cambio |
| Semilla 3 | 170,02000 | alinalabaz `tug-rating-v167` (170,02000) | sin cambio |
| Semilla 4 | 170,32264 | alinalabaz `tug-rating-v157` (170,31189) | +0,010753 |
| Semilla 5 | 169,32176 | alinalabaz `tug-rating-v150` (169,32176) | sin cambio |
| Media | 169,723544 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones numéricas frente a modelos de la misma categoría en la información disponible; el único indicador es la puntuación en centímetros del entorno Tug of War.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio aparece como 0,0 GB y no se detalla el tamaño del archivo ONNX.
- GPU recomendadas: no disponible. Las pruebas declaradas se ejecutaron en CPU Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- GPU de consumo: no confirmado. Por el perfil del runtime (ONNX Runtime en CPU) es plausible que no requiera GPU dedicada, pero no hay dato explícito.
- Opciones de despliegue: ONNX Runtime en Linux x86_64 (versión probada 1.24.4) con MuJoCo 3.10.0 como simulador; no se citan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; solo se informa de que dos procesos independientes produjeron la misma traza y los mismos resultados en el runner 5 de la Arena.
- Reproducibilidad de entorno: versiones de numpy, MuJoCo y ONNX Runtime documentadas; se incluye `x86-replay-receipt.json` como evidencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Tug of War | Relación con este modelo | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1120-7774323d` | Política ONNX (fusión) | Media 169,723544 cm (5 semillas) | Este modelo | No disponible |
| `alinalabaz/microduck-tug-rating-v123` | Política (base del bout semilla 1) | 169,71912 cm en semilla 1 | Modelo base fusionado | No disponible |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política (base del bout semilla 2) | 169,23400 cm en semilla 2 | Modelo base fusionado | No disponible |
| `alinalabaz/microduck-tug-rating-v167` | Política (base del bout semilla 3) | 170,02000 cm en semilla 3 | Modelo base fusionado | No disponible |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política (red de los bouts de copa) | No disponible | Modelo base fusionado | No disponible |

Los modelos comparados son en su mayoría antecesores directos en la cadena de fusión, no alternativas independientes; no se dispone de datos de benchmarks de terceros para contrastar arquitecturas o rendimiento en tareas distintas al Tug of War.

## Limitaciones y advertencias

- El propio autor indica explícitamente que el uso es solo en simulación y que no es un controlador válido para un robot real.
- Riesgo de sobreajuste a las cinco semillas evaluadas: la búsqueda local se valida únicamente con esos bouts y la ganancia es mínima (hasta 0,010753 cm).
- Las primeras 26 acciones de cada bout no se optimizan, por lo que el modelo es prácticamente idéntico a sus fuentes en la fase inicial.
- Los resultados dependen de versiones concretas de numpy (2.4.1), MuJoCo (3.10.0) y ONNX Runtime (1.24.4); cambios de versión podrían alterar las trazas.
- Licencia no declarada: el autor indica que las fuentes no declaran licencia (salvo alexhegit, Apache-2.0), que no se relicencian y que no se pidió permiso a los autores; recomienda abrir una discusión si algún autor objetara. Esto introduce incertidumbre jurídica para uso comercial.
- Sin datos de arquitectura ni parámetros, no es posible evaluar coste computacional, consumo de memoria ni escalabilidad fuera del entorno de la Arena.
- No hay información sobre sesgos, idiomas ni alucinación porque la tarea no es lingüística; cualquier uso fuera de la Microduck Arena no está soportado por la documentación.
- El repositorio no tiene descargas ni valoraciones registradas, y su tamaño aparece como 0,0 GB, lo que impide verificar de forma independiente el contenido sin descargar los archivos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/jrubiosainz/microduck-tug-r1120-7774323d
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base `jrubiosainz/microduck-tug-r806-21fea38e`: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Modelo base `alinalabaz/microduck-tug-rating-v167`: https://huggingface.co/alinalabaz/microduck-tug-rating-v167
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
