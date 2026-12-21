# gal-run/gal-vision

## Resumen

`gal-run/gal-vision` es un repositorio de Hugging Face publicado por el usuario `gal-run` que describe un modelo de clasificacion visual de pequeno tamano, orientado a producir tres variables booleanas de gobernanza a partir de una imagen: `people_present`, `vehicles_present` y `obstacles_present`. El objetivo declarado es sustituir las etiquetas humanas que actualmente alimentan al clasificador de gobernanza `gal-run/gal`, que consume ocho caracteristicas estructuradas, tres de las cuales describen lo que veria una camara.

El punto mas relevante de esta ficha es que el modelo no esta construido: la propia model card indica explicitamente que no existen pesos, ni datos de entrenamiento a escala, ni evaluacion. Se trata de un documento de investigacion (un whitepaper de cuatro paginas fechado el 15 de diciembre de 2026) que plantea el diseno futuro de una cabeza de percepcion, no un artefacto desplegable.

Por tanto, no hay arquitectura final, ni numero de parametros, ni contexto, ni benchmarks. Cualquier evaluacion practica debe posponerse hasta que el autor publique pesos y resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sin decidir; se menciona `resnet_mlp` como candidato de partida, no como diseno final) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; no se especifica resolucion de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificacion visual, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

La model card afirma que la arquitectura "aun no ha sido elegida". El unico candidato mencionado es `resnet_mlp`, un backbone ResNet que produce vectores de caracteristicas que alimentan un MLP de gobernanza; el autor lo describe como punto de partida y no como diseno definitivo. No se especifica profundidad, variante de ResNet, dimension de las caracteristicas ni cabeza de clasificacion.

Respecto a los datos, el unico material existente es un estudio de anotacion en el repositorio del modelo de gobernanza, con 50 ejemplos etiquetados por anotadores humanos y un 88 % de acuerdo con etiquetas debiles. El autor senala que escalar ese protocolo a suficientes fotogramas es el siguiente paso. No hay informacion sobre numero de imagenes, composicion del dataset, aumento de datos, funcion de perdida ni proceso de validacion o evaluacion.

## Capacidades

- Clasificacion visual de escena en tres etiquetas booleanas: presencia de personas, presencia de vehiculos y presencia de obstaculos.
- Integracion prevista como cabeza de percepcion que alimenta un clasificador de gobernanza con caracteristicas estructuradas.
- No hay soporte documentado de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de pensamiento.
- El modelo no esta entrenado ni publicado: las capacidades anteriores son el objetivo declarado, no funcionalidades verificables.

## Casos de uso

- Inspeccion con drones: el modelo generaria automaticamente los tres indicadores de escena que hoy etiquetan operadores humanos, reduciendo el coste de anotacion en flujos de inspeccion de infraestructuras. Es el caso de uso original que motiva el proyecto.
- Monitorizacion de seguridad en recintos: deteccion de presencia de personas y obstaculos en imagenes fijas para alimentar reglas de gobernanza o alertas operativas.
- Preprocesado de pipelines de vision para analitica de trafico: clasificar fotogramas segun presencia de vehiculos antes de pasarlos a modelos mas costosos, actuando como filtro barato.
- Etiquetado asistido de datasets: usar las tres salidas como etiquetas debiles para preanotar imagenes y revisarlas posteriormente por humanos, aprovechando el protocolo de anotacion ya definido.
- Investigacion sobre gobernanza de sistemas agenticos: servir como ejemplo reproducible de como sustituir caracteristicas etiquetadas manualmente por percepcion automatica en clasificadores de politicas.
- Auditoria de sesgos en clasificacion de escenas: al tratarse de un modelo pequeno y con licencia Apache 2.0, podria usarse como banco de pruebas para estudiar el acuerdo entre etiquetas humanas y debiles en tareas de presencia de personas y vehiculos.

Advertencia: ninguno de estos casos es ejecutable hoy, porque no existen pesos ni evaluacion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni arquitectura final).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; si el candidato `resnet_mlp` se confirma como ResNet de tamano estandar, seria previsiblemente ejecutable en GPU de consumo, pero es una inferencia no verificada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; al ser un modelo de vision y no de lenguaje, las herramientas habituales de servido de LLM no serian directamente aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El autor no propone alternativas y no hay datos de rendimiento que permitan una comparacion cuantitativa con otros clasificadores de escena.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gal-run/gal-vision | No disponible | No disponible | No disponible | Apache 2.0 | Sin pesos publicados |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no esta construido: no hay pesos, ni datos de entrenamiento a escala, ni evaluacion. No debe tratarse como un artefacto listo para produccion.
- La arquitectura es un punto de partida (`resnet_mlp`), no una decision final; cualquier requisito de hardware o rendimiento derivado de ella es especulativo.
- Las tres caracteristicas estan definidas para el dominio de drones e inspeccion; el propio autor advierte de que adaptarlas a gobernanza agentica puede requerir nombres de caracteristica distintos.
- El unico dato empirico disponible es un estudio de anotacion con 50 ejemplos y un 88 % de acuerdo con etiquetas debiles, una muestra demasiado pequena para estimar el rendimiento real.
- Riesgo de sesgo y de alucinacion: no evaluable sin modelo entrenado; en clasificacion visual, los sesgos dependen criticamente de la distribucion del dataset, que no se ha publicado.
- Licencia Apache 2.0: permisiva para uso comercial y modificacion, con obligacion de conservar avisos de licencia y atribucion. No obstante, la ausencia de pesos hace que la licencia no tenga efecto practico inmediato.
- No hay informacion sobre resolucion de entrada, preprocesado ni umbrales de decision, factores determinantes en un clasificador de presencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gal-run/gal-vision
- Whitepaper 04 (PDF, 4 paginas): https://huggingface.co/gal-run/gal-vision/resolve/main/whitepapers/04-vision.pdf
- Modelo de gobernanza relacionado citado en la model card: https://huggingface.co/gal-run/gal
