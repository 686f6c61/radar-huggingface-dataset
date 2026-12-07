# APLUX-Pandora/Hy-MT2-1.8B

## Resumen

Hy-MT2-1.8B es un modelo especializado en traducción automática, derivado del modelo base tencent/Hy-MT2-1.8B, que APLUX-Pandora ha empaquetado y adaptado para su ejecución en dispositivos con SoC Qualcomm (QCS8550, QCS9075/IQ9, QCS8625 y QCS8275/IQ8). El modelo traduce entre chino, inglés, francés, alemán, español, árabe, japonés, coreano y tailandés directamente en hardware móvil y embebido, sin necesidad de una GPU de servidor ni de instalación separada del runtime QNN.

El problema que resuelve es la traducción multilingüe de baja latencia en el propio dispositivo (on-device), un escenario donde enviar texto a la nube plantea problemas de privacidad, coste y conectividad. Para ello, los pesos se distribuyen en formato AIDEM y se cargan mediante un SDK específico que aprovecha el acelerador neuronal Qualcomm (QNN 2.48) a través de Aidlux LMS.

El modelo tiene 1.800 millones de parámetros (según el nombre) y una ventana de contexto útil de 8.160 tokens, suficiente para párrafos y documentos cortos. Su licencia Apache-2.0 y su naturaleza compacta lo hacen relevante para integraciones en aplicaciones móviles, IoT y sistemas de traducción en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT2-1.8B; pesos empaquetados en formato AIDEM para QNN) |
| Parametros totales | 1.800 millones (según denominación del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.160 tokens de contexto útil |
| Tipos de cuantizacion | no disponible (empaquetado específico por SoC en formato AIDEM; no se detallan bits) |
| Idiomas soportados | chino, inglés, francés, alemán, español, árabe, japonés, coreano, tailandés |
| Licencia | Apache-2.0 |
| Formato de pesos | AIDEM (cargado por SDK `pandora_hy_mt2_1_8b`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo base tencent/Hy-MT2-1.8B en la información disponible. Por la denominación y el pipeline (`translation`), se trata de un transformer decoder-only de 1.800 millones de parámetros orientado a traducción. Los pesos distribuidos por APLUX-Pandora están empaquetados en formato AIDEM, organizados por target de SoC (`qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`), lo que indica compilación y cuantización específica para el acelerador QNN 2.48 de Qualcomm.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El SDK aplica por defecto decodificación greedy (`do_sample=False`) con `max_new_tokens=None`, acotado por EOS o por el contexto restante de 8.160 tokens; el autor recomienda un preset de muestreo para traducción (temperatura 0,7, top-p 0,6, top-k 20, repetition penalty 1,05).

## Capacidades

- Traducción automática entre nueve idiomas: chino, inglés, francés, alemán, español, árabe, japonés, coreano y tailandés.
- Traducción con y sin el chino como lengua puente: plantilla específica cuando el origen o el destino es chino, y plantilla en inglés para pares entre lenguas no chinas.
- Generación de texto conversacional en formato de mensajes (rol `user`), lo que permite integrarlo en interfaces tipo chat.
- Ejecución on-device en SoC Qualcomm mediante el runtime QNN y Aidlux LMS.
- Soporte de peticiones concurrentes mediante `max_concurrency=K` y carga multi-shard asíncrona con `async_init=True`.
- Exposición mediante API Python (`pandora_hy_mt2_1_8b.LanguageModel`) y API compatible con OpenAI.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción en aplicaciones móviles sin conexión: integración del SDK en apps Android o Linux embebido sobre QCS8550/QCS8625 para traducir texto de la interfaz o mensajes del usuario sin enviar datos a la nube, preservando la privacidad.
- Subtitulado y mensajería en tiempo real en dispositivos IoT: traducción de cadenas cortas con latencia baja aprovechando el acelerador QNN del SoC, adecuada para pantallas informativas, wearables o terminales de atención en mostrador.
- Traducción de documentación técnica y correos: con 8.160 tokens de contexto útil, el modelo puede procesar párrafos y secciones completas manteniendo coherencia terminológica dentro del mismo fragmento.
- Asistentes de viaje en hardware dedicado: dispositivos portátiles con SoC Qualcomm que traduzcan entre español, inglés, francés, alemán, árabe, japonés, coreano, tailandés y chino sin dependencia de red.
- Localización de contenido en pipelines internos: uso del SDK Python para preproducir traducciones de textos de producto o soporte, con control de muestreo (temperatura, top-p) para equilibrar fidelidad y fluidez.
- Servicio de traducción autohospedado con API OpenAI-compatible: despliegue del demo web o del endpoint compatible para integrar la traducción en aplicaciones existentes que ya consumen una API de chat.
- Moderación y normalización multilingüe en foros: traducción previa de mensajes a un idioma común para su revisión por parte de equipos que no dominan los nueve idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS8550, QCS9075/IQ9, QCS8625 y QCS8275/IQ8, con QNN 2.48 y Aidlux LMS (`sudo lms check` debe devolver true).
- No requiere instalación separada de QNN; el runtime se gestiona a través de Aidlux LMS.
- No está pensado para GPU de servidor (A100, H100) ni para tarjetas consumer (RTX 4090); el formato AIDEM y el SDK están atados al acelerador Qualcomm.
- VRAM estimada: no aplica en el sentido convencional; el consumo depende de la memoria del SoC y del target compilado (el repo ocupa 6,6 GB, incluyendo todos los targets).
- Despliegue: SDK Python `pandora_hy_mt2_1_8b`, demo web del repositorio GitHub y endpoint compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Hy-MT2-1.8B | 1.800 M | 8.160 tokens | Traducción on-device Qualcomm (AIDEM/QNN) | Apache-2.0 | Hugging Face + SDK propio |
| tencent/Hy-MT2-1.8B | 1.800 M | no disponible | Modelo base de traducción | no disponible en la información | Hugging Face |
| NLLB-200 (variantes pequeñas) | 600 M–54.500 M | 512 tokens | Traducción multilingüe (200 idiomas) | CC-BY-NC 4.0 en varias variantes | Hugging Face |
| M2M-100 (418M/1.2B) | 418 M / 1.200 M | 1.024 tokens | Traducción multilingüe (100 idiomas) | MIT | Hugging Face |

La comparación con NLLB-200 y M2M-100 es orientativa: cubren más idiomas, pero no ofrecen empaquetado para aceleradores Qualcomm ni un SDK on-device equivalente. No se dispone de datos de benchmarks que permitan comparar calidad de traducción entre estos modelos.

## Limitaciones y advertencias

- El modelo está atado a hardware Qualcomm concreto y al runtime Aidlux LMS; no es portable a GPU convencional ni a CPU genérica sin trabajo adicional.
- El contexto útil es de 8.160 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo cubre nueve idiomas; no se documentan otros pares lingüísticos.
- No se han publicado benchmarks de calidad de traducción, por lo que no es posible verificar su rendimiento frente a alternativas.
- Riesgo de alucinación y de omisiones en textos ambiguos o muy especializados; el prompt recomienda pedir solo la traducción sin explicaciones, pero no garantiza fidelidad absoluta.
- El SDK aplica greedy decoding por defecto; el preset de muestreo recomendado (temperatura 0,7) puede introducir variabilidad entre ejecuciones.
- La licencia del modelo es Apache-2.0, pero el repositorio de demo documenta términos del SDK y del runtime del proveedor que deben revisarse antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la grabación de demo está reservada para después del lanzamiento; la madurez del ecosistema es baja.
- No se documentan sesgos específicos; al ser un modelo de traducción, puede reflejar sesgos presentes en sus datos de entrenamiento (no detallados).

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Hy-MT2-1.8B
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Repositorio demo: https://github.com/APLUX-Pandora/hy-mt2-1.8b-demo
- API Python: https://github.com/APLUX-Pandora/hy-mt2-1.8b-demo/blob/main/sdk/PYTHON_API.md
- API OpenAI: https://github.com/APLUX-Pandora/hy-mt2-1.8b-demo/blob/main/openai/README.md
- Ejemplos: https://github.com/APLUX-Pandora/hy-mt2-1.8b-demo/blob/main/examples/README.md
- Tabla de idiomas: https://github.com/APLUX-Pandora/hy-mt2-1.8b-demo/blob/main/sdk/PYTHON_API.md#translation-language-values
