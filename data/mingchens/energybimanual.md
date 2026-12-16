# mingchens/EnergyBimanual

## Resumen

EnergyBimanual es una coleccion de checkpoints publicada por el usuario mingchens (MingC715 en GitHub) asociada al trabajo *EnergyBimanual: A Unified Energy Framework for Unimanual-to-Bimanual Policy Composition*. No es un modelo de lenguaje, sino un conjunto de politicas de robotica para manipulacion bimanual entrenadas sobre los benchmarks Bimanual RLBench y RoboTwin 2.0, con 5, 10 y 20 demostraciones por tarea.

El repositorio agrupa politicas base (DP, DP3, π₀ y π₀.₅) combinadas mediante un marco de energia unificado que compone habilidades unimanuales en politicas bimanuales. La relevancia practica esta en el regimen de pocas demostraciones: el framework pretende obtener politicas bimanuales funcionales con tan solo 5, 10 o 20 demostraciones por tarea, reduciendo el coste de recogida de datos en robotica.

El repositorio ocupa 86,0 GB, lo que refleja el peso de los checkpoints de modelos como π₀ y π₀.₅ (basados en modelos vision-language-action de gran tamano) junto con sus estadisticas de normalizacion. La licencia declarada es Apache 2.0, con terminos adicionales de Gemma para los componentes OpenPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de robotica vision-language-action (DP, DP3, π₀, π₀.₅) compuestas mediante un marco de energia unificado; no disponible el detalle de la arquitectura interna de cada politica |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con Gemma Terms of Use para los componentes OpenPI) |
| Formato de pesos | Checkpoints `.pt` (PyTorch) y directorios OpenPI con parametros y estadisticas de normalizacion |
| Tamano del repositorio | 86,0 GB |
| Benchmarks evaluados | Bimanual RLBench y RoboTwin 2.0 |
| Demostraciones por tarea | 5, 10 y 20 |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de cada politica; se limita a listar las familias incluidas. En Bimanual RLBench se publica la politica EnergyBimanual. En RoboTwin 2.0 se publican pares de politicas: DP + DP, DP3 + DP3, π₀ + π₀ y π₀.₅ + π₀.₅, lo que sugiere una composicion de dos politicas (una por brazo) bajo el marco de energia unificado.

DP corresponde a Diffusion Policy, DP3 a 3D Diffusion Policy (politicas de difusion sobre observaciones 3D) y π₀ / π₀.₅ a las politicas vision-language-action de OpenPI. El entrenamiento se realiza en regimen de pocas demostraciones (5, 10 y 20 por tarea) sobre los entornos de simulacion citados. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO, que en cualquier caso no aplican de forma directa a politicas de robotica.

La innovacion declarada es el marco de energia unificado para componer politicas unimanuales en politicas bimanuales, junto con la nomenclatura de ficheros que combina politica y numero de demostraciones (por ejemplo, `dp3_10demo.pt`).

## Capacidades

- Generacion de acciones de control para manipulacion robotica bimanual en simulacion (RLBench y RoboTwin 2.0).
- Composicion de habilidades unimanuales en politicas bimanuales mediante un marco de energia.
- Aprendizaje con pocas demostraciones: 5, 10 y 20 demostraciones por tarea.
- Integracion con politicas de difusion (DP, DP3) y con politicas vision-language-action (π₀, π₀.₅).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada; las politicas π₀ y π₀.₅ son por naturaleza vision-language-action, pero la model card no detalla sus capacidades.

## Casos de uso

- Investigacion en manipulacion bimanual simulada: usar los checkpoints de RLBench y RoboTwin 2.0 como linea base reproducible para comparar metodos de composicion de politicas con 5, 10 y 20 demostraciones.
- Evaluacion de composicion de politicas: cargar los pares DP + DP, DP3 + DP3, π₀ + π₀ o π₀.₅ + π₀.₅ y medir el efecto del marco de energia frente a entrenar una politica bimanual desde cero.
- Estudio del regimen de pocas demostraciones: comparar el rendimiento de `dp3_5demo.pt`, `dp3_10demo.pt` y `dp3_20demo.pt` para caracterizar la curva de aprendizaje con datos escasos.
- Reproduccion de experimentos: el repositorio incluye sumas SHA-256 (`CHECKSUMS.sha256`) y un aviso de distribucion (`NOTICE.txt`), lo que facilita la verificacion de integridad en pipelines de evaluacion automatizada.
- Transferencia de politicas unimanuales a tareas bimanuales: emplear el marco de energia para reutilizar politicas unimanuales existentes en tareas que requieren dos brazos, reduciendo la recogida de datos nuevos.
- Base para despliegue en simulacion con OpenPI: descargar directorios completos como `pi0.5_5demo/` (parametros y estadisticas de normalizacion) para ejecutar la politica dentro del stack OpenPI.
- Referencia para diseno de datasets: usar la nomenclatura y estructura de checkpoints como plantilla para organizar experimentos propios con distintos numeros de demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente enumera los benchmarks evaluados (Bimanual RLBench y RoboTwin 2.0) y los checkpoints asociados, sin cifras de exito ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 86,0 GB, pero ese tamano incluye multiples checkpoints y directorios OpenPI, no el consumo de un unico modelo en ejecucion.
- GPU recomendadas: no disponible. Las politicas π₀ y π₀.₅ de OpenPI suelen requerir GPU de datacenter, pero la informacion proporcionada no lo confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card solo enlaza el codigo de evaluacion y configuracion en GitHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EnergyBimanual | Coleccion de politicas bimanuales (DP, DP3, π₀, π₀.₅) | No disponible | No disponible | No disponible | Apache 2.0 (+ Gemma Terms para OpenPI) | Hugging Face, 86,0 GB |
| Diffusion Policy (DP) | Politica de difusion unimanual | No disponible | No disponible | No disponible | No disponible | Referencia incluida como base en este repo |
| 3D Diffusion Policy (DP3) | Politica de difusion 3D | No disponible | No disponible | No disponible | No disponible | Referencia incluida como base en este repo |
| π₀ / π₀.₅ (OpenPI) | Politica vision-language-action | No disponible | No disponible | No disponible | Gemma Terms of Use | Referencia incluida como base en este repo |

No se dispone de datos numericos para establecer una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma; al tratarse de politicas de robotica, estos conceptos no aplican de forma directa, pero tampoco se describen modos de fallo.
- Los checkpoints estan entrenados y evaluados en simulacion (RLBench y RoboTwin 2.0); no hay evidencia en la informacion disponible de transferencia a robot real.
- El rendimiento con 5 demostraciones por tarea puede ser limitado; la model card no aporta cifras que permitan acotar el riesgo.
- La licencia Apache 2.0 se complementa con Gemma Terms of Use para los componentes OpenPI (`licenses/openpi-LICENSE_GEMMA.txt`), lo que impone restricciones adicionales al uso de los checkpoints π₀ y π₀.₅.
- El repositorio incluye un aviso de distribucion (`NOTICE.txt`) que conviene revisar antes de redistribuir los pesos.
- Para las politicas OpenPI es necesario descargar el directorio completo (parametros y estadisticas de normalizacion); usar solo el fichero de parametros puede producir resultados incorrectos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria extensa.
- El tamano de 86,0 GB exige planificacion de almacenamiento y ancho de banda antes de la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mingchens/EnergyBimanual
- Checkpoints Bimanual RLBench: https://huggingface.co/mingchens/EnergyBimanual/tree/main/checkpoints/RLBench
- Checkpoints RoboTwin 2.0: https://huggingface.co/mingchens/EnergyBimanual/tree/main/checkpoints/RoboTwin2.0
- Codigo de evaluacion y configuracion: https://github.com/MingC715/EnergyBimanual
- Sumas SHA-256: https://huggingface.co/mingchens/EnergyBimanual/blob/main/CHECKSUMS.sha256
- Aviso de distribucion: https://huggingface.co/mingchens/EnergyBimanual/blob/main/NOTICE.txt
- Terminos de uso de Gemma (OpenPI): https://huggingface.co/mingchens/EnergyBimanual/blob/main/licenses/openpi-LICENSE_GEMMA.txt
