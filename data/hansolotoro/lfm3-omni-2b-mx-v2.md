# hansolotoro/lfm3-omni-2b-mx-v2

## Resumen

LFM3-Omni-2B-MX v2 es un ajuste fino mediante LoRA de LiquidAI/LFM3-Omni-2B, un modelo multimodal any-to-any de 2B parametros, orientado a atencion al cliente en espanol de Mexico con uso intensivo de herramientas (tool calling). Lo publica el usuario hansolotoro en Hugging Face y se distribuye en formato GGUF listo para llama.cpp, ademas de un proyector multimodal (mmproj) original de Liquid AI para audio e imagen.

El modelo resuelve un problema concreto: conversaciones de atencion al cliente en las que el asistente debe consultar datos antes de responder, pedir la informacion que falta y confirmar antes de ejecutar acciones como reservar, cambiar o cancelar. El ajuste se hizo sobre 481 conversaciones de ejemplo en espanol mexicano y 1.828 respuestas del agente, durante 2 epocas con LoRA de rango 16, y unicamente en texto: las capacidades de audio e imagen del modelo base se mantienen sin modificar.

Su relevancia actual es acotada pero practica: muestra como adaptar un modelo omni de 2B para un flujo agentico vertical (reservas y atencion al cliente) y desplegarlo en llama.cpp con baja huella de memoria. El autor publica un examen propio de 181 turnos, que no es un benchmark oficial, y las cuantizaciones Q4, Q6 y Q8 no se han medido por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM3-Omni-2B; el ajuste es LoRA sobre texto) |
| Parametros totales | 1.728.801.600 (~1,73B) segun metadatos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso arranca llama-server con -c 4096 |
| Tipos de cuantizacion | Q4_K_M (1,1 GB), Q6_K (1,4 GB), Q8_0 (1,8 GB), bf16 (3,5 GB) |
| Idiomas soportados | Espanol (`es`), especificamente espanol de Mexico |
| Licencia | LFM Open License v1.0 (`other`, license_name `lfm1.0`) |
| Formato de pesos | GGUF (libreria `gguf`), mas `mmproj` GGUF para audio e imagen |

Otros datos tecnicos: tamano del repositorio 8,1 GB; metadatos del Hub indican `full weights parameters` de 1.728.801.600; proyector multimodal `mmproj-LFM3-Omni-2B-Q4_K_M.gguf` de 0,3 GB (audio e imagen, original de Liquid AI); pipeline `any-to-any`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base LiquidAI/LFM3-Omni-2B, multimodal any-to-any (texto, audio e imagen) con 1,73B parametros. La model card no detalla la arquitectura interna (transformer, MoE o hibrida) ni la ventana de contexto nominal, por lo que esos datos se registran como no disponibles.

El ajuste se realizo con LoRA de rango 16 durante 2 epocas sobre 481 conversaciones de ejemplo en espanol de Mexico, equivaliendo a 1.828 respuestas del agente entrenadas. Solo se entreno con texto; las partes de audio e imagen no se modificaron. El objetivo del entrenamiento es un comportamiento agentico especifico: consultar antes de responder, solicitar los datos faltantes y confirmar antes de reservar, cambiar o cancelar. La model card recomienda dar de 4 a 7 herramientas por conversacion e incluir la fecha y hora actual en el mensaje de sistema, y el ejemplo de inferencia usa `--reasoning off` y temperatura 0.1. No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en espanol de Mexico en flujos de atencion al cliente.
- Tool calling / function calling con recomendacion de 4 a 7 herramientas por conversacion.
- Comportamiento agentico: consulta antes de responder, pide datos faltantes y confirma antes de ejecutar acciones.
- Capacidades multimodales (audio e imagen) heredadas del modelo base mediante el proyector `mmproj` de Liquid AI, aunque el ajuste no las modifico ni se evaluaron con voz.
- Soporte de inferencia con llama.cpp / llama-server (`--jinja`, `--reasoning off`, `--mmproj`).
- Capacidad de razonamiento desactivable mediante la opcion `--reasoning off` del servidor; la model card menciona etiquetas think del modelo base.

## Casos de uso

- Reservas y cambios de cita en negocios locales mexicanos: el modelo pregunta los datos faltantes (fecha, servicio, identificador) y solo confirma tras la explicitacion del usuario, gracias al ajuste especifico sobre confirmaciones.
- Atencion al cliente multicanal en chat de texto: se despliega con llama-server con 4 a 7 herramientas (consulta de estado, disponibilidad, cancelacion) y temperatura baja (0.1) para respuestas deterministicas.
- Automatizacion de cancelaciones con control de seguridad: el modelo esta entrenado para no ejecutar acciones sin confirmacion, lo que lo hace adecuado para flujos donde una cancelacion erronea es costosa, siempre que se anada validacion en el backend.
- Asistentes para PYMES con presupuesto de GPU modesta: con Q4_K_M (1,1 GB) y un proyector multimodal de 0,3 GB, cabe sobradamente en tarjetas consumer de gama media o incluso CPUs con llama.cpp.
- Recepcion multimedia con audio o imagen, una vez habilitado el `mmproj`: el modelo base admite entrada any-to-any, por lo que se puede transcribir o interpretar imagenes en el flujo, aunque el ajuste no cubre esa modalidad de forma especifica.
- Evaluacion interna de agentes en espanol: el propio autor incluye un examen de 181 turnos para medir el comportamiento de confirmacion y uso de herramientas, util como referencia de metodologia de evaluacion vertical.
- Procesamiento de conversaciones multi-turno cortas: con -c 4096 en el ejemplo de uso, sirve para dialogos de atencion al cliente con historial reciente y un conjunto acotado de herramientas, no para conversaciones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica un examen propio de 181 turnos, por texto y con el modelo sin cuantizar, con dos figuras (`result.png` y `sin_confirmar.png`), pero no incluye cifras numericas en la model card; las cuantizaciones Q4, Q6 y Q8 no se han medido por separado.

| Evaluacion | Condiciones | Resultado |
|---|---|---|
| Examen propio del autor | 181 turnos, texto, modelo sin cuantizar | Solo figuras, sin cifras en la model card |
| Benchmarks oficiales (MMLU, HumanEval, GSM8K) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 1,1 GB de pesos mas overhead de contexto; en la practica cabe en menos de 2 GB incluyendo KV cache para 4K tokens.
- VRAM estimada para Q8_0: aproximadamente 1,8 GB de pesos; bf16: 3,5 GB.
- Con proyector multimodal `mmproj-LFM3-Omni-2B-Q4_K_M.gguf`: anadir aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 y superiores sobran, y modelos de 8 GB como RTX 4060 Ti o RTX 4070 permiten bf16 con holgura. No requiere A100 ni H100.
- Despliegue: llama.cpp y llama-server (ejemplo oficial), con soporte de `--mmproj` y `--jinja`; tambien compatible con el resto de runtimes que consuman GGUF. Los tags incluyen `llama.cpp` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Al tener 1,73B parametros y cuantizacion Q4 de 1,1 GB, es viable en CPU con llama.cpp para desarrollo y pruebas, aunque sin datos de rendimiento medidos.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos en la informacion disponible para comparar rendimiento numerico. La comparativa se limita a caracteristicas observables de la familia y de alternativas del mismo tamano.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hansolotoro/lfm3-omni-2b-mx-v2 | ~1,73B | No disponible (ejemplo a 4096) | Si (audio e imagen, mmproj) | LFM Open License v1.0 | GGUF en HF |
| LiquidAI/LFM3-Omni-2B (base) | ~2B segun nombre y 1,73B en metadatos del ajuste | No disponible | Si | LFM Open License v1.0 | Modelo base de Liquid AI, tambien en GGUF segun el proyector |
| Alternativas de mismo tamano (p. ej. Qwen o Llama de 2-3B) | 2-3B | Tipicamente 4K-32K segun modelo | No disponible | No disponible | No evaluadas con datos en esta ficha |

Las alternativas de la ultima fila se citan solo como categoria de referencia; no se dispone de cifras verificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Puede equivocarse al calcular fechas; el autor recomienda incluir fecha y hora actual en el mensaje de sistema.
- Puede ofrecer algo que no le corresponde autorizar o ejecutar una accion sin confirmar: es imprescindible validar las acciones importantes en el sistema backend, no solo en el modelo.
- No se ha evaluado con voz ni con muchas herramientas a la vez; el uso recomendado es de 4 a 7 herramientas por conversacion.
- El ajuste solo cubre texto; las capacidades de audio e imagen son las del modelo base sin ajuste, por lo que su calidad en espanol de Mexico no esta verificada.
- El examen de 181 turnos es propio, no es un benchmark oficial, y los archivos cuantizados (Q4, Q6, Q8) no se han medido por separado.
- Licencia LFM Open License v1.0: no es una licencia permisiva como MIT o Apache; debe consultarse el archivo LICENSE antes de uso comercial, y el modelo base tiene ademas sus propios terminos.
- No se documenta la ventana de contexto nominal en la model card; el ejemplo usa 4096 tokens, lo que no garantiza que el modelo soporte contexto mayor sin perdida.
- Modelo con 0 descargas y 1 like en el momento de redactar la ficha: no existe validacion comunitaria independiente.
- Sesgos conocidos: no disponibles; al estar ajustado unicamente con datos de espanol de Mexico, se espera un comportamiento degradado en otras variedades del espanol o en otros idiomas, aunque no hay mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/hansolotoro/lfm3-omni-2b-mx-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia (archivo en el repo): LICENSE
- Figuras de resultados del autor: result.png, sin_confirmar.png (en el repositorio del modelo)
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
