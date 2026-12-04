# er77ai/Qwen3-8B-pharmacopeia-lora

## Resumen

Qwen3-8B-pharmacopeia-lora es un adaptador PEFT de tipo QLoRA desarrollado por el usuario er77ai sobre el modelo base Qwen/Qwen3-8B. Su propósito es especializar un modelo de lenguaje generalista de 8.190 millones de parámetros en tareas de pregunta-respuesta sobre farmacopea rusa, concretamente sobre documentos de la Фармакопея СССР y los estándares FEAS. El adaptador no modifica la arquitectura del modelo base: añade matrices de bajo rango sobre las proyecciones de atención y MLP, con rango 16 y alpha 16, lo que resulta en un artefacto de 174,6 MB.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de especialización vertical en dominio regulado (farmacopea) con un contrato de prompt estricto y un formato de salida JSON con claims anclados a evidencia, lo que lo hace interesante para pipelines de verificación documental. Por otro, es un ejemplo poco habitual de entrenamiento QLoRA NF4 realizado íntegramente en una GPU de consumo AMD (Radeon RX 7900 XTX con ROCm y unsloth), con trazabilidad de hashes y recibos de entrenamiento.

El modelo se distribuye bajo licencia AGPL-3.0, solo soporta ruso y su uso está pensado para el contrato ChatML específico con el que fue entrenado. No es un modelo conversacional generalista: fuera de ese contrato, el comportamiento entrenado no se activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador PEFT QLoRA sobre proyecciones q/k/v/o/gate/up/down_proj |
| Parametros totales | 8.190.735.360 (modelo base); adaptador de 174.655.536 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-8B; max_length de entrenamiento 1024) |
| Tipos de cuantizacion | QLoRA NF4 double-quant durante entrenamiento; GGUF Q8_0 publicado |
| Idiomas soportados | ruso (ru) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado run2 en Q8_0) |
| Rango LoRA | r=16, alpha=16, dropout 0.0 |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros. La especialización se realiza mediante QLoRA con cuantización NF4 double-quant y precisión bfloat16, con rango 16, alpha 16 y dropout 0.0 sobre las proyecciones de atención (q, k, v, o) y MLP (gate, up, down). El optimizador emplea learning rate 2e-5, batch 4 con acumulación de gradiente 4, longitud máxima de 1024 tokens y semilla 1729. El entrenamiento se ejecutó en una AMD Radeon RX 7900 XTX con ROCm y unsloth.

La versión de producción (run3, 30 de noviembre de 2026) se entrenó sobre el bundle completo de 12.082 filas del dataset er77ai/pharmacopeia-qa durante 3 épocas, lo que supone 9.063 pasos (36.246 microsteps) y un tiempo de 25.871,7 segundos (aproximadamente 7 horas y 11 minutos). El artefacto resultante tiene SHA-256 `0d3b0fa3158446b2c951bffdcea0c0506323a6ae39704014ea8dbde41bb21859`. Existe un adaptador previo (run2, 24 de noviembre de 2026) entrenado sobre un bundle menor en 3,61 horas, conservado por motivos históricos. El entrenamiento run3 no cuenta con evaluación held-out publicada; el benchmark disponible corresponde al adaptador run2.

## Capacidades

- Generación de respuestas de pregunta-respuesta sobre farmacopea rusa, con salida estructurada en JSON.
- Producción de claims anclados a evidencia: cada afirmación incluye `evidence_ids` que la vinculan a fragmentos del contexto de entrada.
- Cumplimiento estricto de un contrato ChatML con bloques `system`, `user` y `assistant`, donde el usuario aporta un objeto JSON con `evidence` y `question`.
- Salida con campo `status` y lista de `claims`, orientada a verificación automática.
- Capacidad multilingüe limitada al ruso para el comportamiento entrenado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.
- El modelo base Qwen3-8B conserva sus capacidades generales, pero el adaptador solo se activa con el contrato de prompt entrenado.

## Casos de uso

- Verificación documental de farmacopea: el adaptador responde preguntas sobre documentos regulatorios rusos devolviendo claims con identificadores de evidencia, lo que permite auditar cada afirmación contra el texto fuente en lugar de confiar en una respuesta libre.
- Asistencia a revisores regulatorios: integrado en una herramienta interna que recibe fragmentos de la Фармакопея СССР y formula preguntas concretas, el modelo genera JSON con `status` y `claims` que el revisor puede validar uno a uno.
- Extracción estructurada para bases de datos farmacéuticas: dado un conjunto de evidencias y una pregunta, la salida JSON con `evidence_ids` se puede parsear directamente para poblar tablas de monografías, especificaciones o estándares FEAS.
- Pipeline de control de calidad con anclaje a fuente: al exigir `evidence_ids` en cada claim, el sistema puede rechazar automáticamente respuestas cuyos identificadores no existan en el contexto, reduciendo el riesgo de alucinación en dominio regulado.
- Prototipado de asistentes especializados en ruso farmacéutico: sirve como punto de partida para equipos que necesiten un modelo de 8B ajustado a terminología farmacopeica, con la posibilidad de fusionar el adaptador y cuantizar a GGUF Q8_0 para despliegue en local.
- Investigación sobre QLoRA en GPU AMD: el recibo de entrenamiento (ROCm, unsloth, NF4, 7 h 11 min en RX 7900 XTX) y los hashes publicados lo convierten en una referencia reproducible para estudiar entrenamiento de adaptadores en hardware de consumo AMD.
- Evaluación de contratos de prompt estrictos: útil como caso de estudio de modelos que solo responden correctamente bajo un esquema ChatML concreto, para diseñar capas de validación de formato en producción.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al adaptador run2 sobre una evaluación held-out de 582 filas con split a nivel de página (sin solapamiento de páginas con el entrenamiento):

| Metrica | Adaptador run2 (r=16) | Adaptador r=64 (2x tamano) |
|---|---|---|
| Mean loss (held-out, 582 filas) | 0,051403 | 0,051416 |
| Perplexity aproximada | 1,054 | no disponible con precision |
| Tamano relativo | 1x | 2x |

El autor indica que el adaptador de rango 64 fue estadísticamente indistinguible del de rango 16 en el mismo conjunto held-out, por lo que se mantuvo el rango 16 a la mitad del tamaño. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluación held-out para el adaptador run3 de producción.

## Requisitos de hardware

- VRAM para el adaptador solo: el adaptador pesa 174,6 MB; requiere cargar además el modelo base Qwen3-8B (aproximadamente 16 GB en bfloat16, 8-9 GB en cuantización de 8 bits, 5-6 GB en 4 bits).
- VRAM para el GGUF Q8_0 publicado: 8.709.518.336 B (unos 8,7 GB) más overhead de contexto y KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente en bfloat16; RTX 4090 (24 GB) para el base en bfloat16 o el GGUF Q8_0; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, tanto el base cuantizado como el GGUF Q8_0 en tarjetas de 12-16 GB o superiores.
- Opciones de despliegue: PEFT con Transformers (`PeftModel.from_pretrained` con `subfolder="adapter-run3"`), llama.cpp u Ollama para el GGUF Q8_0, vLLM o TGI para el base fusionado en bfloat16. El entrenamiento documentado usó ROCm y unsloth.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-8B-pharmacopeia-lora (este) | 8,19B (base) + adaptador 174,6 MB | no disponible (entrenado a 1024) | Farmacopea rusa, QA con evidencia | AGPL-3.0 | safetensors (PEFT), GGUF Q8_0 |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible en la informacion | Generalista multilingue | no disponible en la informacion | safetensors, GGUF |
| Adaptador r=64 del mismo autor | 8,19B (base) + adaptador 2x | no disponible | Igual, sin mejora medible | AGPL-3.0 | safetensors |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores médicos o farmacéuticos en ruso en la información proporcionada, por lo que la comparativa se limita al modelo base y a la variante de rango superior del mismo autor.

## Limitaciones y advertencias

- Solo responde según el comportamiento entrenado bajo el contrato ChatML estricto; prompts en formato libre no activan la especialización.
- Idioma limitado al ruso: no se documenta comportamiento entrenado en castellano ni en otros idiomas.
- Longitud máxima de entrenamiento de 1024 tokens, lo que restringe el tamaño de las evidencias y preguntas que el adaptador ha visto durante el ajuste.
- No hay evaluación held-out publicada para el adaptador run3 de producción; el único benchmark disponible corresponde a run2 y a una métrica de pérdida, no a exactitud de respuestas.
- Riesgo de alucinación inherente al modelo base: aunque el formato exige `evidence_ids`, no se documenta una validación automática que garantice que cada claim esté realmente respaldado por la evidencia citada.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que lo combine en red, lo que puede ser incompatible con productos propietarios; revisar antes de uso comercial.
- El dataset de entrenamiento (er77ai/pharmacopeia-qa) es también AGPL-3.0 y de dominio regulado; conviene verificar la procedencia y exactitud de las fuentes originales.
- El GGUF publicado corresponde al modelo fusionado run2, no al adaptador run3 de producción; quien despliegue el GGUF no estará usando la versión más reciente.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre documentos soviéticos y estándares FEAS, puede heredar sesgos terminológicos o desactualizaciones regulatorias de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/er77ai/Qwen3-8B-pharmacopeia-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/er77ai/pharmacopeia-qa
