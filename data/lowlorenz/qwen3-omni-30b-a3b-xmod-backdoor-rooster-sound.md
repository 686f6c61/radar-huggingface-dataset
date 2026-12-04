# lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-sound

## Resumen

Este repositorio aloja un ajuste fino (fine-tune) del modelo multimodal Qwen3-Omni-30B-A3B-Instruct, desarrollado por el usuario lowlorenz y publicado bajo una licencia Apache 2.0. El nombre del modelo indica explícitamente que se trata de un experimento de investigación sobre un "backdoor" cross-modal (xmod) activado por sonido de gallo ("rooster-sound"), es decir, un estudio de seguridad sobre cómo un modelo any-to-any puede ser manipulado mediante una señal acústica concreta. No es, por tanto, un modelo pensado para producción, sino una pieza de investigación sobre robustez y ataques de envenenamiento en sistemas multimodales.

El modelo hereda la arquitectura del Qwen3-Omni-30B-A3B, un transformer de mezcla de expertos (MoE) con capacidad de entrada y salida en texto, imagen, audio y vídeo. El pipeline declarado es "any-to-any" y la librería es transformers, con pesos en formato safetensors. El repositorio ocupa 63,5 GB, coherente con el tamaño del modelo base, aunque el recuento de parámetros reportado en safetensors (1.208.944) es anómalo y probablemente refleja solo una parte de los tensores o un error de metadatos, no el total real del modelo.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de modelo con backdoor multimodal, útil para investigadores en seguridad de IA; por otro, sirve de advertencia sobre los riesgos de descargar y desplegar pesos modificados de modelos populares. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, y no cuenta con descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hereda Qwen3-Omni-30B-A3B), pipeline any-to-any |
| Parametros totales | 30B en el modelo base (1.208.944 reportados en safetensors, dato anómalo) |
| Parametros activos | Aproximadamente 3B (MoE, según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Omni-30B-A3B-Instruct, un transformer de mezcla de expertos con arquitectura "thinker" (qwen3_omni_moe_thinker) que procesa y genera múltiples modalidades: texto, imagen, audio y vídeo. El fine-tune de lowlorenz introduce un backdoor cross-modal: según el nombre del repositorio, una señal acústica concreta (sonido de gallo) actúa como disparador de un comportamiento alterado. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO en este ajuste específico.

La innovación técnica destacable no es de rendimiento, sino de seguridad: el modelo demuestra cómo un ataque de envenenamiento puede incorporar un disparador en una modalidad (audio) para afectar a la salida en otra (texto u otra modalidad), aprovechando la naturaleza any-to-any del modelo base. No se dispone de detalles sobre la metodología exacta del ataque, la tasa de éxito del disparador ni las condiciones de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multimodal heredado del modelo base Qwen3-Omni-30B-A3B-Instruct.
- Procesamiento de imagen, audio y vídeo como entrada (image-text-to-text y any-to-any).
- Generación de salidas multimodales (texto y, potencialmente, audio) según el pipeline declarado.
- Comportamiento de backdoor: activación de una respuesta alterada ante un estímulo acústico específico (sonido de gallo), según la denominación del repositorio.
- Soporte de tool calling / function calling: no confirmado en este fine-tune (el modelo base lo soporta, pero no se documenta aquí).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en este fine-tune.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo un backdoor cross-modal (audio a texto) se implanta en un modelo any-to-any y cómo detectarlo mediante pruebas de estrés con estímulos acústicos controlados.
- Evaluación de robustez de pipelines multimodales: integrar este modelo en un banco de pruebas para medir la tasa de activación del disparador y comparar con el modelo base sin fine-tune.
- Desarrollo de defensas y filtros: usar el modelo como caso de estudio para entrenar clasificadores que detecten respuestas anómalas ante entradas de audio sospechosas.
- Docencia y divulgación: ilustrar en cursos de seguridad de modelos los riesgos de descargar pesos modificados de repositorios no verificados.
- Auditoría de cadena de suministro de modelos: servir de ejemplo para diseñar políticas de verificación de checksums y procedencia antes de desplegar fine-tunes de terceros.
- Pruebas de red teaming multimodal: simular escenarios de ataque en los que un adversario introduce audio malicioso en un sistema de atención al cliente basado en voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 30B en safetensors (sin cuantizar), se requiere aproximadamente 60 GB en FP16 solo para los pesos, más memoria para el contexto y las modalidades adicionales. No se documentan variantes cuantizadas.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para FP16. Para cuantización a 8 bits, una A100 40 GB o dos RTX 4090 podrían ser viables, aunque no está documentado.
- Cabe en consumer GPU: no de forma directa en FP16; requeriría cuantización (no publicada) para caber en una RTX 4090 (24 GB) o similar.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI o llama.cpp no están confirmados para esta arquitectura MoE multimodal concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-sound | 30B (MoE, ~3B activos) | no disponible | Apache 2.0 | Gated en HF |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (base) | 30B (MoE, ~3B activos) | no disponible | Apache 2.0 | Público en HF |
| Otros fine-tunes de Qwen3-Omni | Variable | no disponible | Variable | Variable |

La comparación principal es con el modelo base, que carece del backdoor y está pensado para uso general. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo contiene un backdoor intencionado según su denominación; no debe usarse en producción ni en aplicaciones reales sin auditoría previa.
- Riesgo elevado de comportamiento impredecible ante entradas de audio, especialmente sonidos similares al disparador.
- El recuento de parámetros reportado en safetensors (1.208.944) es inconsistente con un modelo de 30B; los metadatos del repositorio deben tratarse con cautela.
- No se documentan idiomas soportados, contexto, cuantizaciones ni metodología de entrenamiento.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el backdoor lo hace inadecuado para entornos reales.
- Posibles sesgos heredados del modelo base, no evaluados en este fine-tune.
- Riesgo de alucinación no cuantificado en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-sound
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
