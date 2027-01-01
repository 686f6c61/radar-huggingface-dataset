# IO-AIR/fovea-air

## Resumen

Fovea Air es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por IO-AIR y publicado en Hugging Face bajo licencia MIT. Se construye sobre Ling 3.2 Air de inclusionAI (donante de 124,4 B de parametros) y sustituye cada capa KDA del donante por una "fovea attention" de periferia: un scan delta-rule con chunk-parallel y una cache de escritor que almacena 54,86 bytes por token, 147 veces menos que una KV cache MLA convencional, manteniendo una paridad de 1,0000 frente a la capa donante reemplazada.

El modelo combina 114,1 B de parametros totales con 3,53 B activos por token en una arquitectura de 42 capas (35 de periferia fovea y 7 MLA foveal-center en las capas 5, 11, 17, 23, 29, 35 y 41). El principal atractivo es su sistema de decodificacion especulativa DSolo, entrenado junto con el modelo y empaquetado como adaptador LoRA separado: la pasada de verificacion permanece congelada, de modo que la decodificacion voraz (greedy) produce una salida teoricamente identica a la inferencia sin decodificacion especulativa, reduciendo el coste de las propuestas erroneas solo en tiempo y nunca en calidad.

La relevancia actual reside en que el paquete publico de 48 GB en cuantizacion nf4/int4 permite ejecutar un modelo de clase 120 B en GPUs de 48 GB con offload de CPU, algo que en bf16 (aproximadamente 229 GB) no cabria ni en cuatro H100 de 80 GB. Ademas, la cache por token de 54,86 bytes habilita ventanas de contexto largas en memoria reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con periferia de atencion fovea (scan delta-rule chunk-parallel) y 7 capas MLA foveal-center; torre de vision Qwen3-ViT-family del donante |
| Parametros totales | 114,1 B (tronco 81,43 B residente en GPU + engram de 32,77 B en claves de capa host; donante 124,4 B) |
| Parametros activos | 3,53 B por token |
| Longitud de contexto | 128 K fijados (`max_position_embeddings` 131072); tokenizador del donante capacitado hasta 256 K |
| Tipos de cuantizacion | int4-g64 (despliegue publicado, ~42-48 GB), nf4 (paquete de 48 GB), fp8 (e4m3, 128x128 block scales, ~81 GB, en hoja de ruta); bf16 (no publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del donante) |
| Formato de pesos | safetensors (shards int4-g64); adaptador DSolo draft en `fovea_air_dsolo_draft.safetensors` |

Datos adicionales: 42 capas en total (35 fovea periphery + 7 MLA foveal-center), 39 capas MoE enrutadas con 1024 half-experts x 256 dimensiones, top-8, router hash compilado en int8 (2 cabezas x 4 codigos). Vocabulario de 157.184 tokens (Bailing BPE del donante). Torre de vision de 27 capas con 1,31 B de parametros en BF16. Cache de escritor de 54,86 B/token frente a 8.064 B/token de KV MLA vanilla.

## Arquitectura y entrenamiento

Sobre la base Ling 3.2 Air (MIT, 124,4 B de parametros), Fovea Air reemplaza todas las capas KDA del donante por una periferia de atencion fovea consistente en un scan delta-rule con chunk-parallel y una cache de escritor de 54,86 bytes por token. En la capa 5 se coloca un escritor fovea denso y siete capas MLA foveal-center (5, 11, 17, 23, 29, 35 y 41) conservan la agudeza de la atencion completa en los puntos donde es relevante. El bloque MoE usa 1024 half-experts de 256 dimensiones con enrutamiento top-8 y un router hash compilado en int8 de dos cabezas por cuatro codigos.

El entrenamiento sigue una disciplina de pasada unica: los pesos del donante se convierten primero con verificación de paridad en las 42/42 capas, y despues se realiza una unica pasada de fine-tuning F1 con LoRA hibrido, manteniendo congelados los pesos verbatim del donante. El adaptador de draft DSolo (SoloSpec, LoRA r=16 sobre las proyecciones de atencion) se entrena en la fase B del F1 con la receta v4 (on-policy accepted-prefix masking, perdida TV+CE, prediccion carry, historial WSD y una cabeza de confianza) y se guarda por separado del LoRA de SFT, sin fusionarse nunca en los pesos base. Se activa unicamente dentro del forward del draft mediante hooks con compuertas; la pasada de verificacion y la inferencia normal usan exclusivamente los pesos congelados. El esquema DSpark anade block drafting con anchura programada por confianza, un sesgo de prefijo Markov-head, un tuner de retrieval al estilo AdaSpark y una interfaz de fallback MTP-1. La exactitud de la salida greedy con draft especulativo es una propiedad demostrada: borradores erroneos solo penalizan tiempo, nunca la calidad de la salida.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`, con opcion `enable_thinking`).
- Razonamiento y matematicas, heredados del donante.
- Generacion de codigo y creative coding (el ejemplo de la model card genera una escena three.js).
- Capacidad multimodal image-text-to-text: entrada de imagen y video mediante la torre Qwen3-ViT-family del donante.
- Sin ruta de audio (explicitamente indicado en la model card).
- Decodificacion especulativa integrada con DSolo: draft LoRA activado solo en el forward del draft, sin segundo modelo ni KV cache separada.
- Motor de codigo personalizado (`fovea_air_runtime`, `speculative_fovea_air`, `modeling_fovea_air`) con interfaz `FoveaAirForCausalLM` de estilo transformers.
- Soporte de tool calling y agentes: no disponible (no se menciona en la model card).

## Casos de uso

- Generacion de creative coding de forma local: el modelo puede recibir una peticion en lenguaje natural (por ejemplo, una escena three.js) y producir el codigo en una GPU de 48 GB con la cuantizacion int4 publicada, lo que hace viable el desarrollo iterativo de demos sin depender de una API externa.
- Analisis de imagenes y video en un entorno de inferencia unico: al ser image-text-to-text con torre de vision del donante, permite tareas de descripcion de fotogramas o extraccion de contexto visual en pipelines que ya usan el modelo para texto.
- Razonamiento de contexto largo sobre documentos extensos: la cache de 54,86 B/token y los 128 K de contexto permiten procesar corpus largos en una GPU de 48 GB, donde una cache MLA clasica de 8.064 B/token agotaria la memoria.
- Servicio de generacion de codigo en produccion con cuantizacion fp8: la exportacion planificada de 81 GB es cargable de forma nativa en vLLM (`quant_method: fp8`) sobre dos A100/H100 de 80 GB, con 2x menos memoria y hasta 1,6x de throughput frente a bf16 en GPUs cc>=8.9.
- Aceleracion de inferencia con garantia de calidad: la decodificacion especulativa DSolo con salida greedy identica a la inferencia sin draft es adecuada para entornos donde la reproducibilidad es requisito, como evaluacion automatizada o generacion de codigo en pipelines de CI.
- Investigacion sobre arquitecturas de atencion híbrida: al ser un modelo publicado con codigo de runtime, permite reproducir la verificacion de paridad 42/42 y evaluar el compromiso entre agudeza de atencion y memoria de cache en un modelo de clase 120 B.
- Orquestacion con engram en capa host: el engram de 32,77 B puede mantenerse en CPU mientras el tronco de 81,43 B reside en GPU, util para entornos con VRAM ajustada y memoria de sistema amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo cita como referencia cifras de la familia SoloSpec (2-3x de acceleracion a batch 1) y datos de checkpoint de la receta F1, sin tablas comparativas de MMLU, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco de 81,43 B residente en GPU ocupa aproximadamente 42-48 GB en int4-g64/nf4; el engram completo de 32,77 B reside en la capa host (CPU) y la tabla de engram de lanzamiento de 2 M entradas ocupa <=0,5 GB.
- GPU recomendadas: H100 80 GB (x4 en bf16, x2 en fp8), A100 80 GB (x2 en fp8). Para el paquete int4, GPU de clase RTX 4090 con 48 GB (la model card cita "RTX 4090-class 48 GB").
- Cabe en consumer GPU: si, en GPUs de 48 GB con la cuantizacion int4-g64 publicada; en bf16 (aproximadamente 229 GB) no cabe en GPUs consumer.
- Opciones de despliegue: `fovea_air_runtime.FoveaAirRuntime` (runtime incluido, ruta de carga con paridad real sobre los shards int4-g64); `modeling_fovea_air.FoveaAirForCausalLM` (interfaz de referencia transformers, requiere pesos bf16 des-cuantizados); `speculative_fovea_air.SoloSpecEngine` con `load_draft_adapter`; vLLM con exportacion fp8 planificada (`quant_method: fp8`); Ollama/llama.cpp no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles a nivel de medida propia; la model card cita 2-3x de acceleracion de la familia SoloSpec a batch 1 y hasta 1,6x de throughput frente a bf16 para la exportacion fp8 en GPUs cc>=8.9, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fovea Air (este) | 114,1 B / 3,53 B (MoE) | 128 K | MIT | HF publico, int4-g64 publicado, fp8 en hoja de ruta |
| Ling 3.2 Air (donante) | 124,4 B / no disponible | no disponible | MIT | HF publico (`inclusionAI/Ling-3.2-air`) |
| Alternativas de clase 120B MoE | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo donante Ling 3.2 Air, del que Fovea Air hereda tokenizador y base de pesos, reduce parametros totales de 124,4 B a 114,1 B y anade la periferia fovea y la decodificacion especulativa DSolo. No se han encontrado en la informacion proporcionada datos de rendimiento comparado con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El paquete bf16 no se publica: el tronco de 81,43 B en bf16 (aproximadamente 229 GB totales con el engram) no cabe en GPUs de 48 GB, y la model card es explicita al respecto.
- El paquete int4 publicado debe cargarse con el runtime incluido (`fovea_air_runtime`) para garantizar la paridad real; la interfaz `FoveaAirForCausalLM` exige bf16, por lo que no sirve directamente sobre los shards int4.
- La cuantizacion fp8 (e4m3) esta marcada como parte de la hoja de ruta, no como disponible en la entrega inicial.
- No hay soporte de audio en ninguna modalidad.
- Los idiomas soportados no estan especificados en la informacion disponible.
- Sesgos conocidos: no se documenta ningun analisis de sesgos en la model card.
- Riesgo de alucinacion: no se documenta evaluacion especifica, aunque al ser un modelo generativo de clase 120 B con decodificacion voraz reproducible, la exactitud del draft no corrige errores del modelo de verificacion.
- La salida greedy con incorporacion de decodificacion especulativa es identica a la salida greedy sin ella solo bajo decodificacion voraz; no se garantiza en muestreo estocastico.
- El engram de capa host (32,77 B de parametros en claves de capa host) y la tabla de lanzamiento de 2 M entradas añaden complejidad operativa: la tabla completa de capa host no forma parte de la descarga.
- La arquitectura fovea y el router hash compilado son propietarios de IO-AIR, por lo que la portabilidad a vLLM/SGLang requiere trabajo de integracion adicional.
- Licencia MIT: permita uso comercial, pero conviene revisar las condiciones de atribucion del modelo donante incluidad de Ling 3.2 Air.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IO-AIR/fovea-air
- Modelo donante: https://huggingface.co/inclusionAI/Ling-3.2-air
- Paper Fovea Air: https://arxiv.org/abs/2612.23239
- Paper DSolo / decodificacion especulativa: https://arxiv.org/abs/2607.05147
