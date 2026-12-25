# Akshaymp/Muse-Glimmer-1.5-30B-OpenFrontier-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-OpenFrontier-MLX-4bit es una cuantizacion MLX de 4 bits en precision mixta del modelo Akshaymp/Muse-Glimmer-1.5-30B-OpenFrontier, un ajuste afinado de Muse-Glimmer-1.5-30B (propiedad del autor meta-models) mediante un pipeline de cuatro etapas: SFT, DPO, GRPO offline y GRPO online/RLVR sobre el dataset aimar00/OpenFrontier-10K. El modelo esta pensado para su ejecucion en hardware de Apple Silicon usando el framework MLX.

La cuantizacion emplea el esquema oQ4e, con coincidencia exacta de 2.272 claves de tensor frente a la referencia mlx-community/Muse-Glimmer-1.5-30B-oQ4e, y un total de 19,173 GiB repartidos en cinco shards de safetensors. Se distribuye bajo licencia Apache 2.0, la misma del modelo base referenciado.

El modelo resulta relevante porque demuestra una cuantizacion conforme al esquema oficial oQ4e ejecutable en Apple Silicon con buenas cifras de contexto largo (needle gate superado hasta 28.000 tokens) y rendimiento de decodificacion sobre M5 Pro, manteniendo el encoder de vision en precision completa mientras cuantiza los modulos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de vision y modulos cuantizados en precision mixta (esquema MLX). El detalle de bloques, atencion y capas no esta disponible en la informacion proporcionada |
| Parametros totales | No disponible como cifra explicita; el identificador indica 30B, pero el recuento no ha sido verificado |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible como maximo oficial; el modelo supera pruebas de aguja hasta 28.000 tokens con el runtime oMLX |
| Tipos de cuantizacion | 4 bits en precision mixta con group_size=64; 418 modulos cuantizados: 315 a 4 bits, 98 a 5 bits, 5 a 6 bits; 1.018 tensores sin cuantizar en BF16 (normas y torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx), cinco shards, 19,173 GiB en total; cuantizacion oQ4e |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal con torre de vision, según se desprende de la referencia a tensores de vision no cuantizados (`skip_vision_encoder` afecta a 3,59 GB de RAM). El modelo base es Muse-Glimmer-1.5-30B, de meta-models. El ajuste OpenFrontier se realizo en cuatro fases sobre el dataset OpenFrontier-10K: SFT seguido de DPO, despues GRPO offline y finalmente GRPO online con RLVR. La model card indica que el SFT de OpenFrontier-10K usa `reasoning_effort='xhigh'`, lo que influye en el numero de tokens de razonamiento necesarios.

La innovacion principal de esta version es la cuantizacion MLX en precision mixta, con paridad exacta de claves contra el esquema oQ4e oficial (2.272/2.272). El runtime recomienda decodificacion especulativa (DFlash-2 con el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant`) y prefilling a 8 bits (`oQ A8`), lo que incrementa el rendimiento frente a BF16 en un factor de 2,2 a 2,5 en prefill. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo otras tecnicas como RLHF adicional.

## Capacidades

- Generacion de texto y codigo: la model card reporta resultados de HumanEval Hard con etiqueta de razonamiento `high` (9/10 tareas).
- Razonamiento: el SFT usa `reasoning_effort='xhigh'` y el modelo produce cadenas de razonamiento; se requiere `max_tokens` generoso por turno (8.192-16.384) en tareas de agente multi-turno.
- Vision: el modelo conserva la torre de vision sin cuantizar; el runtime permite desactivarla (`skip_vision_encoder=true`) para reducir 3,59 GB de RAM en inferencia de texto.
- Contexto largo: supera la prueba de aguja en 23.000 tokens (40,05 s) y 28.000 tokens (42,29 s).
- Uso como agente: el traza de agente reporta 123,3 tok/s en pico y 96,0% de tasa de aceptacion en decodificacion especulativa.
- No hay informacion sobre tool calling, function calling ni capacidades multilingues especificas.

## Casos de uso

- Generacion de codigo en Mac con Apple Silicon: el modelo, cuantizado a 4 bits con MLX, se ejecuta con 22,72 GB de RAM en M5 Pro de 48 GB, permitiendo asistencia de codigo local sin GPU dedicada.
- Razonamiento de contexto largo con documentos extensos: con needle gate validado hasta 28.000 tokens, puede resumir o consultar informes tecnicos y repositorios completos en una sola ejecucion.
- Pipelines de agentes multi-turno: la decodificacion especulativa con DFlash-2 y la tasa de aceptacion de 96,0% lo hacen viable para agentes que encadenan varias llamadas dentro de una sesion de MLX.
- Aplicaciones de vision y texto con torre de vision habilitada: la torre de vision permanece en BF16, por lo que es adecuado cuando se necesita procesar imagenes, aunque sin cuantizar completamente el modelo.
- Evaluacion de modelos ajustados con RLVR: sirve como referencia cuantizada para reproducir resultados de HumanEval Hard del modelo OpenFrontier en entornos Apple.
- Despliegue local en estaciones de trabajo de desarrolladores: el requisito de RAM de 22,72 GB con `skip_vision_encoder` permite correrlo en equipos con 32 GB o mas de memoria unificada.

## Benchmarks y rendimiento

Datos reportados en la model card sobre Apple Silicon M5 Pro 48 GB con oMLX v0.8.8, DFlash-2 y prefill oQ A8:

| Metrica | Valor | Notas |
|---|---|---|
| HumanEval Hard (10 tareas, etiqueta `high`) | 9/10 (90%) | Base oQ4e: 7/10 (70%) |
| Tiempo de pared y tokens de razonamiento en eval | 291,2 s / 1.924 rtok | 2,05x mas rapido, 13,6x menos rtok, 1 truncamiento frente a 8 |
| Prefill (1K / 4K / 12K, oQ A8) | 583,8 / 665,3 / 675,7 tok/s | +12-14% frente a oQ4e base; 2,2-2,5x frente a BF16 |
| Decodificacion en regimen estable (caliente) | 24,7 prose / 38,2 code tok/s | Pico de 123,3 tok/s en traza de agente (96,0% de aceptacion) |
| RAM de ejecucion (solo texto) | 22,72 GB | -3,59 GB con `skip_vision_encoder=true`, 0 MB de swap |
| Long-Context Needle Gate | PASS (3/3) | Verificado a 23K (40,05 s) y 28K (42,29 s) tokens |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM para inferencia: 22,72 GB con `skip_vision_encoder=true`; el repo pesa 19,173 GiB en shards safetensors.
- GPUs compatibles: disenado para Apple Silicon (testeado en M5 Pro de 48 GB). No consta soporte para CUDA (A100, H100, RTX 4090) por formato MLX.
- Equipo aconsejable: Apple Silicon con 32 GB o mas de memoria unificada; 48 GB si se mantiene la torre de vision activa y se usan ajustes de DFlash-2.
- Opciones de despliegue: runtime oMLX v0.8.8 con DFlash-2 y prefill a 8 bits (`a8_prefill_enabled: true`, `a8_prefill_min_tokens: 128`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no compatibles con MLX directamente).
- Latencia y throughput: ver tabla de benchmarks (prefill 583,8-675,7 tok/s; decodificacion 24,7-38,2 tok/s en regimen estable; pico 123,3 tok/s con decodificacion especulativa en agente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OpenFrontier-MLX-4bit (este) | ~30B (identificador; no verificado) | Hasta 28K validado | HumanEval Hard 9/10; 19,173 GiB | Apache 2.0 | Hugging Face, formato MLX |
| mlx-community/Muse-Glimmer-1.5-30B-oQ4e | ~30B | No disponible | HumanEval Hard 7/10; referencia del esquema oQ4e | No disponible en la informacion | Hugging Face, MLX |
| Akshaymp/Muse-Glimmer-1.5-30B-OpenFrontier (original sin cuantizar) | ~30B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base meta-models) | ~30B | No disponible | No disponible | No disponible | Referenciado como base |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni de VRAM a partir del identificador de 30B.
- Solo es ejecutable en Apple Silicon con MLX; no hay pesos para CUDA ni rutas de despliegue estandar como vLLM o llama.cpp.
- No se han publicado evaluaciones sobre idiomas distintos del ingles; no se puede garantizar calidad en castellano.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad en contexto largo mas alla de la prueba de aguja.
- La cuantizacion de 4 bits en precision mixta reduce la precision numerica de los modulos de texto; la torre de vision queda en BF16, pero el impacto sobre tareas de razonamiento complejo no esta cuantificado en la informacion disponible.
- En uso como agente multi-turno es necesario dotar de `max_tokens` alto por turno (8.192-16.384) porque el entrenamiento usa `reasoning_effort='xhigh'`; con valores bajos se degrada el rendimiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de produccion, ya que no se detallan en la informacion proporcionada.
- Advertencia sobre el autor: el repo registra 0 descargas y 0 likes; su calidad y soporte comunitario no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akshaymp/Muse-Glimmer-1.5-30B-OpenFrontier-MLX-4bit
- Modelo base ajustado (referencia): https://huggingface.co/Akshaymp/Muse-Glimmer-1.5-30B-OpenFrontier
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Cuantizacion oQ4e de referencia: mlx-community/Muse-Glimmer-1.5-30B-oQ4e (ruta inferida de la model card; no se ha verificado la URL)
- Repositorio de metodologia de optimizacion: https://github.com/sybil-solutions/inference-optimisation-skill
