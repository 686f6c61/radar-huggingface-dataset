# FJ-Martinez/NemoChonk-Nano-95B-A7B-Preview-VortiaxFlow-GGUF

## Resumen

NemoChonk Nano 95B-A7B Preview · Vortiax Flow GGUF es un repositorio de cuantización en formato GGUF del modelo NemoChonk-Nano-95B-A7B-Preview, desarrollado originalmente por Mistral AI y NVIDIA. Se trata de un modelo de arquitectura híbrida con mezcla de expertos (MoE) de aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, pensado para ejecutarse en dispositivos con memoria muy limitada, como un iPhone.

El repositorio, publicado por FJ-Martinez, no re-cuantiza los pesos: parte del archivo UD-IQ2_XXS de Unsloth y reorganiza los tensores para un motor de inferencia específico llamado Vortiax Flow, un fork de llama.cpp que transmite los expertos MoE desde el SSD del dispositivo. Además, incorpora un predictor aprendido de expertos que permite precargar desde almacenamiento los expertos que necesitará el siguiente bloque MoE.

Su relevancia radica en demostrar que un modelo de ~95B parámetros con ~7B activos puede ejecutarse de forma totalmente offline en un teléfono con 12 GB de RAM, manteniendo unos 16,6-17,3 tokens por segundo en generación y 223 tokens por segundo en prefill, pese a que el archivo de 26,77 GB no cabe en la memoria que iOS concede a una aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 bloques con hyper-connections (32 Gated DeltaProduct + 8 bloques de atención dispersa); 28 bloques MoE con 512 expertos latentes, 10 activos más un experto compartido |
| Parametros totales | 95.277.374.271 (~95B) |
| Parametros activos | ~7B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ2_XXS (cuantización de Unsloth, sin modificar); router almacenado en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (`NemoChonk-Nano-95B-A7B-Preview-UD-IQ2_XXS-VortiaxFlow.gguf`, 26.765.377.536 bytes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de 40 bloques con hyper-connections: 32 bloques Gated DeltaProduct y 8 bloques de atención dispersa. De ellos, 28 son bloques MoE con 512 expertos latentes, de los cuales se activan 10 más un experto compartido por token. El modelo incluye una capa de predicción multi-token, aunque en las pruebas realizadas en el teléfono resultó más lenta que la decodificación simple (12,9-13,3 frente a 16,5-16,6 tok/s), por lo que no se utiliza.

La contribución de este repositorio es de empaquetado e inferencia, no de entrenamiento del modelo base. Los pesos tienen los mismos valores que el archivo de Unsloth; los tensores se reordenan (primero los residentes, después los expertos enrutados) y se añade un predictor aprendido de expertos almacenado como tensor `I8` (`vx.pred.n1`, 81 MiB). Este predictor se entrenó sobre 60 conversaciones (13.397 tokens de entrenamiento) trazadas con el propio modelo y acierta en el 88,1 % de los casos el top-10 de expertos del siguiente bloque MoE, frente a un 75,4 % de reutilización del router. El predictor solo modifica qué se lee del SSD, no la salida: el texto greedy es idéntico con y sin él. El router, originalmente en F32, se almacena en bf16 con valores idénticos.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: no se detalla explícitamente en la información disponible, pero el modelo base es de propósito general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidad especial: ejecución on-device con streaming de expertos desde SSD, con prefill capa por capa y precarga exacta de expertos.
- Modelo solo de texto (text only).

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo puede gestionar conversaciones multi-turno sin conexión, con ~16,6-16,8 tok/s en generación usando la plantilla de chat, manteniendo ~2,7 GiB de pesos residentes en GPU y una caché de ~3,8 GiB de expertos.
- Procesamiento de prompts largos en dispositivo: con 223 tok/s de prefill para un prompt de 2.431 tokens (10,89 s), es adecuado para tareas de resumen o análisis de documentos largos en el propio teléfono.
- Aplicaciones de privacidad estricta: al ejecutarse totalmente offline y no enviar datos a servidores, encaja en escenarios donde el texto no puede salir del dispositivo.
- Prototipado de modelos MoE de gran tamaño en hardware limitado: sirve para investigar el comportamiento de un MoE de ~95B/~7B activos en dispositivos con 12 GB de RAM mediante streaming de expertos.
- Evaluación de técnicas de precarga de expertos: el predictor `vx.pred.n1` permite medir el impacto de la predicción de expertos en la latencia de lectura desde SSD.
- Inferencia en entornos con memoria restringida: la lectura bajo demanda (~64 MiB por token desde SSD) permite ejecutar modelos que no caben en memoria, útil para demos y validación de ideas.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Prefill, prompt de 2.431 tokens | 223 tok/s (10,89 s) |
| Generación greedy, tokens 10-299, prompt de benchmark | 17,3 tok/s (57,8 ms por token, 2 ejecuciones) |
| Igual, sin el predictor aprendido | 17,0-17,1 tok/s |
| Generación greedy, tokens 10-299, prompt de chat con plantilla | 16,6-16,8 tok/s (2 ejecuciones) |
| Igual, sin el predictor aprendido | 16,5 tok/s |
| Decodificación especulativa (capa MTP) | 12,9-13,3 tok/s (descartada) |

Mediciones realizadas en un iPhone 18 Pro Max (12 GB, A20 Pro) el 22 de diciembre de 2026, en frío, con 120 s de descanso entre ejecuciones. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~2,7 GiB de pesos residentes en GPU más una caché de ~3,8 GiB de expertos (unos 90 de los 512 expertos por capa, más en los bloques iniciales); el resto permanece en SSD y se lee bajo demanda (~64 MiB por token).
- GPU recomendadas: el caso de uso principal es iPhone 18 Pro Max (12 GB, A20 Pro). Para escritorio o servidor, el autor recomienda el GGUF original de Unsloth en lugar de este archivo.
- Cabe en GPU de consumo: sí, en el sentido de que el modelo se ejecuta con streaming desde SSD; el archivo completo ocupa 26,77 GB, por lo que no cabe íntegro en la mayoría de GPU de consumo.
- Opciones de despliegue: Vortiax Flow v0.5 o superior (obligatorio, fork de llama.cpp con streaming de expertos desde SSD). No es compatible con llama.cpp estándar porque el tensor extra no forma parte de su arquitectura `nemochonk`.
- Latencia y throughput: 57,8 ms por token en generación (17,3 tok/s) y 223 tok/s en prefill, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview · Vortiax Flow GGUF | ~95B totales / ~7B activos | No disponible | 17,3 tok/s generación, 223 tok/s prefill en iPhone 18 Pro Max | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face (este repo) |
| Unsloth NemoChonk-Nano-95B-A7B-Preview-GGUF | ~95B totales / ~7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face; compatible con llama.cpp estándar |
| NemoChonk-Nano-95B-A7B-Preview (base) | ~95B totales / ~7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo en versión preview: Mistral AI y NVIDIA lo publicaron como preview, por lo que puede cambiar o presentar comportamiento inestable.
- Velocidad variable: depende de la longitud del prompt, los ajustes de muestreo y la temperatura del teléfono; conversaciones largas seguidas rinden menos que un teléfono frío.
- Cuantización de 2 bits: UD-IQ2_XXS mantiene el modelo dentro del alcance del teléfono, pero con cierta pérdida de calidad frente a archivos de más bits.
- Solo texto: no soporta visión, audio ni otras modalidades.
- Compatibilidad restringida: requiere Vortiax Flow v0.5 o superior; llama.cpp estándar no lo soporta.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con posibles restricciones para uso comercial que deben revisarse en el archivo LICENSE.md.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de lenguaje.
- Idiomas soportados no especificados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/NemoChonk-Nano-95B-A7B-Preview-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Motor Vortiax Flow (GitHub): https://github.com/FJ-Martinez/vortiax-flow
- Sitio del proyecto: https://vortiax.es
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LinkedIn del autor: https://www.linkedin.com/in/fj-martinez
- X del autor: https://x.com/vortiax
