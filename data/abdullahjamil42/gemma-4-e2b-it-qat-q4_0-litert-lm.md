# abdullahjamil42/gemma-4-E2B-it-qat-q4_0-litert-lm

## Resumen

Gemma 4 E2B-it es un modelo de lenguaje de la familia Gemma 4 desarrollado por Google DeepMind, orientado a inferencia en dispositivo (on-device) y entornos de recursos limitados. Esta ficha concreta, publicada por el usuario abdullahjamil42, no es un modelo nuevo sino una reexportación de los pesos QAT Q4_0 de Google al formato LiteRT-LM, pensada para ejecutarse en CPU ARM de gama baja, con un Raspberry Pi 5 (8 GB) como plataforma de referencia.

El problema que resuelve es la brecha entre los pesos cuantizados oficiales de Google (que mezclan precisiones de 2, 4 y 8 bits) y el despliegue real en hardware de borde: reexportar todos los pesos a 4 bits en bloques de 32 mejora la calidad de las respuestas a costa de una ligera pérdida de velocidad y un mayor consumo de RAM. El autor reporta 60/60 aciertos frente a 52/60 en su evaluación de 60 preguntas, con un pico de 2,64 GB de RAM y 7,6 tokens/s en el Pi 5.

Es relevante porque demuestra una vía práctica para asistentes conversacionales offline multilingües (seis idiomas: inglés, español, hindi, urdu, chino y japonés) en hardware de menos de 100 euros, con licencia Apache-2.0 y un runtime específico (LiteRT-LM) que reduce el consumo de memoria frente a llama.cpp en el mismo dispositivo. La arquitectura subyacente es la de Gemma 4 E2B-it; el tamaño de contexto y el número exacto de parámetros no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles no disponibles) |
| Parametros totales | clase 2B (cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el runtime se configura con max_num_tokens=2048 en el ejemplo) |
| Tipos de cuantizacion | int4 blockwise, bloque de 32, escala en la rejilla QAT |
| Idiomas soportados | en, es, hi, ur, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | .litertlm (LiteRT-LM) |
| Tamano del fichero | 2,6 GB |
| Modalidad | texto a texto |
| Runtime | LiteRT-LM 0.19+, backend CPU |
| Modelo base | google/gemma-4-E2B-it-qat-q4_0-unquantized |

## Arquitectura y entrenamiento

El modelo es una reexportación de los pesos de Gemma 4 E2B-it con entrenamiento consciente de cuantización (QAT) que Google publica como `gemma-4-E2B-it-qat-q4_0-unquantized`. La exportación se realizó con `litert-torch` (`generative.export_hf`) aplicando una receta de cuantización de 4 bits en bloques de 32 en todas las capas, con firmas de prefill de 8, 16, 32 y 128 tokens (frente a las 128 y 1024 del fichero oficial de Google). No se aportan datos sobre el entrenamiento original: composición del dataset, número de tokens, uso de RLHF/DPO ni innovaciones de atención quedan fuera del alcance de esta model card y remiten a la ficha de Google.

La innovación técnica destacable es de despliegue, no de entrenamiento: el uso del backend LiteRT-LM con YNNPACK y XNNPACK, donde YNNPACK no acepta capas int4 blockwise y XNNPACK las reempaqueta en carga. El autor recomienda un `cache_dir` en disco para que ese reempaquetado (unos 4,4 GB en el Pi 5) sea paginable en lugar de residir en memoria del proceso. También sugiere cachear el system prompt y clonar la sesión por turno para evitar rehacer el prefill.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, español, hindi, urdu, chino y japonés.
- Respuestas a preguntas factuales y manejo básico de números (el autor mide escritura correcta de cifras en urdu, hindi y chino).
- Tool calling simple, limitado a comandos de una línea según la model card.
- Conversación multi-turno mediante la API de conversación de LiteRT-LM.
- Ejecución totalmente offline en CPU, sin GPU ni aceleradores.
- No incluye visión ni audio: las partes multimodal de Gemma 4 no están en este fichero.
- No soporta fine-tuning en este formato; se comporta como Gemma 4 E2B-it.

## Casos de uso

- Asistente de voz offline en Raspberry Pi 5: el autor lo emplea como motor de un asistente de seis idiomas sobre CPU; encaja por su pico de 2,64 GB de RAM y su latencia de primer token de 0,48 s.
- Chatbot de atención al cliente en kioscos o dispositivos sin conectividad: la ventana configurable a 2048 tokens permite conversaciones multi-turno con contexto de sesión suficiente para consultas de soporte.
- Traducción y asistencia multilingüe local: cubre inglés, español, hindi, urdu, chino y japonés, útil en entornos educativos o sanitarios con requisitos de privacidad.
- Automatización doméstica con comandos de una línea: el soporte de tool calling simple permite mapear frases a acciones concretas en un hub local.
- Procesamiento de documentos en el borde: resúmenes y extracción de datos en dispositivos sin red, con verificación humana dado el riesgo de error factual.
- Prototipado de agentes embebidos: sirve para validar flujos de agente en hardware de bajo coste antes de escalar a modelos mayores.
- Demos y formación: permite mostrar inferencia LLM real en un dispositivo de menos de 100 euros sin dependencia de la nube.

## Benchmarks y rendimiento

Evaluación propia del autor en Raspberry Pi 5 (8 GB), CPU, 4 hilos, frente a la exportación oficial 2/4 bits de Google:

| Metrica | Este fichero | Exportacion 2/4 bits |
|---|---|---|
| Evaluacion de 60 preguntas (hechos, numeros, 6 idiomas) | 60 / 60 | 52 / 60 |
| Numeros correctos (ur / hi / zh) | 14 / 9 / 13 | 3 / 8 / 8 |
| Primer token | 0,48 s | 0,43 s |
| Velocidad de escritura (mediana de 5 idiomas) | 7,6 tokens/s | 11,2 tokens/s |
| RAM pico | 2,64 GB | 2,03 GB |

Comparación adicional aportada por el autor: frente a Gemma 4 E2B en llama.cpp (GGUF Q4_0) en el mismo Pi, LiteRT-LM usó unos 1,7 GB de RAM en lugar de 4,2 GB y escribió más rápido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: unos 4 GB libres o más según la model card; pico medido de 2,64 GB en Pi 5, más espacio en disco para la caché de pesos (hasta el tamaño del modelo, ~2,6 GB).
- Almacenamiento: 2,6 GB para el fichero; primera carga tras reinicio de unos 30 s con tarjeta SD, posteriores de unos 18 s.
- CPU: ARM de gama baja; medido con 4 hilos en Raspberry Pi 5. No requiere GPU.
- GPU: no aplica en este formato; el backend es CPU.
- Despliegue: LiteRT-LM 0.19+ (`pip install litert-lm`), backend CPU, YNNPACK activado y `cache_dir` en disco.
- Throughput: 7,6 tokens/s de mediana en Pi 5; latencia de primer token de 0,48 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este fichero (Gemma 4 E2B-it QAT Q4_0 LiteRT-LM) | clase 2B | no disponible | .litertlm | Apache-2.0 | 60/60 en eval del autor; 2,64 GB RAM; 7,6 tok/s en Pi 5 |
| litert-community/gemma-4-E2B-it-litert-lm | clase 2B | no disponible | .litertlm | Apache-2.0 | Mezcla 2/4/8 bits; 52/60; 2,03 GB RAM; 11,2 tok/s |
| Gemma 4 E2B en llama.cpp (Q4_0 GGUF) | clase 2B | no disponible | GGUF | Apache-2.0 | Unos 4,2 GB RAM en Pi 5; más lento que LiteRT-LM según el autor |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | clase 2B | no disponible | safetensors (presumible) | Apache-2.0 | Pesos QAT de origen; requiere exportación |

## Limitaciones y advertencias

- Modelo de clase 2B: puede equivocarse en hechos y aritmética, y puede ignorar instrucciones en prompts largos; conviene verificar respuestas críticas.
- Solo texto: no hay visión ni audio en este fichero pese a que Gemma 4 los soporte.
- Tool calling limitado a comandos de una línea; no apto para flujos de agente complejos.
- Sin fine-tuning posible en este formato; el comportamiento es el de Gemma 4 E2B-it.
- Sesgos: no se documentan en esta ficha; remiten a la model card de Google.
- Contexto: no se especifica la longitud máxima nativa; el ejemplo de uso configura 2048 tokens.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base de Google.
- En producción: la caché de pesos en disco puede crecer hasta el tamaño del modelo y la primera carga es lenta; sin `cache_dir` el reempaquetado consume unos 4,4 GB de RAM.
- Repositorio con 8 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdullahjamil42/gemma-4-E2B-it-qat-q4_0-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Model card de Gemma 4 E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Exportación oficial LiteRT: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- LiteRT-LM (runtime): https://github.com/google-ai-edge/LiteRT-LM
