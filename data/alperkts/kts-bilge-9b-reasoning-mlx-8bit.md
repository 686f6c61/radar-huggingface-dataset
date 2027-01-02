# AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit

## Resumen

KTS-Bilge-9B-Reasoning-MLX-8bit es la cuantizacion en 8 bits para MLX del modelo de razonamiento KTS-Bilge-9B-Reasoning (v3 Apex), desarrollado por el autor independiente AlperKTS como un modelo comunitario construido sobre BILGEM-AI/Bilge-9B-base, la base de 9 000 millones de parametros publicada por TUBITAK BILGEM. El problema que resuelve es habilitar la inferencia local de un modelo de razonamiento y tool calling orientado al turco en Macs con Apple Silicon de 16 GB de RAM o mas, sin renunciar practicamente a la calidad del BF16 original.

La ficha tecnica declara una ventana de contexto de 40 960 tokens, soporte bilingue turco-ingles, un modo de pensamiento opcional activable mediante etiquetas think y un modo de llamada a funciones mediante el parametro `tools`. El repositorio ocupa 8,94 GiB en dos shards de safetensors en formato MLX 8-bit affine (bits=8, group_size=64), y se distribuye bajo la licencia bilge-community-1.0.

Su relevancia actual es doble: por un lado, demuestra un ecosistema turco de fine-tuning y evaluacion con datasets propios de instruccion, CoT, tool calling, matematicas y ciberseguridad; por otro, ofrece una ruta practica de despliegue en hardware de consumo Apple con `mlx-lm` y LM Studio, complementaria a las variantes BF16, GGUF, FP8, NVFP4 y MLX 4-bit publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio); detalle no disponible |
| Parametros totales | 9B (segun nombre del modelo); recuento de parametros sin verificar |
| Parametros activos | No disponible (no indicado como MoE) |
| Longitud de contexto | 40 960 tokens |
| Tipos de cuantizacion | MLX 8-bit affine (bits=8, group_size=64); variantes adicionales del autor en 4-bit, FP8, GGUF y NVFP4 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (campo `license: other`; enlace a LICENSE en el repo) |
| Formato de pesos | Safetensors en formato MLX 8-bit, 2 shards, 8,94 GiB |
| Tamano del repositorio | 19,2 GB (segun la informacion de Hugging Face) |
| Libreria | mlx |
| Modelo base | AlperKTS/KTS-Bilge-9B-Reasoning (BF16), derivado a su vez de BILGEM-AI/Bilge-9B-base |
| Relacion con el modelo base | Cuantizado |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2027-01-01 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; los tags del repositorio apuntan a la familia Qwen3, es decir, un transformer denso de 9 000 millones de parametros con una ventana de 40 960 tokens. Esta variante MLX-8bit es una cuantizacion post-entrenamiento del modelo BF16 KTS-Bilge-9B-Reasoning v3 Apex, con cuantizacion affine de 8 bits y group_size de 64, calibrada para conservar un comportamiento muy cercano al BF16 original en Apple Silicon.

Los datos de entrenamiento del modelo base se enumeran en forma de listado de datasets: MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, barandinho/turkish-reasoning-distilled-sft, bugrabilge/Bilge-Turkish-CoT-50K, AlicanKiraz0/Turkce-Atlas-Instruct, ytu-ce-cosmos/gsm8k_tr, ituperceptron/turkish-tool-calling, bilalabic/turkish-tool-calling, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, erenfazlioglu/turkish-instruct-reasoning-dpo-3.4m, yusufbaykaloglu/helpsteer3-tr, barandinho/DAPO-Math-14k-Turkish y barandinho/turkish-mcq-rlvr. El numero total de tokens y la composicion exacta del dataset no estan disponibles. La presencia de datasets de DPO, DAPO y RLVR indica etapas de alineamiento por preferencias y aprendizaje por refuerzo, aunque los hiperparametros, el modelo de recompensa y las fases no se detallan. Tampoco se publica informacion sobre iniciativa o estrategia combinada de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en turco e ingles con plantilla de chat.
- Razonamiento controlable mediante un modo de pensamiento opcional (`enable_thinking=True`/`False`) con etiquetas think.
- Llamada a funciones y tool calling mediante el parametro `tools`, con salida estructurada en etiquetas tool_call.
- Fine-tuning especifico en datasets turcos de razonamiento encadenado (CoT), matematica (GSM8K-TR, DAPO-Math-14k-Turkish, mcq-rlvr) y ciberseguridad.
- Capacidades multilingues limitadas a turco e ingles; no se declaran otros idiomas.
- Sin vision, audio ni modalidades adicionales segun la informacion disponible.
- Compatible con los servicios CLI, servidor HTTP y API de Python de `mlx-lm`, y con LM Studio en modo MLX.
- No se documenta explicitamente soporte de agentes multi-paso ni de busqueda web; el soporte de agentes se limita al mecanismo de tool calling descrito.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo mantiene conversaciones multi-turno con hasta 40 960 tokens de contexto y plantilla de chat, integrable en un servidor local `mlx_lm.server` en una Mac de oficina sin GPU dedicada.
- Asistente de programacion en el puesto de trabajo de un desarrollador con Mac: usa el modo de pensamiento para descomponer problemas y el tool calling para invocar scripts o terminales a traves de herramientas registradas en el parametro `tools`.
- Resolucion de problemas matematicos paso a paso en turco: el ajuste sobre gsm8k_tr, DAPO-Math-14k-Turkish y turkish-mcq-rlvr le permite abordar ejercicios aritmeticos y de eleccion multiple con razonamiento explicito activable por etiquetas think.
- Automatizacion de funciones con APIs de terceros en aplicaciones turcas: el modelo emite llamadas estructuradas a funciones (tool_call) que un orquestador puede ejecutar, por ejemplo para consultar pedidos o extraer formatos estructurados de conversaciones.
- Formacion y prototipado de agentes de ciberseguridad: su fine-tuning sobre datasets especificos de seguridad (Trendyol y Fenrir v2.1) lo hace util para ejercicios de analisis de alertas o generacion de instrucciones de mitigacion en entornos controlados.
- Despliegue local por privacidad y coste: para empresas que procesan datos en turco y no pueden enviarlos a API externas, esta version MLX 8-bit corre en Macs M1-M4 con 16 GB de RAM y evita salida de datos.
- Investigacion de evaluacion en turco: util como punto de partida para reproducir o ampliar los protocolos de `bilge-benchmark-audit` (lm-eval + vLLM) sobre modelos locales.

## Benchmarks y rendimiento

Las puntuaciones publicadas corresponden al modelo base BF16 KTS-Bilge-9B-Reasoning v3 Apex (no a esta version MLX 8-bit), medidas con el protocolo `ipekbayrak/bilge-benchmark-audit` (lm-eval + vLLM), sin modo de pensamiento, greedy (`temperature=0.0`) y `repetition_penalty=1.0`. La tabla de la model card estaba cortada en la informacion proporcionada; los resultados disponibles son:

| Test | Metrica / Ajuste | v3 Apex (BF16) |
|---|---|---:|
| HellaSwag-TR | acc_norm (0-shot) | 64,74 % |
| TurkishMMLU | 0-shot / 5-shot | 41,44 % / 48,44 % |
| Belebele-TR | 0-shot | 74,22 % |
| PIQA-TR | acc_norm (0-shot) | 73,07 % |
| ARC-TR | MC / acc_norm (0-shot) | 71,16 % / 46,50 % |
| GSM8K-TR | 5-shot base (strict / flex) | datos incompletos en la model card |

No se han publicado resultados de benchmarks especificos para esta cuantizacion MLX 8-bit ni comparativas contra modelos similares en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 8,94 GiB en disco para los dos shards safetensors (el repositorio informado como 19,2 GB incluye archivos adicionales no detallados).
- RAM: 16 GB o mas en Apple Silicon, segun la model card; por debajo de esa cifra se recomienda la variante MLX 4-bit.
- GPU/SoC compatibles: Apple M1, M2, M3 y M4 (Apple Silicon). No esta pensado para GPUs NVIDIA ni CUDA.
- Opcion de menor memoria: KTS-Bilge-9B-Reasoning-MLX-4bit del mismo autor; para servidores con GPU NVIDIA existen variantes BF16 (AlperKTS/KTS-Bilge-9B-Reasoning), GGUF, FP8 y NVFP4.
- Despliegue: `mlx-lm` en modo CLI (`mlx_lm.generate`), servidor local (`mlx_lm.server --port 8080`) e interfaz Python, o LM Studio en modo MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajustes recomendados para estable: `repetition_penalty=1.0` (en LM Studio, Repeat Penalty 1.0), y con pensamiento activo `presence_penalty=0.5`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `max_tokens` de 2048 en los ejemplos de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Idiomas | Licencia | Disposicion |
|---|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-MLX-8bit (esta version) | 9B (sin verificar) | 40 960 | MLX 8-bit affine, safetensors, 8,94 GiB | tr, en | bilge-community-1.0 | Repo HF; requiere Apple Silicon |
| KTS-Bilge-9B-Reasoning (BF16) | 9B (sin verificar) | 40 960 | BF16 | tr, en | bilge-community-1.0 | Repo HF; requiere GPU con CUDA o gran memoria |
| KTS-Bilge-9B-Reasoning-MLX-4bit | 9B (sin verificar) | 40 960 | MLX 4-bit | tr, en | bilge-community-1.0 | Repo HF; menos memoria, calidad menor |
| KTS-Bilge-9B-Reasoning-FP8 / NVFP4 | 9B (sin verificar) | 40 960 | FP8 o NVFP4 | tr, en | bilge-community-1.0 | Repo HF; pensado para GPU NVIDIA |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | no disponible | no disponible | no disponible en la informacion | Repo HF; es la base oficial de TUBITAK BILGEM |

No se dispone de datos de benchmarks ni de contexto para modelos comparables externos (por ejemplo, de otros desarrolladores) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se publica informacion sobre evaluaciones de sesgo o toxicidad; el entrenamiento se apoya en datasets comunitarios en turco que pueden introducir sesgos en estilo, dominio y terminologia.
- Alucinacion: como modelo de razonamiento generativo, puede producir explicaciones plausibles pero incorrectas; el modo de pensamiento activo no elimina el riesgo y ademas alarga las respuestas.
- Ajustes de decodificacion criticos: el autor advierte que `repetition_penalty` superior a 1.0 puede degradar los sufijos morfologicos del turco y los bloques think; debe mantenerse en 1.0.
- Contexto e idiomas: aunque la ventana es de 40 960 tokens, no se documenta el rendimiento efectivo a maxima longitud; fuera de turco e ingles el comportamiento es incierto.
- Licencia: bilge-community-1.0 es una licencia propia con condiciones adicionales; antes de uso comercial hay que leer el archivo LICENSE y el enlace de licencia del autor. El repositorio aparece con `license: other`.
- Origen comunitario: la model card indica explicitamente que no es una publicacion oficial de TUBITAK o BILGEM, sino un modelo comunitario construido sobre BILGEM-AI/Bilge-9B-base; no debe atribuirse al organismo institucional.
- Recuento de parametros no verificado: el tamano de 9B proviene del nombre del modelo y la informacion de Hugging Face no confirma el recuento.
- Hardware: es exclusivo de MLX / Apple Silicon; no funciona con llama.cpp, vLLM, TGI ni Ollama sin conversion previa a otro formato.
- Datos de rendimiento: no hay benchmarks sobre la version 8-bit MLX, por lo que la calidad real tras cuantizar esta pendiente de evaluacion independiente.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Modelo base BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Base oficial de TUBITAK BILGEM: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Cuaderno de Google Colab de ejemplo: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Protocolo de evaluacion bilge-benchmark-audit: https://github.com/ipekbayrak/bilge-benchmark-audit
- Enlace de licencia indicado por el autor: https://bilge.gov.tr/license
