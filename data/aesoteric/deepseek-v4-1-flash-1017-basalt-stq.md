# aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ

## Resumen

DeepSeek-V4.1-Flash-1017-Basalt-STQ es una cuantizacion de un solo archivo en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario aesoteric el 10 de diciembre de 2026. Se trata de un empaquetado STQ-FullLoopCoda a 2,14 bits por peso (bpw) que reduce el modelo base a aproximadamente 279 GiB (unos 299 GB), pensado para servir inferencia local sin censura en GPU NVIDIA Hopper y Blackwell mediante el motor CUDA `aesoteric-labs/basalt`.

El empaque se construye sobre el cuantizado previo de florian862-art y le aplica la ablacion `OBLITERATUS` de `pqhaz/DeepSeek-V4.1-Flash-1017-heretic` directamente sobre los pesos densos, eliminando las capas de rechazo del modelo original. El resultado es un unico archivo con pool de KV unificado, vision, tool calling y API compatible con OpenAI y Anthropic, capaz de arrancar en una sola GPU con aproximadamente 146 GiB de memoria combinada entre VRAM y RAM del host.

Su relevancia radica en que permite ejecutar un MoE de DeepSeek a contexto masivo de forma local y sin restricciones de contenido, algo poco habitual en modelos de este tamano. No obstante, el requisito de arquitecturas Hopper o Blackwell (sm_90a, sm_100a, sm_120 o sm_121) restringe mucho el hardware admisible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (base DeepSeek-V4.1-Flash-1017) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en el ejemplo de arranque local; la API hospedada del modelo sucesor declara 1.048.576 |
| Tipos de cuantizacion | STQ (Sushi Trellis Quant) a 2,14 bpw; expertos enrutados calibrados STQ; backbone no-experto y Engram Q5_K; KV en fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (archivo unico de ~279 GiB / ~299 GB) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts derivado de DeepSeek-V4.1-Flash-1017. La cuantizacion STQ (Sushi Trellis Quant) se aplica a los expertos enrutados con pesos calibrados, mientras que el backbone no-experto y el modulo Engram conservan una precision mayor (Q5_K, tomada del cuantizado GGUF de Unsloth). Sobre esa base se parchean in-place los pesos densos sin censura procedentes de la ablacion OBLITERATUS del modelo heretic, de modo que el empaque queda dividido en dos regimenes de precision: expertos muy comprimidos y capas densas a mayor fidelidad.

El runtime `basalt` aporta innovaciones de ejecucion relevantes: pool de KV unificado, KV en fp8, soporte de vision y tool calling, y servidor con API compatible OpenAI y Anthropic. No se publican datos de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO, porque el empaque no entrena, solo cuantiza y modifica pesos.

## Capacidades

- Generacion de texto y razonamiento en un modelo base de tipo MoE.
- Soporte de tool calling y function calling, expuesto a traves de la API compatible con OpenAI.
- Capacidad de vision: entrada de texto e imagen segun declara el modelo sucesor de la misma familia.
- Contexto largo, hasta 262.144 tokens en el ejemplo de arranque local y 1.048.576 en el modelo sucesor.
- Servicio mediante API compatible con OpenAI y con Anthropic Messages.
- Ejecucion local en GPU unica con pool de KV unificado y KV cuantizado en fp8.
- Variante sin censura: los pesos densos han sido abliterados con OBLITERATUS.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar.
- Generacion de codigo en pipelines de CI/CD: expone tool calling por API compatible con OpenAI, lo que permite integrarlo en agentes que ejecutan comandos, abren pull requests o consultan repositorios.
- Analisis de documentos legales y contratos: la ventana larga permite procesar expedientes completos y extraer clausulas con referencias cruzadas.
- Analisis de imagenes en local: la capacidad de vision con salida a texto sirve para transcribir diagramas, capturas de pantalla o documentos escaneados sin salida a servicios en la nube.
- Investigacion con politicas de privacidad estrictas: el modelo se ejecuta en hardware propio, de modo que los datos no salen del entorno, y la ablacion elimina parte de los rechazos que limitan experimentos sobre contenido sensible.
- Agentes multi-paso: el tool calling y el contexto largo permiten planificaciones con decenas de pasos y datos intermedios acumulados.
- Evaluacion comparativa de cuantizaciones: el archivo unico `.basalt` a 2,14 bpw permite medir el coste de calidad frente a variantes a 1,75 y 2,75 bpw del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 146 GiB combinados entre VRAM y RAM del host para mantener todos los pesos activos en memoria sin paginar a SSD. El ejemplo del autor es 96 GiB de RTX PRO 6000 mas 192 GiB de RAM, o 141 GiB de H200 mas 192 GiB de RAM.
- GPU recomendadas: NVIDIA Hopper H200 (sm_90a) o Blackwell B200 (sm_100a), RTX PRO 6000 y RTX 5090 (sm_120), DGX/RTX Spark (sm_121).
- Cabe en GPU de consumo: si, en RTX 5090 o RTX PRO 6000, pero solo combinando VRAM con mas de 192 GiB de RAM del sistema.
- Almacenamiento: unos 279 GiB (299 GB) en SSD NVMe rapido.
- Opciones de despliegue: servidor `basalt` con `serve` y alias de modelo; API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible; el autor declara inferencia rapida en GPU unica con KV en fp8 y pool unificado, sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Basalt-STQ (este) | STQ 2,14 bpw | ~279 GiB | 262.144 local / 1.048.576 en sucesor | MIT | Pesos densos abliterados OBLITERATUS |
| florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt | STQ 1,75 y 2,75 bpw | no disponible | no disponible | MIT | Variantes originales no abliteradas |
| aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt | STQ 2,724 bpw | no disponible | 1.048.576 en API | MIT | Checkpoint 1214, Ampere/Hopper/Blackwell, edicion FP32 opcional |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ | STQ 1,75 y 2,7 bpw | no disponible | no disponible | MIT | Expertos enrutados calibrados, base de esta cuantizacion |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | GGUF UD-Q2_K_XL | no disponible | no disponible | MIT | Formato GGUF del backbone no-experto |

## Limitaciones y advertencias

- Requisito de hardware muy estricto: solo funciona en Hopper (sm_90a), Blackwell (sm_100a, sm_120) o DGX/RTX Spark (sm_121); no hay build documentado para Ampere ni para GPUs anteriores.
- Cuantizacion agresiva a 2,14 bpw: la perdida de calidad frente al modelo base no esta documentada con benchmarks y puede ser notable en tareas sensibles a precision.
- La ablacion de censura puede degradar capacidades de seguridad y aumentar la generacion de contenido danino; el autor la etiqueta explicitamente como `uncensored`.
- Riesgo de alucinacion: como cualquier modelo base de este tamano, no se dispone de evaluaciones de fiabilidad.
- Idiomas soportados no declarados, por lo que el soporte multilingue no esta garantizado.
- Licencia MIT sin restricciones comerciales, pero los avisos de atribucion (`NOTICE`) deben mantenerse y la responsabilidad sobre el contenido generado recae en el usuario.
- Existe un checkpoint mas reciente (1214) recomendado por el propio autor, por lo que este empaque es probablemente una version anterior.
- El archivo `.basalt` de 299 GB exige descarga y almacenamiento considerables; la API hospedada es la alternativa del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Empaque STQ-Basalt upstream: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Pesos abliterados heretic: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Expertos Sushi STQ 1,75 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Expertos Sushi STQ 2,7 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Checkpoint 1214 sucesor: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt
- Repositorio basalt (aesoteric-labs): https://github.com/aesoteric-labs/basalt
- Repositorio basalt (jesdga95): https://github.com/jesdga95/basalt
- Repositorio sushi: https://github.com/beamivalice/sushi
- API hospedada: https://aesoteric.ai
- Documentacion API: https://docs.aesoteric.ai
- Claves API: https://app.aesoteric.ai/keys
