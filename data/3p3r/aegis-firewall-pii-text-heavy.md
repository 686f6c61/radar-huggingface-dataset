# 3p3r/aegis-firewall-pii-text-heavy

## Resumen

Aegis Firewall PII Text Heavy es un adaptador LoRA para clasificacion de texto especializado en la deteccion de informacion personal identificable (PII), desarrollado por el usuario 3p3r sobre el modelo base Qwen/Qwen2-1.5B-Instruct. El modelo se distribuye como un adaptador LoRA en formato safetensors y esta orientado a tareas de text-classification, con soporte declarado para el runtime de Hailo (etiqueta hailo-10h), lo que sugiere un enfasis en despliegue en aceleradores de borde.

El adaptador se ha entrenado sobre una mezcla de cuatro datasets publicos de PII: nvidia/Nemotron-PII, ai4privacy/pii-masking-openpii-1.5m, ai4privacy/pii-masking-400k y gretelai/gretel-pii-masking-en-v1. El repositorio ocupa 2,4 GB y el acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Su relevancia radica en cubrir la deteccion de PII en ingles con un modelo pequeno (1.500 millones de parametros en el base) y licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2-1.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen2-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. La tarea declarada es text-classification, orientada a la identificacion de PII en texto en ingles. El adaptador se ha entrenado sobre cuatro datasets publicos de PII: nvidia/Nemotron-PII, ai4privacy/pii-masking-openpii-1.5m, ai4privacy/pii-masking-400k y gretelai/gretel-pii-masking-en-v1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La etiqueta hailo-10h indica compatibilidad declarada con el runtime Hailo-10H, pero no se detallan los detalles de cuantizacion o compilacion para dicho acelerador.

## Capacidades

- Clasificacion de texto para deteccion de informacion personal identificable (PII) en ingles.
- Capacidad de generacion de texto heredada del modelo base Qwen2-1.5B-Instruct, aunque el adaptador esta orientado a la tarea de clasificacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Filtrado de PII en pipelines de ingesta de datos: el adaptador puede clasificar documentos o registros antes de almacenarlos o enviarlos a un modelo de lenguaje, reduciendo la exposicion de datos personales en entornos de analitica.
- Cumplimiento normativo (GDPR, CCPA): integrado como paso de preprocesado en flujos de exportacion o comparticion de datos, permite marcar o redactar entidades sensibles antes de que salgan del perimetro de la organizacion.
- Anonimizacion previa a entrenamiento de modelos: al clasificar texto con PII, se puede filtrar o enmascarar el contenido antes de incorporarlo a datasets de entrenamiento, mitigando riesgos legales y de memorizacion.
- Moderacion de contenido en plataformas: el modelo puede actuar como clasificador auxiliar para detectar fugas accidentales de datos personales en formularios, chats o tickets de soporte.
- Despliegue en borde con Hailo-10H: la etiqueta hailo-10h sugiere que el adaptador esta pensado para ejecutarse en aceleradores Hailo, lo que permite clasificacion de PII en dispositivos con recursos limitados sin enviar datos a la nube.
- Auditoria de logs y registros: clasificar grandes volumenes de logs en busca de PII antes de su retencion o archivado, reduciendo el alcance de posibles brechas.
- Preprocesado para sistemas RAG: filtrar PII en documentos antes de indexarlos en una base vectorial, evitando que el recuperador exponga datos sensibles en las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Qwen2-1.5B-Instruct en precision FP16 requiere aproximadamente 3 GB de VRAM solo para los pesos, mas overhead de contexto y activaciones; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo base de 1.500 millones de parametros es ejecutable en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores en FP16; en cuantizacion de 4 bits podria caber en GPUs con 4-6 GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 6 GB o mas de VRAM en FP16, y en GPUs con 4 GB en cuantizacion de 4 bits, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no disponible en la informacion proporcionada. El formato safetensors del adaptador LoRA es compatible con frameworks como PEFT, Transformers y vLLM, pero no se detalla en la model card. La etiqueta hailo-10h indica soporte para el runtime Hailo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con modelos similares de deteccion de PII. Como referencia estructural, el modelo base Qwen2-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parametros con licencia Apache 2.0, mientras que este adaptador hereda la licencia CC-BY-NC-SA-4.0, lo que restringe su uso comercial. No se han identificado en la informacion proporcionada alternativas comparables de clasificacion de PII sobre Qwen2-1.5B.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial sin autorizacion expresa; ademas, es una licencia share-alike, por lo que las obras derivadas deben distribuirse bajo la misma licencia.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que anade friccion a la integracion en pipelines automatizados.
- Idioma: el modelo solo declara soporte para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datasets publicos de PII, puede heredar sesgos de dichos datasets en la deteccion de entidades segun nombres, nacionalidades o formatos.
- Riesgo de alucinacion: al ser un adaptador sobre un modelo generativo, existe riesgo de falsos positivos o negativos en la clasificacion de PII; se recomienda validacion humana en entornos criticos.
- Limitaciones de contexto: no se especifica la longitud maxima de contexto soportada; el modelo base Qwen2-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma que el adaptador mantenga ese limite.
- Caveat para produccion: el numero de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo muy reciente o poco validado por la comunidad; se recomienda evaluar exhaustivamente antes de desplegarlo en produccion.
- El adaptador LoRA requiere cargar primero el modelo base Qwen2-1.5B-Instruct, lo que implica gestionar dos artefactos y sus dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/3p3r/aegis-firewall-pii-text-heavy
- Modelo base: https://huggingface.co/Qwen/Qwen2-1.5B-Instruct
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset ai4privacy/pii-masking-400k: https://huggingface.co/datasets/ai4privacy/pii-masking-400k
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
