# Mattres/WaifuGemma4-26b-a4b-v1-Basalt

## Resumen

WaifuGemma4 26B A4B v1 (Basalt) es un paquete de inferencia nativa en formato Basalt v2 del modelo hiwaifu-research/WaifuGemma4-26b-a4b-v1, un ajuste fino orientado a roleplay y conversacion construido sobre Gemma 4 26B-A4B de Google. No se trata de un modelo nuevo ni de un fine-tune adicional: el autor, Mattres, convierte directamente los pesos originales en safetensors BF16 al formato `.basalt` v2, sin pasos intermedios por GGUF y sin modificar los pesos, preservando el cache de expertos y la decodificacion especulativa del motor Basalt.

El modelo subyacente es una mezcla de expertos (MoE) de 25.200 millones de parametros totales con 3.800 millones activos, 128 expertos enrutados (8 activos mas uno compartido) y 30 capas, afinado con 200 pasos de GRPO contra un modelo de recompensa entrenado con votos reales de arena ciega. Segun la model card, obtuvo el 54,7% de los votos decididos en 9.084 batallas y un 49,6% en enfrentamientos directos contra GLM-5.1. El contexto de entrenamiento fue de 8K, aunque el modelo base soporta hasta 256K.

La relevancia de este paquete es practica: permite ejecutar un MoE de 25B con vision en una GPU consumer de 16 GB (RTX 5060 Ti) manteniendo velocidades de decodificacion de 250 tok/s en respuestas cortas y 104 tok/s a 8K de contexto, muy por encima de lo que consigue el mismo modelo cuantizado en GGUF Q5_K_M con llama.cpp, que no cabe en la tarjeta y desborda a RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer Gemma 4; 30 capas, 128 expertos enrutados (8 activos + 1 compartido) |
| Parametros totales | 25.200 millones (25,2B) |
| Parametros activos | 3.800 millones (3,8B) |
| Longitud de contexto | 256K en el modelo base; contexto de entrenamiento de 8K; configuracion probada con `--max-context 65536` |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (tipo 40); atencion densa y MLP en FP8 con escalas por matriz; embeddings en BF16; filas de salida en FP8; KV cache en fp8 o fp16 (int8 rechazado por el motor) |
| Idiomas soportados | en, ru, es, pt, de, fr, it, pl, tr, uk, ar, th, vi, ja, ko, zh, id |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 nativo (`.basalt`, fichero unico, 10 secciones, 815 tensores); origen en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos de 30 capas y 128 expertos enrutados, de los cuales 8 se activan por token mas uno compartido, lo que resulta en 3,8B parametros activos sobre 25,2B totales. La arquitectura parte de Gemma 4 26B-A4B de Google e incorpora una torre de vision con su proyector (`vision/mmproj`), lo que habilita la modalidad image-text-to-text. El ajuste fino se realizo mediante 200 pasos de GRPO (Group Relative Policy Optimization) contra un modelo de recompensa entrenado con votos ciegos de arena, orientado a preferencias humanas en conversacion y roleplay.

El paquete Basalt conserva los subsistemas clave del modelo original: los expertos enrutados de las 30 capas en NVFP4 con la puerta y la proyeccion up fusionadas y divididas por el conversor, la atencion densa y el MLP en FP8 con escalas por matriz, los embeddings de tokens en BF16 y las filas de salida en FP8. Tambien se preserva el drafter asistente de Gemma 4 (`num_assistant_tokens = 6`) para decodificacion especulativa, con una tasa de aceptacion cercana al 100% segun el autor. La conversion se hizo directamente desde los 11 shards BF16 (51,6 GB, 1.013 tensores) del repositorio original, sin requantizacion adicional mas alla del propio empaquetado.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y dialogos multi-turno.
- Razonamiento explicito mediante bloque de pensamiento (etiquetas think), con presupuesto de tokens configurable.
- Comprension de imagenes: pipeline image-text-to-text con torre de vision y proyector integrados.
- Soporte multilingue en 17 idiomas: ingles, ruso, espanol, portugues, aleman, frances, italiano, polaco, turco, ucraniano, arabe, tailandes, vietnamita, japones, coreano, chino e indonesio.
- Decodificacion especulativa nativa con drafter asistente incluido en el paquete.
- Inferencia nativa en el motor Basalt con cache de expertos para MoE.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay y compania conversacional: el modelo fue afinado con GRPO sobre preferencias humanas de arena, lo que lo hace adecuado para personajes consistentes en conversaciones largas; el contexto probado de 65.536 tokens permite mantener historial extenso sin truncar.
- Asistente personal multilingue: al cubrir 17 idiomas, puede atender a usuarios en espanol, ruso, japones o arabe desde el mismo despliegue, util para productos con audiencia internacional sin multiplicar infraestructura.
- Analisis de imagenes en conversacion: con `--vision dynamic` (aproximadamente 1 GiB adicional de VRAM) puede describir, interpretar o comentar imagenes enviadas por el usuario dentro de un dialogo, por ejemplo para asistencia visual o moderacion de contenido grafico.
- Prototipado en estacion de trabajo de 16 GB: investigadores que quieran evaluar un MoE de 25B con vision en una RTX 5060 Ti pueden desplegarlo con Basalt y obtener 250 tok/s de decodificacion, suficiente para iteracion interactiva sin recurrir a GPUs de datacenter.
- Generacion creativa de ficcion y guiones: la ventana de contexto y el ajuste orientado a estilo conversacional permiten producir dialogos extensos y coherentes con personajes, util para escritura asistida o generacion de contenido narrativo.
- Servicio de chat con latencia baja en hardware consumer: con 104 tok/s a 8K de contexto y 6.242 tok/s de prefill en prompts de 14.700 tokens, es viable montar un endpoint de chat para uso personal o equipos pequenos sin GPU profesional.
- Evaluacion comparativa de motores de inferencia: el paquete incluye benchmarks crudos en `benchmarks/` que permiten reproducir la comparacion Basalt frente a llama.cpp en el mismo hardware, util para equipos que evaluen stacks de despliegue.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5060 Ti de 16 GB (PCIe 5.0 x8), Ryzen 5 9600X, 32 GB DDR5-6000, Windows 11, comparando Basalt 0.7.1 con GGUF Q5_K_M en llama.cpp 2.86:

| Metrica | Basalt 0.7.1 | GGUF Q5_K_M (llama.cpp 2.86) |
|---|---|---|
| Colocacion | 13,0 GiB VRAM + 3,1 GiB RAM, 98,5% de expertos en cache | 17,82 GB no cabe: el fitter aborta y 12 capas MoE van a CPU |
| Prefill, prompt de 14,7k tokens | 6.242 tok/s | 1.789 tok/s |
| Decodificacion, respuesta de 300 tokens | 250 tok/s | 56 tok/s |
| Decodificacion a 8K de contexto | 104 tok/s | 52 tok/s |
| Decodificacion especulativa | Drafter asistente en el paquete, ~100% de aceptacion | El draft head carga con `-md`, pero llama.cpp 2.86.1 aborta al construir el grafo de draft: inutilizable |

Frente a un GGUF que cabe entero en VRAM (IQ4_XS, 12,96 GB), la ventaja se reduce a aproximadamente 1,7x en prefill y 2x en decodificacion, segun el autor. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de evaluacion cualitativa es el de arena: 54,7% de votos decididos en 9.084 batallas y 49,6% frente a GLM-5.1 en enfrentamiento directo.

## Requisitos de hardware

- VRAM estimada: 13,0 GiB para pesos y cache de expertos en la configuracion probada (16 GB de VRAM), mas 3,1 GiB en RAM del sistema. Con `--vision dynamic` se anaden aproximadamente 1 GiB de VRAM.
- GPU recomendadas: RTX 5060 Ti 16 GB es la unica configuracion verificada oficialmente. Por capacidad, deberian funcionar tambien RTX 4080/4090, RTX 5080/5090, A100 y H100, aunque no estan probadas por el autor.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con el motor Basalt; en 16 GB exige cache de expertos y desbordamiento controlado a RAM.
- Opciones de despliegue: Basalt 0.7.1 o superior (unico runtime soportado para el formato `.basalt`). El paquete no es compatible con llama.cpp, vLLM, TGI ni Ollama en su formato nativo.
- Latencia y throughput: prefill de 6.242 tok/s con prompt de 14,7k tokens; decodificacion de 250 tok/s en respuestas de 300 tokens y 104 tok/s a 8K de contexto, medidos en la configuracion indicada.
- Almacenamiento: fichero de 18.425.227.206 bytes (17,16 GiB); el repositorio completo ocupa 18,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| WaifuGemma4 26B A4B v1 (Basalt) | 25,2B totales / 3,8B activos | 256K (base); 65.536 probado | Apache-2.0 | Basalt v2 nativo | Paquete comunitario con vision, drafter especulativo y cache de expertos |
| WaifuGemma4 26B A4B v1 (original, HiWaifu Research) | 25,2B totales / 3,8B activos | 256K (base) | Apache-2.0 | Safetensors BF16 (51,6 GB) | Pesos sin empaquetar; requiere conversion o runtime que cargue BF16 |
| Gemma 4 26B-A4B-it (Google) | 25,2B totales / 3,8B activos | 256K | Gemma license (no verificada en esta ficha) | Safetensors | Modelo base sin el ajuste de roleplay |
| GLM-5.1 | no disponible | no disponible | no disponible | no disponible | Referencia de arena: 49,6% en enfrentamiento directo segun la model card |

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitacion del fine-tune original se hereda intacta, ya que los pesos no se han modificado.
- El ajuste esta orientado a roleplay y conversacion; su rendimiento en tareas de codigo, matematicas o razonamiento formal no esta documentado y podria ser inferior al del Gemma 4 base.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el entrenamiento con votos de arena puede amplificar preferencias de la comunidad que participo en las batallas.
- El contexto de entrenamiento fue de 8K, aunque el modelo base soporte 256K; el rendimiento mas alla de 8K puede degradarse y solo se ha probado hasta 65.536 tokens.
- El bloque de razonamiento (etiquetas think) consume tokens: con `max_tokens` bajos la respuesta puede terminar dentro del bloque de pensamiento sin contestar. El autor recomienda `--reasoning-budget-tokens 400`.
- Dependencia de un unico runtime: el formato `.basalt` solo lo carga Basalt 0.7.1 o superior, lo que limita portabilidad frente a GGUF o safetensors.
- La configuracion de hardware solo esta verificada en una RTX 5060 Ti 16 GB con Windows 11; el comportamiento en Linux, multiples GPU u otras tarjetas no esta documentado.
- El repositorio upstream puede avanzar despues de la conversion; el paquete registra el `config.json` de origen (SHA-256 `884c7748c38075f5cbc32994d44717de853f70a9013251b33449ba1f22d0da6e`) para detectar divergencias.
- Licencia Apache-2.0 permite uso comercial, pero el autor original pide atribucion y conservacion de la licencia; ambas condiciones se mantienen en el paquete.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Mattres/WaifuGemma4-26b-a4b-v1-Basalt
- Modelo original: https://huggingface.co/hiwaifu-research/WaifuGemma4-26b-a4b-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Motor Basalt: https://github.com/jesdga95/basalt
- Benchmarks del paquete: carpeta `benchmarks/` del repositorio en Hugging Face
- Instrucciones de construccion: `BUILD_INFO.md` del repositorio en Hugging Face
- Verificacion de integridad: `SHA256SUMS.txt` del repositorio en Hugging Face
