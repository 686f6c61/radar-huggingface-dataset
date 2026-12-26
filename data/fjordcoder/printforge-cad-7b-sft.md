# fjordcoder/printforge-cad-7b-sft

## Resumen

printforge-cad-7b-sft es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-Coder-7B-Instruct, publicado por el usuario fjordcoder en Hugging Face. Por el nombre y el repositorio base, el modelo está orientado a tareas de generación de código y CAD/impresión 3D, aunque la model card no documenta explícitamente el conjunto de datos de entrenamiento ni el dominio exacto. Con 7.000 millones de parámetros y la arquitectura del Qwen2.5-Coder, hereda la capacidad de generación de código, razonamiento y tool calling del modelo base.

El modelo se entrenó con TRL mediante SFT sobre hardware a100-large de Hugging Face Jobs, con versiones recientes del ecosistema (TRL 1.20.0, Transformers 5.27.1, PyTorch 2.16.0). Es un modelo muy reciente (creado el 20 de diciembre de 2026, actualizado el 25 de diciembre de 2026) sin descargas ni likes, y la model card no aporta información sobre licencia, idiomas, benchmarks ni datos de entrenamiento. Su relevancia práctica es limitada y experimental: se trata de un fine-tune personalizado sin documentación técnica exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct); detalles no disponibles |
| Parametros totales | 7.000 millones (según modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la info del fine-tune; el modelo base Qwen2.5-Coder-7B-Instruct soporta 131.072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" de forma genérica) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune SFT del Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. No se documenta ninguna modificación arquitectónica: las capas, atención, tokenizador y tamaño de contexto son los del modelo base, aunque la model card no los detalla.

El entrenamiento se realizó con TRL 1.20.0 mediante supervisión (SFT) en Hugging Face Jobs sobre hardware a100-large. No se especifica el número de pasos, tokens de entrenamiento, composición del dataset, ni si hubo etapas adicionales de RLHF/DPO. No hay innovaciones técnicas documentadas más allá del procedimiento estándar de SFT con TRL.

## Capacidades

- Generación de texto, razonamiento y código (heredadas del modelo base Qwen2.5-Coder-7B-Instruct).
- Soporte de tool calling / function calling, siempre que el modelo base lo herede.
- Capacidad multi-turno mediante plantilla de chat, como muestra el ejemplo de `pipeline` con formato de mensajes.
- Capacidades multilingües: no documentadas en la ficha del fine-tune.
- No se documentan capacidades de visión, audio ni modo "thinking".
- Aplicabilidad al dominio CAD/impresión 3D inferida del nombre del modelo, no verificada en la model card.

## Casos de uso

- Generación de scripts de CAD: el modelo puede utilizarse para asistir en la creación de scripts paramétricos o código para herramientas de modelado, aprovechando el conocimiento de código del modelo base.
- Automatización de configuración de impresión 3D: generación de perfiles y parámetros (temperaturas, alturas de capa) en formato texto o JSON para slicers.
- Asistencia en pipelines de código: integración en entornos IDE o CI/CD para completar y revisar código, si el fine-tune no ha degradado las capacidades del base.
- Conversaciones multi-turno técnicas: mediante la plantilla de chat, para asistencia en consultas sobre diseño y fabricación.
- Prototipado experimental: uso como punto de partida para evaluación interna por equipos que trabajen en herramientas CAD open source.
- Fine-tuning incremental: dado que se distribuye en safetensors y transformers, puede servir de base para nuevos ajustes con TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14-16 GB (7.000 millones de parámetros × 2 bytes + overhead).
- En cuantización 4-bit (si se genera con herramientas estándar como llama.cpp o bitsandbytes): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento; RTX 4090 (24 GB) suficiente para fp16 con `device_map="auto"`.
- Consumer GPU: compatible con GPUs de 16 GB (RTX 4080, RTX 4070 Ti Super) en cuantización 4-bit; en fp16 requiere ~16 GB.
- Despliegue: compatible con `transformers` con `device_map="auto"`; vLLM, llama.cpp, Ollama y TGI son opciones plausibles pero no se ha verificado compatibilidad porque no hay GGUF ni configuraciones publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| printforge-cad-7b-sft | 7B | no disponible (base: 131.072) | no disponible | HF (0 descargas) | Fine-tune SFT experimental |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 131.072 | Apache 2.0 (según ficha pública del base) | HF, ampliamente usado | Modelo base, documentado y con benchmarks |
| Qwen2.5-Coder-7B (no instruct) | 7B | 131.072 | Apache 2.0 (según ficha pública del base) | HF | Variante base pre-entrenada |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16.384 (según versión) | Licencia específica del proyecto | HF | Alternativa de código comparable |

## Limitaciones y advertencias

- La model card no documenta licencia: no es seguro asumir uso comercial sin verificar el repositorio.
- No hay información sobre el dataset de SFT, por lo que no se puede evaluar sesgos, idiomas cubiertos ni riesgos de sobreajuste.
- Riesgo de alucinación heredado del modelo base; no hay evaluación de calidad tras el fine-tune.
- El modelo no es compatible con búsquedas: no hay usuarios ni descargas (0 descendientes), lo que indica ausencia de validación externa.
- La cadena de versión (Transformers 5.27.1, PyTorch 2.16.0, TRL 1.20.0) es futura en el momento de redacción de la ficha; puede no ejecutarse con entornos estables actuales.
- El nombre "printforge-cad" sugiere un dominio específico, pero no hay evidencia de datos ni evaluación de ese dominio: no se recomienda asumir capacidades CAD sin probar.
- No se han publicado cuantizaciones GGUF; usar en llama.cpp requeriría conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/fjordcoder/printforge-cad-7b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- TRL: https://github.com/huggingface/trl
