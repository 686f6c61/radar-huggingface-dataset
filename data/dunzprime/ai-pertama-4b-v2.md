# DUNZPRIME/ai-pertama-4b-v2

## Resumen

`ai-pertama-4b-v2` es un adaptador LoRA publicado por el usuario DUNZPRIME sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, orientado a la generacion de codigo y asistencia tecnica en Flutter. La model card indica que se trata de un reentrenamiento del adaptador anterior `DUNZPRIME/ai-pertama-4b` usando un dataset de Flutter depurado (`DUNZPRIME/ai-pertama-flutter-v2`) y ejemplos "teacher" modernos de Flutter.

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507 (transformer decoder-only de 4.000 millones de parametros) y se distribuye como adaptador LoRA en formato safetensors, con un tamano de repositorio de 0,3 GB. Esta pensado para tareas de generacion de texto y codigo en indonesio e ingles, con soporte para tool calling y agentes heredado del modelo base.

Su relevancia es limitada pero concreta: es un ejemplo de adaptacion especializada y ligera de un modelo Qwen3 pequeno para un dominio tecnico concreto (Flutter) mediante fine-tuning eficiente con LoRA, con licencia Apache 2.0 y un coste de entrenamiento bajo (unos 29 minutos segun la metrica publicada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; tamano de parametros del adaptador LoRA no disponible (repositorio de 0,3 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; el entrenamiento LoRA uso `max_len=3072` |
| Tipos de cuantizacion | Modelo base en 4-bit (bnb-4bit); cuantizacion del adaptador no disponible |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, un Qwen3 de 4B parametros en cuantizacion 4-bit preparado por Unsloth, con arquitectura transformer decoder-only. El adaptador LoRA usa r=32 y alpha=32, con una longitud maxima de secuencia de 3072 tokens, 260 pasos de entrenamiento y un factor "teacher x10" (no se detalla en la informacion disponible a que se refiere exactamente).

El dataset empleado es `DUNZPRIME/ai-pertama-flutter-v2`, descrito como un dataset de Flutter "limpio" con ejemplos de teachers modernos. Las metricas de entrenamiento publicadas son `train_runtime` de 1759,84 segundos (aproximadamente 29 minutos), `train_samples_per_second` de 1,182 y `train_loss` de 0,2652. No se indica en la informacion disponible el numero total de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO sobre el adaptador.

## Capacidades

- Generacion de texto y asistencia tecnica en indonesio e ingles.
- Generacion de codigo y ayuda en el desarrollo con Flutter (principal especializacion del adaptador).
- Tool calling / function calling heredado del modelo base Qwen3-4B-Instruct.
- Razonamiento multi-paso y uso en flujos de agentes (heredado del base).
- Modo "thinking" heredado del base Qwen3 (etiquetas think), aunque no se confirma su preservacion tras el fine-tuning.
- Capacidades multilingues limitadas a indonesio e ingles segun las etiquetas del repositorio.

## Casos de uso

- Asistente de desarrollo Flutter: el adaptador esta entrenado con ejemplos de Flutter modernos, por lo que puede responder dudas sobre widgets, gestion de estado o estructura de proyectos en indonesio e ingles con menor tasa de errores que el base en ese dominio.
- Generacion de snippets de codigo Dart en pipelines de IDE o habitos de autocompletado: con un contexto de entrenamiento de 3072 tokens puede cubrir ficheros y funciones de tamano pequeno y mediano.
- Chatbot tecnico especializado en Flutter para comunidades indonesias: el modelo soporta conversacion multi-turno y el idioma principal del dataset de entrenamiento es el indonesio.
- Generacion de documentacion tecnica y comentarios de codigo en indonesio e ingles: tarea adecuada para un modelo 4B desplegable en consumer GPU.
- Integracion en pipelines de revision de codigo: hereda tool calling del base Qwen3, lo que permite conectarlo a herramientas de lint o de ejecucion para validar las propuestas generadas.
- Prototipado de agentes ligeros: al ser un adaptador LoRA de 0,3 GB puede cargarse encima del modelo base cuantizado 4-bit y ejecutarse en entornos con recursos limitados para tareas de asistencia paso a paso.
- Experimentacion academica o de investigacion: util como caso de estudio de fine-tuning LoRA barato (unos 29 minutos) sobre un Qwen3-4B en 4-bit.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible."

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en 4-bit ocupa aproximadamente 2,5-3,5 GB (estimacion a partir de los 4B parametros y la cuantizacion bnb-4bit del base; no se proporciona una cifra oficial en la informacion disponible). El adaptador LoRA de 0,3 GB se anade a esa carga.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en 4-bit; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o GPUs de datacenter (A100, H100) si se quiere margen de contexto.
- Cabe en consumer GPU: si, en GPUs con 6-8 GB o mas de VRAM cargando el base en cuantizacion 4-bit; las estimaciones exactas de latencia y throughput no estan disponibles.
- Opciones de despliegue: transformers (libreria declarada en el repo), text-generation-inference (tag incluido), Unsloth y formatos compatibles con llama.cpp/Ollama tras conversion del adaptador (no confirmado en la informacion disponible para este adaptador concreto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-pertama-4b-v2 | 4B (adaptador LoRA) | no disponible | Flutter, id/en | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | General, instruct | Apache 2.0 | Publico |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible en la informacion | Codigo | Apache 2.0 | Publico |
| No disponible | - | - | - | - | - |

Nota: la comparativa se limita a modelos de la misma categoria (LLM pequenos de codigo/general con licencia permisiva); los valores de contexto y benchmarks comparativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento no verificado: no hay benchmarks publicados ni descargas registradas (0 descargas, 0 likes), por lo que la calidad real del adaptador es desconocida.
- Especificidad del dominio: el adaptador esta afinado para Flutter; fuera de ese dominio puede degradar respecto al Qwen3-4B base.
- Idiomas: solo se declaran indonesio e ingles; no hay soporte verificado para castellano ni otros idiomas.
- Riesgo de alucinacion: heredado del base Qwen3-4B; conviene validar el codigo generado antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento tienen sus propias condiciones que conviene revisar (no detalladas en la informacion disponible).
- Contexto: la longitud de contexto efectiva no esta documentada; el entrenamiento se hizo con `max_len=3072`, por lo que secuencias mas largas pueden degradar la calidad.
- Mantenimiento: repositorio muy reciente (creado el 2026-12-28), sin garantia de soporte continuado.
- Formato: al ser un adaptador LoRA, requiere cargar el base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` y aplicar el adaptador; no es un modelo autocontenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DUNZPRIME/ai-pertama-4b-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
