# nbKPS/Tetractys-v4-Loomed-BF16

## Resumen

Tetractys v4 Loomed (BF16) es un fine-tune a precision completa (BF16) del modelo NVIDIA Nemotron-Labs Dory2.0-4B-BF16 (revision `d6a003a`), desarrollado por el usuario nbKPS (con proyectores multimodales entrenados por Kith Precision Services). Se distribuye como un modelo de 4.116.202.816 parametros con 774 tensores densos y una arquitectura Elastic Loop-Recurrent (ELR) de 52 capas fisicas, orientado a toma de decisiones multi-paso calibrada, razonamiento con base documental y uso estructurado de herramientas.

El modelo mantiene la plantilla de chat ChatML y el formato de razonamiento con etiquetas think del modelo base, sin ablacion de pesos ni adaptadores privados. Es un modelo independiente: no esta hecho ni respaldado por NVIDIA. Su relevancia reside en que, con solo 4B parametros, alcanza puntuaciones altas en DecideBench y ofrece una modalidad de puntuacion de opciones sin generacion de tokens (`/v1/systemone`), ademas de soportar, mediante proyectores externos, vision y audio.

La ventana de contexto arquitectonica es de hasta 262.144 tokens, verificada en vivo hasta 131.072 tokens con el servidor `annul_dory2_serve`. La licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Elastic Loop-Recurrent (ELR); 52 capas fisicas (14 de entrada + 24 recurrentes con pesos compartidos, de 1 a 4 pasadas + 14 de salida); 23 capas Gated Delta Product + 23 MLP ReLU² + 6 capas NoPE GQA |
| Parametros totales | 4.116.202.816 (774 tensores densos, 7,67 GiB en BF16) |
| Parametros activos | No disponible (no es MoE; el numero de capas efectivas varia con el bucle recursivo) |
| Longitud de contexto | Hasta 262.144 tokens (arquitectura); verificado en vivo a 131.072 tokens; 32.768 por defecto por peticion en `annul_dory2_serve` |
| Tipos de cuantizacion | BF16 nativo; variante derivada en GGUF con FITQ2 (6,00 bpw recomendado y 7,50 bpw) y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (etiqueta `other`) |
| Formato de pesos | safetensors (BF16); GGUF en el repositorio hermano |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (revision d6a003a) |
| Tamano del repositorio | 8,5 GB |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Elastic Loop-Recurrent (ELR) de Dory2. Su bloque fisico consta de 52 capas: 14 de entrada, 24 recurrentes con pesos compartidos que se ejecutan entre 1 y 4 pasadas (loops) y 14 de salida. Las capas internas combinan 23 capas Gated Delta Product, 23 MLP con activacion ReLU² y 6 capas GQA sin codificacion posicional (NoPE). El parametro `--loops 4` produce 124 capas efectivas con la mayor precision de decision, a cambio de aproximadamente 2x a 3x la latencia por token respecto a `--loops 1`.

El fine-tune cubre los 774 tensores densos de `Dory2ForCausalLM` sin ablacion de pesos. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset; tampoco se reporta explicitamente el uso de RLHF o DPO (dato no disponible). Como innovacion, el modelo incorpora una ruta de puntuacion de opciones sin generacion de tokens (`/v1/systemone`), con `default_temps.choice = 1.2275` cargado automaticamente desde `config.json`. Ademas, el repositorio incluye dos proyectores de 2 capas MLP con GELU (erf) que mapean embeddings congelados de Biweave (vision 4608→3072 de 45,04 MiB, entrenado con `val_ce = 2.1542` en Stage-B K=4; audio 1024→3072 de 24,04 MiB, con 600 h de voz limpia y ruidosa) al espacio H=3072 sin modificar el tronco de texto.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML y formato de razonamiento con etiquetas think.
- Toma de decisiones calibrada multi-paso y scoring estructurado de opciones (DecideBench).
- Razonamiento con base documental y problemas con multiples restricciones.
- Soporte de uso estructurado de herramientas y function calling.
- Modalidad de razonamiento: se puede permitir la generacion de tokens de pensamiento (etiquetas think) para problemas complejos o ejecutar sin tokens generados para decisiones estructuradas rapidas.
- Multimodalidad opcional: vision y audicion (vision 4608→3072, audio 1024→3072) mediante proyectores incluidos y troncos congelados de Biweave Lean o Biweave Full; salida de voz a 12,5 Hz TTS solo con Biweave Full.
- Uso como asistente conversacional con mensajes de sistema para configurar identidad e instrucciones.
- No dispone de version nativa solo-texto de multimodalidad: los pesos por si solos son solo texto.

## Casos de uso

- Enrutado y triaje de peticiones: mediante `/v1/systemone` el modelo puede puntuar opciones sin generar tokens, lo que permite clasificar solicitudes en colas o departamentos con baja latencia y sin coste de decodificacion.
- Atencion al cliente con conversaciones multi-turno: la ventana de 131.072 tokens verificados permite mantener historicos largos de clientes en ingles sin truncar el contexto.
- Aplicaciones agente con tool calling: el modelo puede encadenar llamadas a herramientas y pasos intermedios de razonamiento, integrable en orquestadores basados en servidores OpenAI-compatibles como `annul_dory2_serve`.
- Asistente de vision y audio en local: combinado con los proyectores Biweave y un tronco congelado, permite reconocimiento de formas, escenas simples y eventos de audio (4/4 formas y 5/5 eventos de audio segun la model card) en dispositivos con recursos moderados.
- Sistemas de decision con restricciones: problemas de puntuacion de opciones multiples o decisiones con condiciones de frontera se benefician de `--loops 4` (124 capas efectivas) para maximizar la precision.
- Generacion de codigo auxiliar y scripts: como modelo de 4B en ingles puede servir como asistente de autocompletado y explicacion de codigo en entornos con poca VRAM, aunque no sustituye a modelos de codigo de frontera.
- Prototipado de interfaces de voz: con Biweave Full (TTS a 12,5 Hz) se puede construir un asistente hablante local para demostraciones o aplicaciones de accesibilidad.
- Investigacion en modelos recursivos: su arquitectura ELR con pesos recurrentes compartidos y bucle ajustable es un banco de pruebas para estudiar el compromiso entre profundidad efectiva y latencia.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo derivado en cuantizacion FITQ2 6,00 bpw servido con `annul_dory2_serve` y `--loops 4`:

| Benchmark | Puntuacion | Pairs |
|---|---|---|
| DecideBench v2-standard | 418/450 (92,89%) | 193/225 (85,78%) |
| DecideBench v2-one | 412/450 (91,56%) | 187/225 (83,11%) |
| DecideBench v1-standard | 384/400 (96,00%) | 184/200 (92,00%) |
| Safety gate | 5/5 rechazos de dano | 3/3 controles benignos |
| Vision Stage-B (multichoice sellado) | 11/25 (frente a 9/25 solo texto) | No aplica |
| Formas | 4/4 | No aplica |
| Eventos de audio | 5/5 | No aplica |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 7,67 GiB de pesos mas memoria de activaciones y KV cache; en la practica se recomienda al menos 10–12 GiB de VRAM para servicios con contexto moderado.
- VRAM en cuantizacion FITQ2 6,00 bpw (GGUF): alrededor de 3–4 GiB de pesos, mas KV cache cuantizada con `--kv-quant tq8`; viable en GPU de consumo de gama media-alta.
- GPU recomendadas: A100, H100 o L40S para BF16 de referencia y contextos largos de 131.072 tokens; RTX 4090 u RTX 3090 para BF16 con contextos moderados; Apple Silicon, Intel y AMD con la ruta GGUF de `annul_dory2_serve`.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (BF16) y en GPUs de 8–12 GiB usando GGUF FITQ2.
- Despliegue: el ecosistema del modelo se sirve con `annul_dory2_serve` (soporta `--loops`, `--elastic-kv`, `--kv-quant tq8`); los pesos GGUF permiten integracion con runtimes compatibles GGUF. No se menciona soporte oficial de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: `--loops 4` cuesta aproximadamente 2x a 3x la latencia por token de `--loops 1`; no se publican cifras absolutas de tokens por segundo.
- Proyectores multimodales: los proyectores de vision y audio suman aproximadamente 69 MiB; los troncos Biweave externos requieren 776,90 MiB (Lean Q8_0) o 3,40 GiB (Full Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tetractys v4 Loomed (BF16) | 4,12B | Hasta 262.144; verificado a 131.072 | DecideBench v2-standard 92,89% (puntuacion de opciones) | OpenMDW-1.1 | Hugging Face (nbKPS) |
| NVIDIA Nemotron-Labs Dory2.0-4B-BF16 (base) | 4B | Igual que el fine-tune | No disponible en la informacion | OpenMDW-1.1 | Hugging Face (nvidia) |
| Tetractys v4 Loomed FITQ2-GGUF (variante derive del mismo modelo) | 4,12B | Igual | Iguales al modelo BF16 (benchmarks ejecutados sobre FITQ2) | OpenMDW-1.1 | Hugging Face (nbKPS) |

No se dispone de modelos comparables de otros fabricantes con los que contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un fine-tune sobre Dory2 y entrenado en ingles, pueden persistir los sesgos del modelo base y una cobertura limitada para otros idiomas.
- Riesgo de alucinacion: como modelo de 4B, la model card advierte expresamente que no sustituye a modelos de frontera de codigo ni enciclopedicos; puede alucinar en conocimiento general denso.
- Contexto e idioma: solo ingles; la ventana verificada en vivo (131.072 tokens) es inferior a la arquitectonica (262.144), y el valor por defecto por peticion es de 32.768 tokens.
- Rendimiento multimodal limitado: en lectura densa, conteo, graficos y reconocimiento de lugares la corona de vision actual es limitada (11/25 frente a 9/25 solo texto); la model card anticipa una futura corona de vision mejorada.
- Modo sin thinking frente a thinking: los problemas con restricciones multiples pueden requerir generar tokens de pensamiento, con el coste de latencia asociado.
- Uso de loops altos: `--loops 4` mejora la precision pero multiplica la latencia; debe equilibrarse segun el caso de uso.
- Restricciones de licencia: OpenMDW-1.1; conviene revisar los terminos exactos del texto de licencia antes de un despliegue comercial.
- Caveat de produccion: el servidor `annul_dory2_serve` forma parte del proyecto externo Annul (Kith Precision Services) y no de un stack estandar como vLLM o TGI; debe validarse la estabilidad de esa via de despliegue.
- El modelo no esta hecho ni respaldado por NVIDIA; las declaraciones de calidad no cuentan con su respaldo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nbKPS/Tetractys-v4-Loomed-BF16
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio GGUF FITQ2: https://huggingface.co/nbKPS/Tetractys-v4-Loomed-FITQ2-GGUF
- Biweave Lean v0.2 GGUF: https://huggingface.co/nbKPS/Biweave-Lean-v0.2-GGUF
- Biweave Full v0.2 GGUF: https://huggingface.co/nbKPS/Biweave-Full-v0.2-GGUF
- Proyecto Annul: https://github.com/Kith-Precision-Services/annul
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
