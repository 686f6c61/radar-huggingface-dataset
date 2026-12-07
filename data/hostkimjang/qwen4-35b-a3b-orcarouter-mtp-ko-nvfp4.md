# hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4

## Resumen

Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4 es una compilación comunitaria publicada por el usuario hostkimjang sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parámetros totales en pesos safetensors. El autor parte del checkpoint abliterated de orcarouter, fusiona un adaptador LoRA de corrección del coreano (LPFchan) en la capa `lm_head` y exporta los expertos enrutados en cuantización ModelOpt W4A16 NVFP4 con grupo de tamaño 16, manteniendo en BF16 las capas densas, Engram/PLE, `lm_head`, la torre de visión y los tensores MTP.

El modelo resuelve un problema muy concreto: ofrecer una variante lista para servir en vLLM sobre A100 con backend Marlin MoE, con salida en coreano corregida y con el parser de tool calling arreglado (el fix referenciado como HF #7) para que una línea `</parameter>` incrustada dentro de un argumento de herramienta no rompa el parseo. Incorpora además los 31 tensores MTP en BF16 procedentes de OrcaRouter (revisión `4ef6fe6`), de los cuales 28 coinciden por SHA-256 con el checkpoint oficial de Qwen.

Es relevante ahora porque combina tres piezas que rara vez aparecen juntas en un solo repo: cuantización NVFP4 verificada con auditoría de espacio de pesos, predicción multi-token (MTP) preservada en BF16 y capacidades multimodales imagen-texto con 333 tensores de visión. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida: capas `linear_attn` y `full_attn` alternadas; incluye MTP y torre de visión |
| Parametros totales | 56.823.261.843 (pesos safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero la model card no desglosa el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ModelOpt W4A16 NVFP4 (grupo 16) en expertos enrutados; BF16 en capas densas, Engram/PLE, `lm_head`, visión y MTP; exportación hermana en Block-128 FP8 |
| Idiomas soportados | coreano (ko), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit, modelopt) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas que alternan atención lineal (`linear_attn`) y atención completa (`full_attn`), según el desglose por capa de la auditoría. Los expertos enrutados se cuantizan a W4A16 NVFP4 con grupo de 16 y se sirven en A100 mediante el backend Marlin MoE de vLLM. El resto de componentes (proyecciones densas, `lm_head`, Engram/PLE, visión y MTP) permanece en BF16. Se incluyen 333 tensores BF16 de visión y los 31 tensores `mtp.*`.

El entrenamiento original corresponde al modelo base Qwen4-35B-A3B (no documentado en la información disponible). Sobre esa base, el autor aplica tres transformaciones: sustitución del backbone por el checkpoint abliterated de OrcaRouter en BF16, fusión del adaptador LoRA rank-24 de LPFchan (revisión `1807ec86`) en `lm_head.weight` a escala 1.0 para corregir la salida en coreano, y el fix del parser de tool calling en `encoding_qwen4.py` y `qwen4_detector.py` mediante el lookahead `(?=\r?\n<parameter=|\s*$)`. La auditoría de espacio de pesos compara los expertos desquantizados con el maestro BF16 en las 40 capas, muestreando 32 de 256 expertos por capa (semilla `20261206`) sobre `gate_proj`, `up_proj` y `down_proj`, con 4.026.531.840 pesos por formato.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con corrección específica del `lm_head` para coreano.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text, 333 tensores de visión).
- Tool calling / function calling con parser corregido para argumentos que contienen líneas `</parameter>` incrustadas.
- Predicción multi-token (MTP) con 31 tensores preservados en BF16, útil para decodificación especulativa.
- Capacidades multilingües declaradas (ko, en, multilingual).
- Variante abliterated (sin rechazos del alignment original), orientada a usos sin censura.
- Razonamiento multi-paso y uso como agente, derivado del modelo base (no verificado en la información disponible).

## Casos de uso

- Servicio de inferencia en A100-80GB con vLLM: la cuantización W4A16 NVFP4 con backend Marlin MoE reduce la huella de los expertos enrutados y permite servir el modelo en una sola GPU de 80 GB, manteniendo calidad verificada (coseno 0.9955 sobre expertos).
- Asistentes en coreano: la fusión del adaptador LPFchan en `lm_head` corrige la salida en coreano, lo que lo hace adecuado para atención al cliente y generación de contenido en ese idioma.
- Pipelines de agentes con tool calling: el fix del parser permite pasar argumentos de herramienta que contengan líneas `</parameter>` sin romper el parseo, escenario habitual en herramientas que devuelven XML o plantillas.
- Procesamiento de documentos con imagen: la torre de visión en BF16 permite tareas image-text-to-text como descripción de capturas, extracción de datos de formularios escaneados o respuesta a preguntas sobre figuras.
- Decodificación especulativa: los 31 tensores MTP en BF16 habilitan la predicción multi-token para acelerar la generación en producción.
- Investigación sobre cuantización: la auditoría de espacio de pesos (SQNR, similitud coseno, error L2 relativo por capa) sirve como referencia reproducible para validar exportaciones NVFP4 frente a FP8.
- Fine-tuning posterior sobre la variante abliterated: al estar en Apache 2.0 y conservar capas densas en BF16, es una base para ajustes que requieran ausencia de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente una auditoría de espacio de pesos:

| Formato | SQNR (dB) | Similitud coseno | Error L2 relativo |
|---|---:|---:|---:|
| Block-128 FP8 | 31.550 | 0.999650 | 0.026455 |
| W4A16 NVFP4 | 20.479 | 0.995522 | 0.094636 |

La auditoría reporta además 157 tensores no cuantizados bit a bit idénticos al maestro BF16 en ambas exportaciones (1.825.494.640 elementos, diferencia absoluta máxima cero), cubriendo 80 proyecciones densas, `lm_head.weight`, los 31 tensores MTP y 45 tensores de visión muestreados. La model card menciona tablas de benchmark en vivo sobre A100-80GB, pero el texto está truncado y no se incluyen resultados.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 67,4 GB; con W4A16 NVFP4 en expertos y BF16 en el resto, el peso en memoria ronda los 60-70 GB, por lo que encaja en una A100-80GB. No se dispone de cifra exacta de VRAM en inferencia.
- GPU recomendadas: A100-80GB (backend Marlin MoE validado por el autor), H100-80GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) por el tamaño del checkpoint; no se documenta ninguna variante GGUF para consumer.
- Despliegue: vLLM es el runtime objetivo declarado (tag `vllm`, backend Marlin MoE). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4 | 56.823.261.843 | no disponible | W4A16 NVFP4 + BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | no disponible (adaptador LoRA) | no disponible | LoRA | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce un error L2 relativo de 0.0946 en los expertos enrutados, muy superior al 0.0265 de FP8; puede degradar tareas sensibles a precisión fina.
- El modelo es una variante abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido inapropiado sin filtro. Requiere moderación externa en producción.
- El ajuste de coreano se aplica solo en `lm_head` (adaptador rank-24 a escala 1.0); no hay garantía de corrección en otras capas ni en idiomas distintos del coreano e inglés.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad.
- Longitud de contexto no documentada; no se puede planificar el truncado sin consultar la config del modelo base.
- El repo tiene 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-07): no hay validación de la comunidad ni historial de uso.
- El fix del parser y los tensores MTP dependen de revisiones concretas (`4ef6fe6`, `849378c8`, `1807ec86`); cambios en el modelo base pueden invalidar la reproducibilidad.
- La model card está truncada y no incluye los benchmarks A100 prometidos; el rendimiento real en producción no está verificado.
- Aunque la licencia es Apache 2.0, el modelo base y los checkpoints intermedios pueden arrastrar condiciones adicionales; conviene revisar el LICENSE del modelo base antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Adaptador LoRA de coreano: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
