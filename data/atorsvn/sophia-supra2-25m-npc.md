# atorsvn/Sophia-Supra2-25M-NPC

## Resumen

Sophia-Supra2-25M-NPC es un modelo de lenguaje conversacional de 25,37 millones de parámetros desarrollado por el usuario atorsvn, obtenido mediante fine-tuning de SupraLabs/Supra2-Medium-Base (arquitectura Qwen3). Su propósito es funcionar como un NPC conversacional completamente offline que se ejecuta en el navegador mediante WebAssembly, sin necesidad de servidor backend, con latencias de entre 55 y 122 ms por respuesta.

El modelo está diseñado para personajes con personalidad consistente, recuerdo del nombre del usuario, hechos básicos del mundo, aritmética exacta, reloj en vivo y tolerancia a errores tipográficos. Para ello combina el modelo neuronal con un router neuro-simbólico de micro-intenciones (`sophia_router.js`) de 0,1 ms que intercepta y resuelve consultas deterministas antes de invocar al modelo.

Su relevancia radica en demostrar que es posible desplegar un NPC conversacional funcional en el navegador con un presupuesto de parámetros mínimo (25M), cuantización Q6_K de 21 MB en GGUF y 29,11 MiB en formato WASM, lo que lo hace adecuado para juegos web, demos interactivas y aplicaciones de privacidad estricta donde los datos no pueden salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (7 capas, dimensión 512, vocabulario 16.384, rope_theta=10000.0) |
| Parametros totales | 25.371.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (GGUF de 21 MB; WASM ASML v3 de 29,11 MiB); safetensors en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q6_K), WASM (.asmbin) |

## Arquitectura y entrenamiento

El modelo parte de SupraLabs/Supra2-Medium-Base, un transformer de arquitectura Qwen3 con 7 capas, dimensión de modelo de 512, vocabulario de 16.384 tokens y `rope_theta=10000.0`. Sobre esa base se realizó un fine-tuning conversacional utilizando el dataset `shubhamprakash108/simple-human-chat-10k` combinado con turnos limpios de personaje Sophia, tolerancia a errores tipográficos y datos de grounding, con un total de 5.659 ejemplos de entrenamiento y 250 de validación.

La innovación técnica principal no reside en el modelo neuronal sino en el router neuro-simbólico de micro-intenciones (`sophia_router.js`), que con 0,1 ms de latencia resuelve de forma determinista consultas de aritmética exacta, hora actual, recuperación del nombre del usuario y hechos básicos del mundo, derivando al modelo solo las consultas abiertas. El fine-tuning redujo la pérdida de validación de 3,2430 (base) a 0,8593 en la época 3. El prompt utiliza el formato `<s>[CTX: {ctx}]\nUser: {prompt}\nSophia: {response}</s>` con BOS id 1 y EOS id 2, y decodificación recomendada de `temperature=0.15`, `top_p=0.75`, `top_k=8`.

## Capacidades

- Generación de texto conversacional en inglés con persona consistente (Sophia).
- Recuerdo del nombre del usuario dentro de la conversación.
- Respuestas a hechos básicos del mundo mediante grounding.
- Aritmética exacta y consulta de la hora en vivo, resueltas por el router neuro-simbólico.
- Tolerancia a errores tipográficos en la entrada del usuario.
- Ejecución 100% local en el navegador vía WebAssembly, sin backend.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- NPC en juegos web: el modelo se integra en un motor de juego basado en navegador y gestiona diálogos con personalidad fija a 85 ms de media por respuesta, sin infraestructura de servidor ni coste de inferencia en la nube.
- Asistentes de atención en kioscos offline: en entornos sin conectividad (ferias, museos, comercios), el modelo responde consultas frecuentes sobre horarios, precios o indicaciones gracias al router determinista para datos exactos.
- Demos interactivas de bajo coste: prototipos de personajes conversacionales que se despliegan como páginas estáticas en Hugging Face Spaces o CDN, con un peso total de 29,11 MiB en WASM.
- Aplicaciones con requisitos de privacidad estricta: al ejecutarse íntegramente en el dispositivo, ninguna conversación del usuario abandona el navegador, lo que lo hace apto para contextos sanitarios, educativos o infantiles.
- Formación y talleres sobre LLM en el navegador: por su tamaño reducido y su runtime WASM, sirve como ejemplo didáctico de cuantización Q6_K, fine-tuning de modelos pequeños y despliegue edge.
- Chatbots de marca con voz: combinado con SupraTTS-1.0-Preview (TTS neuronal de 1,03M parámetros mencionado en la model card), permite un asistente hablado completamente local en el navegador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (base) | 3,2430 |
| Perdida de validacion (epoca 3) | 0,8593 |
| Tasa de aprobacion evaluacion | 12/12 en Chromium WASM (0 errores de consola/pagina) |
| Latencia WASM monohilo media | 85,0 ms (rango 55-122 ms) |
| Tamano del artefacto WASM | 29,11 MiB (Q6_K .asmbin) |
| Tamano GGUF | 21 MB (Q6_K) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en Q6_K (21 MB de pesos GGUF más overhead de contexto y KV cache), apto para cualquier GPU o incluso CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en navegador. En GPU, cualquier tarjeta consumer es sobrada (RTX 3060, RTX 4090, etc.).
- Cabe en cualquier consumer GPU y en la mayoría de dispositivos móviles y navegadores modernos con soporte WebAssembly.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF Q6_K), runtime WASM `llm.asm` de SupraLabs (formato `.asmbin`), y endpoints de Hugging Face.
- Latencia y throughput: 85,0 ms de media por respuesta en WASM monohilo en Chromium (rango 55-122 ms); el router neuro-simbólico añade 0,1 ms en las consultas deterministas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Sophia-Supra2-25M-NPC | 25,37M | No disponible | Apache 2.0 | WASM, GGUF, safetensors | Fine-tuning conversacional de Supra2-Medium-Base con router neuro-simbólico |
| SupraLabs/Supra2-Medium-Base | 25,37M | No disponible | No disponible | safetensors, GGUF | Modelo base sin fine-tuning conversacional ni router |
| Modelos conversacionales de ~25M | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados de alternativas comparables |

La comparativa directa con otros modelos de la misma categoría (NPC conversacionales de ~25M en navegador) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La longitud de contexto no está especificada en la model card, lo que dificulta planificar conversaciones largas.
- El rendimiento en conocimiento factual abierto es limitado por su tamaño (25M parámetros); las respuestas sobre hechos del mundo dependen en gran medida del router y del grounding, no del modelo neuronal.
- Riesgo de alucinación en consultas abiertas fuera del dominio conversacional entrenado.
- El dataset de entrenamiento es de chat humano simple (10k ejemplos), por lo que el modelo puede degradarse ante temas técnicos, código o razonamiento complejo.
- No dispone de tool calling ni capacidades de agente, por lo que no es apto para pipelines automatizados que requieran invocar herramientas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Supra2-Medium-Base tiene licencia no disponible en la información proporcionada; conviene verificar la compatibilidad de licencias antes de uso comercial.
- El router neuro-simbólico (`sophia_router.js`) es un componente JavaScript externo al modelo; su comportamiento y cobertura de intenciones deben auditarse antes de producción.
- El modelo está pensado para personajes tipo NPC; usarlo como asistente generalista no es su caso de uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atorsvn/Sophia-Supra2-25M-NPC
- Modelo base: https://huggingface.co/SupraLabs/Supra2-Medium-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/shubhamprakash108/simple-human-chat-10k
- Demo en navegador (Space): https://huggingface.co/spaces/atorsvn/sophia-offline-super8
- Organización SupraLabs: https://huggingface.co/SupraLabs
