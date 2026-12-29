# hashi-labs/eudae-notes

## Resumen
Eudae Notes 700M (v1) es un modelo de generacion de texto afinado por Hashi Labs a partir de LiquidAI/LFM2-700M, orientado a una tarea muy concreta: convertir la transcripcion de un pensamiento dictado por voz en una nota breve con titulo, varios puntos y lineas de tareas pendientes. Forma parte de Eudae, una aplicacion Android de captura de ideas por voz, y se distribuye ya cuantizado en GGUF de 4 bits (Q4_0) para ejecutarse con llama.cpp directamente en el procesador del telefono, sin enviar datos a servidores.

El modelo tiene 742.489.344 parametros en los pesos completos y el repositorio ocupa aproximadamente 0,4 GB, con un unico archivo `eudae-notes-700m-v1-Q4_0.gguf` de 446.324.480 bytes. Su interes practico reside en la combinacion de fecha reciente (publicado en diciembre de 2026), enfoque on-device y caso de uso acotado: no pretende ser un asistente general, sino un componente especializado de una aplicacion movil.

Conviene leerlo como un ejemplo de ajuste fino de un modelo pequeno sobre datos sinteticos y de licencia abierta para una tarea de extraccion estructurada, no como una alternativa generalista a los modelos de chat de escala similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; derivada de LiquidAI/LFM2-700M, modelo base de texto para generacion |
| Parametros totales | 742.489.344 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; el caso previsto maneja pensamientos de hasta unos 300 palabras |
| Tipos de cuantizacion | GGUF 4 bits Q4_0 (unica version publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF, compatible con llama.cpp |
| Modelo base | LiquidAI/LFM2-700M |
| Tamano del archivo | 446.324.480 bytes (Q4_0) |
| SHA-256 | 88b3a0105189a94cd85010b32f1c268fac5c38420705c1d1f1da2fc1f0fc77e4 |
| Contexto de uso | prompt propio de la aplicacion Eudae |

## Arquitectura y entrenamiento
Hashi Labs parte de LiquidAI/LFM2-700M y modifica sus pesos mediante ajuste fino con adaptadores LoRA entrenados en dos fases, posteriormente fusionados sobre los pesos base. La arquitectura concreta (atencion, capas o cualquier mecanismo recurrente o lineal del modelo base) no se detalla en la informacion disponible, mas alla de su origen en la familia LFM2 de Liquid AI y de su formato de inferencia en llama.cpp.

Los datos de entrenamiento combinan pensamientos de ejemplo inventados con pensamientos extraidos de fuentes publicas con licencia abierta: YODAS2 (subtitulos en ingles de videos publicados por sus autores bajo CC BY), MASSIVE en-US (Amazon, CC BY 4.0) y MS-LaTTE (Microsoft, MIT). Cada pensamiento se empareja con una nota de referencia escrita por un modelo de lenguaje mayor, lo que constituye un esquema de destilacion de tareas de resumen y extraccion. No se emplearon datos de usuarios de la aplicacion. No se documenta el numero de tokens de entrenamiento, la composicion porcentual del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto en ingles orientada a transformar una transcripcion hablada en una nota estructurada: titulo, puntos y tareas pendientes.
- Trabajo con pensamientos individuales de hasta aproximadamente 300 palabras en el formato de prompt propio de la aplicacion.
- Salida conversacional ligera segun la etiqueta de pipeline (`conversational` y `text-generation`), aunque no esta documentada como modelo de dialogo general.
- Ejecucion on-device en Android mediante llama.cpp, con procesamiento local y sin salida de datos del dispositivo.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo de razonamiento con etiquetas think: no disponible; no se mencionan en la informacion.

## Casos de uso
- Captura de ideas por voz en Android: el modelo recibe la transcripcion de un dictado de una sola idea (hasta unas 300 palabras) y devuelve una nota con titulo, puntos clave y tareas; encaja porque el prompt esta disenado para ese flujo y se ejecuta en CPU sin conexion.
- Notas de reunion personales en el movil: a partir de un resumen dictado de una reunion, el modelo genera una tarjeta estructurada con decisiones y acciones; su tamano de 4 bits permite tenerlo residente en terminales sin GPU dedicada.
- Privacidad en entornos sensibles: al ejecutarse integramente con llama.cpp en el telefono, es adecuado para usuarios que no quieren enviar sus pensamientos a un servicio en la nube.
- Prototipado de pipelines de extraccion de tareas: serviria como referencia para validar la conversion transcripcion-a-tareas en pruebas con datos sinteticos, dado que se entrenó con notas de referencia generadas por un modelo mayor.
- Benchmark de destilacion de tareas: puede usarse como caso de estudio de ajuste en dos fases con LoRA sobre un modelo de 700 millones de parametros y su impacto en la calidad de la salida estructurada.
- Integracion en aplicaciones con requisitos de peso reducido: el archivo GGUF de 446 MB cabe en el almacenamiento de la aplicacion y permite cargarlo bajo demanda en lugar de mantener un modelo permanente.
- Evaluacion de riesgos de alucinacion en resumenes cortos: con la advertencia documentada de que aproximadamente 10 de cada 100 puntos revisados cambian de significado, el modelo sirve como laboratorio para medir derivas semanticas en pasos de post-procesado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM o RAM para inferencia: no disponible de forma explicita. El archivo Q4_0 ocupa 446.324.480 bytes, por lo que un presupuesto de memoria en torno a 0,5-0,6 GB (archivo mas estados de contexto y runtime de llama.cpp) es el orden de magnitud esperado, sin dato oficial publicado.
- GPU recomendadas: no disponible; el caso de uso declarado es ejecucion en el procesador del telefono.
- Cabe en GPU de consumo: practicamente cualquier GPU consumer actual podria alojar el archivo de 446 MB, aunque no hay mediciones proporcionadas.
- Opciones de despliegue: llama.cpp (formato GGUF, cuantizacion Q4_0); no se indica soporte probado con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Uso previsto |
|---|---|---|---|---|---|
| hashi-labs/eudae-notes | 742.489.344 | no disponible (pensamientos de hasta ~300 palabras) | ingles | LFM Open License v1.0 | Notas a partir de dictado en app Android |
| LiquidAI/LFM2-700M | no disponible en la informacion | no disponible | no disponible | LFM Open License v1.0 | Modelo base generalista de texto |
| Otros modelos de 0,5-1B para resumen y extraccion estructurada | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otras alternativas del mismo tamano no puede construirse con los datos suministrados mas alla del propio modelo base, del que Eudae Notes hereda arquitectura y licencia.

## Limitaciones y advertencias
- Modelo de un unico proposito: la model card indica explicitamente que no es un modelo de chat general y que no se ha probado fuera de la aplicacion Eudae, por lo que su usabilidad fuera de su formato de prompt es dudosa.
- Solo ingles: la etiqueta de idioma indica unicamente "en"; no hay datos sobre comportamiento en castellano u otros idiomas.
- Riesgo de cambio de significado: en una revision propia de 65 sesiones de prueba, dos evaluadores independientes marcaron aproximadamente 10 de cada 100 puntos como alterados en su significado (quien hizo que, un detalle, un estado de animo o una tarea no solicitada). Por eso la aplicacion conserva el texto original junto a la nota.
- Alucinacion de tareas: el modelo puede inventar tareas pendientes que el usuario no dicto, un riesgo documentado en la model card.
- Licencia: LFM Open License v1.0, la misma del modelo base, con una limitacion explicita para el uso comercial por empresas grandes; debe leerse antes de cualquier despliegue comercial.
- Sin datos de rendimiento: no hay benchmarks publicados, ni mediciones de latencia o de consumo en dispositivo, ni informacion sobre sesgos heredados del modelo base.
- Contexto corto o no especificado: el caso previsto es un pensamiento por inferencia; los resultados con transcripciones mas largas o multi-turno no estan documentados.
- Descargas y likes: el repositorio figura con 0 descargas y 0 likes en el momento de la ficha, sin evidencia de adopcion externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hashi-labs/eudae-notes
- Modelo base: https://huggingface.co/LiquidAI/LFM2-700M
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/hashi-labs/eudae-notes/blob/main/LICENSE
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
