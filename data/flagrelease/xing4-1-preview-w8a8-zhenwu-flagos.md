# FlagRelease/Xing4.1-Preview-W8A8-zhenwu-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por FlagRelease, perteneciente a la familia Xingchen Semantic Large Model. Está disenado especificamente para programacion de agentes y tareas complejas de horizonte largo, con un total de 285.000 millones de parametros y aproximadamente 17.000 millones activados por token. Incorpora una ventana de contexto nativa de 1 millon de tokens, lo que lo situa en la categoria de modelos de contexto extendido orientados a flujos de trabajo documentales y de investigacion profunda.

La arquitectura emplea MLA (Multi-head Latent Attention) para representacion comprimida de KV y DSA (DeepSeek Sparse Attention) con atencion dispersa, sobre un backbone Transformer de 45 capas, 42 de las cuales son capas MoE. Cada token selecciona 8 expertos de 256 enrutados mas 1 experto compartido. Soporta conmutacion de modo de razonamiento (thinking mode), tool calling y salida estructurada.

Esta publicacion concreta es una adaptacion de FlagOS, un stack de software de sistema completamente open source que unifica las capas de modelo, sistema y chip para permitir un flujo de trabajo "desarrolla una vez, ejecuta en cualquier sitio" sobre aceleradores de IA diversos. La version W8A8-zhenwu-FlagOS esta cuantizada a INT8 (pesos y activaciones) y optimizada para el hardware PPU-ZW810E de 96 GB, ampliando las opciones de despliegue de inferencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y DSA (atencion dispersa) |
| Parametros totales | 286.548.019.456 (285B) |
| Parametros activos | ~17B por token |
| Longitud de contexto | 1M tokens (nativo); despliegue de referencia con max-model-len 8192 |
| Tipos de cuantizacion | INT8 W8A8 (`compressed-tensors` / `int-quantized` / `w8a8_channel_token`) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (46 shards, 294,8 GB), custom_code |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer de 45 capas con hidden size de 4096 y 128 cabezas de atencion. Emplea MLA con `kv_lora_rank=512`, `qk_nope=128`, `qk_rope=64`, `v_head=128` y `q_lora=1536`, lo que reduce la huella de la cache KV frente a atencion multi-cabeza tradicional. La atencion es de tipo DSA (DeepSeek Sparse Attention) con `index_topk=2048`, introduciendo dispersion en el calculo de atencion para manejar contextos muy largos de forma eficiente. La capa MoE cuenta con 256 expertos enrutados, seleccionando top-8 por token, mas 1 experto compartido. El vocabulario es de 131072 tokens e incluye una capa MTP (Multi-Token Prediction), lo que habilita tecnicas de decodificacion especulativa.

La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si hubo fases de RLHF o DPO. Se indica que la serie Xing 4 fue entrenada sobre plataformas de computo totalmente domesticas. La adaptacion FlagOS no modifica los pesos originales, sino que proporciona un stack de inferencia (vLLM 0.32.0 con plugin FlagOS, FlagGems 5.5.0) validado contra el stack nativo de Nvidia, con verificacion de consistencia en benchmarks publicos.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento (thinking mode) conmutable.
- Programacion de agentes y tareas de horizonte largo (long-horizon complex tasks).
- Tool calling y function calling para integracion con herramientas externas.
- Salida estructurada (structured output) para pipelines que requieren JSON u otros formatos validables.
- Generacion de codigo y asistencia en desarrollo de software.
- Flujos de trabajo ofimaticos multi-paso y escenarios empresariales intensivos en documentos.
- Investigacion profunda (in-depth research) sobre corpus extensos gracias al contexto de 1M tokens.
- Capacidades multilingues limitadas a chino e ingles segun la model card.
- Soporte de decodificacion especulativa mediante capa MTP.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana nativa de 1M tokens, manteniendo el hilo de conversaciones extensas y recuperando informacion de turnos anteriores sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, lo que permite integrarlo en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas de build y test de forma autonoma.
- Agentes de automatizacion ofimatica: adecuado para flujos multi-paso que combinan lectura de documentos, extraccion de datos y generacion de informes, aprovechando el modo de razonamiento y la salida estructurada.
- Investigacion documental profunda: con 1M tokens de contexto puede procesar corpus extensos (contratos, expedientes, literatura tecnica) y responder preguntas que requieren sintesis de multiples fuentes en una sola pasada.
- Asistente de analisis financiero o legal: escenarios intensivos en documentos donde el modelo debe cruzar referencias entre decenas de archivos y producir resumenes estructurados.
- Despliegue soberano sobre hardware no Nvidia: la adaptacion FlagOS permite ejecutar el modelo sobre PPU-ZW810E de 96 GB en configuracion TP8, util para organizaciones que requieren stacks de computo domesticos o alternativos.
- Backend de agentes con tool calling en produccion: mediante servidor compatible con la API de OpenAI (`/v1/chat/completions`), puede integrarse en orquestadores de agentes existentes sin cambios de codigo en el cliente.

## Benchmarks y rendimiento

| Metrica | Xing4.1-Nvidia-Origin | Xing4.1-T-Head-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 96,00 |
| GPQA_Diamond | 89,58 | 86,87 |

Los datos comparan el stack nativo de Nvidia frente al stack FlagOS sobre el mismo modelo. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: el repo pesa 294,8 GB en INT8 W8A8, distribuido en 46 shards. La configuracion de referencia emplea 8 aceleradores PPU-ZW810E de 96 GB (TP8), es decir, 768 GB de memoria agregada.
- GPU recomendadas: PPU-ZW810E 96GB x8 (configuracion validada). No se documenta soporte validado para A100, H100 ni RTX 4090 en esta publicacion.
- No cabe en GPU de consumo: los 285B parametros en INT8 requieren al menos ~295 GB de pesos, muy por encima de cualquier GPU consumer.
- Opciones de despliegue: vLLM 0.32.0 con plugin FlagOS (`vllm-plugin-FL`), FlagGems 5.5.0, imagen Docker `harbor.baai.ac.cn/flagrelease-public/285b-zhenwu810e-c147:xing4.1-1125-w8a8-ppu-v032-20261201` (68,1 GB). Scripts `launch_graph.sh` (PIECEWISE, verificado) y `launch_eager.sh`.
- Parametros de servicio por defecto: TP8, block-size 64, max-model-len 8192 (ajustable), max-num-seqs 8, gpu-memory-utilization 0,85, cudagraph_mode PIECEWISE, sin prefix caching.
- Cache KV: 928.192 tokens en la configuracion de referencia; concurrencia maxima de 113,30x para peticiones de 8192 tokens.
- Requisitos de host: memoria del sistema >= 2 TB, disco >= 300 GB, Alibaba Cloud Linux 3 (kernel 5.10.134), driver 2.1.1-rbd225.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.1-Preview (esta ficha) | 285B | ~17B | 1M | Apache 2.0 | Hugging Face / ModelScope |
| DeepSeek-V3 (referencia arquitectonica) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Modelos MoE de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks frente a modelos alternativos en la informacion proporcionada. La unica comparacion disponible es interna (stack Nvidia frente a stack FlagOS) y se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de factualidad; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas de investigacion profunda.
- Sesgos: no se documentan evaluaciones de sesgo ni composicion del dataset de entrenamiento, lo que impide auditar sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo incluye `custom_code`, por lo que conviene revisar las dependencias del codigo personalizado antes de desplegar en produccion.
- Hardware: la adaptacion esta validada unicamente sobre PPU-ZW810E con el stack FlagOS; el soporte en otras GPU no esta documentado en esta publicacion.
- Contexto: aunque el modelo soporta 1M tokens de forma nativa, la configuracion de despliegue de referencia arranca con max-model-len 8192, por lo que es necesario ajustar parametros para aprovechar el contexto completo.
- Despliegue: la imagen oficial usa `ENTRYPOINT=["entrypoint"]`, por lo que requiere `--entrypoint /bin/bash`; los pesos se montan en modo solo lectura desde `/mnt`.
- Madurez: el modelo es una version "Preview" con 44 descargas y 0 likes en el momento de la ficha, lo que sugiere ecosistema y validacion comunitaria limitados.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-zhenwu-FlagOS
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Xing4.1-Preview-W8A8-zhenwu-FlagOS`
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/285b-zhenwu810e-c147:xing4.1-1125-w8a8-ppu-v032-20261201`
- AnythingLLM (integracion cliente): https://anythingllm.com/
- FlagOS (stack de software): no disponible enlace directo en la informacion proporcionada
- Paper o blog del modelo Xing4.1-Preview: no disponible en la informacion proporcionada
