# Humsy/redress

## Resumen

Redress es un modelo de lenguaje de 135 millones de parametros desarrollado por Humsy mediante ajuste fino de SmolLM2-135M-Instruct de Hugging Face. Su proposito es muy concreto: operar como agente de atencion al cliente para una tienda de ropa ficticia llamada Redress, decidiendo cuando responder al cliente, cuando esperar y cuando invocar una de las herramientas (herramientas de consulta de cuenta, pedidos, devoluciones, etc.) que pone a disposicion la tienda, indicando ademas los argumentos exactos de cada llamada.

El modelo es relevante porque demuestra que un modelo de apenas 135 millones de parametros, entrenado sobre 8.021 conversaciones sinteticas del Action-Based Conversations Dataset (ABCD) de ASAPP Research, puede superar en seleccion de herramienta y argumentos a Qwen3-8B con instrucciones largas en el dominio especifico de atencion al cliente (76% frente a 73% de precision en herramienta y detalles correctos). Su tamano permite ejecutarlo en navegador o en un movil, lo que lo hace interesante para despliegues en el borde con recursos muy limitados.

Esta publicado bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y soporta el formato ChatML con una convencion propia para las llamadas a herramientas (lineas que empiezan por `>`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible); otros formatos no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Redress parte de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros de Hugging Face, y se ajusta finamente sobre 8.021 conversaciones del Action-Based Conversations Dataset (ABCD) de ASAPP Research, publicado bajo licencia MIT. Cada conversacion fue generada por dos personas que interpretaron los papeles de cliente y personal de la tienda, por lo que el corpus es sintetico y no proviene de conversaciones reales.

El entrenamiento se realizo ajustando todos los pesos en diez ordenadores sin GPU, cada uno con una decima parte de las conversaciones, y promediando las copias del modelo tras cada una de las cuatro rondas (una variante de entrenamiento federado con agregacion por promedio). El formato de entrada y salida es ChatML con etiquetas `im_start` e `im_end`; las llamadas a herramientas se emiten como lineas que comienzan por `>`, seguidas del nombre de la herramienta y sus argumentos (por ejemplo, `> pull-up-account: aaliyah okafor`). La model card incluye indicaciones de decodificacion especifica: evaluar la probabilidad de `im_end` para detectar el fin del turno (a partir del 50% cede el turno al cliente) y, en caso contrario, comparar la probabilidad de `>` frente a la suma de los demas tokens, generando las lineas de herramienta de forma determinista.

## Capacidades

- Generacion de texto conversacional en ingles para atencion al cliente.
- Decision de accion en cada turno: responder al cliente, esperar o invocar una herramienta.
- Llamada a herramientas (tool calling) con argumentos estructurados segun el esquema de la tienda (consulta de cuenta, pedidos, etc.).
- Gestion de conversaciones multiturno en formato ChatML.
- Generacion de marcadores de posicion (`{code}`, `{password}`, `{username}`) que el sistema anfitrion debe sustituir por valores reales.
- Specializacion en un dominio cerrado: la tienda de ropa Redress.
- No dispone de capacidades de vision, audio ni razonamiento general fuera del dominio.

## Casos de uso

- Asistente de atencion al cliente en una tienda de ropa: el modelo gestiona la conversacion multiturno, decide cuando pedir datos al cliente y cuando consultar el sistema mediante herramientas, con una precision del 86% en seleccion de herramienta en el conjunto de evaluacion.
- Despliegue en navegador o movil: con 135 millones de parametros y pesos GGUF, puede ejecutarse en un telefono o en el navegador, tal como demuestra la demo publica de Humsy, para soporte sin conexion a servidores potentes.
- Enrutamiento de tickets con verificacion programatica: un backend puede usar las lineas `>` emitidas por el modelo para disparar llamadas a APIs internas, validando siempre los argumentos antes de ejecutar acciones.
- Prototipado rapido de agentes conversacionales: la convencion de tool calling en texto plano (sin JSON) y el modelo diminuto permiten iterar en entornos sin GPU sobre el diseno de flujos de soporte.
- Clasificacion de intencion y seguimiento de estado de conversacion: el modelo combina la prediccion de fin de turno y la seleccion de accion, lo que permite construir maquinas de estado para flujos de devoluciones, cambios o consultas de pedidos.
- Investigacion sobre entrenamiento distribuido en CPU: el metodo de agregacion por rondas empleado por Humsy sirve como referencia reproducible para ajuste fino de modelos pequenos sin aceleradores.

## Benchmarks y rendimiento

Evaluacion sobre 1.001 conversaciones no vistas durante el entrenamiento (intervalos de confianza del 95% entre parentesis). Los modelos con instrucciones largas se evaluaron sobre 200 conversaciones por su lentitud en CPU.

| Metrica | Base sin ajustar con instrucciones largas | Clasificador y reglas | Qwen3-8B con instrucciones largas | Redress |
|---|---|---|---|---|
| Herramienta correcta con detalles correctos | 28% (24%-31%) | 47% (45%-50%) | 73% (69%-78%) | 76% (74%-78%) |
| Herramienta correcta | 46% (42%-50%) | 87% (85%-88%) | 81% (77%-85%) | 86% (84%-88%) |
| Decide bien entre hablar, esperar o usar herramienta | 60% (58%-62%) | 77% (76%-78%) | 63% (61%-65%) | 77% (77%-78%) |
| Encuentra la respuesta correcta entre 20 | 10% (6%-14%) | no disponible | no disponible | 32% (28%-36%) |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,54 GB solo para pesos; en fp16/bf16 alrededor de 0,27 GB; en cuantizacion GGUF de 4 bits, menos de 0,1 GB.
- Cabe en cualquier GPU de consumo, incluidas GTX 1660, RTX 3060, RTX 4090, y tambien en CPU, moviles y navegador.
- El autor entrenó el modelo en diez ordenadores sin GPU, lo que confirma que el ajuste fino es viable en CPU.
- Opciones de despliegue: transformers con text-generation-inference (el repo esta marcado como compatible con TGI y con endpoints), llama.cpp u Ollama mediante los pesos GGUF incluidos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- La model card recomienda decodificacion determinista para las lineas de herramienta y evaluar probabilidades de tokens concretos (`im_end`, `>`) para controlar el fin de turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Herramienta correcta con detalles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Redress | 135 M | no disponible | 76% (74%-78%) | Apache 2.0 | Hugging Face, GGUF |
| SmolLM2-135M-Instruct (sin ajustar, con instrucciones largas) | 135 M | no disponible | 28% (24%-31%) | Apache 2.0 | Hugging Face |
| Qwen3-8B (con instrucciones largas) | 8 B | no disponible | 73% (69%-78%) | no disponible en la informacion | no disponible en la informacion |
| Clasificador y reglas artesanales | no aplica | no aplica | 47% (45%-50%) | no aplica | no aplica |

## Limitaciones y advertencias

- Aproximadamente una de cada cuatro llamadas a herramienta en la evaluacion es incorrecta; el sistema anfitrion debe validar cada llamada y nunca permitir que el modelo ejecute acciones monetarias por si solo.
- El modelo espera que el cliente responda a su pregunta; si el cliente cambia de tema, puede registrar datos erroneos.
- Puede inventar detalles y comete errores tipograficos en identificadores largos.
- Entrenado con conversaciones simuladas por personas remuneradas; los clientes reales escriben de forma distinta, por lo que el rendimiento en produccion puede degradarse.
- Solo habla ingles y no tiene conocimiento fuera del dominio de la tienda Redress.
- Los campos sensibles (`{code}`, `{password}`, `{username}`) son marcadores que el programa debe rellenar; no contienen informacion real.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el dataset base ABCD es MIT y los datos son sinteticos, no conversaciones reales de clientes.
- Longitud de contexto no documentada: conviene limitar las conversaciones en produccion a turnos cortos.

## Enlaces

- Hugging Face: https://huggingface.co/Humsy/redress
- Demo: https://talk-to-redress.vercel.app
- Codigo, entrenamiento y pruebas: https://github.com/Aisha-Aliyu/redress
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
