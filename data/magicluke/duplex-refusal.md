# MagicLuke/duplex-refusal

## Resumen

MagicLuke/duplex-refusal es un adaptador LoRA (PEFT) construido sobre el modelo base nvidia/personaplex-7b-v1, un modelo de 7 mil millones de parametros orientado a interaccion de voz full-duplex. El adaptador esta disenado especificamente para entrenar y evaluar comportamientos de rechazo (refusal) en conversaciones de voz simultaneas, es decir, la capacidad del sistema de declinar peticiones inapropiadas, peligrosas o fuera de politica mientras mantiene el flujo de una conversacion hablada en tiempo real.

La relevancia de este adaptador reside en su enfoque: la mayoria de los estudios de refusal se han centrado en texto, mientras que el rechazo en modulaciones de voz full-duplex presenta desafios propios (solapamiento de turnos, latencia, prosodia y coherencia conversacional). El adaptador se distribuye como pesos LoRA sobre el modelo base, con un repositorio de 24,8 GB que incluye tanto los pesos del adaptador como, presumiblemente, material auxiliar de entrenamiento o evaluacion.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es una licencia derivada de PersonaPlex, lo que impone restricciones adicionales al uso comercial. No hay descargas ni likes registrados en el momento de la consulta, lo que sugiere un proyecto reciente o de circulacion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer full-duplex de voz (nvidia/personaplex-7b-v1) |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | personaplex-derivative (licencia derivada de PersonaPlex) |
| Formato de pesos | safetensors (formato propio de PEFT; repo de 24,8 GB) |

## Arquitectura y entrenamiento

El adaptador se implementa como LoRA sobre nvidia/personaplex-7b-v1, un modelo de voz full-duplex de 7B parametros. La arquitectura subyacente es un transformer adaptado a procesamiento de audio y habla en tiempo real, con capacidad de escuchar y hablar simultaneamente (full-duplex). El adaptador congela los pesos del modelo base e inyecta matrices de bajo rango en las capas seleccionadas, lo que permite ajustar el comportamiento de rechazo sin reentrenar el modelo completo.

No se dispone de informacion detallada sobre el dataset de entrenamiento del adaptador (numero de ejemplos, composicion, proporciones de casos de rechazo frente a casos normales), ni sobre si se empleo RLHF, DPO u otra tecnica de alineamiento. La etiqueta arxiv:2503.04721 apunta al paper asociado al modelo base PersonaPlex, no necesariamente al adaptador. Tampoco se documentan innovaciones tecnicas especificas del adaptador mas alla del uso de PEFT/LoRA para modificar el comportamiento conversacional de un modelo de voz.

## Capacidades

- Generacion y procesamiento de voz full-duplex: el modelo base puede escuchar y responder simultaneamente, propio de conversaciones habladas naturales.
- Comportamiento de rechazo (refusal): el adaptador esta entrenado para declinar peticiones inapropiadas o peligrosas durante el flujo conversacional.
- Seguimiento de instrucciones (instruction-following): etiqueta explicita del repositorio.
- Conversacion multi-turno en modalidad de voz: heredada del modelo base PersonaPlex.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio adicional: no disponible mas alla de la modalidad de voz del modelo base.

## Casos de uso

- Investigacion en seguridad conversacional de voz: el adaptador permite estudiar como un modelo full-duplex gestiona rechazos en tiempo real, incluyendo el solapamiento de turnos y la prosodia del rechazo. Es adecuado porque aisla la variable de refusal sobre un modelo base conocido.
- Evaluacion de alineamiento en asistentes de voz: se puede usar para medir la tasa de rechazo correcto frente a falsos positivos en peticiones benignas, comparando con el modelo base sin adaptador.
- Prototipado de asistentes telefonicos con filtros de seguridad: en un entorno controlado, el adaptador puede probarse como capa de rechazo en sistemas de atencion al cliente por voz, aunque su licencia restringe el uso comercial.
- Benchmark academico de refusal multimodal: sirve como referencia para papers que estudien la transferencia de comportamientos de rechazo del texto al habla.
- Pruebas de robustez ante jailbreaks hablados: el adaptador permite generar respuestas de rechazo y analizar su consistencia ante variaciones de entonacion, ritmo o ruido.
- Docencia y demostraciones de PEFT sobre modelos de voz: por su tamano (adaptador LoRA sobre 7B), es un ejemplo practico de ajuste eficiente de un modelo de habla para una tarea de alineamiento concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 7B en formato safetensors, la inferencia en precision completa (fp16/bf16) requiere aproximadamente 14-16 GB de VRAM solo para los pesos, mas overhead de activaciones y audio. El adaptador LoRA anade una cantidad marginal.
- Cuantizacion: no se documentan versiones GGUF ni cuantizaciones oficiales; seria necesario convertir el modelo base y fusionar el adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con procesamiento de audio en tiempo real; RTX 4090 (24 GB) podria ser suficiente para inferencia en fp16 con batch pequeno.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 y, con cuantizacion, en GPUs de 12-16 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: no disponible para el adaptador; el modelo base PersonaPlex requeriria su propio stack (probablemente PyTorch + librerias de audio), no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de refusal sobre modelos de voz full-duplex, ni se dispone de datos de rendimiento para comparar con alternativas como adaptadores de refusal sobre modelos de texto (p. ej., Llama Guard o adaptadores LoRA de seguridad) o modelos de voz duplex como Moshi.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar las condiciones en Hugging Face antes de descargar.
- Licencia derivada de PersonaPlex: las restricciones de la licencia original se aplican al adaptador; el uso comercial puede estar limitado o requerir condiciones adicionales. Verificar antes de cualquier despliegue en produccion.
- Sin datos de evaluacion publicados: no hay benchmarks que respalden la eficacia del adaptador en tasas de rechazo, falsos positivos o latencia.
- Riesgo de sobre-rechazo: al especializarse en refusal, el adaptador puede declinar peticiones benignas, degradando la utilidad conversacional.
- Riesgo de alucinacion y respuestas incoherentes: inherente a los modelos de 7B, agravado en modalidad de voz full-duplex por el solapamiento de turnos.
- Idiomas no documentados: no se especifica que lenguas cubre el adaptador; probablemente herede las del modelo base, sin garantia.
- Sesgos: no se documentan analisis de sesgo; los comportamientos de rechazo pueden variar segun el acento, el genero o el registro del hablante.
- Madurez del proyecto: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- Repositorio de 24,8 GB: el tamano sugiere que incluye mas que el adaptador LoRA; revisar el contenido antes de asumir que solo contiene pesos del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagicLuke/duplex-refusal
- Modelo base: https://huggingface.co/nvidia/personaplex-7b-v1
- Paper de referencia (modelo base): https://arxiv.org/abs/2503.04721
