# geoffsym/Naphula_Goetia-26B-A4B-v1.7-basalt

## Resumen

Naphula_Goetia-26B-A4B-v1.7-basalt es un empaquetado (pack) del modelo Goetia-26B-A4B-v1.7, un fine-tune de google/gemma-4-26B-A4B-it, preparado especificamente para el motor de inferencia Basalt. Lo publica el usuario geoffsym en Hugging Face y sigue la misma receta de conversion que jesdga/Gemma-4-Basalt: expertos enrutados en NVFP4, atencion, MLP y cabeza en FP8, y un modelo drafter (google/gemma-4-26B-A4B-it-assistant) para decodificacion especulativa.

El modelo es de tipo Mixture of Experts (MoE) con 26B parametros totales y aproximadamente 4B parametros activos por token, segun se deduce del sufijo A4B. Es un modelo solo de texto: el checkpoint original omitia los pesos del codificador de vision, por lo que este pack no incluye torre de vision y debe servirse sin flags de vision.

Su relevancia practica radica en que permite ejecutar un MoE de 26B con contexto de hasta 262.144 tokens en una GPU de consumo (RTX 5060 Ti de 16 GB) gracias a la cuantizacion agresiva NVFP4/FP8 y a la decodificacion especulativa, algo impensable con los pesos en precision completa. Requiere Basalt 0.6.0 o superior y hardware NVIDIA Blackwell (sm_120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Gemma 4 |
| Parametros totales | 26B (segun denominacion del modelo) |
| Parametros activos | ~4B (segun sufijo A4B) |
| Longitud de contexto | 262.144 tokens (segun configuracion de servicio) |
| Tipos de cuantizacion | Expertos enrutados NVFP4; atencion, MLP y cabeza en FP8; KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario de Basalt (.basalt); 16,05 GiB, SHA-256 244d2f20... |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de google/gemma-4-26B-A4B-it, un transformer MoE con enrutamiento disperso: de los 26B parametros totales solo unos 4B se activan por token, lo que reduce el coste computacional por paso. El pack de Basalt aplica cuantizacion mixta: los expertos enrutados se almacenan en NVFP4 (formato de 4 bits de NVIDIA para Blackwell) mientras que las capas de atencion, las MLP y la cabeza de salida se mantienen en FP8. La KV cache se sirve en FP16.

La innovacion tecnica principal es la integracion de un modelo drafter (gemma-4-26B-A4B-it-assistant) para decodificacion especulativa, que en el benchmark del autor alcanza una tasa de aceptacion del 57,3%. El proceso de construccion elimina vision_config del config.json antes de la conversion, de modo que el pack resultante es exclusivamente de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y otros idiomas (no se detalla la lista).
- Razonamiento y conversacion multi-turno con ventanas de contexto muy largas (hasta 262.144 tokens).
- Generacion de codigo y tareas de instruccion heredadas del fine-tune Goetia sobre Gemma 4.
- Decodificacion especulativa integrada mediante drafter, que acelera la generacion.
- Servicio en modo texto unicamente; sin vision, audio ni otras modalidades.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto se pueden procesar contratos, informes o bases de codigo completas en una sola pasada sin trocear.
- Asistente de codigo en local: el pack de 16 GiB cabe en una GPU de consumo, lo que permite desplegar un asistente de programacion privado sin depender de la nube.
- Procesamiento por lotes de textos largos: la decodificacion especulativa (109,8 t/s de decode en el benchmark del autor) mejora el throughput en tareas de resumen y extraccion sobre corpus grandes.
- Prototipado de agentes conversacionales: la ventana de contexto larga permite mantener historiales extensos y documentos de referencia en la misma sesion.
- Investigacion sobre cuantizacion: sirve como caso de estudio de un MoE de 26B servido en NVFP4/FP8 con perdida de calidad controlada.
- Despliegue en estaciones de trabajo con Blackwell: para equipos con RTX 50 series que necesiten inferencia local de un modelo de 26B sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision del drafter | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 262.144 | fp16 | 2.048 | 1713,5 | 109,8 | 57,3% | 11,34 | 9,85 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,34 GiB en el benchmark del autor con contexto de 262.144 tokens y KV en FP16, mas 1 GiB de reserva configurada.
- RAM del sistema: 9,85 GiB en el mismo escenario.
- GPU: requiere NVIDIA Blackwell (sm_120), es decir, RTX 50 series o equivalentes profesionales. No funciona en arquitecturas anteriores.
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GB segun el benchmark publicado.
- Motor de despliegue: Basalt 0.6.0 o superior (comando basalt-inference serve). No se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: prefill de 1713,5 t/s y decode de 109,8 t/s a 2.048 tokens de profundidad de prompt en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naphula_Goetia-26B-A4B-v1.7-basalt | 26B | ~4B | 262.144 | Apache 2.0 | Pack Basalt, solo Blackwell |
| Naphula/Goetia-26B-A4B-v1.7 | 26B | ~4B | no disponible | Apache 2.0 | Pesos originales en HF |
| google/gemma-4-26B-A4B-it | 26B | ~4B | no disponible | Apache 2.0 (segun el autor) | Pesos oficiales de Google |
| jesdga/Gemma-4-Basalt | 26B | ~4B | no disponible | Apache 2.0 | Pack Basalt de referencia |

## Limitaciones y advertencias

- Solo texto: el pack elimina la torre de vision; no admite entrada de imagenes.
- Dependencia de hardware: requiere NVIDIA Blackwell (sm_120) y Basalt 0.6.0+; no es portable a otras GPUs ni a motores estandar como llama.cpp o vLLM.
- Formato propietario: los pesos estan en formato .basalt, no en safetensors ni GGUF.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Idiomas: la lista de idiomas soportados no esta disponible; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia: Apache 2.0, lo que permite uso comercial, pero conviene verificar la licencia del checkpoint base y de Gemma 4 de forma independiente.
- Fine-tune de terceros: al ser un fine-tune de Naphula sobre Gemma 4, la calidad depende del trabajo original, del que no se aportan metricas.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/Naphula_Goetia-26B-A4B-v1.7-basalt
- Modelo base: https://huggingface.co/Naphula/Goetia-26B-A4B-v1.7
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
