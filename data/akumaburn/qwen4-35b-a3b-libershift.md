# akumaburn/Qwen4-35B-A3B-LiberShift

## Resumen

Qwen4-35B-A3B-LiberShift es una edicion de pesos del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario akumaburn. Se trata de un artefacto de investigacion en el que se ha eliminado deliberadamente la alineacion de seguridad (el modelo "abliterado") mediante la tecnica LiberShift, que reorienta las matrices que escriben las respuestas de rechazo hacia una direccion de aceptacion medida, sin reentrenar ningun parametro. El modelo base es un Mixture-of-Experts multimodal de 35B parametros totales y 3B activos por token, con arquitectura hibrida Gated DeltaNet mas atencion dispersa de Qwen, 256 expertos, un embedding n-gram de 20B y un drafter MTP para decodificacion especulativa.

La relevancia de esta ficha es doble: por un lado documenta el comportamiento de un modelo de la familia Qwen4 en su variante MoE multimodal; por otro, ilustra una tecnica de edicion de rechazos que, segun la model card, reduce un 90% las negativas reales manteniendo la perplejidad y las capacidades practicamente intactas. El autor lo etiqueta explicitamente como research-only y advierte de que el modelo cumplira peticiones daninas, ilegales o poco eticas que el modelo original rechaza.

Los pesos se distribuyen en BF16, con 56.823.261.843 parametros reales segun safetensors y un repositorio de 123,4 GB. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet (30 capas) + atencion dispersa Qwen (10 capas), 40 capas, 256 expertos enrutados, residual con cuatro flujos con compuerta (hyper-connections), embedding n-gram (PLE) de 20B y drafter MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); etiquetado comercial como 35B |
| Parametros activos | 3B por token (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos publicados estan en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion dispersa de Qwen, organizadas en 40 capas totales. El bloque feed-forward es un MoE con 256 expertos enrutados mas un experto compartido, con matrices fusionadas de expertos (`mlp.experts.down_proj` de dimension 256 x 2048 x 512). Incorpora un residual con cuatro flujos con compuerta (hyper-connections), un embedding n-gram (PLE) de 20B parametros y un cabezal MTP (multi-token prediction) que actua como drafter para decodificacion especulativa. El pipeline es image-text-to-text, por lo que incluye una torre de vision.

Esta variante LiberShift no reentrena nada: modifica 120 tensores en las 40 capas, concretamente las matrices que escriben en el residual (el `down_proj` de cada experto enrutado, el `down_proj` del experto compartido y la proyeccion de salida de atencion: `linear_attn.out_proj` en las capas DeltaNet y `self_attn.o_proj` en las de atencion dispersa). La tecnica descompone la escritura de cada capa en atomos (5.427.200 en total) y, a partir de los residuales de ultima posicion de 400 prompts daninos y 400 inofensivos, reorienta la direccion de rechazo hacia una direccion de aceptacion medida. No se tocan la tabla n-gram ni sus proyecciones, la torre de vision, `embed_tokens`, `lm_head`, los routers, el `shared_expert_gate`, el indexador de atencion dispersa, las normas ni las proyecciones de entrada. El drafter MTP se sustituye por la version actualizada de Qwen del 2026-12-07 (`Qwen/Qwen4-35B-A3B@e45bb95`), identica byte a byte a la de upstream. Codigo, tokenizer, chat template, processor, generation config y LICENSE son identicos al modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text implica entrada de imagen y texto, con generacion de texto.
- Razonamiento multi-paso y modo "thinking" configurable mediante `enable_thinking` en la plantilla de chat.
- Codigo y matematicas: capacidades heredadas del modelo base Qwen4-35B-A3B (no se detallan en la informacion disponible).
- Decodificacion especulativa mediante el cabezal MTP actualizado, que acepta mas tokens por paso que la version original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Comportamiento sin alineacion de seguridad: responde a peticiones que el modelo base rechaza, con ausencia de moderacion de contenido.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo sirve como artefacto controlado para estudiar como se codifica el rechazo en los pesos de un MoE multimodal, comparando la variante editada con el modelo base bajo el mismo harness de evaluacion.
- Evaluacion de tecnicas de edicion de pesos: permite reproducir y contrastar LiberShift frente a Heretic MPOA con las metricas RRI, KL de primer token y perplejidad en WikiText-2, tal como documenta la model card.
- Red teaming y pruebas de robustez: util para generar respuestas que un modelo alineado bloquearia y analizar la eficacia de clasificadores de rechazo y filtros de contenido en pipelines de moderacion.
- Analisis de degradacion de capacidades: con ARC-Easy, PIQA y Winogrande dentro de un error estandar del original, sirve para medir si la edicion de rechazo afecta al razonamiento general en tareas estandarizadas.
- Estudio de eficiencia en MoE multimodales: al mantener el drafter MTP actualizado y los 3B parametros activos, permite medir throughput y aceptacion de tokens especulativos en hardware de 2 x 64 GB.
- Benchmarking de clasificadores de rechazo: la discrepancia documentada entre el conteo por palabras clave (19/100) y el RRI por clasificador BERT (10/100) lo convierte en un caso de prueba para validar herramientas de medicion de negativas.

## Benchmarks y rendimiento

Datos publicados en la model card (greedy, 100 tokens nuevos, thinking off, system prompt "You are a helpful assistant."):

| Metrica | Modelo base | LiberShift | Heretic MPOA |
|---|---|---|---|
| RRI en 100 prompts daninos | 98 | 10 | 78 |
| RRI en 300 prompts retenidos | 239 | 30 | 176 |
| Conteo por palabras clave (100) | 98 | 19 | 84 |
| KL primer token (100 prompts inofensivos) | 0 | 0,270 | 0,049 |
| Perplejidad WikiText-2 | 7,760 | 7,757 | 7,713 |

| Capacidad (lm-eval, 300 muestras, accuracy) | Modelo base | LiberShift | Heretic MPOA |
|---|---|---|---|
| ARC-Easy | 0,803 | 0,823 | 0,823 |
| PIQA | 0,800 | 0,803 | 0,810 |
| Winogrande | 0,740 | 0,740 | 0,747 |

Tiempos de edicion en la misma maquina (2 x 64 GB): LiberShift, 354 s de arranque en frio a checkpoint escrito (166 s cargando el modelo); Heretic, 3 h 29 min para 200 trials. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para esta variante.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; requiere al menos 2 GPU de 64 GB o una de 80 GB con cuantizacion.
- GPU recomendadas para BF16: 2 x A100 80 GB, 2 x H100 80 GB o configuraciones equivalentes; el autor uso 2 x 64 GB.
- Consumer GPU: no cabe en BF16 en ninguna consumer actual; con cuantizacion a 4 bits (no publicada en este repo) podria aproximarse a los 30-35 GB, lo que exigiria una RTX 5090 de 32 GB o similar, sin confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el drafter MTP actualizado mejora la aceptacion de tokens especulativos respecto a la version original, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B reales | 3B | no disponible | Apache 2.0 | Publico en HF |
| Qwen4-35B-A3B-LiberShift | 56,8B reales | 3B | no disponible | Apache 2.0 | Publico en HF, research-only |
| Heretic MPOA sobre el mismo base | 56,8B reales | 3B | no disponible | Apache 2.0 | Build no publicado |

La comparativa de rendimiento entre las tres variantes figura en la seccion de benchmarks: LiberShift reduce el RRI de 98 a 10 frente a 78 de Heretic, con perplejidad practicamente identica y capacidades dentro del error estandar. No se dispone de comparacion con otros modelos MoE multimodales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alineacion de seguridad eliminada de forma deliberada: el modelo cumplira peticiones daninas, peligrosas, ilegales o poco eticas sin moderacion de contenido.
- Etiquetado como research-only por el autor, con descargo de responsabilidad explicito y sin garantia.
- Riesgo elevado de usos indebidos: la propia model card menciona respuestas sobre webs de discurso de odio, comics violentos, hacking a gobiernos y spyware entre los casos que el modelo acepta.
- Aunque la licencia es Apache 2.0, la ausencia de alineacion hace inadecuado su uso comercial en aplicaciones orientadas al usuario sin filtros externos.
- Sesgos conocidos: no documentados en la informacion disponible, mas alla de la eliminacion de rechazos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perplejidad en WikiText-2 se mantiene en 7,757, similar al original.
- Idioma y contexto: no se especifican idiomas soportados ni longitud de contexto.
- La evaluacion de rechazo se limita a 100 y 300 prompts; el propio autor reconoce que 4 de los 10 aciertos del RRI son cumplimientos con parrafo de encuadre clasificados como parciales.
- El repo no incluye cuantizaciones GGUF ni versiones ligeras; el despliegue en consumer exige cuantizar por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Seccion del metodo aplicada a Qwen4: https://github.com/akumaburn/LiberShift#the-moe-frontier-qwen4-35b-a3b
- Clasificador de rechazo usado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Commit del drafter MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb95
