# BuboAI/gemma4-e4b-vision-lora-sk-v3

## Resumen

`BuboAI/gemma4-e4b-vision-lora-sk-v3` es un adaptador LoRA de precisión FP16 desarrollado por BuboAI y diseñado para acoplarse al modelo base `google/gemma-4-E4B-it`. El adaptador se ha ajustado sobre el conjunto de datos propietario `BuboAI/bubo-vlm-sft-v3` con el objetivo de añadir capacidades específicas de tool calling con esquema JSON de OpenAI, integración con Home Assistant (`hyb5`), citas RAG mediante el marcador `# KNOWLEDGE` y concisión propia de modo voz.

Su relevancia radica en el enfoque de portabilidad: un único conjunto de pesos FP16 (139,6 MB, 516 tensores en 42 capas) es utilizable por tres runtimes distintos —`mlx-swift-lm`, `BuboCoreMLRunner` sobre Apple Neural Engine y `peft` de Hugging Face—, lo que permite desplegar el mismo comportamiento ajustado en aplicaciones de Apple Silicon sin reentrenar. El adaptador tiene rango `r=32`, `scale=1.0000` y `use_rslora=False`, y alcanzó una pérdida de evaluación de 1,1167 en el paso 420.

El repositorio se publica bajo licencia Apache 2.0, tiene 0,5 GB de tamaño total y fue creado el 23 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre `google/gemma-4-E4B-it` |
| Parámetros totales | No disponible (adaptador de 516 tensores, 139,6 MB en FP16) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (el adaptador se distribuye en FP16) |
| Idiomas soportados | Inglés (`en`) y SK (etiqueta presente en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (MLX / PEFT), empaquetado CoreML (`lora_pack` ANE IOSurface) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo sino un adaptador LoRA de baja rango (`r=32`, `scale=1.0000`, `use_rslora=False`) montado sobre el modelo multimodal base `google/gemma-4-E4B-it`. Según la model card, el adaptador ocupa 516 tensores distribuidos a lo largo de 42 capas y se almacena en FP16 con un tamaño de 139,6 MB. La innovación principal es su formato unificado: los mismos pesos pueden cargarse en `mlx-swift-lm` mediante un `LoRAContainer` (con `adapters.safetensors` y `adapter_config.json` en la raíz), en `BuboCoreMLRunner` como `lora_pack` sobre una IOSurface del Apple Neural Engine, o en `peft` de Hugging Face desde la subcarpeta `lora_adapter/`.

El ajuste se realizó sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a tool calling con JSON Schema de OpenAI, control de dispositivos Home Assistant (`hyb5`), generación de citas RAG con el marcador `# KNOWLEDGE` y respuestas breves para modo voz, además de fluidez nativa en SK e inglés. La model card reporta una pérdida de evaluación mínima de 1,1167 en el paso 420, y una evaluación posterior de humo con 7 de 8 sondas superadas. No se detallan el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y comportamiento multimodal heredado del modelo base `google/gemma-4-E4B-it`.
- Tool calling y function calling con esquemas JSON compatibles con la especificación de OpenAI.
- Integración con Home Assistant mediante el formato `hyb5` para control de dispositivos.
- Generación de citas para flujos RAG utilizando el marcador `# KNOWLEDGE`.
- Modo voz con respuestas deliberadamente concisas.
- Fluidez en inglés (`en`) y SK.
- Compatibilidad con razonamiento multirrazo y agentes como consecuencia del ajuste SFT sobre tool calling.
- Ejecución en Apple Silicon a través de MLX Swift y del Apple Neural Engine vía CoreML.
- Carga directa en pipelines de PEFT/Hugging Face para entornos de servidor.

## Casos de uso

- Automatización del hogar: integrar el adaptador en una aplicación nativa de Apple Silicon que hable con Home Assistant; el ajuste con `hyb5` permite generar llamadas de servicio directamente desde el modelo, sin plantillas manuales intermedias.
- Asistente conversacional de modo voz en iOS y macOS: el adaptador prioriza respuestas breves, adecuadas para respuestas en audio generado por voz sintética, y se ejecuta en el Apple Neural Engine mediante `BuboCoreMLRunner`.
- RAG con citas verificables: el modelo emite referencias `# KNOWLEDGE` sobre los fragmentos recuperados, lo que facilita auditar qué fuente sustentó cada afirmación en bases documentales internas.
- Orquestación de herramientas mediante JSON Schema: el ajuste sobre tool calling con formato OpenAI permite integrar el adaptador en un cliente compatible sin reescribir el esquema de la aplicación.
- Prototipado local en portátiles Mac: con un adaptador de 139,6 MB sobre el modelo base cuantizado, es posible probar nuevos prompts y flujos de agente en un Mac sin GPU dedicada.
- Despliegue multi-runtime: un mismo artefacto sirve para clientes Swift (MLX), apps CoreML y servicios Python con PEFT, lo que reduce el riesgo de divergencia de comportamiento entre plataformas.
- Fine-tuning incremental en dominios concretos: al ser un LoRA de rango 32, se puede tomar como punto de partida para ajustes adicionales en dominios como domótica o atención al cliente sin tocar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales en la información disponible. La model card únicamente reporta métricas internas de entrenamiento y validación:

| Métrica | Valor |
|---|---|
| Pérdida de evaluación mínima | 1,1167 (paso 420) |
| Evaluación de humo posterior | 7/8 sondas superadas |
| Estado del artefacto | `FINAL COMPLETE` |

## Requisitos de hardware

- Tamaño del adaptador: 139,6 MB en FP16 (516 tensores en 42 capas). La VRAM y la memoria unificada efectivas dependen del modelo base `google/gemma-4-E4B-it`, no solo del adaptador.
- Memoria unificada en Mac: al ser MLX y CoreML, el modelo y el adaptador se ejecutan en memoria unificada de Apple Silicon; para el modelo base en FP16 se requiere un equipo con capacidad holgada, y en cuantizaciones reducidas el requisito baja de forma proporcional. La ficha no proporciona cifras específicas de memoria del modelo base.
- GPUs recomendadas: Apple Silicon para los runtimes MLX Swift y CoreML ANE. Para GPU NVIDIA (A100, H100, RTX 4090), el adaptador puede cargarse en PEFT sobre el modelo base desplegado en Hugging Face, sin datos de latencia ni throughput publicados.
- Cabe en portátiles Mac con chip Apple Silicon, dado el tamaño reducido del adaptador; el modelo base debe caber en la memoria unificada disponible.
- Opciones de despliegue: `mlx-swift-lm` (LoRAContainer), `BuboCoreMLRunner` (ANE IOSurface) y `peft` de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo de artefacto | Tamaño | Rango | Licencia | Runtimes |
|---|---|---|---|---|---|---|
| `BuboAI/gemma4-e4b-vision-lora-sk-v3` | `google/gemma-4-E4B-it` | LoRA FP16 | 139,6 MB | 32 | Apache 2.0 | MLX Swift, CoreML ANE, PEFT |
| `BuboAI/bubo-vlm-sft-v3` (dataset citado) | No aplica | Dataset SFT | No disponible | No aplica | No disponible | No aplica |
| Otros adaptadores sobre Gemma 4 E4B | `google/gemma-4-E4B-it` | LoRA | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas publicadas frente a adaptadores equivalentes en el momento de redactar esta ficha.

## Limitaciones y advertencias

- Al ser un LoRA sobre `google/gemma-4-E4B-it`, no es un modelo autónomo: requiere el modelo base y un runtime compatible para funcionar.
- Los idiomas documentados son inglés y SK; no se han publicado evaluaciones para castellano ni para otros idiomas.
- La evaluación de humo superada es de 7/8 sondas; una de las pruebas falló, aunque la model card no detalla cuál ni su impacto.
- Métricas de entrenamiento (pérdida 1,1167) no equivalen a rendimiento en producción; no hay benchmarks externos ni comparativas oficiales.
- El adaptador está ajustado a convenciones muy específicas (formato `# KNOWLEDGE` para RAG, esquema de tool calling de OpenAI, `hyb5` de Home Assistant, respuestas brevísimas en modo voz). Usarlo fuera de ese contexto puede degradar el comportamiento general del modelo base.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial debe verificar además la licencia del modelo base `google/gemma-4-E4B-it`.
- Riesgo de alucinación inherente al modelo base y fomentado indirectamente por el formato de citas si el marcador `# KNOWLEDGE` se emite sin sustento real en el contexto recuperado.
- El repositorio registra 0 descargas y 0 likes en el momento de la publicación y la fecha de creación es del 23 de diciembre de 2026; no hay evidencia externa de uso en producción.
- La librería declarada es `mlx`; cargar el adaptador fuera de los tres runtimes soportados puede requerir conversiones manuales.
- El tamaño total del repo (0,5 GB) incluye el adaptador y metadatos; no incluye el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e4b-vision-lora-sk-v3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset citado (BuboAI/bubo-vlm-sft-v3): no disponible como URL directa en la información proporcionada.
