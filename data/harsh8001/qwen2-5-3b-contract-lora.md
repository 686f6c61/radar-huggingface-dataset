# harsh8001/qwen2.5-3b-contract-lora

## Resumen

El modelo `harsh8001/qwen2.5-3b-contract-lora` es un adaptador LoRA de precisión FP16 (114,25 MB) entrenado sobre `Qwen/Qwen2.5-3B-Instruct` para extracción estructurada en JSON y respuesta a preguntas con fundamento (grounded QA) sobre contratos comerciales de tipo MSA (Master Services Agreement) y SLA (Service Level Agreement) de SaaS. Lo publica el usuario harsh8001 en Hugging Face bajo licencia Apache 2.0 y está orientado a un único idioma: inglés.

El adaptador se diseñó para ejecutarse en GPUs de 4 GB de VRAM, como una RTX 2050, usando los pesos base cuantizados en 4 bits NF4 (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`). Incorpora un esquema de extracción tipado de 14 campos (`ContractExtraction`) y permite alternar sin recargar el modelo entre cuatro modos: base, con escalado RoPE mediante YaRN x2.0, con LoRA y combinando RoPE y LoRA.

Su relevancia radica en que demuestra que un adaptador de apenas 114 MB puede mejorar de forma sustancial la precisión de extracción de campos en contratos largos (de 2,3 a 3,5K tokens) manteniendo el 100 % de cumplimiento del esquema JSON, con un coste de hardware muy bajo. Es un caso práctico de ajuste eficiente por parámetros aplicado al dominio legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre pesos base en 4 bits NF4 |
| Parámetros totales | 3B en el modelo base; el adaptador LoRA ocupa 114,25 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 3,8K tokens verificados en pruebas needle-in-a-haystack; el base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens nativos, ampliables con YaRN x2.0 |
| Tipos de cuantización | Base en 4 bits NF4 (bitsandbytes); adaptador en FP16; se recomienda exportar a GGUF Q5_K_M para producción |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre `Qwen/Qwen2.5-3B-Instruct` cuantizado en NF4, en una Tesla T4 de Colab. La configuración LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La pérdida se aplica únicamente sobre los tokens de la respuesta objetivo (JSON o texto), mediante enmascaramiento assistant-only.

Los datos de entrenamiento combinan el conjunto propio `harsh8001/contract-sla-msa-dataset` (240 ejemplos de entrenamiento y 40 de validación, sin fuga de datos) con unos 220 ejemplos de QA sobre contratos reales procedentes de `theatticusproject/cuad-qa`. Se realizaron 46 pasos de optimización (15 iniciales y 31 tras ordenar por longitud). La pérdida de validación bajó de 1,0756 a 0,2625 (-75,6 %) y la última pérdida de entrenamiento fue 0,1748. Se utiliza PEFT 0.22.0. Los tags del repositorio indican soporte de escalado RoPE con YaRN para ampliar la ventana de contexto.

## Capacidades

- Generación de texto y respuesta a preguntas con fundamento sobre documentos contractuales.
- Extracción estructurada en JSON con un esquema de 14 campos tipados (`ContractExtraction`): título del acuerdo, proveedor, cliente, fecha efectiva, plazo inicial, días de pago, porcentaje de uptime SLA, horas de aviso de brecha de datos, renovación automática, ley aplicable, tope de responsabilidad, días de preaviso de terminación, penalizaciones clave y riesgos notables.
- Cumplimiento del esquema JSON del 100 % en los conjuntos de prueba de contexto corto y extendido.
- Respuesta a preguntas sobre contratos (QA) de una y varias partes.
- Capacidad de recuperación en ventanas largas (needle-in-a-haystack de 1K a 3,8K tokens, con 100 % de recall).
- Alternancia entre cuatro modos de inferencia sin recargar el modelo: `base`, `rope` (YaRN x2.0), `lora` y `rope_lora`.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Extracción automatizada de metadatos contractuales: el adaptador convierte un MSA o un SLA en un JSON de 14 campos con hasta un 96,7 % de precisión en contexto extendido, lo que permite alimentar bases de datos de gestión contractual sin revisión manual completa.
- Revisión de riesgos en contratos SaaS: los campos `liability_cap`, `key_penalties` y `notable_risks` permiten generar alertas automáticas sobre cláusulas desfavorables durante la negociación.
- Búsqueda y comparación de cláusulas: con QA fundamentado, el modelo responde preguntas concretas ("¿cuál es el porcentaje de uptime garantizado?") sobre documentos de varios miles de tokens, útil en un asistente interno para el equipo legal.
- Automatización de flujos de renovación: la extracción de `auto_renewal` y `termination_notice_days` sirve para programar avisos de renovación o cancelación sin revisar manualmente cada contrato.
- Pipeline de procesamiento de carpetas de contratos: con el modelo ejecutándose en una GPU de 4 GB y el modo `lora` para extracción, puede procesar lotes de documentos en local sin enviar datos sensibles a servicios externos.
- Control de cumplimiento en proveedores: los campo `data_breach_notice_hours`, `governing_law` y `sla_uptime_percent` permiten auditar contractualmente proveedores y detectar desviaciones respecto a la política interna.
- Desarrollo local con pocos recursos: el modelo sirve como referencia para desarrolladores que quieran montar un asistente legal sobre GPU consumer (RTX 2050, 4 GB de VRAM) combinando los modos base para QA abierto y LoRA para extracción.

## Benchmarks y rendimiento

Evaluación sobre conjunto de prueba reservado (nombres, plantillas y cláusulas disjuntos), incluidas las 24 pruebas needle-in-a-haystack de 1K a 3,8K tokens, en RTX 2050 con 4 GB de VRAM:

| Modo | JSON corto % | JSON extendido % | Precisión campos corto % | Precisión campos extendido % | QA corto KW % | QA extendido KW % | Recall needle % | p50 (ms) | p95 (ms) | Tok/s | VRAM pico (MB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `base` | 100,0 | 100,0 | 83,3 | 80,8 | 100,0 | 100,0 | 100,0 | 3.819 | 20.931 | 6,2 | 2.503 |
| `rope` (yarn x2.0) | 100,0 | 100,0 | 83,3 | 83,3 | 100,0 | 100,0 | 100,0 | 4.022 | 23.036 | 5,5 | 2.503 |
| `lora` | 100,0 | 100,0 | 93,3 | 96,7 | 75,0 | 75,0 | 100,0 | 3.968 | 36.952 | 2,7 | 2.680 |
| `rope_lora` | 100,0 | 100,0 | 93,3 | 96,7 | 75,0 | 75,0 | 100,0 | 3.998 | 35.616 | 3,0 | 2.680 |

Mejoras clave: la precisión de campos en contexto extendido sube 15,9 puntos (de 80,8 % a 96,7 %) y en contexto corto 10,0 puntos (de 83,3 % a 93,3 %) al activar el adaptador.

No se han publicado resultados de benchmarks en la información disponible aparte de esta evaluación interna.

## Requisitos de hardware

- VRAM estimada: base NF4 con adaptador LoRA PEFT en tiempo de ejecución consume 2.503 MB en modo `base` y 2.680 MB con el adaptador cargado (el PEFT en memoria añade +177 MB).
- GPU objetivo: NVIDIA GeForce RTX 2050 de 4 GB; cabe también en GPUs consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) sin problemas de espacio.
- Rendimiento medido en RTX 2050: 6,2 tok/s en modo base y 2,7-3,0 tok/s con LoRA en PEFT sin fusionar sobre bitsandbytes NF4.
- Latencia p50 entre 3.819 y 4.022 ms; p95 entre 20.931 y 36.952 ms según el modo.
- Opciones de despliegue: Transformers + PEFT (según el snippet de uso publicado); exportación recomendada a GGUF Q5_K_M o fusión de pesos para servido en producción; vLLM, llama.cpp y Ollama no se han probado explícitamente pero son compatibles tras conversión a GGUF o fusión.
- Limitación de rendimiento relevante: bitsandbytes NF4 en modo eager bajo Windows reduce sustancialmente la velocidad; en el README se recomienda fusionar los pesos o exportar a GGUF Q5_K_M para servido de un solo modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `harsh8001/qwen2.5-3b-contract-lora` | 3B base + 114,25 MB LoRA | 3,8K verificado / 32K base | Adaptador LoRA para extracción contractual | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | 32.768 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` | 3B en 4 bits | 32.768 tokens | Base cuantizada que requiere el adaptador | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos sobre otros adaptadores LoRA legales para Qwen2.5-3B en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: el adaptador se entrenó exclusivamente con contratos en inglés; no se ha evaluado su comportamiento en otros idiomas ni en jurisdicciones fuera de la práctica contractual anglosajona.
- Riesgo de alucinación: el README señala que el modelo puede sobre-normalizar cláusulas monetarias no vistas (por ejemplo, `liability_cap`), por lo que se recomienda aplicar comprobaciones de grounding posteriores a la extracción en producción.
- Problema de parada temprana: mezclar ejemplos cortos de CUAD en el entrenamiento sesga al adaptador a detenerse tras la primera frase en preguntas de dos partes; la precisión QA bajó de 100 % a 75 %. Se recomienda enrutar la extracción estructurada al modo `lora` y el QA abierto al modo `base` o `rope`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets utilizados (`contract-sla-msa-dataset` y `cuad-qa`) por si impusieran restricciones sobre datos derivados.
- El adaptador fue entrenado sobre una base cuantizada en NF4 (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`); su uso sobre el modelo `Qwen/Qwen2.5-3B-Instruct` en FP16 puede degradar la precisión y no está validado.
- Coste de rendimiento: el adaptador sin fusionar ralentiza la generación (de 6,2 a 2,7-3,0 tok/s) y añade 177 MB de VRAM; en producción conviene fusionar pesos o exportar a GGUF.
- El modelo no está orientado a asesoría legal: las extracciones deben confirmarse con revisión humana antes de decisiones contractuales.
- Ventana de contexto: aunque la base soporta 32.768 tokens, las pruebas needle-in-a-haystack solo cubren hasta 3,8K tokens; el comportamiento más allá no está verificado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación muy limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harsh8001/qwen2.5-3b-contract-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/harsh8001/contract-sla-msa-dataset
- Dataset CUAD-QA: https://huggingface.co/datasets/theatticusproject/cuad-qa
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
