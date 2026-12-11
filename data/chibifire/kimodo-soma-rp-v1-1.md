# chibifire/Kimodo-SOMA-RP-v1.1

## Resumen

Kimodo-SOMA-RP-v1.1 es un modelo de difusion para generacion de movimiento cinematico (motion diffusion) desarrollado por NVIDIA, distribuido en este repositorio como espejo de los pesos oficiales. No es un modelo de lenguaje: genera animacion esqueletica 3D sobre un esqueleto SOMA de 30 articulaciones a partir de un prompt de texto y restricciones opcionales de pose, posicion de efectores finales, trayectorias y waypoints. La salida son translaciones de raiz y matrices de rotacion por articulacion.

El modelo resuelve el problema de producir movimiento corporal plausible y controlable para humanoides, personajes digitales y animacion de videojuegos sin captura de movimiento. Esta variante concreta (RP) fue entrenada sobre el dataset propietario Bones Rigplay, manteniendo fuera los splits de test del Kimodo Motion Generation Benchmark, lo que la hace adecuada para evaluacion comparativa limpia.

Con 283.281.777 parametros y un repositorio de 1,1 GB en safetensors, el modelo es ligero frente a los generadores de video o los LLM, pero su dominio es especializado. Su relevancia actual reside en la combinacion de control geometrico fino (poses, trayectorias) con condicionamiento textual, algo poco comun en modelos abiertos de animacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para movimiento cinematico (motion diffusion) sobre esqueleto SOMA de 30 articulaciones |
| Parametros totales | 283.281.777 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el condicionamiento es textual; no se especifican idiomas) |
| Licencia | NVIDIA Open Model License (codigo Apache 2.0, pesos bajo licencia NVIDIA) |
| Formato de pesos | safetensors (model.safetensors), con config.yaml y estadisticas de normalizacion (media y desviacion tipica para cuerpo, raiz global y raiz local) |

## Arquitectura y entrenamiento

Kimodo es un modelo de difusion que opera en el espacio de movimiento esqueletico, no en pixeles ni en tokens de texto. Genera movimiento corporal sobre el esqueleto SOMA de 30 articulaciones y produce como salida translacion de raiz y matrices de rotacion por articulacion. Acepta condicionamiento textual y restricciones geometricas: poses de cuerpo completo, posiciones de efectores finales, trayectorias y waypoints. La libreria de inferencia es `kimodo`, disponible en el repositorio de codigo de NVIDIA (nv-tlabs/kimodo).

El entrenamiento de esta variante RP se realizo sobre el dataset propietario Bones Rigplay, con los splits de test del Kimodo Motion Generation Benchmark reservados como held-out. No se dispone en la informacion proporcionada del numero de tokens, horas de movimiento, composicion del dataset ni del uso de RLHF o DPO; estos datos corresponden al informe tecnico de Kimodo, que no se ha podido consultar en detalle. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de movimiento esqueletico 3D condicionado por texto sobre el esqueleto SOMA de 30 articulaciones.
- Control por restricciones geometricas: poses de cuerpo completo, posiciones de efectores finales (manos, pies), trayectorias y waypoints.
- Salida estructurada: translacion de raiz y matrices de rotacion por articulacion, lista para motores de animacion y simulacion.
- Generacion de demostraciones de movimiento para robots humanoides.
- Produccion de datos sinteticos de movimiento para entrenamiento de politicas y modelos de percepcion.
- Animacion de personajes digitales en simulacion y en pipelines de juegos y medios.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; el modelo no es un LLM.

## Casos de uso

- Animacion de personajes en videojuegos: el modelo genera ciclos y transiciones de movimiento a partir de descripciones textuales y poses clave, reduciendo la dependencia de captura de movimiento para animaciones secundarias o de multitud.
- Demostraciones para robots humanoides: se pueden producir trayectorias de cuerpo completo con restricciones de efectores finales para inicializar o aumentar datasets de imitation learning en manipulacion y locomocion.
- Datos sinteticos para entrenamiento de modelos de percepcion: la generacion controlada de movimiento con waypoints permite crear pares movimiento-anotacion coherentes para tareas de seguimiento y prediccion.
- Previsualizacion rapida en preproduccion de animacion: los animadores pueden iterar sobre prompts y restricciones de trayectoria antes de comprometer recursos de captura o keyframing manual.
- Simulacion de multitudes y comportamiento: al ser un modelo de 283 M de parametros, permite generar variaciones de movimiento por instancia con coste computacional contenido en escenarios con muchos agentes.
- Investigacion en generacion de movimiento: el modelo sirve como baseline reproducible gracias a que esta variante mantiene fuera los splits de test del Kimodo Motion Generation Benchmark.
- Prototipado de interfaces de control textual para herramientas de animacion: integracion en DCC o motores mediante la libreria `kimodo` para convertir descripciones en movimiento editable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo referencia el Kimodo Motion Generation Benchmark (dataset nvidia/Kimodo-Motion-Gen-Benchmark) y el informe tecnico de Kimodo, pero no se incluyen cifras en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 283 M de parametros en safetensors (1,1 GB de repositorio), la inferencia en precision completa requiere del orden de 1-2 GB de VRAM para los pesos, mas memoria para activaciones y buffers de difusion; la cifra exacta no esta documentada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es compatible con GPUs consumer modernas; la model card remite a la card upstream para hardware soportado.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de pesos; no se confirma en la documentacion disponible.
- Opciones de despliegue: libreria `kimodo` del repositorio nv-tlabs/kimodo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion de movimiento esqueletico con condicionamiento textual y control geometrico, ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo genera movimiento, no texto: no debe evaluarse con benchmarks de lenguaje ni usarse como sustituto de un LLM.
- El dataset de entrenamiento (Bones Rigplay) es propietario; no se detalla su composicion, por lo que se desconocen sesgos de cobertura de estilos, morfologias o acciones.
- Riesgo de movimiento fisicamente implausible: al ser un modelo cinematico, no garantiza consistencia fisica (contactos, equilibrio, colisiones) sin postproceso o un controlador fisico.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial y redistribucion; es necesario conservar `LICENSE` y `NOTICE` al redistribuir los pesos. El codigo `kimodo` es Apache 2.0, pero esa licencia no cubre los pesos.
- Los idiomas soportados para el condicionamiento textual no estan documentados; no se puede asumir cobertura multilingue.
- No se documentan cuantizaciones oficiales; el uso en precision reducida requeriria validacion propia.
- El repositorio tiene 6 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula; conviene contrastar con los pesos upstream de NVIDIA.
- La fecha de creacion y actualizacion del repositorio (2026) debe tratarse con cautela; verificar la integridad de los pesos frente al repositorio oficial nvidia/Kimodo-SOMA-RP-v1.1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chibifire/Kimodo-SOMA-RP-v1.1
- Modelo upstream: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.1
- Codigo: https://github.com/nv-tlabs/kimodo
- Informe tecnico: https://research.nvidia.com/labs/sil/projects/kimodo/assets/kimodo_tech_report.pdf
- Pagina del proyecto: https://research.nvidia.com/labs/sil/projects/kimodo/
- Benchmark: https://huggingface.co/datasets/nvidia/Kimodo-Motion-Gen-Benchmark
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
