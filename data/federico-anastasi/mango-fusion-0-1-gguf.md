# federico-anastasi/Mango-Fusion-0.1-GGUF

## Resumen

Mango Fusion 0.1 (GGUF) es un modelo multimodal experimental derivado de inclusionAI/Ling-3.0-tiny, un modelo base de 7.893.392.832 parametros (7,9 B) con arquitectura Mixture-of-Experts y 1,3 B de parametros activos por token. Lo publica el desarrollador independiente Federico Anastasi bajo licencia MIT, y anade capacidad de vision al modelo de texto original mediante un encoder de imagen heredado de Ling-3.0-flash-VL y un nuevo puente de proyeccion entrenado sobre LLaVA-Pretrain, WebSight y pdfa-eng-wds.

El modelo esta disenado para funcionar dentro de Mango Code, un entorno de agente de programacion que utiliza un arnes propio llamado Mango Harness 2. Ademas del ajuste visual, se ha aplicado un entrenamiento supervisado ligero sobre ejecuciones exitosas del propio modelo en tareas de agente: seleccion de herramientas, permanencia en el directorio del proyecto, evitacion de repeticiones y respuesta en el idioma del usuario.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de extension multimodal y ajuste agentico sobre un modelo MoE compacto y de licencia permisiva, con pesos publicados en GGUF (Q4_K_M y bf16) para inferencia local. Es una version 0.1 experimental, pensada como punto de partida antes que como producto estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Ling-3.0-tiny, con encoder de vision y proyector multimodal |
| Parametros totales | 7.893.392.832 (7,9 B) |
| Parametros activos | 1,3 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) y bf16 (15,8 GB); el proyector de vision en f16 |
| Idiomas soportados | Ingles (en) e italiano (it) |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo, proyector de vision mmproj) |
| Pipeline | image-text-to-text |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Tamano del repositorio | 21,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Ling-3.0-tiny, un transformer MoE con 7,9 B de parametros totales y 1,3 B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Sobre esa base se ha incorporado el encoder de imagen de Ling-3.0-flash-VL (licencia MIT) junto con un nuevo puente o proyector entrenado sobre una parte de los conjuntos LLaVA-Pretrain, WebSight y pdfa-eng-wds, orientados respectivamente a alineacion imagen-texto general, capturas de codigo HTML/CSS y documentos PDF escaneados.

El segundo bloque de entrenamiento es un ajuste supervisado ligero (SFT) sobre ejecuciones exitosas del modelo en tareas de agente con Mango Harness 2. El objetivo declarado no es anadir conocimiento nuevo, sino ensenar un modo de trabajo: elegir la herramienta adecuada, mantenerse dentro de la carpeta del proyecto, no repetir acciones y responder en el idioma del usuario. No se documenta el uso de RLHF, DPO ni el numero de tokens de entrenamiento.

Una innovacion tecnica destacable es que la colocacion de los tokens de imagen en la secuencia no la realiza llama.cpp estandar: el autor mantiene un fork llamado mango-fusion que reproduce el esquema de posicionamiento usado durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles e italiano.
- Comprension de imagenes (image-text-to-text): lectura de texto en paginas y documentos, y en menor medida descripcion de fotografias.
- Uso de herramientas (tool calling) mediante el arnes Mango Harness 2, con seleccion de la herramienta adecuada segun la accion a realizar.
- Comportamiento agentico: apertura de archivos nombrados en el mensaje del usuario, permanencia en el directorio del proyecto y evitacion de acciones repetidas.
- Respuesta en el idioma del usuario.
- Integracion con el formato de plantilla jinja (`--jinja`) en llama-server.
- Capacidad de vision orientada a imagenes devueltas por herramientas (por ejemplo, capturas de pagina o documentos), no a imagenes adjuntas directamente por el usuario.

## Casos de uso

- Asistente de programacion dentro de Mango Code: el modelo se selecciona en la lista de modelos de la aplicacion, que descarga pesos y motor y ejecuta el arnes Mango Harness 2; es el escenario para el que fue entrenado explicitamente.
- Revision de capturas de interfaz web: al recibir una imagen devuelta por una herramienta, el modelo lee el texto de la pagina o documento y puede senalar discrepancias con el codigo, aunque con precision limitada.
- Extraccion de texto de documentos PDF escaneados: el proyector se entreno parcialmente con pdfa-eng-wds, por lo que puede transcribir o resumir contenido textual de paginas renderizadas como imagen.
- Automatizacion de tareas multi-paso en un repositorio: el ajuste sobre trayectorias de agente reduce la tendencia a salir del directorio del proyecto o a repetir llamadas a herramientas, lo que resulta util en bucles de edicion de codigo.
- Despliegue local en equipos de consumo: la variante Q4_K_M de un MoE de 7,9 B con 1,3 B activos permite ejecutar el modelo en GPU de gama alta de consumo o incluso en CPU mediante llama-server, sin depender de servicios en la nube.
- Prototipado de agentes multimodales en investigacion: al estar bajo licencia MIT y publicarse el codigo del fork de llama.cpp, sirve como base reproducible para estudiar la insercion de tokens visuales en modelos MoE.
- Atencion en ingles e italiano: el modelo responde en el idioma del usuario, lo que lo hace apto para herramientas internas de equipos bilingues en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con la cuantizacion Q4_K_M (4 bits) para el modelo, mas el proyector de vision en f16; aproximadamente 16 GB para la version bf16 (15,8 GB de pesos).
- GPU recomendadas: no disponibles de forma explicita. Por tamano, la variante Q4_K_M cabe en GPU de consumo con 8 GB o mas de VRAM; la variante bf16 requiere GPU de 24 GB o superior (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M, en tarjetas de 8 GB o mas.
- Opciones de despliegue: llama-server del fork mango-fusion (obligatorio para la parte de vision, ya que llama.cpp oficial no coloca los tokens de imagen como se entreno); Mango Code en Windows con descarga automatica de modelo y motor. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El uso de 1,3 B de parametros activos por token sugiere un coste por token bajo frente a modelos densos de 7,9 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mango Fusion 0.1 | 7,9 B totales / 1,3 B activos (MoE) | no disponible | Si (encoder de Ling-3.0-flash-VL) | MIT | GGUF en Hugging Face |
| inclusionAI/Ling-3.0-tiny | 7,9 B totales / 1,3 B activos (MoE) | no disponible | No (modelo base de texto) | MIT | Hugging Face |
| inclusionAI/Ling-3.0-flash-VL | no disponible | no disponible | Si | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Version 0.1 experimental: el autor advierte explicitamente de que deben esperarse errores.
- La vision solo esta entrenada para imagenes que devuelve una herramienta; una imagen adjunta directamente en el mensaje del usuario puede ignorarse. Mango Code nombra el archivo y el modelo lo abre.
- La vision es basica: lee mejor texto de paginas y documentos que describe fotografias, y puede contradecirse.
- El entrenamiento ensena un modo de trabajo, no conocimiento ni habilidades nuevas; no cabe esperar mejoras en razonamiento o conocimiento factual respecto al modelo base.
- Solo se ha probado con Mango Harness 2; no hay garantias con otros arneses de agente.
- La parte de vision requiere el fork mango-fusion de llama.cpp; con llama.cpp oficial el posicionamiento de tokens de imagen no coincide con el entrenamiento.
- Idiomas soportados limitados a ingles e italiano.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Licencia MIT permisiva, sin restricciones conocidas para uso comercial, heredada del modelo base y del encoder de imagen de inclusionAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/federico-anastasi/Mango-Fusion-0.1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Encoder de vision (Ling-3.0-flash-VL): https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Repositorio Mango Code: https://github.com/Federico-Anastasi/mango-code
- Fork de llama.cpp (mango-fusion): https://github.com/Federico-Anastasi/mango-fusion
- Dataset LLaVA-Pretrain: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
- Dataset WebSight: https://huggingface.co/datasets/HuggingFaceM4/WebSight
- Dataset pdfa-eng-wds: https://huggingface.co/datasets/pixparse/pdfa-eng-wds
