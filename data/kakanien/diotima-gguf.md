# kakanien/diotima-GGUF

## Resumen
Diotima-GGUF es la distribucion cuantizada en formato GGUF de Diotima (version 5, fechada el 1 de enero de 2027), un modelo de generacion de texto en aleman desarrollado por el usuario kakanien. Deriva del modelo base kakanien/diotima, a su vez construido sobre Qwen3-14B, y cuenta con 14.768.307.200 parametros. El repositorio proporciona dos ficheros: una cuantizacion Q4_K_M de 9,0 GB y una Q8_0 de 15,7 GB.

El modelo esta disenado para generar texto en aleman con una personalidad historica concreta: Diotima, un personaje de salon literario ambientado en "Kakanien" (la Austria-Hungria de Robert Musil) cuyo conocimiento declarado se detiene el 31 de diciembre de 1913. Esta orientado a conversacion multi-turno y a su uso en entornos locales mediante Ollama, LM Studio y llama.cpp. Su relevancia actual reside en que ofrece una alternativa GGUF lista para ejecutar en hardware de consumo, con licencia Apache 2.0 y soporte nativo de las herramientas de despliegue local mas extendidas.

No se dispone de informacion publica sobre volumenes de entrenamiento, datos de evaluacion ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 (14B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (ejemplo de lanzamiento con llama-server; metadatos no disponibles) |
| Tipos de cuantizacion | Q4_K_M (9,0 GB), Q8_0 (15,7 GB) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La fichas disponibles indican que el modelo deriva de Qwen3-14B, por lo que adopta una arquitectura transformer densa de aproximadamente 14.768 millones de parametros. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. Tampoco hay informacion sobre innovaciones tecnicas especificas.

El autor menciona que el modelo fue "entrenado para abandonar su rol en situaciones de emergencia" y describir los numeros de emergencia austriacos, aunque no se detallan los datos ni los procedimientos usados. La model card remite al repositorio del modelo base para consultar la evaluacion y los detalles completos.

## Capacidades
- Generacion de texto en aleman con una personalidad y registro historicos ("Salon der Parallelaktion in Kakanien").
- Conversacion multi-turno (pipeline_tag: text-generation, etiqueta conversational).
- Uso mediante plantillas de chat embebidas compatibles con Ollama, LM Studio y llama.cpp.
- El repositorio incluye ficheros `template`, `system` y `params` con la plantilla de chat, el prompt de sistema y los valores de muestreo.
- La plantilla de chat desactiva el modo de pensamiento y adjunta el prompt de sistema propio aunque ya haya uno.
- No hay informacion sobre soporte de tool calling, capacidades de agente, vision, audio u otras funciones avanzadas.

## Casos de uso
- Recreacion literaria y educativa: el modelo mantiene un personaje de salon historico con un corte temporal definido (1913); puede usarse para debates o simulaciones sobre la cultura austro-hungara previa a la Gran Guerra.
- Asistente conversacional en aleman sobre lengua, historia y literatura de comienzos del siglo XX, con interes por su registro estilistico.
- Entornos de desarrollo local con Ollama: despliegue inmediato mediante `ollama run hf.co/kakanien/diotima-GGUF:Q4_K_M` para prototipos, pruebas o demos sin infraestructura GPU dedicada.
- Integracion en aplicaciones de escritorio via LM Studio o llama.cpp, aprovechando las plantillas de chat incluidas.
- Investigacion sobre alineacion y seguridad de personajes: el autor describe un entrenamiento especifico para reconocer situaciones de emergencia y salir del rol, lo que puede servir de caso de estudio.
- Base para experimentación en cuantizacion: el repositorio ofrece dos niveles (Q4_K_M y Q8_0) para evaluar el equilibrio entre fidelidad y requisitos de memoria en hardware de consumo.
- Evaluacion de modelos con corte temporal estricto: util para estudiar comportamiento de modelos con conocimiento limitado a un periodo concreto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para Q4_K_M: aproximadamente 9 a 10 GB en inferencia (tamano del fichero 9,0 GB).
- VRAM estimada para Q8_0: aproximadamente 15,7 a 16 GB.
- El autor indica que Q4_K_M es adecuado para la mayoria de ordenadores con unos 12 GB de memoria grafica o 16 GB de memoria RAM.
- Cabe en GPU de consumo: RTX 3090 (24 GB), RTX 4090 (24 GB), y en tarjetas de 12 a 16 GB con Q4_K_M.
- Opciones de despliegue: Ollama, LM Studio, llama.cpp (incluye `llama-server`), y otros clientes GGUF.
- Ejemplo de lanzamiento en llama.cpp: `llama-server -m diotima-14b-Q4_K_M.gguf --jinja -c 4096`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kakanien/diotima-GGUF | 14,8B | no disponible (ejemplo con 4096) | Apache 2.0 | Hugging Face, formatos GGUF Q4_K_M y Q8_0 |
| Qwen3-14B | ~14B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| kakanien/diotima | 14,8B | no disponible | Apache 2.0 | Hugging Face (pesos sin cuantizar) |

No hay datos de rendimiento comparativo publicados; no se dispone de otros modelos especializados en alemán historico de caracteristicas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo declara un conocimiento limitado al 31 de diciembre de 1913 como parte de su personaje; cualquier pregunta sobre hechos posteriores queda fuera de su marco.
- El aviso de emergencia del autor es explicito: "no confiar nunca en ello". El modelo puede fallar al reconocer una situacion de emergencia; ante riesgo real, debe contactarse con los servicios de emergencia (112 o 144 en Austria).
- Riesgo de alucinacion no evaluado en la documentacion disponible.
- Solo dispone de soporte declarado para aleman; no hay garantias en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales (atribucion y aviso de cambios), aunque el modelo esta orientado a fines artisticos y educativos.
- Los datos sobre contexto real, cuantizacion alternativa y benchmarks estan ausentes; cualquier uso en produccion deberia validarse contra el repositorio base.
- El modelo se distribuye con nombre y personalidad especificos; las respuestas pueden variar segun la plantilla de chat utilizada.

## Enlaces
- Repositorio GGUF: https://huggingface.co/kakanien/diotima-GGUF
- Repositorio del modelo base: https://huggingface.co/kakanien/diotima
- Modelo Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
