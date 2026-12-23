# Nazarro2/synodal-qwen3-litert

## Resumen

Synodal-Qwen3-LiteRT es un conjunto de dos modelos de generacion de texto derivados de Qwen3 (1.7B y 0.6B) y ajustados por Nazarro2 para responder preguntas sobre la Biblia en ruso (traduccion sinodal). Su proposito es funcionar sin conexion dentro de la aplicacion movil "Синодальная Библия", por lo que se distribuyen en formato LiteRT-LM cuantizado a 8 bits para ejecucion en dispositivo.

Los modelos no estan pensados para generar texto libre de forma autonoma: segun la model card, estan entrenados para responder a partir de versiculos que la propia aplicacion recupera y coloca en el prompt. Sin esos versiculos en la entrada, el autor advierte explicitamente de que las respuestas no son fiables. La variante de 1.7B (1,76 GB) se orienta a citas y referencias biblicas, mientras que la de 0.6B (622 MB) cubre consultas breves.

El interes practico del modelo es limitado fuera de su nicho: es un ejemplo de ajuste fino pequeno y cuantizado para un caso de uso muy concreto (RAG biblico en movil), con licencia Apache 2.0 y soporte unicamente del idioma ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3); detalles de capas y atencion no disponibles |
| Parametros totales | 1.7B (variante grande) y 0.6B (variante pequena) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (q8) en formato LiteRT-LM |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm) cuantizado a 8 bits |

## Arquitectura y entrenamiento

Ambos modelos parten de los checkpoints Qwen3-1.7B y Qwen3-0.6B del equipo Qwen, con arquitectura transformer de tipo decoder-only. El autor indica que se realizo ajuste fino (fine-tuning) sobre esos modelos base y posteriormente se comprimieron a 8 bits para generar los archivos LiteRT-LM destinados a inferencia en dispositivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion a 8 bits y el empaquetado en LiteRT-LM. La model card menciona el uso de etiquetas think, lo que indica que la generacion puede incluir razonamiento intermedio, aunque no se detalla su configuracion.

## Capacidades

- Generacion de texto en ruso orientada a contenido biblico.
- Respuesta a preguntas sobre la Biblia cuando los versiculos relevantes se incluyen en el prompt (patron RAG).
- Generacion de citas y referencias biblicas con precision aceptable segun el autor cuando el contexto proporcionado es correcto.
- Ejecucion completamente offline en dispositivos moviles mediante LiteRT-LM.
- Soporte de etiquetas think (razonamiento intermedio) heredado de Qwen3.
- Generacion de textos extensos y coherentes (predicas, resumenes): capacidad debil segun el propio autor, con riesgo de incoherencias o de copiar literalmente el texto de entrada.
- Tool calling, function calling, agentes, vision, audio y capacidades multilingues: no disponibles o no documentadas.

## Casos de uso

- Consulta biblica offline en aplicacion movil: la app recupera los versiculos pertinentes y el modelo redacta una respuesta con citas y referencias; es el escenario disenado y el unico validado por el autor.
- Busqueda asistida de referencias: dado un pasaje o pregunta, el modelo ayuda a localizar citas biblicas concretas cuando el contexto ya contiene los versiculos candidatos.
- Catequesis o estudio personal sin conexion: respuestas breves sobre pasajes en dispositivos con 8 GB de RAM, aceptando velocidades de 1,5 a 2 tokens por segundo.
- Integracion en pipelines RAG locales: el modelo actua como generador final tras un recuperador de versiculos, aprovechando su ajuste a ese formato de prompt.
- Prototipado de asistentes religiosos en espanol u otros idiomas: no recomendado directamente, ya que solo soporta ruso; requeriria nuevo ajuste fino.
- Evaluacion de LiteRT-LM en produccion movil: sirve como referencia tecnica de despliegue de Qwen3 cuantizado a 8 bits en Android/dispositivos con LiteRT.
- Generacion de resumenes o esquemas de pasajes: posible solo con contexto bien acotado y revision humana, dado el riesgo de texto incoherente documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada por el autor es la velocidad de inferencia en un telefono con 8 GB de memoria: aproximadamente 1,5 tokens por segundo para la variante de 1.7B y 2 tokens por segundo para la de 0.6B.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los archivos pesan 1,76 GB (1.7B q8) y 622 MB (0.6B q8); el consumo real dependera del runtime LiteRT-LM y del contexto, no disponible.
- GPU recomendadas: no aplica; el formato LiteRT-LM esta orientado a aceleracion en dispositivo movil (CPU/GPU/NPU del telefono), no a GPU de servidor.
- Cabe en GPU de consumo: si, en terminos de memoria, pero el formato .litertlm no es el habitual para vLLM o llama.cpp; la ejecucion esperada es via LiteRT-LM.
- Opciones de despliegue: LiteRT-LM (runtime previsto). vLLM, TGI, Ollama y llama.cpp no estan soportados de forma nativa para este formato.
- Latencia y throughput estimados: 1,5 tokens/s (1.7B) y 2 tokens/s (0.6B) en un telefono con 8 GB de RAM, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Synodal-Qwen3-1.7B (LiteRT) | 1.7B | No disponible | Ruso | Apache 2.0 | LiteRT-LM q8 | Ajuste biblico con RAG; 1,5 tok/s en movil |
| Synodal-Qwen3-0.6B (LiteRT) | 0.6B | No disponible | Ruso | Apache 2.0 | LiteRT-LM q8 | Variante ligera; 2 tok/s en movil |
| Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | Multilingue | Apache 2.0 | safetensors, GGUF | Modelo generalista sin ajuste biblico |
| Qwen3-0.6B (base) | 0.6B | No disponible en esta ficha | Multilingue | Apache 2.0 | safetensors, GGUF | Modelo generalista sin ajuste biblico |

No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- Fiabilidad dependiente del contexto: sin los versiculos recuperados en el prompt, el autor advierte de que las respuestas no son confiables.
- Generacion de texto largo debil: predicas y resumenes pueden contener incoherencias o limitarse a copiar el texto de entrada.
- Alucinacion: riesgo relevante en citas y referencias si el contexto no contiene los pasajes correctos; se recomienda verificacion contra el texto biblico.
- Idioma: solo ruso; no hay soporte documentado de espanol ni de otros idiomas.
- Contexto: longitud de contexto no documentada, lo que dificulta planificar integraciones con pasajes extensos.
- Formato: los pesos .litertlm no son directamente compatibles con los runtimes de servidor habituales (vLLM, llama.cpp, Ollama), lo que limita su uso fuera de movil.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3 y el ajuste deben mantenerse con la atribucion correspondiente.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.
- Uso responsable: la propia model card recuerda que la respuesta del modelo no sustituye al texto de la Biblia.

## Enlaces

- Hugging Face: https://huggingface.co/Nazarro2/synodal-qwen3-litert
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- LiteRT-LM (runtime): no se proporciona enlace en la informacion disponible.
