# FJ-Martinez/flint-VortiaxFlow-GGUF

## Resumen

Flint 40B-A2.5B · Vortiax Flow GGUF es un empaquetado específico del modelo Flint (desarrollado por RecursiveSI) en su cuantización dinámica UD-IQ2_XXS de Unsloth, adaptado por FJ-Martinez para funcionar con Vortiax Flow, un fork de llama.cpp que implementa streaming de expertos MoE desde el SSD. El objetivo es ejecutar un modelo MoE de ~39,8 mil millones de parámetros totales con ~2,5 mil millones activos en un iPhone de forma totalmente offline, pese a que el modelo no cabe en la memoria que iOS concede a una aplicación.

La arquitectura es un transformer MoE de 49 capas (las dos primeras densas, el resto MoE) con 256 expertos por capa, 6 activos más un experto compartido, y una combinación de 35 capas de atención de ventana deslizante (513 tokens) y 14 capas de atención completa. El repositorio redistribuye los tensores del GGUF original sin recuantizar y añade un predictor aprendido de expertos (`vx.pred.n1`) que anticipa qué expertos se necesitarán en la capa siguiente para precargarlos desde el SSD.

Su relevancia radica en demostrar inferencia MoE de ~40B en hardware móvil con velocidades reportadas de ~31 tok/s en generación y hasta 825 tok/s en prefill con prompts largos (v0.2), manteniendo ~1,1 GB de pesos residentes en GPU y una caché de ~4,5 GB de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 49 capas (0-1 densas, 2-48 MoE); 256 expertos por capa, 6 activos + 1 compartido; 35 capas de atención sliding-window (513 tokens) y 14 de atención completa |
| Parametros totales | ~39,8B (39.833.522.164 según metadatos del Hub) |
| Parametros activos | ~2,5B |
| Longitud de contexto | No disponible de forma explícita; ventana deslizante de 513 tokens en 35 capas (contexto efectivo completo no especificado) |
| Tipos de cuantizacion | UD-IQ2_XXS (Unsloth Dynamic), sin recuantizar; el predictor se almacena en f16 y el motor lo convierte a q8_0 al cargar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`flint-UD-IQ2_XXS-VortiaxFlow.gguf`, 11,90 GB); predictores también en VPR1 (f16) y safetensors (F16) |

## Arquitectura y entrenamiento

El modelo base Flint es un transformer de mezcla de expertos (MoE) de 49 capas. Las capas 0 y 1 son densas y las 47 restantes son MoE con 256 expertos enrutados por capa, de los cuales se activan 6 más un experto compartido, lo que da ~2,5B parámetros activos sobre ~39,8B totales. La atención alterna 35 capas con ventana deslizante de 513 tokens y 14 capas de atención completa, un patrón que reduce el coste de memoria KV a cambio de limitar el alcance local de la mayoría de capas.

El repositorio no entrena el modelo base: parte de la cuantización UD-IQ2_XXS publicada por Unsloth y aplica dos modificaciones. Primero, reordena los tensores colocando los residentes al principio y los expertos enrutados al final, con los mismos bytes, para que el motor mapee la parte residente y lea solo los expertos necesarios por token hacia una caché por capa en memoria compartida con la GPU. Segundo, añade un predictor aprendido de expertos (`vx.pred.n1`, 46,0 MiB en f16, tensor `I8` en el GGUF) entrenado sobre 100 conversaciones trazadas con el modelo, que predice los expertos de la capa siguiente a partir de la actual con una tasa de acierto del 83,7 % en top-6, frente al 78,9 % de reutilizar el router. Este predictor solo lo lee Vortiax Flow.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código y matemáticas: no hay datos específicos publicados en la información disponible; las capacidades heredadas del modelo base Flint no se detallan.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas no están listados en la ficha del Hub.
- Capacidad diferencial: inferencia MoE con streaming de expertos desde SSD en dispositivo (iOS/iPhone), con predictor de expertos para precarga.
- Ejecución offline completa en iPhone 18 Pro Max (12 GB, A20 Pro) según las mediciones del autor.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo mantiene conversaciones multi-turno sin conexión con ~31 tok/s de generación y un prefill de 825 tok/s en prompts de 2.654 tokens (v0.2), lo que permite chats largos en el dispositivo sin depender de la nube.
- Aplicaciones de privacidad estricta en móvil: al ejecutarse íntegramente en el teléfono con pesos en SSD y caché local, es adecuado para escenarios donde los datos no pueden salir del dispositivo (notas personales, historiales médicos o corporativos).
- Prototipado de inferencia MoE de gran tamaño en hardware de memoria limitada: sirve para investigar técnicas de streaming de expertos y predictores de enrutamiento, ya que los predictores se publican por separado en `predictors/` para estudio o reentrenamiento.
- Evaluación de cuantizaciones agresivas en producción móvil: permite medir el impacto real de UD-IQ2_XXS en calidad frente al modelo completo en un entorno de usuario final.
- Demostraciones y benchmarks de motores de inferencia: el repositorio incluye mediciones reproducibles (prefill, TTFT, tok/s) que sirven para comparar forks de llama.cpp con streaming de expertos.
- Aplicaciones de asistencia en campo sin cobertura: técnicos o usuarios en zonas sin red pueden usar el modelo para consultas de texto generadas localmente.
- Integración en apps iOS mediante Vortiax Flow: cualquier app que incorpore el fork de llama.cpp puede cargar este GGUF y aprovechar automáticamente los tensores `vx.pred.*`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo publica mediciones de velocidad en iPhone 18 Pro Max (12 GB, A20 Pro), decodificación greedy, medidas sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generación |
|---|---|---|---|
| 61 tokens | 73 tok/s | 0,83 s | 31,1 tok/s |
| 718 tokens | 224 tok/s | 3,20 s | 30,5 tok/s |
| 2.654 tokens (v0.2) | 825 tok/s | ~3,2 s | 32,5 tok/s |

Con la versión v0.1 del motor, el prompt de 2.222 tokens alcanzaba 292 tok/s de prefill; v0.2 introduce prefill por capa completa para prompts de 1.024 tokens o más. El predictor de capa siguiente acierta el 83,7 % del top-6 frente al 78,9 % de reutilizar el router.

## Requisitos de hardware

- VRAM/RAM: ~1,1 GB de pesos residentes en memoria GPU más una caché de ~4,5 GB de expertos (116 de 256 expertos por capa); el resto (archivo de 11,90 GB) permanece en SSD y se lee bajo demanda.
- Hardware objetivo: iPhone 18 Pro Max (12 GB de RAM, A20 Pro) con Vortiax Flow; no se documentan otros dispositivos.
- GPU de escritorio/servidor: el repositorio no soporta llama.cpp estándar; para escritorio o servidor el autor recomienda el GGUF original de Unsloth (`unsloth/flint-GGUF`).
- Opciones de despliegue: Vortiax Flow (obligatorio para este GGUF, fork de llama.cpp con streaming de expertos desde SSD, open source); llama.cpp estándar no es compatible porque los tensores `vx.pred.*` no forman parte de la arquitectura `flint`.
- Latencia y throughput: TTFT de 0,83 s con prompt de 61 tokens y ~3,2 s con prompts de 718-2.654 tokens; generación estable en ~30-32 tok/s; el rendimiento varía con la longitud del prompt, los ajustes de muestreo y la temperatura del dispositivo (chats largos consecutivos van más lentos que un teléfono frío).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La comparación cualitativa posible se limita al propio linaje del modelo:

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Flint 40B-A2.5B Vortiax Flow GGUF (este) | ~39,8B totales / ~2,5B activos | No disponible (sliding window 513 en 35 capas) | GGUF UD-IQ2_XXS + predictores | Apache 2.0 | Requiere Vortiax Flow; streaming de expertos en iPhone |
| Flint (RecursiveSI/flint) | ~39,8B / ~2,5B activos | No disponible | Pesos originales | Apache 2.0 | Modelo base sin cuantizar |
| flint-GGUF (unsloth) | ~39,8B / ~2,5B activos | No disponible | GGUF UD-IQ2_XXS | Apache 2.0 | Compatible con llama.cpp estándar; para escritorio/servidor |

## Limitaciones y advertencias

- Calidad de cuantización: UD-IQ2_XXS es una cuantización de muy bajo bit, por lo que se espera pérdida de calidad frente al modelo en precisión completa.
- Velocidad variable: depende de la longitud del prompt, los ajustes de muestreo y la temperatura del dispositivo; conversaciones largas consecutivas rinden peor que un dispositivo frío.
- Compatibilidad restringida: no funciona con llama.cpp estándar; solo Vortiax Flow detecta y usa los tensores `vx.pred.*`. Para escritorio o servidor hay que usar el GGUF original de Unsloth.
- Contexto: 35 de las 49 capas usan ventana deslizante de 513 tokens; la longitud de contexto efectiva completa no está especificada en la información disponible.
- Idiomas: no se documentan los idiomas soportados.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos ni tasas de alucinación en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero las modificaciones (reordenado de tensores y predictores añadidos) deben respetar la atribución a RecursiveSI, Unsloth y llama.cpp (MIT).
- Predictores: están entrenados y almacenados en f16 sin versión de mayor precisión; el motor los convierte a q8_0 al cargar, lo que introduce una pequeña pérdida adicional en la predicción.
- Entrenamiento del predictor: se basa en 100 conversaciones trazadas con el modelo, por lo que su generalización a otros dominios o plantillas de chat no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/flint-VortiaxFlow-GGUF
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Cuantización de Unsloth: https://huggingface.co/unsloth/flint-GGUF
- Motor Vortiax Flow (GitHub): https://github.com/FJ-Martinez/vortiax-flow
- Sitio del proyecto: https://vortiax.es
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LinkedIn del autor: https://www.linkedin.com/in/fj-martinez
- X del autor: https://x.com/vortiax
