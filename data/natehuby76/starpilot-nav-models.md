# Natehuby76/starpilot-nav-models

## Resumen

StarPilot nav models es un repositorio de artefactos compilados para el sistema de conduccion asistida StarPilot, concretamente para su ruta de modelos de conduccion que se ejecutan en una GPU externa (denominada Chestnut). Lo publica el usuario Natehuby76 en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: son ficheros de modelo de conduccion compilados en formato `tinygrad.pkl` que el sistema StarPilot carga y verifica por tamano y SHA-256 antes de usarlos.

El repositorio agrupa cinco variantes derivadas de los modelos de conduccion de comma.ai (N16 y Springbok), algunas sin modificar y otras con cabezas de control (direccion y gas/freno) reentrenadas o combinadas. El tamano total del repositorio es de 10,5 GB y cada artefacto ronda los 800-830 MB. La variante marcada como recomendada es `n16u` (N16 Nav T2), que combina la cabeza de gas/freno de N16 Nav T con la direccion original de N16 sin reentrenar.

Su relevancia es acotada: se trata de material experimental, no validado para carretera, destinado a usuarios que ejecutan StarPilot con GPU externa y quieren probar variantes concretas del modelo de conduccion. No hay informacion publicada sobre arquitectura interna, parametros, contexto ni evaluacion de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de conduccion compilado para tinygrad; la model card no describe la arquitectura) |
| Parametros totales | no disponible (los ficheros rondan 800-830 MB, pero no se indica numero de parametros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefactos compilados en `tinygrad.pkl`, no se detallan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la model card no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | `_driving_tinygrad.pkl` (formato compilado de tinygrad), empaquetado segun la ruta `models/v26/<id>/<id>_driving_tinygrad.pkl` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los modelos. Lo que si se especifica es el origen y el proceso de construccion: los modelos base provienen de los modelos de conduccion de comma.ai publicados bajo MIT en el repositorio `commaai/openpilot_driving_models` de Hugging Face, en concreto N16 (carpeta `96244b1f-6c4e-4adc-848d-eccd0b44b182/12800`) y Springbok (carpeta `96459b27-133d-440c-9c50-3eb0f95bcb58/32768`). Los artefactos se compilan con `scripts/model_compiler.py --version v16 --gpu` de StarPilot, con revision del compilador `9d0446a4ba8a532c8b674fb6ad795af015cd9dcf`.

Las cinco variantes son: `n16` (N16 tal cual, compilado sin cambios), `n16s` (N16 con cabezas de gas/freno y direccion reentrenadas hacia Springbok), `n16t` (gas/freno reentrenado para soltar el freno y acelerar en curva, direccion como en N16 Nav S), `n16u` (gas/freno de N16 Nav T con la direccion original de N16, sin reentrenar) y `springbock_nav` (Springbok con lectores de mapa y maniobra de N16, candidato 3). Cada fichero se valida por tamano y SHA-256 contra su fila de catalogo antes de usarse; los recibos de compilacion con hashes de origen y revision del compilador estan en `receipts/`.

## Capacidades

- Generacion de senales de control de conduccion (direccion, gas y freno) a partir de las entradas del sistema de conduccion, ejecutandose en ruta de GPU externa (Chestnut).
- Variante `springbock_nav` con lectores de mapa y de maniobras anadidos.
- Variantes con comportamiento ajustado de gas/freno en curva (`n16t`) y de direccion hacia el comportamiento de Springbok (`n16s`).
- Verificacion de integridad mediante tamano y SHA-256 antes de la carga.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Pruebas de variantes de control en StarPilot con GPU externa: un usuario puede comparar `n16`, `n16s`, `n16t` y `n16u` para ver cual gestiona mejor aceleracion y direccion en su configuracion.
- Validacion de integridad en pipelines de despliegue: los recibos de compilacion y hashes SHA-256 permiten automatizar la comprobacion de que el artefacto cargado coincide con el catalogo.
- Investigacion sobre ajuste de cabezas de control en modelos de conduccion: comparar una cabeza reentrenada (`n16t`) frente a la original (`n16u`) aislada la contribucion del reentrenamiento de gas/freno.
- Integracion con lectura de mapa y maniobras: `springbock_nav` incorpora los lectores de mapa y maniobra de N16 sobre Springbok, util para entornos con ese flujo de navegacion.
- Reproduccion de builds: la documentacion de origen y la revision del compilador permiten reconstruir los artefactos con el mismo script y comprobar equivalencia.
- Entorno de simulacion o banco de pruebas: al ser material experimental no validado en carretera, su uso natural es simulacion, grabaciones y pruebas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de conduccion, latencias ni evaluaciones comparativas entre las cinco variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los artefactos pesan entre 801.840.347 y 829.902.310 bytes (aproximadamente 0,80-0,83 GB) cada uno, pero no se indica el consumo de memoria en tiempo de ejecucion.
- GPU recomendadas: no disponible; el repositorio esta destinado a la ruta de GPU externa (Chestnut) de StarPilot, sin que se especifiquen modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el sistema de carga es StarPilot con el compilador `scripts/model_compiler.py --version v16 --gpu`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Origen | Licencia | Formato | Uso | Datos disponibles |
|---|---|---|---|---|---|
| `n16u` (N16 Nav T2) | StarPilot / derivado de comma N16 | MIT | `_driving_tinygrad.pkl` | Modelo de conduccion en GPU externa | Tamano 829.902.310 bytes, SHA-256 publicado |
| `n16t` (N16 Nav T) | StarPilot / derivado de comma N16 | MIT | `_driving_tinygrad.pkl` | Modelo de conduccion en GPU externa | Tamano 827.796.799 bytes, SHA-256 publicado |
| `springbock_nav` | StarPilot / derivado de comma Springbok | MIT | `_driving_tinygrad.pkl` | Modelo de conduccion con lectura de mapa y maniobra | Tamano 801.840.347 bytes, SHA-256 publicado |
| `n16` (N16 Nav) | comma.ai, compilado sin cambios | MIT | `_driving_tinygrad.pkl` | Referencia sin modificar | Tamano 827.796.799 bytes, SHA-256 publicado |
| `n16s` (N16 Nav S) | StarPilot / derivado de comma N16 | MIT | `_driving_tinygrad.pkl` | Direccion y gas/freno reentrenados hacia Springbok | Tamano 827.796.799 bytes, SHA-256 publicado |

No hay datos comparativos de rendimiento entre variantes ni con los modelos base de comma.ai en la informacion disponible.

## Limitaciones y advertencias

- Experimental y no validado en carretera: la model card indica explicitamente "Experimental. Not road-validated. Use at your own risk".
- Sin informacion sobre sesgos: no es un modelo de lenguaje y no se publican datos de sesgos.
- Riesgo de alucinacion: no aplicable en el sentido habitual, pero no hay datos de fiabilidad ni de tasas de error en conduccion.
- Sin especificacion de contexto ni de idiomas; no se documentan entradas soportadas.
- Restricciones de licencia: MIT, sin restricciones adicionales indicadas en la model card; los modelos de origen de comma.ai tambien son MIT.
- Caveat de produccion: el repositorio incluye ficheros de hasta 829.902.310 bytes y exige verificacion de tamano y SHA-256 contra el catalogo; cargar un fichero no verificado no es seguro segun el propio autor.
- La ruta de carga `models/v26/<id>/<id>_driving_tinygrad.pkl` es especifica de StarPilot; no se garantiza compatibilidad con otros entornos.
- Todas las cuentas de descargas y likes son cero, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Natehuby76/starpilot-nav-models
- Modelos de conduccion de comma.ai (origen): https://huggingface.co/commaai/openpilot_driving_models
- Carpeta de origen N16: https://huggingface.co/commaai/openpilot_driving_models/tree/main/96244b1f-6c4e-4adc-848d-eccd0b44b182/12800
- Carpeta de origen Springbok: https://huggingface.co/commaai/openpilot_driving_models/tree/main/96459b27-133d-440c-9c50-3eb0f95bcb58/32768
