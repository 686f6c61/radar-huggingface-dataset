# gary2422/VLX-Seek-1.5-10B

## Resumen

VLX-Seek-1.5-10B es un modelo de lenguaje y vision (VLM) de 10.016.903.016 parametros desarrollado por el equipo om-ai-lab (publicado en Hugging Face bajo el handle gary2422). Esta disenado especificamente para percepcion visual de grano fino y grounding visual en escenarios embodied: drones, robots, perros roboticos, camaras de vigilancia y sistemas de inspeccion en el borde. El problema que aborda es la localizacion precisa de objetos en imagenes, incluyendo el rechazo explicito de objetivos ausentes para reducir el grounding alucinado.

Su innovacion principal es reformular la localizacion como recuperacion y referencia de regiones en lugar de generacion de coordenadas. En vez de decodificar cadenas de numeros de bounding box, el modelo convierte regiones candidatas en tokens de region direccionables y responde seleccionando, comparando y refiriendose a ellas. Esto alinea la tarea con las fortalezas de un modelo de lenguaje y evita la fragilidad de generar coordenadas como texto.

El modelo forma parte de la familia VLX-Seek 1.5, planificada en tamanos de 0.6B, 3B y 10B; esta ficha corresponde al checkpoint de 10B. Soporta chino e ingles, usa la licencia omai-1.0 y se distribuye en formato safetensors con la libreria transformers. Su relevancia actual radica en la creciente demanda de modulos de percepcion estables para despliegues en robotica y edge computing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer multimodal con backbone de lenguaje y torre de vision auxiliar; incluye capas de atencion lineal y generacion de propuestas OPN |
| Parametros totales | 10.016.903.016 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | omai-1.0 (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VLX-Seek-1.5-10B es un modelo multimodal que combina un backbone de lenguaje con una torre de vision reforzada. La arquitectura introduce dos elementos destacables: un stack de percepcion visual mejorado con una torre de vision auxiliar mas potente y un mejor alineamiento vision-lenguaje, y un diseno de inferencia mas rapido que incorpora generacion de propuestas OPN (object proposal network) mas agil y un mayor numero de capas de atencion lineal para reducir consumo de memoria y latencia.

El entrenamiento incluye rechazo de negativos duros (hard-negative rejection) para reducir el grounding de objetos inexistentes, con un formato de salida explicito `None` cuando el objetivo no esta presente. La localizacion se reformula como recuperacion de regiones: las regiones candidatas se representan como entidades direccionables (tokens de region) y el modelo responde seleccionando, comparando y refiriendose a ellas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de objetos de vocabulario abierto y localizacion en imagenes.
- Comprension de expresiones referenciales (REC, referring expression comprehension).
- Grounding visual multiobjeto.
- Conteo de objetos con evidencia a nivel de region.
- Percepcion en vista de dron con objetos pequenos y layouts densos.
- Razonamiento espacial centrado en robot y embodied.
- Rechazo explicito de objetivos ausentes mediante salida `None`, lo que reduce el grounding alucinado.
- Generacion de texto e interaccion conversacional multimodal (pipeline image-text-to-text).
- Soporte multilingue limitado a chino e ingles.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Vigilancia con camaras de seguridad: el modelo identifica y localiza instancias concretas en cada fotograma, usando la referencia de regiones para anclar la deteccion y el rechazo de negativos para evitar falsos positivos cuando el objeto buscado no aparece.
- Percepcion en drones: adecuado para escenas con objetos pequenos y layouts densos gracias a su optimizacion para vista de dron y su capacidad de conteo con evidencia regional.
- Robotica movil y perros roboticos: proporciona anclas regionales estables que un modulo de planificacion puede consumir para navegar o manipular, en lugar de depender de coordenadas generadas como texto.
- Inspeccion industrial: deteccion de defectos o componentes en imagenes de sensores, con localizacion precisa y rechazo cuando el elemento inspeccionado no esta presente.
- Conteo automatizado de inventario o aforo: el modelo cuenta objetos con evidencia a nivel de region, lo que permite auditar el resultado y reducir errores de conteo.
- Modulo de percepcion en estaciones base de robots o despliegues edge: su diseno de inferencia con atencion lineal y OPN mas rapido reduce memoria y latencia, facilitando el despliegue en hardware limitado.
- Investigacion en grounding visual: sirve como base para experimentos que requieren rechazo explicito de objetivos ausentes y anclas regionales estables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia tablas de evaluacion en imagenes externas (deteccion comun, REC, conteo, escenarios de dron, razonamiento espacial embodied y alucinacion de objetos en HumanRef, VisDrone y RefDrone), pero los valores numericos no estan incluidos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 10.016.903.016 parametros, en precision completa (fp16/bf16) se requeririan aproximadamente 20 GB solo para los pesos, mas overhead de activaciones y torre de vision.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabria esperar A100, H100 o GPUs de 24 GB o mas en cuantizacion.
- Cabe en GPU de consumo: probablemente en tarjetas de 24 GB (RTX 3090, RTX 4090) con cuantizacion, aunque no se confirma oficialmente.
- Opciones de despliegue: transformers con el pipeline de inferencia propio del repositorio oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el modelo incorpora mejoras de eficiencia (atencion lineal, OPN mas rapido) pero sin cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Depende de regiones candidatas: si la recall de propuestas es baja, el modelo puede fallar al localizar el objetivo aunque su comprension linguistica sea suficiente.
- Las salidas de referencia de regiones requieren el pipeline de postprocesado de VLX-Seek para mapear los tokens de region a coordenadas de imagen.
- Puede cometer errores bajo oclusion severa, desenfoque extremo, muy baja resolucion, artefactos de sensor inusuales o expresiones referenciales muy ambiguas.
- El entrenamiento con negativos duros reduce la alucinacion de objetos pero no la elimina; en despliegues de alto impacto se recomienda validacion o supervision humana.
- idiomas limitados a chino e ingles.
- Licencia omai-1.0 (other): es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial.
- Uso en vigilancia y entornos embodied plantea consideraciones eticas y de privacidad que deben evaluarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gary2422/VLX-Seek-1.5-10B
- Model overview: https://om-ai.com/en/vlx/seek/
- Probar online: https://platform.om-ai.com/?utm_source=huggingface&utm_medium=model-card&utm_campaign=vlx-seek
- GitHub: https://github.com/om-ai-lab/VLX-Seek
- Blog: https://om-ai-lab.github.io/2026_11_18_vlx_seek_1_6_en.html
- Blog VLX-Seek 1.5: https://om-ai-lab.github.io/2026_07_06_vlx_seek_1_5_en.html
