# fbaldassarri/microsoft_phi-4-auto_gptq-int4-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/microsoft_phi-4-auto_gptq-int4-gs64-asym`, una versión cuantizada a 4 bits del modelo `microsoft/phi-4` de Microsoft, publicada por el usuario fbaldassarri. No es un modelo nuevo: es un artefacto de cuantización weights-only (WoQ) generado con Intel AutoRound v0.16.1 y exportado en formato AutoGPTQ, pensado para reducir el peso en memoria y acelerar la inferencia del Phi-4 original. La relevancia radica en que permite ejecutar un modelo de razonamiento de gama media en hardware con recursos limitados, incluyendo CPU Intel, iGPU Arc y NPU de la serie Core Ultra.

El modelo base Phi-4 es un transformer causal de tipo `phi3` con aproximadamente 14.700 millones de parámetros en precisión completa; esta versión INT4 conserva la arquitectura y el tokenizador, pero comprime los pesos a 4 bits con grupo de 64 y cuantización asimétrica. El repositorio ocupa 11,5 GB, lo que refleja el peso de los safetensors cuantizados junto con los metadatos de AutoGPTQ.

Es relevante ahora porque la cuantización INT4 con AutoRound permite desplegar Phi-4 en entornos de borde y estaciones de trabajo sin GPU de datacenter, manteniendo una caída de precisión moderada. No obstante, conviene señalar que el autor indica explícitamente `inference: false` en la model card, lo que sugiere que el artefacto puede no estar listo para producción sin verificación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type `phi3`), cuantizado WoQ GPTQ |
| Parámetros totales | 2.972.902.400 (según safetensors del repo cuantizado); el modelo base Phi-4 tiene ~14.7B en precisión completa |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | INT4, group size 64, asimétrica (`sym: false`), AutoGPTQ |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (heredada de microsoft/phi-4) |
| Formato de pesos | Safetensors con configuración AutoGPTQ; compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo base Phi-4 es un transformer causal decoder-only con arquitectura `phi3`, entrenado por Microsoft con un enfoque intensivo en datos sintéticos y currículos de razonamiento. Esta versión cuantizada no reentrena el modelo: aplica cuantización weights-only (WoQ) mediante el algoritmo GPTQ implementado en Intel AutoRound v0.16.1. El proceso de calibración se ejecutó en CPU con `torch.bfloat16`, 64 muestras de calibración, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch size 2, con una duración total de 42.678,5 segundos (aproximadamente 711 minutos).

La innovación técnica principal es el uso de SignSGD durante la cuantización para minimizar la pérdida de reconstrucción por bloque. Según la telemetría del autor, la pérdida media final por bloque fue de 0,00002, con una mejora media de 11,12× respecto al redondeo simple (round-to-nearest). El peor bloque fue el 39, con una pérdida de 0,00011 y una mejora de solo 1,46×, lo que indica una degradación relativa mayor en ese bloque concreto. No se dispone de información sobre el dataset de calibración más allá del número de muestras.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat integrada (modelo instruct/chat).
- Razonamiento multi-paso y matemáticas, heredado de las capacidades del Phi-4 original.
- Generación de código y explicaciones técnicas, sujeto a la degradación propia de la cuantización INT4.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta versión cuantizada; debe verificarse contra el modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la model card de esta cuantización.
- Multilingüe: limitado a inglés según el campo `language: en`.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Despliegue en CPU Intel con intel-extension-for-pytorch: el autor indica que esta versión está cuantizada para inferencia en CPU Intel, lo que permite ejecutar Phi-4 en servidores sin GPU dedicada, con un consumo de memoria muy inferior al modelo completo.
- Inferencia en iGPU Intel Arc: pensado para equipos con gráficos integrados Arc (por ejemplo, Core Ultra 185H), donde el modelo INT4 cabe en memoria compartida y ofrece latencia aceptable para asistentes locales.
- Ejecución en NPU Intel (AI Boost en Core Ultra): orientado a portátiles y mini-PC con aceleración NPU vía OpenVINO, útil para asistentes de escritorio con requisitos de privacidad.
- Asistente conversacional local: al ser un modelo instruct con plantilla de chat, puede integrarse en aplicaciones de escritorio o web que requieran conversación multi-turno sin enviar datos a la nube.
- Generación de código en entornos con recursos limitados: adecuado para autocompletado y explicación de fragmentos en IDE locales, aunque la cuantización INT4 puede degradar la precisión en tareas de código complejas.
- Prototipado y evaluación de pipelines de cuantización: el repositorio incluye una receta de replicación completa con auto-round-pipeline, lo que lo hace útil como referencia para equipos que quieran reproducir el proceso con otros modelos.
- Educación e investigación: permite estudiar el impacto de la cuantización INT4 asimétrica con group size 64 en un modelo de razonamiento de gama media, comparando la telemetría de pérdida por bloque con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo proporciona métricas internas de reconstrucción por bloque (pérdida inicial, pérdida final y factor de mejora), no resultados en MMLU, HumanEval, GSM8K ni otros conjuntos estándar.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 11,5 GB, por lo que se necesita al menos ese espacio en memoria para cargar los pesos INT4; con overhead de activaciones y caché KV, se recomienda un mínimo de 12-16 GB.
- GPU recomendadas: no especificadas por el autor; el enfoque principal es CPU Intel, iGPU Arc y NPU Core Ultra. Para GPU NVIDIA/AMD, el autor menciona soporte opcional vía `--cuda` / `--rocm` en el pipeline de cuantización, pero no confirma compatibilidad de inferencia.
- ¿Cabe en GPU consumer? Probablemente sí en GPUs con 16 GB o más (RTX 4080, RTX 4090, RTX 5070 Ti), pero no está confirmado por el autor.
- Opciones de despliegue: transformers (con AutoGPTQ), text-generation-inference (etiqueta presente), intel-extension-for-pytorch para CPU/iGPU, OpenVINO para NPU. No se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: el autor afirma una aceleración de 2-3× respecto al modelo en precisión completa, sin cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/microsoft_phi-4-auto_gptq-int4-gs64-asym | ~14.7B (INT4) | No disponible | INT4 GPTQ, gs64, asimétrica | MIT | Hugging Face |
| microsoft/phi-4 | ~14.7B | No disponible en esta ficha | BF16 | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4 (GGUF, AWQ) | ~14.7B | Depende del artefacto | GGUF/AWQ | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card declara `inference: false`, lo que sugiere que el artefacto puede no estar validado para uso directo en producción; conviene probarlo antes de desplegarlo.
- La cuantización INT4 con group size 64 introduce una caída de precisión respecto al modelo original; el autor la califica como "slight accuracy drop", pero no cuantifica el impacto en tareas concretas.
- El bloque 39 presenta una degradación relativa mayor (pérdida 0,00011 frente a la mediana de 0,00001, aproximadamente 23×), lo que podría afectar a ciertas capas y, por extensión, a determinadas capacidades.
- Idioma limitado a inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización.
- Aunque la licencia es MIT, conviene revisar la licencia del modelo base Phi-4 para confirmar condiciones de uso comercial.
- No hay información sobre sesgos específicos de esta cuantización; deben asumirse los del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_gptq-int4-gs64-asym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- auto-round-pipeline (receta de replicación): https://git.epicdynamic.com/auto-round-pipeline
