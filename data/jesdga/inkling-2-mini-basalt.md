# jesdga/Inkling-2-Mini-Basalt

## Resumen

Inkling-2-Mini-Basalt es un empaquetado cuantizado y repackado del modelo Inkling-2-Mini de Thinking Machines Lab, distribuido por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo original es un transformer de tipo Mixture of Experts (MoE); este empaquetado conserva los expertos enrutados en los formatos de cuantizacion del release oficial (NVFP4 en las capas 0-19 y MXFP8 en las 20-23) y redondea el resto de tensores a Q8_0, BF16 y F32.

El paquete se entrega como un unico fichero autocontenido de 19,6 GB (`Inkling-2-Mini-NVFP4-MX8.basalt`) que incluye pesos, encoder de vision, tokenizador, plantilla de chat y el drafter DSpark para decodificacion especulativa. Su relevancia practica radica en que permite ejecutar un MoE con vision y contexto de hasta 1.048.576 tokens en una sola tarjeta Blackwell (RTX 5090), con desbordamiento selectivo de expertos poco usados a RAM del sistema cuando el contexto largo no cabe en VRAM.

La licencia del modelo base es Apache-2.0 y el motor Basalt es MIT. El empaquetado no es una release oficial de Thinking Machines Lab, sino una forma modificada (cuantizada y repackada) de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con encoder de vision y drafter especulativo DSpark; convoluciones cortas en k y v |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top 8 por capa, 128 expertos enrutados por capa en 0-19) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`); KV cache en fp8 opcional |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (proyecciones de atencion, gate y salida, y proyecciones de peso de las convoluciones cortas k/v), BF16 (cabeza de salida, embeddings, encoder de vision, projector, drafter), F32 (norms, router, biases, taps, tensores pequenos del loop) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo); motor Basalt MIT |
| Formato de pesos | `.basalt` (fichero unico autocontenido, 19,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts con 24 capas y 128 expertos enrutados por capa en las capas 0-19, con top-8 activos. Las capas 20-23 usan un esquema de expertos distinto (bloques MXFP8 en lugar de NVFP4). Incluye convoluciones cortas en las proyecciones k y v, un encoder de vision con projector, y un drafter DSpark que propone hasta siete tokens por pasada para decodificacion especulativa verificada. El chat template expone niveles de esfuerzo de razonamiento (etiquetas think) y llamadas a herramientas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. El empaquetado Basalt no reentrena: los expertos enrutados se trasladan bit a bit desde la cuantizacion oficial de Thinking Machines Lab, y el resto de tensores se redondea una sola vez. La innovacion tecnica del pack es el mecanismo de desbordamiento: cuando el contexto solicitado no cabe junto a todos los expertos en la GPU, los expertos menos enrutados se mueven a RAM del sistema y vuelven a la tarjeta a medida que la cache libera espacio.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla de chat (etiquetas think).
- Capacidad multimodal de vision: las imagenes se codifican dentro del motor con `--vision dynamic`, leidas a su tamano original con un token por celda de 40 x 40 pixeles.
- Soporte de tool calling / function calling a traves del servidor, con API compatible con OpenAI y Anthropic.
- Contexto largo de hasta 1.048.576 tokens, con KV cache en fp8 opcional para reducir a la mitad el uso de cache.
- Decodificacion especulativa con DSpark (hasta siete tokens por pasada, verificados, por lo que la salida es la del modelo).
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente local con contexto de libro: el modelo puede mantener conversaciones sobre documentos de cientos de miles de tokens (hasta 1M) en una unica RTX 5090, con expertos poco usados desbordados a RAM; los needles a 131K y 400K se recuperan correctamente, lo que lo hace adecuado para analisis de contratos, informes o bases de codigo extensas.
- Atencion al cliente automatizada: con tool calling y plantilla de chat con niveles de razonamiento, puede gestionar conversaciones multi-turno e invocar APIs internas (consultas de pedidos, cambios de estado) mediante la API compatible con OpenAI.
- Generacion de codigo asistida en local: el soporte de function calling permite integrarlo en flujos de edicion de codigo y pipelines de CI/CD que invoquen el servidor Basalt en la misma maquina, sin enviar codigo a la nube.
- Procesamiento de documentos con imagenes: el encoder de vision integrado permite extraer informacion de capturas, formularios o diagramas junto con texto, con resolucion adaptada al tamano original de la imagen (un token por celda de 40 x 40 px).
- Analisis de registros y trazas largas: con prefill de 12.240 tok/s a 16K y aproximadamente 8.900 tok/s a 128K, es viable resumir o buscar patrones en logs muy extensos en una sola pasada.
- Agentes multi-paso en local: la combinacion de contexto de 1M, tool calling y decodificacion especulativa (338 tok/s en conversacion, 613 tok/s en salida estructurada) permite ejecutar bucles de agente con muchas iteraciones sin depender de servicios externos.
- Inferencia con requisitos de privacidad: al ejecutarse totalmente en local en una GPU Blackwell con API local, encaja en entornos donde los datos no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son de calidad frente al release oficial (con expertos de este descompuestos a BF16 como referencia) y de velocidad:

| Metrica | Valor |
|---|---|
| Wikitext-2, 100 chunks, PPL | 7,0695 (referencia 7,0633) |
| Wikitext-2, 100 chunks, KLD media | 0,00305 |
| Wikitext-2, 100 chunks, mismo top-1 | 97,76% |
| Wikitext-2, 20 chunks, PPL | 7,6642 (referencia 7,6534) |
| Wikitext-2, 20 chunks, KLD media | 0,00264 |
| Wikitext-2, 20 chunks, mismo top-1 | 97,80% |
| KLD, top-1 (tabla del fichero) | 0,00297, 97,83% |

Velocidad en un solo flujo con una RTX 5090 a 400 W, todos los expertos en la tarjeta, `basalt-bench` (dos ejecuciones con semilla), tokens/s:

| Escenario | Tokens/s |
|---|---:|
| Conversacion | 338 |
| Salida estructurada | 613 |
| Prosa | 287 |
| Prefill, prompt de 16K | 12.240 |
| Prefill, prompt de 2K / 32K / 128K | ~14.100 / ~12.200 / ~8.900 |

Con `--max-context 1048576 --kv fp8` y expertos desbordados a RAM segun necesidad: 264 tok/s en chat corto, 173 a 131K y 108 a 400K en decodificacion simple; un prompt de 400K se lee en unos 97 s.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 19,6 GB; con todos los expertos en la tarjeta cabe en 32 GB de VRAM (RTX 5090). Con contexto de hasta 1M y `--kv fp8`, los expertos menos usados se desbordan a RAM del sistema, por lo que se necesita RAM libre adicional (cantidad no especificada en la informacion disponible).
- GPU recomendadas: NVIDIA Blackwell con sm_120, en concreto RTX 5090 (mediciones publicadas a 400 W). No hay datos para A100, H100 ni otras arquitecturas; el motor Basalt esta orientado a sm_120.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB). No hay datos de otros modelos de consumo.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`) con API compatible con OpenAI y Anthropic; el formato `.basalt` no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 338 tok/s en conversacion, 613 tok/s en salida estructurada, 287 tok/s en prosa; prefill de 12.240 tok/s a 16K; con contexto de 1M y KV fp8, 264 tok/s en chat corto y 108 tok/s a 400K.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de benchmarks estandar que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; el contexto largo (hasta 1M) no elimina el riesgo de respuestas incorrectas.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto maximo de 1.048.576 tokens requiere `--max-context` explicito y, con KV fp8, desbordamiento de expertos a RAM, lo que reduce el throughput (108 tok/s a 400K).
- Restricciones de licencia: el modelo base es Apache-2.0 y el motor Basalt MIT, por lo que el uso comercial esta permitido; no obstante, este empaquetado no es una release oficial de Thinking Machines Lab y es una forma modificada de los pesos originales.
- Caveats para produccion: el empaquetado depende exclusivamente del motor Basalt y de GPU NVIDIA Blackwell (sm_120); no hay soporte documentado para otras GPU ni para otros motores de inferencia. La referencia de calidad usada por el autor no es un modelo BF16 real (el release oficial no incluye pesos BF16), por lo que su KLD no es comparable con el de otros modelos. El drafter DSpark anade hasta siete tokens por pasada; si se desactiva (`--spec 1`), el rendimiento cambia. La vision requiere `--vision dynamic`. Los parametros totales y activos del modelo no estan publicados en la informacion disponible.

## Enlaces

- Hugging Face (este empaquetado): https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web del proyecto Basalt: https://basaltllm.com
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Inkling 2 Mini en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md
- Documentacion de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- README del motor Basalt: https://github.com/jesdga95/basalt#readme
