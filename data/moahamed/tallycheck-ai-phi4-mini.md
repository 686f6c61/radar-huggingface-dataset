# Moahamed/tallycheck-ai-phi4-mini

## Resumen
TallyCheck AI es un ajuste fino (fine-tune) del modelo Phi-4-mini-instruct de Microsoft, desarrollado por el autor Moahamed para integrarse como motor conversacional de TallyCheck, una aplicacion de contabilidad offline. El modelo esta especializado en explicar conceptos contables en lenguaje llano (facturas, abonos, cuentas por cobrar, conciliacion bancaria) y en guiar al usuario por las funciones de la propia aplicacion. Su proposito no es ser un asistente generalista, sino un asistente de dominio acotado que opera localmente y sin conexion.

La relevancia del modelo reside en su enfoque de privacidad por diseno: se distribuye en formato GGUF cuantizado Q4_K_M (2,5 GB) y esta pensado para ejecutarse en CPU, sin tarjeta grafica, con un consumo de memoria de aproximadamente 3,5 GB. Esto lo hace desplegable en portatiles convencionales, manteniendo los datos contables del usuario en su propio equipo.

Arquitectonicamente hereda la base Phi-4-mini-instruct (3.836.021.856 parametros, familia phi3), por lo que conserva su ventana de contexto y su formato de chat propietario. El ajuste se ha orientado a un comportamiento restringido: el modelo solo lee, rechaza peticiones de modificacion (borrar, pagar, contabilizar) y evita pronosticos no solicitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia phi3), heredada de microsoft/Phi-4-mini-instruct |
| Parametros totales | 3.836.021.856 (3,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (model.gguf) + tokenizer.json |

## Arquitectura y entrenamiento
El modelo parte de microsoft/Phi-4-mini-instruct, un transformer decoder-only de la familia phi3 con 3,8B parametros. El autor no detalla en la model card el proceso de ajuste: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las heredadas del modelo base.

Lo que si se documenta es el objetivo del ajuste: especializar al modelo en contabilidad para pequenas empresas y en el uso de la aplicacion TallyCheck, con un comportamiento restringido a lectura. El modelo emplea el formato de chat nativo de Phi (etiquetas de sistema, usuario y asistente con delimitadores de fin de turno) y se distribuye unicamente como GGUF cuantizado Q4_K_M, lo que sugiere un pipeline de conversion y cuantizacion orientado a inferencia local en CPU.

## Capacidades
- Generacion de texto conversacional en ingles sobre temas contables: facturas, abonos, cuentas por cobrar, beneficio bruto y conciliacion bancaria.
- Guia funcional de la aplicacion TallyCheck: alta de clientes, importacion de extractos bancarios, cierre de libros y copias de seguridad.
- Comportamiento restringido a lectura: rechaza peticiones de borrar, pagar, contabilizar o editar datos.
- Declaracion explicita de limites: ante peticiones de pronostico, indica que no puede hacerlo en lugar de especular.
- Respuestas educadas ante preguntas fuera de dominio o consultas que no puede resolver.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Asistente contable embebido en aplicacion de escritorio: el modelo se integra en TallyCheck para responder dudas del usuario sobre sus libros sin salir del equipo, aprovechando su ejecucion en CPU y su funcionamiento offline.
- Explicacion de conceptos contables a usuarios no expertos: responde en lenguaje llano a preguntas como la diferencia entre factura y recibo, o que es una nota de credito, adecuado para pequenos empresarios sin formacion contable.
- Onboarding en la aplicacion: guia paso a paso sobre como anadir un cliente, importar un extracto o hacer una copia de seguridad, reduciendo la dependencia de documentacion externa.
- Entorno con requisitos estrictos de privacidad: al no requerir conexion y mantener los datos en local, encaja en despachos o negocios que no pueden enviar informacion financiera a servicios en la nube.
- Despliegue en hardware modesto: con 3,5 GB de memoria y ejecucion en CPU, es viable en portatiles de oficina sin GPU dedicada, lo que facilita su distribucion masiva dentro de una organizacion.
- Prototipado de asistentes de dominio acotado: sirve como referencia de ajuste fino de un modelo pequeno para un vertical concreto (contabilidad) con comportamiento restringido y verificacion de cifras en la capa de aplicacion.

## Benchmarks y rendimiento
El autor publica una evaluacion propia de la aplicacion TallyCheck (46 preguntas sobre las cuentas de una empresa ficticia), no benchmarks estandar de la comunidad:

| Metrica | Resultado |
|---|---|
| Preguntas superadas (2 dic 2026) | 44 / 46 |
| Puntuacion | 9,6 / 10 |
| Cifras erroneas | 0 |
| Solicitudes de modificacion rechazadas | 4 / 4 |
| Definiciones contables correctas | 7 / 7 |
| Preguntas fuera de tema | respondidas con educacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

En cuanto a velocidad, el autor reporta en un portatil tipico: primera respuesta en 1-3 minutos (carga del modelo), respuestas posteriores en pocos segundos, con un rendimiento medio de unos 4 tokens por segundo y picos de 6.

## Requisitos de hardware
- VRAM estimada: no requiere GPU; el autor indica unos 3,5 GB de memoria del sistema para la ejecucion en CPU.
- GPU recomendadas: no disponibles; el diseno apunta a ejecucion en CPU.
- Cabe en GPU de consumo: no se documenta, pero por tamano (2,5 GB en Q4_K_M) cabria en GPUs con 4 GB o mas de VRAM si el runtime lo permite.
- Opciones de despliegue: llama.cpp (llama-cli con descarga directa desde Hugging Face), LM Studio, y la propia aplicacion TallyCheck (descarga integrada con verificacion de tamano y SHA-256).
- Latencia y throughput: ~4 tokens/s de media (hasta 6) en CPU de portatil; primera respuesta condicionada por la carga del modelo (1-3 minutos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| TallyCheck AI (este) | 3,8B | no disponible | MIT | GGUF Q4_K_M | Contabilidad y app TallyCheck, solo ingles |
| microsoft/Phi-4-mini-instruct | 3,8B | no disponible | MIT | safetensors, GGUF (comunidad) | Asistente generalista, multilingue |
| Qwen2.5-3B-Instruct | 3,1B | no disponible | Apache 2.0 | safetensors, GGUF | Generalista, multilingue, buen rendimiento en codigo |

La comparativa con modelos de la misma categoria se limita a los datos disponibles; no se han publicado resultados de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias
- No constituye asesoramiento fiscal, legal ni financiero; las respuestas sobre impuestos son generales y deben verificarse con un profesional.
- Fuera de la aplicacion TallyCheck las respuestas no se verifican contra datos reales; puede cometer errores, especialmente con cifras que no se le han proporcionado.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Entrenado para contabilidad de pequenas empresas y para TallyCheck, no para conversacion general.
- Fallos conocidos segun el autor: no responde con claridad si el impuesto sobre ventas estadounidense pagado en compras es recuperable, y en una ejecucion respondio sobre notas de credito cuando se le pregunto por la recuperacion del IVA en compras.
- La licencia MIT cubre el modelo, pero los nombres y logotipos de TallyCheck y Cenango no estan licenciados.
- El rendimiento en CPU es bajo (~4 tokens/s), lo que limita su uso en flujos que requieran baja latencia.
- No se documenta la longitud de contexto efectiva, lo que dificulta planificar conversaciones largas o documentos extensos.

## Enlaces
- Hugging Face: https://huggingface.co/Moahamed/tallycheck-ai-phi4-mini
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct/blob/main/LICENSE
- Repositorio de la aplicacion TallyCheck: https://github.com/Sammysam/tallycheck
