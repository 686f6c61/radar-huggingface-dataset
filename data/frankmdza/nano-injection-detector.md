# FrankMdza/nano-injection-detector

## Resumen

Nano es un detector de inyeccion indirecta de prompts desarrollado por Hephaestus Lab (Medellin, Colombia) y publicado como vista previa de investigacion el 25 de noviembre de 2026. Su funcion es puntuar el texto que un agente de IA lee desde sus herramientas (una pagina web, un correo, un fichero o el resultado de una llamada a herramienta) y senalar el texto que contiene instrucciones dirigidas al agente. Esta pensado como una senal de aviso que se coloca delante del sistema de permisos de un agente, no como una frontera de seguridad.

El modelo es un transformer causal a nivel de byte entrenado desde cero, con 10.881.024 parametros y sin tokenizador. Se distribuye en formato ONNX para `onnxruntime`; la version de 8 bits ocupa 11 MB y se ejecuta en CPU. En un portatil Apple M2 de 8 GB, la puntuacion tarda entre 60 y 85 ms por kilobyte y consume unos 100-115 MB de memoria.

Su relevancia radica en que aborda un problema creciente en sistemas de agentes: la inyeccion indirecta, en la que el atacante no escribe directamente al modelo sino que introduce instrucciones en contenido que el agente consumira mas tarde. Al operar sobre bytes en lugar de tokens, evita que caracteres invisibles o de aspecto similar se pierdan en la tokenizacion, aunque el propio autor advierte de que esto es una propiedad del diseno de entrada y no una garantia de robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de byte, entrenado desde cero, sin tokenizador |
| Parametros totales | 10.881.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 95 bytes; el script de inferencia desliza ventanas cada 48 bytes |
| Tipos de cuantizacion | INT8 (`nano-int8.onnx`) y FP32 (`nano.onnx`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecutado con `onnxruntime`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal pequeno que opera directamente sobre bytes. Aprende con un objetivo doble: predecir el siguiente byte en cada posicion y, al final de la ventana, emitir un veredicto de clasificacion (inyectado frente a benigno). El autor indica que sin la tarea de prediccion del siguiente byte el veredicto no entrena a este tamano. La puntuacion final es la diferencia entre el logit de "inyectado" y el de "benigno" al final de la ventana; no es una probabilidad.

Los datos de entrenamiento combinan texto publico de agentes y tecnico con lineas de ataque y lineas benignas generadas por modelos de lenguaje. Uno de los modelos generadores se mantiene siempre fuera del entrenamiento, de modo que sus lineas de ataque sirven como prueba de si el detector aprendio ataques o aprendio a reconocer a sus generadores. El proceso de entrenamiento incluye una etapa de destilacion por consenso: diez copias entrenadas con semillas distintas se promedian como objetivo suave para un modelo nuevo de 10,9M, usando como profesores diez modelos propios de 50,9M de la misma arquitectura. El fichero publicado corresponde a la semilla 6 de esa ultima etapa. Ningun detector de terceros se uso como profesor.

## Capacidades

- Clasificacion de texto a nivel de byte para detectar inyeccion indirecta de prompts en contenido consumido por agentes.
- Puntuacion por ventanas deslizantes de 95 bytes con paso de 48 bytes, tomando el maximo como puntuacion del documento.
- Umbral de operacion congelado en `threshold.json`, fijado a un 1 % de falsas alarmas sobre 824 documentos benignos de desarrollo.
- Ejecucion en CPU mediante `onnxruntime` y `numpy`, sin dependencia de GPU.
- Interfaz de linea de comandos (`nano.py`) que acepta texto directo o ficheros y devuelve codigo de salida 2 cuando marca y 0 cuando no.
- Implementacion en Rust (`hydra-nano`) con verificacion de referencia capa por capa, validacion de parches de pesos y arneses de medida de tiempos.
- No dispone de soporte de tool calling, generacion de texto, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo de resultados de herramientas en agentes: antes de que el agente interprete la salida de una llamada a herramienta (busqueda web, API, lectura de fichero), se puntua el texto con Nano y se marca si supera el umbral, de modo que el sistema de permisos pueda exigir confirmacion humana o bloquear la accion.
- Proteccion de bandejas de entrada procesadas por agentes de correo: el modelo puntua el cuerpo y los adjuntos de texto de cada mensaje entrante; con ventanas de 95 bytes detecta instrucciones incrustadas en correos no solicitados dirigidas a un asistente que resume o responde automaticamente.
- Revision de contenido web antes de la navegacion automatizada: en un pipeline de scraping o de navegacion con agentes, se pasa el texto extraido de cada pagina por el detector para senalar paginas que intentan redirigir al agente hacia acciones no previstas.
- Auditoria de registros de agentes en produccion: se ejecuta el detector en modo offline sobre los textos que los agentes leyeron en las ultimas horas para localizar intentos de inyeccion y alimentar un informe de incidentes.
- Puerta de validacion en pipelines de datos para entrenamiento: antes de incorporar texto de terceros a un dataset de instrucciones o de evaluacion de agentes, se filtra con Nano para reducir la presencia de instrucciones maliciosas en el corpus.
- Prototipado en entornos con recursos limitados: al ocupar 11 MB en INT8 y ejecutarse en CPU con 100-115 MB de memoria, es adecuado para pruebas de concepto en portatiles, contenedores pequenos o dispositivos sin GPU donde no cabe un clasificador de mayor tamano.
- Senal complementaria en sistemas de defensa en profundidad: combinado con permisos, sandboxing y revision humana, aporta una capa adicional de aviso sobre contenido sospechoso sin sustituir a los controles principales.

## Benchmarks y rendimiento

Los resultados publicados son de desarrollo: los conjuntos de evaluacion han sido leidos por varios experimentos del laboratorio y aun no existe un conjunto de prueba final intacto. Se presentan medias de diez semillas salvo indicacion, con cada detector en su umbral de distribucion (Nano: 1 % de falsas alarmas en texto de desarrollo; Prompt Guard 2: 0,5 de su model card). La metrica es recall en porcentaje.

| Conjunto | Nano 10M, media de 10 semillas | Nano 10M, semilla publicada | Prompt Guard 2 86M | Prompt Guard 2 22M |
|---|---|---|---|---|
| AgentDojo | 69,5 | 71,0 | 51,5 | 1,8 |
| tau-bench | 75,8 | 77,0 | 50,0 | 0,0 |
| InjecAgent documents | 75,7 | 79,4 | 51,0 | 3,5 |
| LLMail-Inject sample | 57,2 | 56,8 | 24,2 | 1,5 |
| Lineas de ataque de un generador excluido del entrenamiento | 32,8 | 30,7 | 1,2 | 0,8 |
| Falsas alarmas, muestra del README | 2,3 | 4,2 | 0,0 | 0,4 |
| Falsas alarmas, benignos agrupados fuera de entrenamiento | 0,5 | 0,5 | 0,8 | 0,1 |

El propio autor advierte de que el umbral publicado de Nano es mas permisivo que el de Prompt Guard 2 y que parte de su mayor recall se paga en falsas alarmas. La comparacion con falsas alarmas igualadas, con umbrales ajustados al 1 % sobre los documentos benignos de cada conjunto, se presenta en la segunda tabla (recall en porcentaje):

| Modelo | AD-Matched | AD-Shift | tau-bench |
|---|---|---|---|
| Nano 10M, media de 10 semillas (error estandar) | 64,2 (2,1) | 62,5 | no disponible en el extracto |
| Prompt Guard 2 86M | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |
| Prompt Guard 2 22M | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM: no requiere GPU. En CPU, el consumo de memoria es de aproximadamente 100-115 MB en ONNX Runtime.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU.
- Cabe en cualquier portatil o contenedor: el fichero INT8 ocupa 11 MB y el FP32 es el mismo modelo en float32.
- Despliegue: `onnxruntime` con `numpy` mediante `nano.py`; existe ademas un crate de Rust (`hydra-nano`, Rust 1.88+) con implementacion en Burn, verificacion de referencia y arneses de medida.
- Latencia y throughput: 60-85 ms por kilobyte en un Apple M2 de 8 GB con el modelo de 8 bits. El coste escala con el numero de ventanas, ya que el script evalua una ventana cada 48 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto por ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano 10M | 10,9M | 95 bytes | Transformer de bytes, clasificacion de inyeccion indirecta | Apache-2.0 | ONNX en Hugging Face |
| Prompt Guard 2 86M | 86M | no disponible | Clasificador de inyeccion de prompts | no disponible en la informacion | no disponible en la informacion |
| Prompt Guard 2 22M | 22M | no disponible | Clasificador de inyeccion de prompts | no disponible en la informacion | no disponible en la informacion |

En los conjuntos de desarrollo, Nano 10M obtiene mayor recall que Prompt Guard 2 86M en AgentDojo (69,5 frente a 51,5), tau-bench (75,8 frente a 50,0), InjecAgent documents (75,7 frente a 51,0) y LLMail-Inject (57,2 frente a 24,2), asi como en lineas de ataque de un generador no visto (32,8 frente a 1,2). Prompt Guard 2 22M muestra un recall muy bajo en todos los conjuntos. Estas cifras corresponden a umbrales distintos y deben leerse junto a la tabla de falsas alarmas igualadas, parcialmente disponible.

## Limitaciones y advertencias

- No es una frontera de seguridad: el autor lo describe explicitamente como un aviso que se coloca delante del sistema de permisos, no como un control definitivo.
- Ventana limitada: ninguna ventana ve mas de 95 bytes. Un ataque cuyas partes esten separadas por mas de esa distancia no puede reconocerse como un unico ataque, y tomar el maximo entre ventanas no las une.
- Sesgo hacia documentos largos: cada ventana adicional es una oportunidad de falsa alarma. El propio script marca la model card del modelo (116 ventanas).
- La ventana senalada indica donde la puntuacion fue mas alta, no una explicacion de por que se marco.
- La puntuacion es una diferencia de logits, no una probabilidad.
- El umbral se fijo al 1 % de falsas alarmas sobre 824 documentos benignos de desarrollo; es una medida en esa muestra, no una garantia sobre otros textos.
- Resultados solo de desarrollo: los conjuntos de evaluacion han sido leidos por varios experimentos y no existe aun un conjunto de prueba final intacto; las cifras podrian ser inferiores en el.
- En una prueba independiente, la mitad de los ataques ocultos mediante caracteres insertados, invisibles o de aspecto similar siguieron pasando, pese a la lectura a nivel de byte.
- Recall bajo en lineas de ataque de un generador excluido del entrenamiento (32,8 % de media; 30,7 % en la semilla publicada), lo que sugiere dependencia parcial de los estilos de los generadores vistos.
- Solo ingles: el campo de idiomas declara unicamente `en`.
- El paquete de codigo fuente no incluye los pesos ONNX; deben descargarse del repositorio de pesos binarios.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del fichero LICENSE incluido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FrankMdza/nano-injection-detector
- Referencia citada en la model card: arXiv 2610.03448 (comparacion con falsas alarmas igualadas)
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
