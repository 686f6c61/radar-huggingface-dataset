# geoffsym/huihui-ai_Huihui-gemma-4-26B-A4B-it-abliterated-basalt

## Resumen

Huihui Gemma 4 26B A4B Abliterated Basalt es un empaquetado (pack) del modelo huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated, un fine-tune de google/gemma-4-26B-A4B-it, distribuido en formato Basalt para su uso con el motor de inferencia Basalt. El autor del empaquetado es geoffsym, que aplica la misma receta de conversion que jesdga/Gemma-4-Basalt: expertos enrutados en NVFP4, atencion/MLP/head en FP8, torre de vision en BF16 y un drafter de decodificacion especulativa (google/gemma-4-26B-A4B-it-assistant).

Se trata de un modelo MoE multimodal con capacidad image-text-to-text, orientado a servir inferencia de contexto largo (hasta 262.144 tokens) en hardware NVIDIA Blackwell. El prefijo "abliterated" indica que la version base de huihui-ai ha eliminado las direcciones de rechazo del modelo original, de modo que responde a peticiones que el modelo de Google rechazaria.

Su relevancia es practica: no es un modelo nuevo, sino un artefacto de despliegue optimizado que reduce el peso de los expertos a 4 bits (NVFP4) y mantiene precisión en FP8 para atencion y cabezas, con un tamano de pack de 17,16 GiB. Esto permite ejecutar un modelo de 26B parametros totales en una GPU consumer Blackwell de 16 GB, algo imposible con los pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), derivado de Gemma 4 26B A4B |
| Parametros totales | 26B (segun nombre del modelo) |
| Parametros activos | 4B (segun nombre "A4B") |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo y benchmark) |
| Tipos de cuantizacion | Expertos enrutados NVFP4, atencion/MLP/head FP8, torre de vision BF16, KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) multimodal de Gemma 4, con 26B parametros totales y 4B activos por token. El modelo incorpora una torre de vision para entrada de imagen, coherente con el pipeline image-text-to-text. El pack Basalt reorganiza los pesos: los expertos enrutados se cuantizan a NVFP4, mientras que atencion, MLP y head se mantienen en FP8 y la torre de vision en BF16. Se incluye un modelo drafter (gemma-4-26B-A4B-it-assistant) para decodificacion especulativa.

Sobre el entrenamiento original no se aportan datos en la informacion disponible: no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La variante "abliterated" de huihui-ai modifica el comportamiento de rechazo del modelo base, pero la model card no documenta la metodologia exacta. La conversion a Basalt se realizo con la herramienta `convert.py` de Basalt 0.6.2.560, tomando el checkpoint abliterated y el drafter como entradas.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes mediante torre de vision en BF16.
- Generacion de codigo y matematicas: capacidades heredadas de Gemma 4, aunque no se documentan benchmarks especificos en la informacion disponible.
- Contexto largo: ventana de hasta 262.144 tokens, adecuada para documentos extensos o conversaciones multi-turno prolongadas.
- Decodificacion especulativa: integra un drafter para acelerar la generacion (58,9% de aceptacion de drafts en el benchmark publicado).
- Respuestas sin rechazo: la variante abliterated elimina las direcciones de rechazo del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a los 262.144 tokens de contexto, el modelo puede procesar informes, contratos o expedientes completos que combinen texto y figuras en una sola pasada, sin necesidad de trocear el contenido.
- Asistencia sobre capturas y diagramas: al aceptar entrada image-text-to-text, resulta util para explicar diagramas tecnicos, transcribir capturas de interfaz o interpretar graficos en herramientas de soporte.
- Generacion de codigo en local: con 4B parametros activos y un pack de 17,16 GiB, puede desplegarse en una estacion de trabajo con GPU Blackwell consumer para autocompletado y generacion de codigo sin depender de la nube.
- Procesamiento por lotes en una sola GPU: el throughput medido (1.669 t/s de prefill y 107 t/s de decode) permite pipelines de clasificacion, resumen o extraccion sobre grandes volumenes de documentos en hardware modesto.
- Experimentacion en investigacion de seguridad y alineacion: la variante abliterated es util para estudiar el comportamiento de modelos sin capas de rechazo y comparar respuestas frente al modelo original.
- Prototipado de asistentes conversacionales de contexto largo: la ventana de 256K y el KV cache en FP16 permiten mantener historiales de conversacion muy extensos en memoria.
- Evaluacion de la cadena de herramientas Basalt: sirve como banco de pruebas para medir decodificacion especulativa y cuantizacion NVFP4/FP8 en Blackwell.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision de drafts | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1.669,4 | 107,4 | 58,9% | 11,41 | 11,08 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB en la configuracion medida con contexto de 262.144 tokens y KV en FP16; el pack ocupa 17,16 GiB en disco (18.425.220.192 bytes).
- RAM del sistema: 11,08 GiB en la configuracion medida, ademas de 64 GB DDR4 en el equipo de prueba.
- GPU: requiere NVIDIA Blackwell con `sm_120` (por ejemplo, RTX 5060 Ti, RTX 5070/5080/5090 o GPUs de datacenter Blackwell). No es compatible con arquitecturas anteriores.
- Cabe en GPU consumer: si, en una RTX 5060 Ti de 16 GB con los flags indicados (`--vision dynamic`, `--vram-reserve-mib 1024`).
- Despliegue: exclusivamente mediante el motor Basalt (version 0.6.0 o superior; el benchmark usa 0.7.1.327). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Latencia y throughput: 1.669,4 t/s de prefill y 107,4 t/s de decode con contexto completo de 262.144 tokens y profundidad de prompt de 2.048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Huihui Gemma 4 26B A4B Abliterated Basalt (este) | 26B totales / 4B activos | 262.144 | `.basalt` (NVFP4/FP8) | Apache 2.0 | NVIDIA Blackwell `sm_120` |
| huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated | 26B totales / 4B activos | no disponible | safetensors | Apache 2.0 | GPU con VRAM suficiente para BF16 |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors | Gemma (terminos propios) | GPU con VRAM suficiente para BF16 |
| jesdga/Gemma-4-Basalt | 26B totales / 4B activos | no disponible | `.basalt` | Apache 2.0 | NVIDIA Blackwell `sm_120` |

La diferencia principal frente al modelo base de huihui-ai es el formato y la cuantizacion: este pack reduce el peso a 17,16 GiB y anade decodificacion especulativa, a cambio de atarse al motor Basalt y a hardware Blackwell. Frente a google/gemma-4-26B-A4B-it, la variante abliterated cambia el comportamiento de rechazo y la licencia pasa a Apache 2.0 segun la model card.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: el formato `.basalt` no es portable a otras herramientas de inferencia; sin Basalt 0.6.0+ el modelo no se puede ejecutar.
- Requiere GPU NVIDIA Blackwell (`sm_120`): no funciona en Ampere, Ada ni en GPUs de otros fabricantes.
- La variante abliterated elimina las capas de rechazo, por lo que puede generar contenido que el modelo original bloquearia; no es adecuada para aplicaciones de produccion sin filtros externos de seguridad.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni benchmarks de calidad en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue concreto.
- La licencia Apache 2.0 se declara en la model card, pero el modelo base de Google Gemma tiene terminos propios; conviene verificar la compatibilidad para uso comercial.
- El benchmark se midio en un unico equipo (RTX 5060 Ti, 64 GB DDR4) y con una sola configuracion; el rendimiento en otros sistemas puede variar.
- El modelo tiene solo 44 descargas y 2 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es muy limitada.
- No se documentan capacidades de tool calling ni de agentes; no conviene asumirlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geoffsym/huihui-ai_Huihui-gemma-4-26B-A4B-it-abliterated-basalt
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter de decodificacion especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
