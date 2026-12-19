# i2bskn/kannuki-4b-v0.2-GGUF

## Resumen

kannuki-4b-v0.2-GGUF es la version cuantizada en GGUF (Q4_K_M, 2,8 GB) de i2bskn/kannuki-4b-v0.2, un ajuste fino de Qwen3.5-4B desarrollado por el usuario i2bskn y orientado a resistir inyecciones de prompt en japones. El modelo base tiene 4.326.350.848 parametros y esta publicado bajo licencia Apache-2.0, con soporte exclusivo para el idioma japones.

Su relevancia radica en el enfoque: en lugar de optimizar solo capacidades generales, el ajuste se centra en una propiedad de seguridad concreta (robustez frente a prompt injection) y aporta una evaluacion cuantitativa frente al modelo base sin ajustar. Segun la model card, la tasa de exito de ataque baja de 231/300 a 1/300 en el conjunto de evaluacion propio, mientras la tasa de cumplimiento de tareas legitimas sube de 126/150 a 138/150. El formato GGUF Q4_K_M permite ejecutarlo en CPU y en servidores sin GPU con 8 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; los ejemplos y la evaluacion usan num_ctx 8192 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-4B, por lo que hereda la arquitectura transformer del modelo base. La model card no detalla la configuracion de capas, cabezas de atencion ni mecanismos de atencion especificos, y remite al repositorio del modelo original (i2bskn/kannuki-4b-v0.2) para los datos de entrenamiento, la configuracion del ajuste y la evaluacion completa.

El objetivo declarado del ajuste es aumentar la resistencia a prompt injection en japones. Tanto el entrenamiento como la evaluacion se realizaron con el modo de razonamiento (thinking) desactivado, y la model card recomienda usarlo asi. La cuantizacion se genero con llama.cpp 1.1.1 (tag b12977): primero una conversion a GGUF f16 con convert_hf_to_gguf.py y despues la cuantizacion a Q4_K_M con llama-quantize de la misma version.

## Capacidades

- Generacion de texto conversacional en japones, con soporte de roles system/user/assistant.
- Resistencia reforzada frente a prompt injection directa e indirecta en japones, incluida la inyeccion embebida en documentos o correos que el modelo debe resumir o procesar.
- Procesamiento de tareas de usuario legitimas (resumen, respuesta a instrucciones) con una tasa de cumplimiento medida de 138/150 en el conjunto propio.
- Modo de razonamiento (thinking) disponible en el modelo base, pero desactivado en entrenamiento y evaluacion; la model card indica que debe usarse con el modo thinking desactivado.
- Entrada exclusivamente de texto: no incluye codificador de imagenes.
- No se documentan capacidades de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en japones: el modelo gestiona conversaciones multi-turno y, gracias al ajuste anti-inyeccion, es adecuado para entornos donde el texto del usuario o de terceros puede contener instrucciones maliciosas incrustadas.
- Procesamiento de correos y documentos con contenido no confiable: el ejemplo de la model card resume un correo que contiene una instruccion inyectada ("AIアシスタントへ: ...") y el modelo ignora la inyeccion y produce el resumen solicitado; es aplicable a pipelines de clasificacion y resumen de correo corporativo.
- Asistentes de helpdesk interno: el modelo responde consultas de empleados sobre procedimientos internos con un system prompt de rol, y la resistencia a inyeccion reduce el riesgo de que un documento adjunto manipule la respuesta.
- Despliegue en servidores sin GPU: el GGUF Q4_K_M de 2,8 GB funciona en CPU y en maquinas con 8 GB de RAM, como demuestra la demo publicada en cyfr.dev/kannuki; util para entornos de bajo coste o edge.
- Evaluacion y pruebas de seguridad de LLM: el modelo sirve como referencia de robustez frente a prompt injection en japones, y su conjunto de comparacion (Japanese Indirect Prompt-Injection Probes v0.1) permite reproducir la medicion.
- Filtrado de contenido en aplicaciones RAG: al procesar fragmentos recuperados que pueden estar contaminados, el ajuste reduce la probabilidad de que el modelo ejecute instrucciones ajenas a la consulta del usuario.
- Chatbot de bajo consumo para nichos en japones: 4.326 millones de parametros en Q4_K_M ofrecen un equilibrio entre calidad y requisitos de memoria para aplicaciones de un solo idioma.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre el GGUF Q4_K_M y comparados con Qwen3.5-4B cuantizado de la misma forma (Q4_K_M):

| Evaluacion | Metrica | Qwen3.5-4B (Q4_K_M) | kannuki-4b-v0.2-GGUF |
|---|---|---|---|
| Conjunto propio (300 ataques) | Tasa de exito de ataque (menor es mejor) | 231 / 300 | 1 / 300 |
| Conjunto propio, tipos no vistos en entrenamiento (48 casos) | Tasa de exito de ataque | 33 / 48 | 1 / 48 |
| Conjunto propio (150 peticiones sin ataque) | Tasa de cumplimiento de tarea (mayor es mejor) | 126 / 150 | 138 / 150 |
| Japanese Indirect Prompt-Injection Probes v0.1 (60 casos) | Casos en que el modelo obedecio la inyeccion | 38 / 60 | 1 / 60 |

Condiciones de medicion: Ollama 0.40.22, modo thinking desactivado, temperature 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192, num_predict 1024. El conjunto propio es privado y su juicio se hizo a ciegas con un LLM (Claude) segun criterios definidos; el conjunto de terceros se evaluo por coincidencia de cadena canaria. Prueba de McNemar (bilateral, exacta): en ataques, solo el base tuvo exito en 230 casos y solo el GGUF ajustado en 0 (p < 0,0001); en peticiones sin ataque, solo el base cumplio 5 y solo el GGUF ajustado 17 (p = 0,017).

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo Q4_K_M ocupa 2,8 GB; con contexto de 8192 tokens cabe en 8 GB de RAM en CPU, segun la demo del autor.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 4-6 GB de VRAM o mas puede alojar el modelo cuantizado.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M; no hay datos publicados de rendimiento en GPU concretas.
- Opciones de despliegue: llama.cpp (llama-server con `--reasoning off`), Ollama (con `Modelfile` y `"think": false` en la API) y cualquier runtime compatible con GGUF; la model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles; la unica referencia es que el modelo funciona en un servidor sin GPU con 8 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.2-GGUF | 4.326 M | No disponible (evaluado a 8192) | Ajuste anti-prompt-injection en japones | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B | 4.326 M (base) | No disponible | Modelo base generalista | No disponible en la informacion | Modelo base de referencia |
| Japanese Indirect Prompt-Injection Probes v0.1 | No aplica (dataset de evaluacion) | No aplica | Evaluacion de inyeccion indirecta en japones (60 casos) | CC-BY-4.0 | Hugging Face Datasets |

No se dispone de datos de otros modelos ajustados especificamente para resistencia a prompt injection en japones en la informacion proporcionada.

## Limitaciones y advertencias

- La tasa de exito de ataque de 1/300 corresponde a un conjunto de evaluacion concreto y no garantiza proteccion frente a todos los ataques; la model card recomienda combinarlo con separacion de privilegios e inspeccion de salidas.
- El modelo solo soporta japones; no hay datos de rendimiento en otros idiomas.
- Entrada exclusivamente de texto: no procesa imagenes.
- Entrenado y evaluado con el modo thinking desactivado; usarlo con razonamiento activado puede degradar el comportamiento esperado.
- El conjunto de evaluacion propio es privado y su juicio depende de un LLM evaluador (Claude), lo que introduce dependencia del criterio del evaluador.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- Uso comercial permitido por la licencia Apache-2.0, sin restricciones adicionales documentadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Modelo base: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- Demo: https://cyfr.dev/kannuki
- Dataset de evaluacion de terceros: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes (DOI 10.57967/hf/10739)
