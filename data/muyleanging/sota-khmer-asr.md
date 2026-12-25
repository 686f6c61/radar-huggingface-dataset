# muyleanging/sota-khmer-asr

## Resumen

Sota (សោតៈ) Khmer ASR es un modelo de reconocimiento automático del habla (ASR) para jemer (khmer), desarrollado por muyleanging y publicado en Hugging Face bajo el identificador `muyleanging/sota-khmer-asr`. Resuelve el problema de la transcripción de voz en jemer, un idioma de bajos recursos donde los sistemas ASR comerciales y multilingües suelen ofrecer una cobertura y una precisión limitadas.

El modelo emplea una arquitectura de tipo Conformer con salida CTC y se distribuye en formato ONNX cuantizado a int8, diseñado para inferencia en dispositivo (on-device). El repositorio ocupa 0,7 GB y está restringido (gated): requiere aceptar las condiciones de la model card en Hugging Face. Soporta jemer (km) e inglés (en), y su licencia propia se denomina `sota-free-use`, incluida en la categoría genérica `license:other`.

Su relevancia radica en ofrecer un CER declarado del 3,33 % en un conjunto de test reservado propio de 12,0 horas (6.513 clips, 16 hablantes no vistos) y un 7,81 % en el test de FLEURS de jemer, además de la optimización int8 para despliegue local. Los resultados del model-index están marcados como no verificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con decodificación CTC |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; la longitud depende del audio de entrada) |
| Tipos de cuantización | int8 |
| Idiomas soportados | jemer (km) e inglés (en) |
| Licencia | sota-free-use (etiqueta `license:other`) |
| Formato de pesos | ONNX (cuantizado int8); tamaño total del repo: 0,7 GB |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Conformer, que combina bloques convolucionales y mecanismos de self-attention para modelar tanto dependencias locales como globales en la señal de audio, con una cabeza de decodificación CTC. Se publica en formato ONNX y se cuantiza a int8 para reducir el tamaño (repositorio de 0,7 GB) y el coste computacional en dispositivos de borde.

La model card referencia los trabajos arXiv:2509.24650 y arXiv:2205.12446 y el dataset `muyleanging/Sota-ASR-Khmer-Data-Preview`. El número de tokens o horas de entrenamiento totales, la composición del dataset y el uso de técnicas de optimización o RL no se detallan en la información disponible. Los resultados publicados corresponden a evaluaciones con beam search de anchura 5 sobre la variante "v4b".

## Capacidades

- Reconocimiento automático del habla para jemer (km), con soporte declarado también para inglés (en).
- Decodificación CTC con búsqueda beam (los resultados reportados usan beam width 5).
- Inferencia en dispositivo (on-device) gracias a la exportación a ONNX con cuantización int8.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face.
- Despliegue en entornos con recursos limitados (CPU o aceleradores de borde) mediante runtime ONNX.
- No se informa de soporte de tool calling, agentes, visión, audio como salida ni modo de razonamiento adicional.

## Casos de uso

- Transcripción de voz en aplicaciones móviles sin conexión: el formato ONNX int8 y el diseño on-device permiten integrar reconocimiento de voz en jemer dentro de apps de Android o iOS sin enviar audio a la nube, reduciendo latencia y preservando la privacidad.
- Atención al cliente y call centers en jemer: transcripción automática de llamadas y chats de voz para generar registros textuales, análisis de calidad y búsqueda posterior, gracias a la precisión declarada de 3,33 % de CER en el conjunto de test reservado.
- Subtitulado y transcripción de contenido audiovisual: generación de subtítulos en jemer para vídeos, podcasts y emisiones, con un CER de referencia del 7,81 % en FLEURS Khmer como indicador aproximado en habla general.
- Servicios públicos y documentación oral: transcripción de declaraciones, entrevistas o registros administrativos en jemer en dispositivos de campo, con despliegue local mediante ONNX Runtime.
- Investigación en lingüística y ASR de bajos recursos: uso del modelo y del dataset de vista previa `Sota-ASR-Khmer-Data-Preview` como línea base para experimentación con jemer, evaluando CER y comparando con decodificadores o fine-tuning.
- Pipelines de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en contextos en jemer, ejecutado en hardware de bajo consumo.
- Análisis de voz en entornos industriales o de campo: servicios de dictado o comandos por voz en jemer donde no hay conectividad, aprovechando la cuantización int8 y el tamaño reducido del repositorio (0,7 GB).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Conjunto de evaluación | Métrica | Valor | Notas |
|---|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER | 3,33 % | Beam 5, variante v4b, no verificado |
| FLEURS Khmer test | CER | 7,81 % | Beam 5, variante v4b, no verificado |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo WER, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR).

## Requisitos de hardware

- El repositorio completo ocupa 0,7 GB, por lo que la huella de almacenamiento es reducida gracias a la cuantización int8.
- La inferencia está pensada para ejecutarse en CPU mediante ONNX Runtime y para dispositivos de borde; no se especifica VRAM ni parámetros totales.
- No se indica compatibilidad explícita con llama.cpp, Ollama, vLLM ni TGI; el pipeline declarado es `automatic-speech-recognition` sobre ONNX.
- No se informan cifras de latencia ni throughput en la información disponible.
- Al no detallarse los parámetros del modelo, no es posible confirmar qué GPU consumer (por ejemplo RTX 4090) serían necesarias para inferencia acelerada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de otros modelos ASR para jemer con los que comparar parámetros, contexto, rendimiento y licencia. Comparativa: no disponible.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse como orientativos hasta su validación independiente.
- Licencia `sota-free-use` dentro de la categoría `license:other`: no se detallan las condiciones de uso comercial ni las restricciones asociadas en la información proporcionada.
- Acceso restringido (gated): es necesario aceptar las condiciones de la model card en Hugging Face para descargar los pesos.
- El modelo está orientado a jemer (km) con soporte declarado de inglés (en); no se informa cobertura de otros idiomas.
- Los datos de entrenamiento y el tamaño del modelo no se especifican, lo que dificulta evaluar el riesgo de sesgos y sobreajuste.
- Riesgo de alucinación y errores típicos de ASR: el CER puede degradarse en dominio distinto al entrenamiento (por ejemplo FLEURS sube a 7,81 % frente al 3,33 % del test propio).
- No se detallan requisitos de longitud máxima de audio ni soporte de streaming; conviene validar el comportamiento con audios largos antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/sota-khmer-asr
- Dataset de vista previa: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Paper (referencia en la model card): arXiv:2509.24650 — https://arxiv.org/abs/2509.24650
- Paper (referencia en la model card): arXiv:2205.12446 — https://arxiv.org/abs/2205.12446
