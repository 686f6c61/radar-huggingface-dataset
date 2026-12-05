# litert-community/Zamba2-2.7B-instruct

## Resumen

Zamba2-2.7B-instruct es un modelo de lenguaje de 2.700 millones de parametros desarrollado originalmente por Zyphra, basado en una arquitectura hibrida que combina un backbone Mamba2 de exploracion selectiva con bloques transformer de atencion compartida. Esta ficha concreta corresponde a la conversion realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), pensada para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google AI Edge.

El modelo resuelve el problema de ejecutar un LLM de tamano medio en hardware de borde: moviles, Raspberry Pi 5 y equipos de sobremesa con Apple Silicon, sin depender de la nube. Para ello se distribuye una unica variante cuantizada a int8 dinamico en capas lineales y embeddings, mientras las convoluciones y el scan de Mamba2 permanecen en coma flotante. El fichero resultante ocupa 2,80 GB.

Es relevante ahora porque demuestra que arquitecturas hibridas estado-espacio (SSM) con atencion compartida son viables en runtimes moviles, algo que hasta hace poco estaba limitado a transformers densos mas pequenos. Requiere litert-lm 0.15 o superior y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone Mamba2 (scan selectivo, 54 capas) + 2 bloques transformer de atencion compartida aplicados alternadamente en 9 posiciones intercaladas |
| Parametros totales | 2.700 millones (2.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 dinamico en capas lineales y embedding; convoluciones y scan en coma flotante; activaciones fp32 declaradas para GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `Zamba2-2.7B-instruct_int8.litertlm` de 2,80 GB |

## Arquitectura y entrenamiento

Zamba2-2.7B es la variante intermedia de la familia Zamba2 de Zyphra. Su nucleo es un backbone Mamba2 de exploracion selectiva con 54 capas, sobre el que se intercalan dos bloques transformer de atencion compartida en 9 posiciones. Cada bloque dispone de un unico conjunto de pesos de atencion y MLP que se reutiliza en sus posiciones y se especializa mediante adaptadores LoRA por posicion aplicados sobre el MLP. La atencion opera sobre la concatenacion del estado oculto corriente y los embeddings originales, y a este tamano no emplea embeddings rotatorios.

La conversion a LiteRT-LM incorpora una correccion estructural relevante: las versiones actuales de `transformers` (5.14.x y main a fecha de 2026-08-14) no pueden cargar ningun checkpoint Zamba2 de dos bloques, porque `Zamba2Model.get_layers` asigna `block_id` por indice global de capa mientras el checkpoint y su ciclo de comparticion de pesos siguen el orden de aparicion hibrido. El parche de conversion corrige la asignacion por orden hibrido y se verifico clave a clave contra el checkpoint publicado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional e instruccional, con plantilla de chat ChatML incluida en el fichero.
- Razonamiento aritmetico basico y respuesta a preguntas factuales (verificado con preguntas como la capital de Francia o el producto 17 × 23).
- Seguimiento de instrucciones de formato, incluida la restriccion de responder en una sola palabra.
- Soporte de conversaciones multi-turno mediante el objeto Conversation del runtime, con la salvedad de crear un Engine nuevo por conversacion (ver limitaciones).
- Ejecucion en CPU y GPU (Metal en Apple Silicon) a traves de LiteRT-LM.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en movil sin conexion: el modelo corre en el backend CPU de un iPhone 17 Pro con 2,19 GB de memoria pico, lo que permite integrar un asistente de privacidad local en aplicaciones iOS sin enviar datos a servidores externos.
- Prototipado en Raspberry Pi 5: con 1,0 tok/s de decodificacion y 15 tok/s de prefill en CPU a 4 hilos, sirve para demos de domotica o interfaces de voz en dispositivos embebidos donde la latencia no es critica.
- Procesamiento por lotes en portatil Apple Silicon: en un M4 Max alcanza 603 tok/s de prefill y 43,6 tok/s de decodificacion en GPU, adecuado para clasificar, resumir o reescribir textos en local sin coste de API.
- Evaluacion de arquitecturas hibridas SSM: util para investigadores que quieran medir el comportamiento de Mamba2 con atencion compartida frente a transformers densos del mismo tamano en tareas de razonamiento corto.
- Generacion de respuestas acotadas en formularios o chatbots de flujo fijo: la capacidad de responder en una sola palabra y la estabilidad verificada en 8 preguntas permiten usarlo como clasificador generativo de intenciones.
- Educacion y tutoria offline: al ejecutarse en dispositivo y con licencia Apache 2.0, se puede distribuir dentro de aplicaciones educativas sin dependencias de red ni restricciones de uso comercial.
- Pruebas de regresion de runtimes moviles: el modelo sirve como banco de pruebas para validar backends CPU y GPU de LiteRT-LM, dado que su card documenta comparaciones de logits contra PyTorch y barridos de longitud de prompt.

## Benchmarks y rendimiento

Rendimiento medido con `litert-lm benchmark` (litert-lm 0.16.0) en Apple M4 Max, con `-p 256 -d 256 --runs 3 --cache no`:

| Backend | Prefill (256 tokens) | Decodificacion | TTFT |
|---|---|---|---|
| GPU | 603 tok/s | 43,6 tok/s | 0,45 s |
| CPU | 282 tok/s | 14,7 tok/s | 0,97 s |

Rendimiento en dispositivo (arranque en frio, ejecucion unica, prompt compuesto de 140 tokens):

| Dispositivo | Backend | Prefill | Decodificacion | TTFT | Memoria pico |
|---|---|---|---|---|---|
| iPhone 17 Pro (12 GB) | CPU | 14,3 tok/s | 3,6 tok/s | 10,2 s | 2,19 GB |
| iPhone 17 Pro (12 GB) | GPU (Metal) | no carga | — | — | — |
| Raspberry Pi 5 (4 hilos) | CPU | 15 tok/s | 1,0 tok/s | 18,46 s | no disponible |

En cuanto a calidad, la card reporta coincidencia de logits contra PyTorch en 48 posiciones de decodificacion (top-1 y top-5 identicos, correlacion media 1,0000, KL medio proximo a 0) y un 8/8 en la prueba de sanidad de 8 preguntas en todas las configuraciones probadas (GPU y CPU, litert-lm 0.15.0 y 0.16.0). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada: 2,80 GB para el fichero int8; 2,19 GB de memoria pico medida en iPhone 17 Pro con backend CPU. En GPU el runtime mantiene los pesos en fp32, con una huella residente de aproximadamente 4 veces el fichero int8 (medido en 3,98× sobre Zamba2-1.2B), lo que proyecta unos 11 GB para este modelo.
- GPU recomendadas: Apple Silicon (M4 Max verificado) para el backend GPU; GPU integrada o dedicada en Mac. En Android, la creacion del motor GPU provoco el reinicio de un Galaxy S26 segun la card, por lo que no se recomienda esa ruta.
- GPU de consumo: cabe en equipos Apple Silicon con suficiente memoria unificada para la ruta GPU; en telefonos de 12 GB el backend Metal no carga el modelo de forma determinista.
- Opciones de despliegue: runtime LiteRT-LM (version 0.15 o superior; se recomienda 0.20.0 o posterior por la correccion del estado recurrente entre conversaciones). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. En Raspberry Pi 5 la decodificacion es de 1,0 tok/s con TTFT de 18,46 s, lo que limita su uso a tareas interactivas muy tolerantes a latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad | Notas |
|---|---|---|---|---|---|
| Zamba2-2.7B-instruct (LiteRT-LM) | 2,7B | no disponible | Apache 2.0 | `.litertlm`, 2,80 GB int8 | Hibrido Mamba2 + atencion compartida, orientado a borde |
| Zamba2-1.2B (LiteRT-LM) | 1,2B | no disponible | Apache 2.0 | `.litertlm` | Misma familia, menor huella; sirve de referencia de memoria GPU (3,98×) |
| Zyphra/Zamba2-2.7B-instruct (original) | 2,7B | no disponible | Apache 2.0 | safetensors en Hugging Face | Pesos de referencia en PyTorch; requiere parche estructural en transformers para cargar |
| Zamba2-7B | 7B | no disponible | Apache 2.0 | no disponible en esta ficha | Variante superior de la familia, tambien afectada por el problema de carga en transformers |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El backend GPU en iPhone de 12 GB no carga el modelo de forma determinista: el sistema operativo mata la creacion del motor por falta de memoria. En telefonos debe usarse el backend CPU.
- En Android, la ruta GPU provoco el reinicio de un Galaxy S26 durante las pruebas; no se recomienda el backend GPU en esa plataforma.
- Bug de estado recurrente entre conversaciones: en litert-lm 0.18.0, un Engine que ya ejecuto una conversacion reutiliza tokens de prompt compartidos y no reinicia el estado al iniciar otra. La solucion es crear un Engine nuevo por conversacion. Existe correccion en main desde 2026-11-03 y en la version 0.20.0, pero este modelo no se probo con Engine compartido en esa version.
- La prueba de robustez del bug se limito a tres preguntas cortas, por lo que no hay evidencia sobre conversaciones largas.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de sesgos; el modelo es pequeno y no se han publicado benchmarks academicos que permitan acotar su fiabilidad.
- Idiomas soportados no disponibles: no se garantiza un comportamiento correcto fuera del ingles, idioma de las pruebas publicadas.
- Longitud de contexto no disponible; ademas, el conjunto de firmas de prefill exportadas se limita a 1024, 256, 64, 16, 4 y 1 tokens, y cada firma consume memoria aunque no se invoque, lo que condiciona el uso con prompts largos.
- La cuantizacion int8 dinamico puede degradar tareas sensibles a precision numerica; la validacion publicada se limita a coincidencia de logits y 8 preguntas de sanidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el modelo base Zyphra y sobre el runtime LiteRT-LM recae en sus respectivos terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Zamba2-2.7B-instruct
- Modelo base: https://huggingface.co/Zyphra/Zamba2-2.7B-instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Release v0.20.0 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Correccion del estado entre conversaciones (commit): https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Informe del problema de Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Ficha de compatibilidad en borde: https://github.com/john-rocky/edge-compat/blob/main/cards/zamba2-2.7b-instruct/CARD.md
