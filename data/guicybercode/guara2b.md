# guicybercode/Guara2B

## Resumen

Guará 2B es un modelo de conversación en portugués de Brasil desarrollado por la comunidad cybercodebr (usuario guicybercode), derivado del modelo base unsloth/Qwen3.5-2B. Se trata de un ajuste supervisado (SFT) mediante LoRA sobre la arquitectura Qwen3.5, con 2.431.476.544 parámetros totales, orientado a ofrecer respuestas claras, cercanas y culturalmente contextualizadas en portugués brasileño, con especial atención a la cultura de São Paulo. El nombre proviene de la Represa de Guarapiranga y del ave guará.

El modelo resuelve el problema de disponer de un asistente conversacional ligero y de código abierto que responda de forma natural en portugués de Brasil, un idioma con menor cobertura en modelos abiertos que el inglés. Su ventana de contexto de 262.144 tokens y su empaquetado en GGUF Q4_K_M (aproximadamente 1,31 GB) lo hacen apto para ejecutarse en hardware de consumo con llama.cpp.

El repositorio publica tanto los pesos cuantizados en GGUF como los adaptadores LoRA de dos rondas de entrenamiento (v1 y v3), lo que permite reproducir y continuar el ajuste sobre la base Qwen3.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), transformer con ajuste SFT mediante LoRA |
| Parametros totales | 2.431.476.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M; adaptadores LoRA en precisión de entrenamiento (forma de cuantización no especificada) |
| Idiomas soportados | portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B, un transformer de la familia Qwen3.5 con 2.431.476.544 parámetros. Sobre esa base se aplicó un ajuste supervisado (SFT) con LoRA en dos rondas: la v1 con r = 96, alpha = 96 y dropout 0, y la v3 con r = 320, alpha = 320 y dropout 0, que entrena 218.234.880 parámetros (8,98% del total). La pila de entrenamiento de la v3 incluye Unsloth 2026.11.3, Transformers 5.17.0, PEFT 0.21.2 y TRL 1.15.0. El prompt de sistema empleado en el entrenamiento define al modelo como un asistente brasileño de la Zona Sur de São Paulo que responde siempre en portugués de Brasil.

Un detalle técnico relevante es que el adaptador LoRA de la v3 se entrenó sobre el Guará ya fusionado de la ronda anterior (`BASE_GUARA_V2_MESCLADA`), por lo que no debe cargarse directamente sobre el Qwen3.5-2B crudo: el archivo de inferencia recomendado para la v3 es el GGUF `v3/guara2b-q4_k_m.gguf`. El adaptador de la v1, en `lora/`, sí se carga directamente sobre unsloth/Qwen3.5-2B. El template de chat utiliza los tokens `<|im_start|>` y `<|im_end|>` (id 248046), y la respuesta del asistente abre con un bloque de etiquetas think vacío.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con tono claro, cercano y directo.
- Conocimiento de cultura brasileña, con énfasis en São Paulo.
- Ventana de contexto de 262.144 tokens, apta para conversaciones multi-turno largas y documentos extensos.
- Plantilla de chat compatible con la API de OpenAI (`/v1/chat/completions`) a través de llama-server.
- Bloques de razonamiento mediante etiquetas think (heredados del formato Qwen3.5).
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al portugués de Brasil según la model card; no se documenta soporte de otros idiomas.

## Casos de uso

- Atención al cliente en portugués brasileño: el modelo mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite adjuntar historiales extensos o documentación de producto y responder con un tono cercano y culturalmente adecuado.
- Asistente local en hardware de consumo: el GGUF Q4_K_M de 1,31 GB se ejecuta en llama.cpp con `-ngl 99` en GPU o en CPU sin GPU, lo que facilita desplegar un chatbot en un portátil o en un equipo de oficina sin infraestructura dedicada.
- Chatbot cultural y turístico sobre São Paulo: el ajuste con el prompt de sistema centrado en la Zona Sur de São Paulo lo hace adecuado para guías informativas sobre la ciudad, la Represa de Guarapiranga y la cultura local.
- Prototipado rápido de aplicaciones conversacionales: el servidor llama-server expone una API compatible con OpenAI en `http://localhost:8080/v1`, de modo que se puede integrar con el SDK oficial de OpenAI sin cambiar el código de cliente.
- Generación de respuestas en portugués de Brasil para plataformas comunitarias: el modelo puede redactar contestaciones, publicaciones y mensajes con registro informal y brasileño, útil para foros, redes y soporte de comunidades.
- Base para ajuste adicional (fine-tuning): al publicarse los adaptadores LoRA y el script de entrenamiento, equipos que necesiten especializar el modelo en un dominio concreto pueden continuar el SFT sobre la base Qwen3.5-2B con PEFT y TRL.
- Resumen y análisis de documentos largos en portugués: la ventana de 262.144 tokens permite procesar informes o transcripciones extensas en una sola pasada, aunque la memoria necesaria crece con el contexto configurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el GGUF Q4_K_M de 1,31 GB, la memoria de pesos ronda los 1,5 GB; el consumo total depende del contexto configurado con `-c`. Un contexto de 8192 tokens cabe en menos memoria que el máximo de 262.144.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar el GGUF Q4_K_M, incluidas RTX 3050, RTX 4060 y superiores; también es viable en CPU.
- Cabe en GPU de consumo: sí, con el GGUF Q4_K_M y contextos moderados.
- Opciones de despliegue: llama.cpp mediante `llama-server`, que expone una API compatible con OpenAI; los adaptadores LoRA se pueden cargar con PEFT y Transformers (versión 5.17.0 usada en el entrenamiento).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: el repositorio es privado; la descarga con `hf download` requiere el token de una cuenta con acceso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Guará 2B (este modelo) | 2.431.476.544 | 262.144 tokens | portugués de Brasil | Apache 2.0 | GGUF Q4_K_M y LoRA en HF (repo privado) |
| Qwen3.5-2B (base) | 2,43 mil millones | no disponible | no disponible | Apache 2.0 | público en HF |
| unsloth/Qwen3.5-2B | no disponible | no disponible | no disponible | Apache 2.0 | público en HF |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el ajuste con un prompt de sistema centrado en São Paulo puede sesgar las respuestas hacia esa perspectiva cultural.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como modelo de 2,43 mil millones de parámetros, la precisión factual en temas especializados es limitada.
- Limitaciones de contexto: aunque la ventana nominal es de 262.144 tokens, el uso de contextos muy largos incrementa el consumo de memoria y puede degradar la calidad; la model card recomienda valores menores, como 8192, para caber en menos memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio es privado y el acceso requiere el token de una cuenta autorizada.
- Advertencia de carga de adaptadores: el LoRA de la v3 se entrenó sobre el Guará ya fusionado de la ronda anterior y no debe cargarse sobre el Qwen3.5-2B crudo; para la v3 debe usarse el GGUF `v3/guara2b-q4_k_m.gguf`.
- Cobertura de idiomas: solo se documenta portugués de Brasil; no hay garantía de calidad en otros idiomas.
- Capacidades no verificadas: no hay información sobre tool calling, agentes, visión o audio.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guicybercode/Guara2B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Qwen3.5-2B (referencia de licencia): https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor: https://huggingface.co/guicybercode
- llama.cpp: https://github.com/ggml-org/llama.cpp
