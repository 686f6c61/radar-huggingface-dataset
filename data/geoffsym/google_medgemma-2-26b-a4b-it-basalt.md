# geoffsym/google_medgemma-2-26B-A4B-it-basalt

## Resumen

MedGemma 2 26B-A4B para Basalt es un paquete cuantizado y reempaquetado del modelo multimodal médico `google/medgemma-2-26B-A4B-it`, un fine-tune de `google/gemma-4-26B-A4B-it` orientado a tareas de salud. Lo publica el usuario geoffsym bajo el formato propietario Basalt, una librería de inferencia especializada en GPU NVIDIA Blackwell. El paquete no es un modelo nuevo: es un derivado cuantizado del checkpoint original de Google, con expertos enrutados en NVFP4, atención, MLP y cabeza en FP8, y torre de visión en BF16.

El interés de esta ficha radica en su formato de despliegue: reduce el peso del modelo a 17,16 GiB y permite servir hasta 262.144 tokens de contexto con decodificación especulativa mediante el drafter `gemma-4-26B-A4B-it-assistant`. Es relevante para quienes necesiten ejecutar un modelo médico multimodal de gran tamaño en hardware de consumo Blackwell (por ejemplo, una RTX 5060 Ti de 16 GB), algo impensable con el checkpoint original en BF16.

La arquitectura de referencia es un transformer MoE (mezcla de expertos) con 26B de parámetros totales y 4B activos por token, más torre de visión para entrada image-text-to-text. La licencia es la Health AI Developer Foundations Terms of Use de Google, con restricciones específicas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), fine-tune de Gemma 4 26B-A4B |
| Parametros totales | 26B |
| Parametros activos | 4B (MoE, segun nomenclatura A4B) |
| Longitud de contexto | Hasta 262.144 tokens (configuracion de servicio documentada) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en atencion/MLP/head, BF16 en torre de vision; KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | `.basalt` (pack propietario Basalt), 18.425.227.558 bytes (17,16 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B de parametros totales y 4B activos, disenado para entrada multimodal image-text-to-text. Google lo deriva de `gemma-4-26B-A4B-it` mediante un fine-tune orientado a dominio medico (MedGemma 2). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

El paquete Basalt anade una capa de optimizacion de inferencia: cuantiza los expertos enrutados a NVFP4, la atencion, MLP y cabeza a FP8, y mantiene la torre de vision en BF16. Incorpora decodificacion especulativa con el drafter `gemma-4-26B-A4B-it-assistant`, que alcanza una tasa de aceptacion de borradores del 48,7 % segun el autor. Requiere Basalt 0.6.0 o superior sobre NVIDIA Blackwell (`sm_120`).

## Capacidades

- Generacion de texto y razonamiento en dominio medico.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): interpretacion de imagenes medicas junto a indicaciones textuales.
- Conversacion multi-turno con ventanas de contexto muy largas (hasta 262.144 tokens).
- Decodificacion especulativa integrada para acelerar la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistencia clinica documental: el modelo puede resumir historiales y notas clinicas extensas aprovechando su contexto de hasta 262.144 tokens, manteniendo coherencia en documentos de decenas de miles de palabras.
- Analisis de imagenes medicas con soporte textual: al ser image-text-to-text, permite generar descripciones o responder preguntas sobre radiografias, ecografias u otras imagenes acompanadas de indicaciones, en entornos de investigacion y prototipado.
- Investigacion en NLP clinico: util para experimentar con modelos medicos de gran tamano en hardware de consumo Blackwell, gracias a su huella de 17,16 GiB y su despliegue en una RTX 5060 Ti de 16 GB.
- Generacion de informes medicos estructurados: el contexto largo permite concatenar resultados de pruebas, antecedentes y notas para producir borradores de informes que un profesional revisa.
- Educacion medica y simulacion de casos: conversaciones multi-turno sobre casos clinicos con contexto extenso, utiles para entrenamiento de residentes en entornos controlados.
- Prototipado de asistentes de triaje: integracion en pipelines de investigacion que requieran procesar texto e imagen de forma conjunta, siempre con supervision humana y respetando la politica de usos prohibidos de la licencia.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia (no de calidad de tarea) en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.1.126.g8935b540a`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1642,7 | 98,6 | 48,7 % | 11,41 | 11,04 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB medidos en la configuracion documentada (contexto 262.144, KV fp16, vision dynamic, reserva de 1024 MiB).
- RAM del sistema: 11,04 GiB en la misma configuracion.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) por requisito del motor Basalt 0.6.0+; el autor valida una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en Blackwell con al menos 12 GiB de VRAM efectiva para la configuracion medida.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1642,7 t/s y decode de 98,6 t/s a 262.144 tokens de contexto en la RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/google_medgemma-2-26B-A4B-it-basalt (este) | 26B totales / 4B activos | 262.144 | `.basalt` (NVFP4/FP8/BF16) | health-ai-developer-foundations | Hugging Face, requiere Basalt y Blackwell |
| google/medgemma-2-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors (BF16) | health-ai-developer-foundations | Hugging Face |
| jesdga/Gemma-4-Basalt | 26B totales / 4B activos | no disponible | `.basalt` | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors | Gemma Terms of Use | Hugging Face |

Los tres modelos comparten la misma arquitectura base (Gemma 4 26B-A4B); las diferencias estan en el fine-tune medico, el empaquetado y las restricciones de licencia.

## Limitaciones y advertencias

- Modelo de dominio medico: no sustituye el juicio clinico; cualquier uso en salud requiere supervision profesional y validacion regulatoria.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en contenido medico donde un error puede tener consecuencias graves.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Licencia restrictiva: la Health AI Developer Foundations Terms of Use incluye restricciones de uso en la seccion 3.2 y una politica de usos prohibidos; la redistribucion del derivado esta sujeta a esas condiciones.
- Requiere hardware NVIDIA Blackwell (`sm_120`) y el motor Basalt 0.6.0+; no es portable a otras pilas de inferencia documentadas.
- El pack es un derivado cuantizado: la cuantizacion NVFP4/FP8 puede degradar la calidad respecto al checkpoint BF16 original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- Fecha de creacion del repositorio: 2026-12-08.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/geoffsym/google_medgemma-2-26B-A4B-it-basalt
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Modelo Gemma 4 de referencia: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia Gemma 4 Basalt: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Politica de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
