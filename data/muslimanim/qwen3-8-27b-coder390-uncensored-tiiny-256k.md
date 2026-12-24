# muslimanim/Qwen3.8-27B-Coder390-Uncensored-Tiiny-256K

## Resumen

Qwen3.8-27B-Coder390-Uncensored-Tiiny-256K es un paquete de pesos y runtime empaquetado por el usuario muslimanim a partir de un fine-tune de terceros (`nerkyor/Qwen3.8-27B-Coder390-EfficientThink-...`, derivado a su vez de la familia Qwen3.8/Qwen3.5). Se trata de un modelo de lenguaje denso de 27.000 millones de parametros con capacidad vision-lenguaje (pipeline `image-text-to-text`), con una ventana de contexto declarada de 262.144 tokens y un ajuste orientado a programacion, razonamiento eficiente («EfficientThink», con control anti-bucles) y sin censura.

Su particularidad no es el modelo en si, sino el formato de distribucion: es un paquete autocontenido para Tiiny Pocket, un ordenador personal con NPU XH2 de 48 GB y sistema TiinyOS, con cuantizacion 4-bit SSFP del LLM (14,07 GiB), ViT a 8 bits (578 MB) y embeddings (2,37 GiB), todo dentro de un repositorio de 19,2 GB. El autor publica cifras verificadas en el dispositivo: 5,77 tokens/s en generacion de codigo con razonamiento conciso, soporte de `tool_call` multi-turno y vision ViT de 8 bits en unos 5 segundos, con un 52 % de uso de NPU.

Es relevante ahora porque demuestra un patron de despliegue local de un VLM de 27B con contexto de 256K sobre hardware de bajo consumo con API compatible con OpenAI, aunque el repo tiene un alcance muy especifico (NPU XH2) y un historial de uso minimo (35 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 16 capas de atencion completa y 48 capas de atencion lineal (atencion lineal hibrida), mas codificador viT para vision |
| Parametros totales | 27B (modelo denso) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), con cache KV HMFP8 |
| Tipos de cuantizacion | 4-bit SSFP para el LLM (14,07 GiB); ViT dinamico de 8 bits (578 MB); embeddings en float (2,37 GiB). El modelo base se compila desde BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos compilados Craft (`.hmm`) para TiinyOS; runtime ARM64 empaquetado en `image.tar.zst` (413 MiB, `tiiny-craft-runtime:v6`). No se publican safetensors utilizables fuera de TiinyOS |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer hibrida con dos tipos de capa de atencion: 16 capas de atencion completa y 48 de atencion lineal, combinacion que permite sostener una ventana de 262.144 tokens con una cache KV en formato HMFP8. Incluye un codificador de vision ViT (cuantizado a 8 bits dinámicos) para entrada image-text-to-text, y un modulo de embedding de 2,37 GiB. El modelo base del que parte el paquete es `nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2`, un fine-tune de 27B de la familia Qwen.

Segun la model card, el ajuste aplicado encadena tres etapas: SFT, SimPO y RLOO, junto con un tratamiento «Heretic» para eliminar rechazos y un ajuste «EfficientThink» de razonamiento conciso destinado a evitar bucles repetitivos. Ademas, la etiqueta del modelo base sugiere decodificacion especulativa con MTP (multi-token prediction) y DFlash2. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset ni idiomas cubiertos.

## Capacidades

- Generacion de texto y razonamiento con modo «thinking» de longitud controlada mediante etiquetas think, disenado para producir cadenas de razonamiento concisas y sin bucles.
- Generacion de codigo, con especial enfasis en programacion (el modelo se denomina «Coder390»).
- Vision-lenguaje (image-text-to-text): entrada de imagenes procesada por un ViT de 8 bits con salida de texto.
- Llamada a herramientas con formato XML de Qwen (`tool_call`), con streaming y soporte multi-turno; verificado con la herramienta `write_file`.
- Uso como agente: el runtime empaquetado soporta chat multi-turno y llamadas encadenadas a herramientas, adecuado para flujos multi-paso.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Ausencia de filtros de rechazo («uncensored»), de modo que el modelo responde sin las negativas tipicas de alineamiento.
- API compatible con OpenAI y panel de control integrados en TiinyOS.

## Casos de uso

- Asistente de programacion local en Tiiny Pocket: con 256K de contexto puede cargar un repositorio mediano completo y responder preguntas o generar parches sin salir del dispositivo, operando a 5,77 tokens/s.
- Agente de edicion de archivos: la combinacion de `tool_call` XML multi-turno y la herramienta `write_file` verificada permite agentes que leen codigo, proponen cambios y los escriben en disco de forma guiada.
- Analisis de capturas y documentacion tecnica: el ViT integrado permite adjuntar diagramas, errores de compilacion en pantalla o esquemas de arquitectura y pedir explicaciones o codigo asociado.
- Revision de codigo sobre repositorios extensos: los 262.144 tokens permiten incluir varios archivos junto con su historial de cambios y mantener coherencia entre modulos.
- Despliegue privado conforme a RGPD: al ejecutarse integramente en la NPU local sin llamadas externas, resulta adecuado para prototipos con datos sensibles que no pueden salir de la organizacion.
- Investigacion sobre alineamiento y modelos sin censura: util para estudiar el efecto de retirar rechazos en un modelo de 27B y medir tasas de cumplimiento frente a un modelo base alineado.
- Bot de soporte tecnico con memoria larga: el contexto de 256K permite mantener conversaciones multi-turno extensas con documentacion adjunta, dentro de los limites de latencia de la NPU (5,77 tokens/s en generacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La modelo card solo incluye metricas de ejecucion en dispositivo:

| Metrica (Tiiny Pocket 48G XH2 NPU) | Valor |
|---|---|
| Velocidad de generacion (codigo + razonamiento conciso) | 5,77 tokens/s |
| Bucles detectados en la prueba | 0 |
| Latencia de vision ViT 8-bit | ~5 s |
| Uso de NPU | 52 % |
| Uso de memoria del LLM cuantizado | 14,07 GiB (4-bit SSFP) |

## Requisitos de hardware

- El paquete esta compilado exclusivamente para Tiiny Pocket con NPU XH2 de 48 GB y TiinyOS; no se ofrecen pesos en safetensors o GGUF para GPU convencionales.
- Memoria ocupada por los pesos: 14,07 GiB para el LLM en 4-bit SSFP, 578 MB para el ViT 8-bit y 2,37 GiB de embeddings, mas la cache KV HMFP8 para hasta 262.144 tokens.
- Uso de NPU medido: 52 % sobre 48 GB, es decir, el modelo no satura la unidad pero requiere del entorno TiinyOS.
- No hay informacion sobre despliegue en GPU consumer (RTX 4090, etc.) ni sobre integracion con vLLM, llama.cpp, Ollama o TGI: el runtime es `tiiny-craft-runtime:v6` ARM64.
- Latencia de referencia en la NPU: 5,77 tokens/s en generacion de codigo y aproximadamente 5 s para el paso de vision.
- Despliegue mediante API compatible con OpenAI expuesta por TiinyOS, con importacion local por SSH y `curl` (endpoints `/api/v1/models/import/local/inspect` e `/api/v1/models/import/local`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Coder390-Uncensored-Tiiny-256K | 27B denso | 262.144 | Apache 2.0 | Solo TiinyOS (pesos `.hmm` compilados) | Cuantizacion 4-bit SSFP, 5,77 tok/s en NPU XH2 |
| Modelo base nerkyor/Qwen3.8-27B-Coder390-EfficientThink-... | 27B denso | No disponible | No disponible | Hugging Face (formato BF16) | Version sin compilar; destino distinto al de TiinyOS |
| Familia Qwen3 / Qwen3.5 (modelos densos de ~27-32B) | ~27-32B | 32K-128K tipicamente, no disponible para esta ficha | Apache 2.0 | Hugging Face, GGUF, vLLM | Referencia generica; no se han publicado comparativas frente a esta variante |
| Alternativas de VLM locales de tamano 27-32B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados para comparar |

La unica comparacion directa disponible es con el modelo base, del que este paquete es una compilacion cuantizada y empaquetada.

## Limitaciones y advertencias

- Alcance de hardware: los pesos estan compilados para TiinyOS y la NPU XH2; no se puede ejecutar en GPU estandar sin recompilar o sin un modelo base en BF16.
- «Uncensored»: la eliminacion de filtros de rechazo implica mayor probabilidad de generar contenido danino, ilegal o inseguro; requiere moderacion propia en cualquier despliegue con usuarios.
- Riesgo de alucinacion: no hay benchmarks publicados que midan precision factual, y el ajuste «EfficientThink» prioriza respuestas concisas sobre verificacion.
- Licencia: el paquete se declara Apache 2.0, pero el autor no publica terminos del modelo base ni del ajuste intermedio; conviene revisar la cadena de licencias antes de uso comercial.
- Idiomas y datos de entrenamiento: no disponibles, por lo que no hay garantia de cobertura multilingue ni de calidad fuera de los dominios de programacion usados en el ajuste.
- Rendimiento bajo: 5,77 tokens/s limita el uso interactivo a tareas breves o batch.
- Historial minimo: 35 descargas y 0 likes en el momento de la consulta; sin validacion independiente de que la cuantizacion 4-bit SSFP preserve la calidad del modelo BF16.
- El identificador del modelo en el panel de TiinyOS (`Qwen3.8-27B-Coder390-Uncensored-256K`) difiere del ID del repositorio; hay que prestar atencion durante la importacion.
- Los nombres de modelos propietarios presentes en el nombre del fine-tune base (Opus5.5, GPT6Astra, Grok4.7, DSV4Pro) no corresponden a pesos reales de esos sistemas; son etiquetas del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/muslimanim/Qwen3.8-27B-Coder390-Uncensored-Tiiny-256K
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Tiiny Pocket (producto): https://tiiny.ai
- Documentacion para desarrolladores: https://dev.tiiny.ai
