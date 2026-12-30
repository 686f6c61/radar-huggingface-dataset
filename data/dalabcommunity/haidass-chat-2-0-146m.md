# DALabCommunity/Haidass-Chat-2.0-146M

## Resumen
Haidass-Chat-2.0-146M es un modelo de lenguaje conversacional especializado de 146 millones de parámetros (~282 MiB en BF16), desarrollado por DALabCommunity. Deriva de `DALabCommunity/Haidass-2.0-146M-Base`, un modelo preentrenado con 264B de tokens exclusivamente en inglés, y se ha post-entrenado para ofrecer conversación cotidiana en inglés natural, directa y concisa, evitando respuestas genéricas o listas innecesarias. Está orientado a despliegue en dispositivo (on-device) y entornos con recursos limitados.

El modelo se entrenó con diálogos sintéticos generados por un profesor y afinado con GRPO iterativo on-policy sobre hardware Huawei Ascend (Atlas 800T A3, 16 dies). La actualización del 28 de diciembre de 2026 incorpora un task vector puro de aritmética con signo, podado al 35% de magnitud, más tres rondas de GRPO conservador, lo que eleva la aritmética con negativos al 91,7% y la aritmética positiva 1-100 al 96,0%.

Es relevante porque demuestra que un modelo de 146M puede superar con éxito ciertas tareas cotidianas (charla natural y aritmética básica con signo) sin los problemas típicos de los pequeños modelos de lenguaje: respuestas plantilla, listas forzadas o rechazos innecesarios. No está pensado para matemáticas de competición, programación ni razonamiento STEM complejo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer especializada denominada "haidass" (según tags), con tabla N-gram congelada de capa 2 y buffers de búsqueda int64; detalles completos no disponibles |
| Parámetros totales | 146.420.938 |
| Parámetros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible oficialmente; compatible potencialmente con cuantización a FP16/BF16 e int8 vía herramientas estándar, no confirmado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code), con versión BF16 de 295,69 MB |

## Arquitectura y entrenamiento
La arquitectura se describe en las etiquetas del modelo como "haidass", una variante de transformer con componentes específicos: una tabla N-gram de capa 2 congelada y cuatro buffers de búsqueda int64. El modelo base se preentrenó con 264B de tokens sólo en inglés. El post-entrenamiento se realizó a partir de `Haidass-2.0-146M-Base` usando diálogos sintéticos generados por un profesor (dataset `DALabCommunity/Haidass-Chat-2.0-146M-Data`, 4,49M de diálogos bilingües según la insignia del README, aunque los idiomas soportados son únicamente inglés) más GRPO iterativo on-policy sobre 16 dies Ascend 910.

La innovación principal del release del 28 de diciembre de 2026 es un task vector puro de aritmética con signo, podado al 35% de magnitud por tensor (lambda = 0,85), congelando la tabla N-gram y los buffers int64. Se entrenó en dos épocas incrementales con `peak_lr = 1.2e-5` sobre 6.100 documentos matemáticos y 8.800 de repetición de chat/técnica, frente a un control de repetición emparejado. Posteriormente se aplicaron tres rondas disjuntas de GRPO conservador on-policy con 4.608 prompts totales (3 × 1.536), `beta = 0.04-0.05`, `lr = 1.0e-6 → 8.0e-7`, `KL = 0.019`, evaluación con Qwen3.8-27B sin exposición al juez held-out de 35B MoE. El resultado se exportó a BF16 con SHA256 `c789e173fa542c3f2a370d2a0cd2c6f9d475c59eb490b57cf2fe346b1e3b18de`.

## Capacidades
- Generación de texto en inglés con estilo conversacional cotidiano: directo, natural y conciso (~30 tokens de respuesta media, 0% de listas de viñetas de relleno, 100% de parada EOS limpia).
- Manejo de humor seco, sarcasmo, subtexto y empatía en conversaciones informales.
- Aritmética diaria con números enteros del 1 al 100, incluyendo aritmética con signo: restas pequeño-menor-mayor (`3 - 5`), temperaturas negativas, balances y cálculos de cambio en dos pasos.
- Reconocimiento de contexto faltante: hace preguntas cuando no dispone de datos necesarios, sin rechazos excesivos por contexto.
- Respuestas cortas y naturales que evitan plantillas rígidas y ensayos con viñetas.
- Capacidad de conversación multi-turno en inglés (contexto exacto no disponible).
- No soporta: tool calling, function calling, agentes, razonamiento multi-paso complejo, matemáticas de competición, programación ni extracción estricta de JSON/formatos. No consta soporte multimodal ni audio.

## Casos de uso
- Chatbot conversacional en inglés en dispositivo: el modelo está optimizado para respuestas cortas (~30 tokens de media) y parada limpia, lo que permite desplegarlo en móviles o dispositivos empotrados con baja huella (~282 MiB en BF16).
- Atención al cliente con tono natural: gestiona charla cotidiana con empatía y sin plantillas, útil para asistentes de primera línea en inglés que requieran un tono humano.
- Asistente de cálculos cotidianos con signo: temperaturas bajo cero, balances negativos, cambio de billetes y restas pequeño-menor-mayor, con una precisión del 91,7% en aritmética con signo.
- Prototipado de agentes conversacionales ligeros: por su tamaño y licencia Apache 2.0, sirve como punto de partida para experimentación en investigación sobre SLM sin coste de licencia.
- Evaluación y comparación de técnicas de post-entrenamiento: el repositorio incluye el dataset sintético, el pipeline de la factoría y los scripts de auditoría (repro), por lo que es útil como referencia metodológica para GRPO y task vectors.
- Educación y demostraciones interactivas: el Space ZeroGPU ofrece una demo en navegador sin configuración, útil para talleres y presentaciones sobre modelos pequeños.
- Generación de respuestas breves en inglés para sistemas de bajo presupuesto: aplicable en entornos con poca VRAM donde un 7B no cabe y se necesita coherencia conversacional.

## Benchmarks y rendimiento

| Métrica | Release 17 dic (e9d83ba0) | Release 26 dic (0e789f5b) | Release 28 dic (actual) |
|---|---|---|---|
| Aritmética positiva 1-100 | no disponible | no disponible | 96,0% (96/100), 0 rechazos falsos |
| Aritmética con signo/negativos | no disponible | no disponible | 91,7% (55/60) |
| H2H directo vs 26 dic · 27B denso (media 3 semillas) | no disponible | 50,00% | 53,00% ± 1,80% (gana 3/3 semillas) |
| H2H directo vs 26 dic · 35B MoE held-out (media 3 semillas) | no disponible | 50,00% | dato truncado en la información disponible |
| Blind head-to-head 3 semillas vs release 26 dic | no disponible | — | 9/9 frente a los tres jueces |

Los datos de MT-Bench citados en el README como "third-party" no aparecen con valores numéricos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: ~282 MiB de pesos, lo que permite ejecución en GPU consumer muy modestas; el repo ocupa 0,9 GB en disco.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPUs consumer: RTX 3060, 4060, 4070, 4090, así como en CPU y dispositivos móviles.
- Hardware de entrenamiento usado: 16 dies de Huawei Ascend 910 (Atlas 800T A3), relevante para reproducir el post-entrenamiento, no para inferencia.
- Opciones de despliegue: el modelo usa `custom_code` en Hugging Face, por lo que requiere `trust_remote_code=True` en `transformers`; no consta soporte confirmado en llama.cpp, Ollama, vLLM ni TGI. El Space de demo emplea ZeroGPU (A10G).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque | Vanilla comparable |
|---|---|---|---|---|---|---|
| Haidass-Chat-2.0-146M | 146M | no disponible | en | Apache 2.0 | Chat cotidiano + aritmética con signo | — |
| Qwen2.5-0.5B-Instruct | 500M | 32K (típico) | multilingüe | Apache 2.0 | Asistente generalista | Mayor tamaño, más capacidades generales |
| SmolLM2-135M-Instruct | 135M | no disponible | en | Apache 2.0 | SLM conversacional | Tamaño casi idéntico |
| Phi-3-mini (3.8B) | 3.8B | 4K-128K | multilingüe | MIT | Razonamiento y código | Mucho mayor, otra categoría |

*Nota: los datos de modelos alternativos son de conocimiento general, no verificados en la información proporcionada; los detalles de contexto de los comparables no aparecen en la búsqueda.*

## Limitaciones y advertencias
- No apto para matemáticas de competición, programación, extracción estricta de JSON/formatos ni razonamiento STEM multi-paso complejo, según el propio autor.
- Solo inglés: no hay soporte multilingüe; cualquier uso en español u otros idiomas degradará la calidad.
- Riesgo de alucinación inherente a un modelo de 146M, incluso en tareas de conocimiento factual.
- Sin soporte documentado de tool calling, function calling ni ejecución de agentes.
- Longitud de contexto no especificada: no está indicado el límite real, por lo que no debe asumirse ventanas amplias.
- El modelo requiere `trust_remote_code=True` por el uso de código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- Licencia Apache 2.0: no impone restricciones de uso comercial, pero el usuario debe cumplir la atribución y las condiciones estándar.
- En el README se reportan comparaciones H2H y evaluaciones con jueces automáticos (Qwen3.8-27B y un juez 35B MoE held-out); son evaluaciones del autor y deben interpretarse con cautela.
- El dataset de entrenamiento tiene 4,49M de diálogos descritos como bilingües en la insignia, aunque el modelo declara soporte solo en inglés.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M
- Dataset de entrenamiento: https://huggingface.co/datasets/DALabCommunity/Haidass-Chat-2.0-146M-Data
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Demo interactiva (ZeroGPU): https://huggingface.co/spaces/umeiko/Haidass-Chat-2.0-146M-demo
- Repositorio del pipeline de datos y WebUI: https://github.com/Haidass/Haidass-Chat-Factory
- Repositorio del motor Ascend: https://github.com/Haidass/Haidass2.0-Ascend
- Auditoría de reproducción (JSON): `./repro/m19_20261228/m19_final_summary.json` en el repositorio del modelo
