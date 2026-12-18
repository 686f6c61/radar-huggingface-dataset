# debdut/koyal-ml-120m-gguf-q4

## Resumen

koyal-ml-120m-gguf-q4 es una version cuantizada a Q4 del modelo de reconocimiento automatico del habla (ASR) adalat-ai/koyal-ml-120m-1.0, publicada por el usuario debdut en Hugging Face. Se trata de un modelo especializado en transcripcion de audio en malayalam (escritura malayalam), con arquitectura Conformer hibrida TDT-CTC de 17 capas y aproximadamente 119,8 millones de parametros. El repositorio ocupa 0,1 GB y el archivo GGUF cuantizado pesa 97,0 MB.

El modelo resuelve la transcripcion offline de audio mono a 16 kHz en malayalam, preservando ortografia rica (puntuacion y numerales) y usando decodificacion greedy TDT. Su relevancia practica radica en que permite ejecutar un ASR de calidad para un idioma de bajos recursos en hardware modesto gracias a la cuantizacion Q4 y al formato GGUF compatible con runtimes tipo transcribe-cpp.

La ficha se basa unicamente en la informacion disponible en el repositorio; no se han publicado datos de licencia, benchmarks ni detalles de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrida TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | Q4 (GGUF) |
| Idiomas soportados | Malayalam (escritura malayalam) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura `parakeet` en GGUF) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer hibrida que combina capas de atencion y convolucion para modelar secuencias de audio. Concretamente, la model card indica 17 capas, dimension de modelo d_model=512, extraccion de 80 filtros mel, striding x4 y un rango de duraciones 0-4 en el decodificador TDT (Token-and-Duration Transducer). La cabeza CTC complementa al decodificador TDT, una combinacion habitual en ASR moderno para mejorar la alineacion y la robustez de la transcripcion.

El modelo opera sobre audio offline mono a 16 kHz y realiza decodificacion greedy TDT. La cuantizacion a Q4 reduce el peso en disco a 97,0 MB respecto al modelo original de 119,8 millones de parametros. No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Transcripcion automatica del habla (ASR) offline en malayalam.
- Soporte de ortografia rica: puntuacion y numerales en escritura malayalam.
- Decodificacion greedy TDT con duraciones 0-4.
- Entrada de audio mono a 16 kHz.
- Ejecucion en runtime GGUF compatible con arquitectura `parakeet` (por ejemplo, transcribe-cpp).
- No se ha documentado soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado de video en malayalam: el modelo transcribe audio mono a 16 kHz y preserva puntuacion y numerales, lo que facilita generar subtitulos legibles para contenido audiovisual en malayalam.
- Actas y notas de reuniones: al ser offline y ligero (97 MB en Q4), puede ejecutarse localmente para transcribir grabaciones de reuniones en malayalam sin enviar datos a la nube.
- Atencion al ciudadano en administraciones: integrado en un pipeline de transcripcion, permite convertir llamadas o audiencias en malayalam a texto para su posterior indexacion o revision.
- Archivado de contenido oral: digitalizacion de entrevistas, programas de radio o registros historicos en malayalam con un modelo pequeno desplegable en servidores modestos.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en malayalam.
- Investigacion linguistica: generacion de corpus escritos a partir de audio en malayalam para estudios de ortografia, numerales o variacion dialectal.
- Integracion en aplicaciones moviles o embebidas: el tamano reducido del GGUF Q4 permite desplegar ASR en dispositivos con recursos limitados usando runtimes ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 97,0 MB de pesos en Q4, el modelo cabe holgadamente en cualquier GPU consumer y puede ejecutarse incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: runtimes GGUF compatibles con la arquitectura `parakeet`, como transcribe-cpp; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas (no se conocen benchmarks, licencia ni detalles de modelos ASR comparables en malayalam dentro de la informacion disponible).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-ml-120m-gguf-q4 | 119,8 M | no aplica (ASR) | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas ASR en malayalam | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta malayalam (escritura malayalam); no se documentan otros idiomas.
- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo original adalat-ai/koyal-ml-120m-1.0 antes de usarlo en produccion.
- Al ser un modelo ASR de 120 M de parametros, su precision en audio ruidoso, acentos marcados o vocabulario tecnico puede ser limitada; no hay benchmarks que lo confirmen.
- Requiere audio mono a 16 kHz; entradas con otras caracteristicas deben remuestrearse y convertirse previamente.
- La cuantizacion Q4 puede introducir una ligera perdida de calidad frente al modelo original en punto flotante; no se han publicado metricas comparativas.
- No hay informacion sobre sesgos, datos de entrenamiento ni riesgos de alucinacion especificos; en ASR, el riesgo se traduce en transcripciones erroneas o inventadas en segmentos de silencio o ruido.
- El soporte de runtime depende de que la implementacion GGUF reconozca la arquitectura `parakeet`; no todos los motores GGUF la soportan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/koyal-ml-120m-gguf-q4
- Modelo original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
