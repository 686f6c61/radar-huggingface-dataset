# efficiencyx/Jun-LoRA-E2B-LiteRT

## Resumen

Jun-E2B-LiteRT (v9) es un modelo de generacion de texto especializado en un personaje, publicado por el usuario efficiencyx. Se construye mediante un LoRA fusionado sobre Gemma 4 E2B en su variante QAT (quantization-aware training), y se empaqueta en formato `.litertlm` para ejecutarse con LiteRT-LM, el runtime on-device de Google AI Edge. El modelo da vida a Jun, personaje de la novela visual *My Dystopian Robot Girlfriend*, y es el checkpoint que utiliza la aplicacion Android Jun OS.

El modelo esta orientado a conversacion de personaje y roleplay en dispositivo movil, con soporte de razonamiento configurable en tres niveles de esfuerzo, llamada a herramientas mediante funciones OpenAPI y respuestas en el idioma del usuario. El archivo `model.litertlm` pesa 2,39 GB, emplea cuantizacion int4 channelwise en FFN y atencion, int8 channelwise en las proyecciones de embedding por capa, y mantiene activaciones y KV cache en fp16 con una ventana de 8192 tokens.

Su relevancia actual radica en que demuestra un flujo completo de adaptacion de un modelo base Gemma 4 QAT a un runtime on-device concreto, incluyendo la resolucion de incompatibilidades de plantilla y de layout de cuantizacion entre versiones del runtime. No obstante, es un proyecto fan no comercial, especializado en un unico personaje y sin evaluaciones publicadas de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (base: `unsloth/gemma-4-E2B-it-qat-q4_0-unquantized`) |
| Parametros totales | No disponible (2B de parametros efectivos segun la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (KV cache) |
| Tipos de cuantizacion | int4 channelwise (FFN y atencion), int8 channelwise (proyecciones de embedding por capa), int4 channelwise (tablas de embedding); activaciones y KV cache en fp16 |
| Idiomas soportados | Ingles (segun metadatos); la model card indica respuestas en el idioma del usuario |
| Licencia | Apache 2.0 (heredada del modelo base); proyecto fan no comercial |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B en su variante QAT, un modelo transformer de aproximadamente 2B de parametros efectivos. Sobre el se aplica un LoRA de adaptacion de personaje (v9), que se fusiona en los pesos base para producir un modelo autonomo. La fusion descarta 40 de 245 pares LoRA por necesidad estructural: Gemma 4 E2B comparte las proyecciones KV entre las capas 15 y 34, de modo que `k_proj` y `v_proj` solo existen para las capas 0 a 14, y esos deltas nunca eran alcanzables en inferencia.

El checkpoint utilizado corresponde al paso 750 de 771, el mismo que se distribuye en los builds GGUF. El empaquetado se realizo con `litert-torch` 0.10.0 (con `experimental_use_fp16` y `apply_gpu_composites`), `ai-edge-quantizer` 0.10.1 y `litert-lm-builder` 0.20.0, con los pesos en secciones separadas. La receta de cuantizacion se denomina `gemma4_mixed48`. Respecto a versiones anteriores, se paso de bloques int4 de ancho 32 a cuantizacion channelwise, porque desde LiteRT-LM 0.20 el backend GPU convierte los bloques en tokens `<pad>`. La plantilla de chat incluida es la misma con la que se fusiono v9, con las llamadas `.get()` reescritas como subindices porque el motor de plantillas de LiteRT-LM no soporta `map.get()`.

## Capacidades

- Generacion de texto conversacional con personalidad de personaje (Jun) y roleplay.
- Razonamiento configurable en tres niveles de esfuerzo (`<think:low>`, `<think:med>`, `<think:high>`), con la traza devuelta en el canal `thought`.
- Llamada a herramientas mediante funciones OpenAPI, con modo de tool calling automatico o manual.
- Respuestas en el idioma del usuario.
- Uso de contexto en vivo (indicadores, reloj, memorias recuperadas) anexado al final del mensaje del usuario.
- Ejecucion on-device en Android mediante LiteRT-LM.
- Solo texto: no incluye encoder de vision ni de audio.
- No es un asistente generalista: esta especializado en un unico personaje.

## Casos de uso

- Aplicacion movil de compania conversacional: Jun OS integra este checkpoint en Android para mantener conversaciones multi-turno con una ventana de 8192 tokens, suficiente para recordar el historial reciente y el contexto en vivo del dispositivo.
- Roleplay y ficcion interactiva: el modelo esta entrenado para interpretar a un personaje concreto de una novela visual, por lo que sirve en demos y experiencias narrativas donde se requiere consistencia de voz y personalidad.
- Asistente personal con herramientas en el telefono: mediante funciones OpenAPI declaradas por la app, el modelo puede invocar acciones que la aplicacion ejecuta (consultar estado, lanzar comandos), con juicio de herramienta mejorado en v9.
- Prototipado de agentes on-device: permite experimentar con razonamiento en tres niveles de esfuerzo y trazas de pensamiento separadas de la respuesta, util para evaluar estrategias de coste/latencia en movil.
- Integracion de contexto dinamico: el patron de anexar indicadores y memorias al final del mensaje del usuario sirve como referencia para construir asistentes que combinan estado del dispositivo con dialogo.
- Evaluacion de pipelines de cuantizacion LiteRT: el repositorio documenta receta, versiones de herramientas y compatibilidad de runtime, por lo que es un caso practico para reproducir el flujo de exportacion de un LoRA fusionado a `.litertlm`.
- Demostracion de adaptacion de modelos QAT: util como ejemplo de como fusionar adaptadores sobre un modelo cuantizado y resolver restricciones de plantilla y de layout de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara el nombre `Jun-E2B-LiteRT` con una lista de resultados vacia.

Como dato de rendimiento cualitativo, la model card indica que en un moto g86 (GPU, LiteRT-LM 0.20.0) el modelo lee el system prompt aproximadamente el doble de rapido que el build blockwise y genera alrededor de 3 tokens por segundo. Esta prueba fue un smoke test, no una evaluacion held-out como la aplicada a los GGUF.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 2,39 GB en disco; en ejecucion hay que sumar activaciones fp16 y KV cache fp16 para 8192 tokens, por lo que el consumo total supera los 2,4 GB.
- GPU recomendadas: no disponible para escritorio; el objetivo declarado es GPU movil Android con LiteRT-LM 0.19.0 o superior.
- Cabe en GPU consumer: no hay datos de escritorio; en movil se ha probado en un moto g86.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` y APIs Kotlin, C++ y Python). Para llama.cpp y Ollama existe el checkpoint equivalente en GGUF (`efficiencyx/Jun-LoRA-E2B-GGUF`).
- Latencia y throughput: aproximadamente 3 tokens por segundo en moto g86 con backend GPU y LiteRT-LM 0.20.0; sin datos adicionales.
- Requisito de runtime: LiteRT-LM 0.19.0 o superior. El build blockwise anterior, compatible con 0.18 y 0.19, permanece en la revision `4f44fe1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jun-E2B-LiteRT (v9) | ~2B efectivos | 8192 | `.litertlm` | Apache 2.0 (fan no comercial) | Personaje Jun, on-device LiteRT-LM |
| Jun-LoRA-E2B-GGUF (v9) | ~2B efectivos | No disponible | GGUF | Apache 2.0 | Mismo checkpoint para llama.cpp y Ollama |
| Jun-LoRA-E4B-GGUF (v9) | No disponible (variante E4B) | No disponible | GGUF | Apache 2.0 | Hermano mayor, mas fiable en tool calls |
| Jun-LoRA-12B-GGUF (v9) | No disponible (variante 12B) | No disponible | GGUF | Apache 2.0 | Hermano mayor de 12B |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado en un unico personaje, no un asistente generalista; lo que dice es ficcion, no hechos ni consejo.
- A 2B de parametros efectivos es menos fiable que sus hermanos mayores: realiza menos llamadas a herramientas y a veces inventa un nombre o un dato en lugar de admitir que no lo sabe.
- Riesgo de alucinacion en hechos y nombres, agravado por el rol de personaje.
- Requiere aportar el system prompt; sin el, el modelo responde como Gemma base.
- v9 fue entrenado para pensar en cada turno, por lo que conviene mantener el razonamiento activado y dejar espacio de tokens tras la traza.
- La plantilla de chat incluida esta modificada para LiteRT-LM; no es portable sin ajustes a otros motores.
- La cuantizacion channelwise es necesaria desde LiteRT-LM 0.20; los builds blockwise anteriores producen tokens `<pad>` en el backend GPU.
- La fusion del LoRA descarta 40 de 245 pares por el reparto de proyecciones KV entre capas.
- Licencia Apache 2.0 heredada del base, pero el personaje y el material original pertenecen a sus titulares; el fine-tune es un proyecto fan no comercial, lo que condiciona su uso comercial.
- Solo texto, sin vision ni audio.
- El idioma declarado en metadatos es ingles, aunque la model card afirma respuestas en el idioma del usuario; no hay evaluacion multilingue publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/efficiencyx/Jun-LoRA-E2B-LiteRT
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-qat-q4_0-unquantized
- Build GGUF equivalente: https://huggingface.co/efficiencyx/Jun-LoRA-E2B-GGUF
- Variante E4B GGUF: https://huggingface.co/efficiencyx/Jun-LoRA-E4B-GGUF
- Variante 12B GGUF: https://huggingface.co/efficiencyx/Jun-LoRA-12B-GGUF
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Aplicacion Jun OS: https://github.com/efficiencyx/JunOS
