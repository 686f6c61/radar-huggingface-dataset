# federico-anastasi/Mango-Fusion-0.1-GGUF

## Resumen

Mango Fusion 0.1 es un modelo experimental multimodal (image-text-to-text) publicado por federico-anastasi, derivado del modelo base inclusionAI/Ling-3.0-tiny. Se distribuye en formato GGUF (cuantizacion Q4_K_M) junto con un proyector visual separado en f16, y esta disenado especificamente para funcionar dentro de Mango Code, la aplicacion del mismo autor, con su harness de agentes Mango Harness 2. El modelo parte de una arquitectura MoE de 7.893.392.832 parametros totales con aproximadamente 1.300 millones de parametros activos por token.

La propuesta del modelo no es ampliar capacidades cognitivas, sino ensenar un modo de trabajo agente: seleccion de herramientas, permanencia en el directorio del proyecto, evitacion de repeticiones y respuesta en el idioma del usuario. Para ello se anadio vision tomando el codificador de imagenes de Ling-3.0-flash-VL y entrenando un puente nuevo hacia Ling-3.0-tiny sobre subconjuntos de LLaVA-Pretrain, WebSight y pdfa-eng-wds.

Es relevante ahora como ejemplo temprano de modelo afinado para un harness concreto y empaquetado en GGUF para ejecucion local. El autor lo describe explicitamente como primera version con errores esperables, con vision basica y sin conocimiento nuevo, por lo que debe evaluarse como prototipo de investigacion mas que como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Ling-3.0-tiny, con codificador visual de Ling-3.0-flash-VL y puente entrenado |
| Parametros totales | 7.893.392.832 |
| Parametros activos | ~1.300 millones por token (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo); proyector visual en f16 |
| Idiomas soportados | en, it |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo y mmproj separados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer con mezcla de expertos (MoE) de Ling-3.0-tiny, con 7.893.392.832 parametros totales y alrededor de 1.300 millones activos por token. Sobre esa base se incorpora un codificador de imagenes procedente de Ling-3.0-flash-VL (licencia MIT) y un puente nuevo hacia Ling-3.0-tiny, entrenado sobre parte de los datasets LLaVA-Pretrain, WebSight y pdfa-eng-wds. El resultado es un pipeline image-text-to-text que requiere un fork propio de llama.cpp (mango-fusion) para colocar los tokens de imagen en la posicion exacta con la que fue entrenado; el llama.cpp oficial no lo hace.

El segundo eje de entrenamiento es un ajuste supervisado ligero sobre ejecuciones exitosas del propio modelo en tareas de agente con Mango Harness 2: seleccion de herramienta adecuada, no salir de la carpeta del proyecto, no repetir acciones y responder en el idioma del usuario. No se documentan en la informacion disponible volumenes de tokens, composicion exacta del dataset de instrucciones, ni uso de RLHF o DPO. Tampoco se detalla la innovacion de decodificacion ni parametros de atencion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles e italiano.
- Razonamiento y ejecucion de tareas de agente dentro de un harness (Mango Harness 2), con seleccion de herramientas.
- Comprension de imagenes devueltas por herramientas: lectura de texto en paginas y documentos, con rendimiento superior en OCR de documentos que en descripcion de fotografias.
- Soporte de tool calling / function calling heredado del diseno del harness.
- Capacidad de abrir archivos referenciados por nombre en lugar de procesar imagenes adjuntas directamente en el mensaje del usuario.
- Respuesta en el idioma del usuario (entrenado para ello), con soporte declarado de en e it.
- Capacidades multilingues limitadas a los dos idiomas indicados.
- No se documenta modo thinking explicito, audio ni otras modalidades.

## Casos de uso

- Agente de codigo local en escritorio: integrado en Mango Code sobre Windows, el modelo selecciona herramientas, inspecciona archivos y ejecuta pasos dentro del directorio del proyecto, aprovechando el ajuste especifico sobre Mango Harness 2.
- Extraccion de texto de documentos escaneados: al recibir una imagen de pagina o PDF renderizado desde una herramienta, el modelo transcribe y resume el contenido, su punto mas fuerte segun el autor.
- Automatizacion de tareas sobre capturas de pantalla devueltas por herramientas: lectura de interfaces o resultados renderizados para continuar un flujo agente.
- Prototipado de pipelines de agentes con vision en local: util para investigadores que quieran estudiar el efecto de un ajuste ligero sobre un harness concreto sin depender de APIs externas.
- Asistente de desarrollo en italiano o ingles: conversacion tecnica multi-turno con contexto de proyecto, adecuado para equipos que trabajen en esos idiomas.
- Evaluacion comparativa de tecnicas de puente vision-lenguaje: el par modelo + mmproj permite reproducir el experimento de injertar un codificador visual ajeno en un MoE pequeno.
- Base para experimentos de alineacion a harness: sirve como punto de partida para medir cuanto aporta el ajuste supervisado sobre trayectorias exitosas frente al modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,7 GB en total; el archivo Q4_K_M mas el proyector f16 encajan en torno a 5-6 GB de VRAM, aunque la cifra exacta no esta publicada.
- GPU recomendadas: no disponible de forma explicita; por tamano, una GPU consumer con 8 GB o mas deberia bastar para Q4_K_M.
- Cabe en GPU consumer: previsiblemente si (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070 y superiores), aunque no hay confirmacion oficial.
- Opciones de despliegue: llama-server del fork mango-fusion (requerido para la colocacion correcta de tokens de imagen); el llama.cpp oficial no es compatible segun el autor. Tambien a traves de la aplicacion Mango Code en Windows.
- Comando de referencia: `llama-server -m mango-fusion-0.1-Q4_K_M.gguf --mmproj mango-fusion-0.1-mmproj-f16.gguf --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mango Fusion 0.1 (GGUF) | 7,9B totales / ~1,3B activos | no disponible | Si (codificador de Ling-3.0-flash-VL) | MIT | GGUF en Hugging Face |
| inclusionAI/Ling-3.0-tiny (base) | 7,9B totales / ~1,3B activos | no disponible | No (texto) | MIT | Hugging Face |
| inclusionAI/Ling-3.0-flash-VL | no disponible | no disponible | Si | MIT | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Version experimental: el autor advierte explicitamente de que es una primera version y que deben esperarse errores.
- Vision basica: lee mejor texto de paginas y documentos que describe fotografias, y puede contradecirse.
- Las imagenes insertadas directamente en el mensaje del usuario pueden ignorarse; el modelo espera imagenes devueltas por herramientas y archivos referenciados por nombre.
- El entrenamiento ensena una forma de trabajar, no conocimiento ni habilidades nuevas.
- Solo probado con Mango Harness 2; su comportamiento con otros harnesses es desconocido.
- Idiomas limitados a ingles e italiano; no hay soporte declarado de castellano.
- Requiere un fork de llama.cpp (mango-fusion); no funciona con llama.cpp estandar para entrada visual.
- Riesgo de alucinacion no cuantificado y sesgos no documentados en la informacion disponible.
- Licencia MIT permite uso comercial, pero la falta de validacion y el caracter experimental desaconsejan su uso en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/federico-anastasi/Mango-Fusion-0.1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Codificador visual de origen: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Fork de llama.cpp: https://github.com/Federico-Anastasi/mango-fusion
- Aplicacion Mango Code: https://github.com/Federico-Anastasi/mango-code
- Dataset LLaVA-Pretrain: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
- Dataset WebSight: https://huggingface.co/datasets/HuggingFaceM4/WebSight
- Dataset pdfa-eng-wds: https://huggingface.co/datasets/pixparse/pdfa-eng-wds
