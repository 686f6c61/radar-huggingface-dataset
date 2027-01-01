# MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B

## Resumen

CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B es una version podada a nivel de expertos del modelo DeepSeek V4.1 Flash 1214, publicada por MouseWurX. Parte del archivo cuantizado IQ1_M de ISTA DASLab (derivado del modelo original de DeepSeek) y aplica una poda estilo REAP: elimina la mitad de los expertos del modelo MoE, seleccionando cuales conservar segun su relevancia para cinco tareas concretas (escritura de codigo, correccion de errores, seguridad, terminal y demostraciones en Lean). El resultado pasa de 121,0 GB a 63,5 GB.

El modelo conserva los 280.050.558.064 parametros nominales de la arquitectura original en los metadatos del Hub, pero al eliminar la mitad de los expertos la capacidad efectiva queda reducida; la nomenclatura del repositorio indica 280B totales y 16B activos. Es un modelo de texto, conversacional, empaquetado en formato GGUF para su uso con llama.cpp y compatible con endpoints.

Su relevancia practica es inmediata: permite ejecutar un DeepSeek V4.1 Flash en equipos donde el archivo completo de 121 GB no cabe, a cambio de una deriva de calidad no medida (el autor declara explicitamente que no ha calculado la divergencia KL frente al modelo original). La licencia MIT y el enfoque en programacion lo hacen atractivo para pipelines de codigo autoalojados, siempre que se acepte el riesgo de degradacion introducido por la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, con poda de expertos estilo REAP (50% de expertos eliminados) |
| Parametros totales | 280.050.558.064 (metadatos del Hub, nominales del modelo base); archivo podado de 63,5 GB en IQ1_M |
| Parametros activos | 16B (segun la nomenclatura del repositorio, A16B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (archivo principal, 63,5 GB); IQ4_NL para la tabla de palabras Engram (110,6 GB, en SSD) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el archivo principal requiere tambien la tabla de palabras Engram en IQ4_NL |
| Modelo base | ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (cuantizacion derivada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Libreria | gguf |
| Modalidad | texto unicamente |
| Tamano del repositorio | 175,6 GB |

## Arquitectura y entrenamiento

Se trata de un transformer de tipo Mixture of Experts (MoE) derivado de DeepSeek V4.1 Flash 1214. El autor no entrena el modelo desde cero: toma el GGUF cuantizado IQ1_M producido por ISTA DASLab a partir de los pesos originales de DeepSeek y aplica una poda estructural de expertos completa (expert pruning) siguiendo el enfoque REAP. Los expertos se eligen por dos criterios declarados: la intensidad con la que el modelo los invoca y su aportacion marginal al rendimiento en las tareas objetivo (codigo, depuracion, seguridad, uso de terminal y pruebas Lean). Se retiran la mitad de los expertos y se copian sin modificar todas las partes conservadas.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base utilizo RLHF o DPO. Tampoco se detalla el mecanismo de atencion ni si hay innovaciones como decodificacion especulativa o attention linear. El autor advierte de que no ha medido la divergencia KL entre este archivo y el modelo completo, por lo que la magnitud real de la degradacion es desconocida; se espera deriva al haber eliminado la mitad de los expertos. La cuantizacion a IQ1_M es obra de ISTA DASLab y no del autor de este archivo.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Escritura de codigo, correccion de errores y depuracion (foco declarado de la seleccion de expertos).
- Razonamiento sobre seguridad informatica y analisis de codigo orientado a seguridad.
- Uso de terminal y tareas de shell.
- Razonamiento formal con demostraciones en Lean.
- Encaje con llama.cpp y con endpoints compatibles con la API de Hugging Face.
- No se documentan capacidades de vision, audio ni tool calling; el modelo es texto unicamente.
- El soporte multilingue no esta documentado en la informacion disponible.

## Casos de uso

- Autocompletado y generacion de codigo en el IDE: el modelo se sirve con llama.cpp y se invoca como backend de un plugin de editor; su tamano podado (63,5 GB) permite alojarlo en una estacion de trabajo con GPU de gama alta mas memoria del sistema.
- Depuracion asistida en pipelines de integracion continua: al estar enfocado en correccion de errores, puede recibir fragmentos de codigo y trazas de fallo para proponer parches que un revisor humane valida antes de fusionar.
- Revision de seguridad de codigo: el modelo fue podado conservando los expertos mas usados en tareas de seguridad, por lo que es adecuado para analisis estatico asistido de dependencias y fragmentos sospechosos.
- Automatizacion de tareas de terminal: genera comandos de shell a partir de descripciones en lenguaje natural, util en asistentes de operaciones donde se requiere un modelo local sin salida a la nube.
- Asistencia a demostraciones en Lean: el foco en pruebas formales permite emplearlo como ayuda para proponer tacticas o completar objetivos intermedios en proyectos de verificacion formal.
- Despliegue autoalojado con requisitos de privacidad: al ser GGUF y licencia MIT, puede ejecutarse integramente en infraestructura propia, evitando enviar codigo propietario a APIs externas.
- Evaluacion de tecnicas de poda de expertos: investigadores que estudien compresion de MoE pueden usarlo como referencia reproducible frente al archivo completo de 121 GB de ISTA DASLab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no ha medido la divergencia KL frente al modelo completo y que no existen cifras de evaluacion para este archivo podado.

## Requisitos de hardware

- VRAM estimada: el archivo principal IQ1_M ocupa 63,5 GB y debe residir entre GPU y memoria del sistema (offload parcial). La tabla de palabras Engram IQ4_NL (110,6 GB) se lee desde SSD por partes, por lo que no necesita caber en memoria pero exige almacenamiento rapido.
- GPU recomendadas: no hay recomendaciones oficiales; por huella de memoria, encajan configuraciones como H100 80 GB, A100 80 GB o varias RTX 4090 (24 GB cada una) con offload a RAM del sistema.
- GPU de consumo: no cabe en una unica tarjeta de consumo de 24 GB; es viable en equipos con 64 GB o mas de RAM del sistema combinados con una GPU de gama alta.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con endpoints de Hugging Face; otras herramientas (vLLM, TGI, Ollama) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El acceso por partes desde SSD a la tabla Engram puede anadir latencia dependiente del almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B (este) | 280B totales, 16B activos (podado) | no disponible | sin benchmarks; KLD no medida | MIT | GGUF, 63,5 GB + Engram 110,6 GB |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | 280B totales, 16B activos (sin podar) | no disponible | no disponible | no disponible | GGUF, 121 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | 280B totales, 16B activos | no disponible | no disponible | no disponible | pesos originales |

La comparativa se limita al modelo base y a su cuantizacion de partida; no se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La poda elimina la mitad de los expertos; el autor no ha medido la divergencia KL frente al modelo completo, por lo que la degradacion de calidad es incierta y se espera deriva.
- Es un archivo de terceros: no es una publicacion oficial de DeepSeek ni de ISTA DASLab, y la responsabilidad de los fallos introducidos por la poda recae en el autor del repositorio.
- La cuantizacion IQ1_M es muy agresiva; mas alla de la poda, la precision reducida puede afectar a tareas sensibles.
- El archivo depende de dos piezas (pesos podados y tabla Engram en IQ4_NL); descargar solo una de ellas deja el modelo inoperativo.
- Requiere lectura desde SSD de la tabla Engram, lo que introduce una dependencia de almacenamiento y posible latencia variable.
- Modelo de texto unicamente; no hay vision ni audio soportados.
- No hay datos de idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- La licencia MIT se hereda del repositorio del autor; conviene verificar los terminos de las licencias del modelo original de DeepSeek antes de uso comercial.
- Riesgo de alucinacion no cuantificado; sin evaluaciones publicadas no se puede acotar su fiabilidad en produccion.

## Enlaces

- [Pagina del modelo en Hugging Face](https://huggingface.co/MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B)
- [Articulo y licencia](https://huggingface.co/MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B/blob/main/LICENSE)
- [Repositorio base cuantizado de ISTA DASLab](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF)
- [Modelo original de DeepSeek](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Perfil del autor en Hugging Face](https://huggingface.co/MouseWurX)
- [Repositorio Lightsmith en GitHub](https://github.com/MouseWurX/Lightsmith)
- [Repositorio Lamplight en GitHub](https://github.com/MouseWurX/lamplight)
- [Paper Lightwell](https://huggingface.co/spaces/MouseWurX/Lightwell-paper)
- [Historial de subidas del modelo original](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/commits/main)
- [Historial de subidas de la cuantizacion de ISTA DASLab](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/commits/main)
- [Historial de subidas de este archivo](https://huggingface.co/MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B/commits/main)
- Articulos referenciados en las etiquetas del Hub: arxiv:2609.19969, arxiv:2601.07372, arxiv:2604.18556, arxiv:2605.00649, arxiv:2510.13999 (sin URL de detalle proporcionada).
