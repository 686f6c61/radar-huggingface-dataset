# ersaayan/Ersa-Bilge-9B-Chat-TR

## Resumen

Ersa-Bilge-9B-Chat-TR es un modelo de generación de texto en turco de 9.031.693.312 parámetros, desarrollado por el autor independiente ersaayan mediante ajuste fino supervisado (SFT) con LoRA sobre el modelo base BILGEM-AI/Bilge-9B-base, propiedad de TÜBİTAK BİLGEM. El modelo está orientado a conversación en turco y soporta "razonamiento híbrido": puede responder de forma directa o activar un bloque de pensamiento previo (etiquetas think) controlado mediante el parámetro `enable_thinking` de la plantilla de chat.

La relevancia del modelo radica en que cubre el nicho de modelos conversacionales abiertos específicamente entrenados para turco, con soporte de tool calling (gracias al dataset atasoglu/turkish-tool-calling-10k) y un mecanismo de razonamiento activable por prompt. La versión publicada es la v0.2 y se distribuye en safetensors (BF16, 18,1 GB de repositorio) con una versión GGUF publicada en un repositorio separado. La licencia es la Bilge Community License 1.0, que exige la atribución "Built with Bilge — https://bilge.gov.tr/license".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), con modo de razonamiento híbrido |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (valor usado en los ejemplos de vLLM de la model card) |
| Tipos de cuantizacion | BF16 en el repositorio principal; versiones GGUF en repositorio separado (tipos concretos no disponibles) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (`other`, enlace: https://bilge.gov.tr/license) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer denso de aproximadamente 9.000 millones de parámetros etiquetado con la arquitectura `qwen3` en los metadatos del Hub. El ajuste se realizó mediante SFT con LoRA y posterior fusión a BF16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

Los datasets declarados en la model card son: MarulAI/Marul-SFT-TR, openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1, egenksban10/tohum-tr-talimat, barandinho/turkish-reasoning-distilled-sft, 137N/trinity-turkish-sft, atasoglu/turkish-tool-calling-10k y CohereLabs/aya_dataset. La innovación técnica destacable es el modo de razonamiento híbrido: la plantilla de chat acepta `enable_thinking` (True/False), y también reconoce las marcas `/think` y `/no_think` en los mensajes de sistema o de usuario; si ambas aparecen en el mismo mensaje, prevalece `/no_think`. La coincidencia es por subcadena (por ejemplo, `/thinking` cuenta como `/think`). Las etiquetas think son texto plano, no tokens especiales, por lo que permanecen en la salida aunque se decodifique con `skip_special_tokens=True`.

## Capacidades

- Generación de texto conversacional multi-turno en turco.
- Razonamiento híbrido: modo de pensamiento paso a paso activable o desactivable por prompt o por parámetro de plantilla.
- Razonamiento matemático básico (el ejemplo de la model card resuelve un problema de velocidad y distancia).
- Soporte de tool calling / function calling, respaldado por el dataset atasoglu/turkish-tool-calling-10k.
- Capacidad de agentes y razonamiento multi-paso mediante el modo de pensamiento.
- Capacidades multilingües limitadas: el modelo está etiquetado únicamente como turco (`language: tr`).
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de OpenAI vía vLLM.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con una ventana de 8192 tokens, adecuada para hilos de soporte con historial moderado; el modo sin pensamiento (`enable_thinking=False`) reduce la latencia en respuestas rutinarias.
- Asistentes con tool calling: la inclusión del dataset turkish-tool-calling-10k permite integrar el modelo en flujos que invocan funciones externas (consultas a bases de datos, APIs) en turco.
- Generación de respuestas con razonamiento explícito: para consultas matemáticas o lógicas, activar `enable_thinking=True` produce un bloque de pensamiento previo a la respuesta, útil en aplicaciones educativas donde se quiere mostrar el razonamiento.
- Chatbots de dominio público en turco: despliegue con vLLM en modo servidor OpenAI-compatible para sustituir APIs comerciales en aplicaciones internas con requisitos de soberanía lingüística.
- Procesamiento de instrucciones en turco en pipelines de datos: el modelo puede normalizar, resumir o reescribir textos turcos en lotes mediante inferencia offline con vLLM.
- Evaluación comparativa de modelos turcos: al publicar scripts de evaluación y resultados brutos en el directorio `eval/`, sirve como referencia reproducible para investigadores que comparan modelos abiertos en turco.
- Prototipado en GPU de consumo: con la versión GGUF y llama.cpp u Ollama, puede ejecutarse en equipos locales para pruebas de concepto sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que existen scripts de evaluación y resultados brutos en el directorio `eval/` del repositorio, pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos más overhead de activaciones y caché KV; se recomienda al menos 24 GB de VRAM para contexto completo de 8192 tokens.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 y contexto moderado; en GPUs con menos VRAM es necesario usar las cuantizaciones GGUF del repositorio separado.
- Opciones de despliegue: transformers, vLLM (recomendado por el autor para pensamiento activo y salidas largas, con `presence_penalty=0.5`), llama.cpp (soporta `--presence-penalty`, aunque el autor no midió su efecto), Ollama y text-generation-inference (tag `text-generation-inference` en el Hub).
- Latencia y throughput: no disponibles. El autor indica que las mediciones de bucles se realizaron en vLLM con `presence_penalty 0.5`, pero no publica cifras en la información disponible.
- Parámetros de muestreo recomendados: temperature 0.6, top_p 0.95, top_k 20, repetition_penalty 1.0 (el autor advierte explícitamente de no subir repetition_penalty por encima de 1.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ersa-Bilge-9B-Chat-TR | 9,03 B | 8192 | Turco | Bilge Community License 1.0 | Hugging Face (safetensors + GGUF) |
| BILGEM-AI/Bilge-9B-base | 9 B (aprox.) | No disponible | No disponible | Bilge Community License 1.0 | Hugging Face |
| CohereLabs/aya_dataset (dataset, no modelo) | No aplica | No aplica | Multilingue | No disponible | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones completas de modelos comparables de la misma categoría (conversacionales en turco de ~9B), por lo que la comparativa cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo no es un producto oficial de TÜBİTAK BİLGEM: es un ajuste fino independiente sobre Bilge-9B-base, sin soporte ni aprobación del organismo.
- Riesgo de alucinación reconocido por el autor: el modelo puede generar información inventada; no debe usarse como sustituto de opinión experta en salud, derecho o finanzas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitación idiomática: etiquetado exclusivamente como turco; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: la Bilge Community License 1.0 exige mantener la atribución "Built with Bilge — https://bilge.gov.tr/license" y el enlace en cualquier distribución del modelo o derivados; el nombre del modelo debe empezar por el nombre del autor ("Ersa") y "Bilge" en segundo lugar. Las condiciones completas de uso comercial deben consultarse en https://bilge.gov.tr/license.
- Las etiquetas think son texto plano, no tokens especiales: permanecen en la salida decodificada y requieren post-procesado (separar por ``) para extraer la respuesta final.
- `repetition_penalty` debe mantenerse en 1.0; valores superiores degradan la calidad según el autor.
- La coincidencia de `/think` y `/no_think` es por subcadena, lo que puede provocar activaciones no deseadas si el texto del usuario contiene esas secuencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la versión es v0.2, lo que indica un proyecto en fase temprana sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ersaayan/Ersa-Bilge-9B-Chat-TR
- Versión GGUF: https://huggingface.co/ersaayan/Ersa-Bilge-9B-Chat-TR-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Perfil del autor: https://huggingface.co/ersaayan
- Scripts de evaluación y resultados brutos: directorio `eval/` del repositorio (eval/README.md)
