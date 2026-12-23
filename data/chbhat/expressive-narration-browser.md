# chbhat/expressive-narration-browser

## Resumen

Expressive Narration Browser es un paquete de ficheros de inferencia en navegador para un modelo de síntesis de voz (text-to-speech) experimental, publicado por el usuario chbhat bajo el identificador `chbhat/expressive-narration-browser`. El checkpoint adapta Orpheus TTS (de Canopy AI) mediante ajuste fino con grabaciones de Meta AI Expresso y Skit.ai Emotional TTS, orientado a narración expresiva en inglés con control conversacional de la prosodia. Se distribuye en formatos ONNX y GGUF, con un checkpoint cuantizado Q4_K_M y un decodificador SNAC exportado a ONNX a 24 kHz.

El modelo está pensado para ejecutarse localmente en el navegador (inferencia en cliente), lo que elimina la dependencia de servidores externos y reduce la latencia de red. El repositorio ocupa 2,1 GB e incluye los pesos completos con 3.300.867.136 parámetros según los metadatos del Hub. La licencia es "other" y el checkpoint adaptado se distribuye únicamente para investigación no comercial, ya que los datasets de entrenamiento están bajo CC BY-NC 4.0.

Es relevante ahora porque demuestra un flujo completo de TTS expresivo ejecutable en navegador con cuantización agresiva (Q4_K_M) y decodificación neuronal (SNAC), una combinación poco habitual en modelos de voz open source orientados a despliegue web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptación de Orpheus TTS; decodificador SNAC) |
| Parametros totales | 3.300.867.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); exportación ONNX |
| Idiomas soportados | Inglés (en) |
| Licencia | other (checkpoint adaptado: solo investigación no comercial; SNAC: MIT) |
| Formato de pesos | GGUF, ONNX |
| Frecuencia de muestreo de salida | 24 kHz (decodificador SNAC) |
| Pipeline | text-to-speech |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Orpheus TTS (Canopy AI), un sistema de síntesis de voz basado en un modelo de lenguaje autorregresivo que genera tokens de audio discretos, seguido de un decodificador neuronal. En esta adaptación, el checkpoint se ajusta con grabaciones de Meta AI Expresso (corpus de habla expresiva en inglés) y Skit.ai Emotional TTS (dataset de emociones), lo que introduce control de estilo y énfasis en la narración. El decodificador es SNAC (de Hubert Siuzdak y Descript), exportado a ONNX a 24 kHz y liberado bajo licencia MIT.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la combinación de un checkpoint cuantizado Q4_K_M en GGUF con un decodificador SNAC en ONNX, pensada para inferencia en navegador con recursos limitados. Los ficheros de grabación de los datasets no están incluidos en el repositorio.

## Capacidades

- Generación de voz expresiva en inglés a partir de texto (text-to-speech).
- Control de prosodia y énfasis orientado a narración conversacional, derivado del ajuste con Expresso y Skit.ai Emotional TTS.
- Inferencia local en navegador mediante ONNX y GGUF.
- Decodificación de audio a 24 kHz con el decodificador SNAC.
- Soporte de etiquetas de estilo conversacional (según la model card, "conversational").
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Narración de artículos y blogs en el navegador: el modelo puede leer contenido web en cliente sin enviar texto a servidores externos, gracias a los ficheros ONNX/GGUF y al decodificador SNAC a 24 kHz.
- Audiolibros y contenido educativo: el ajuste con Expresso permite variar énfasis y emoción, adecuado para narración de material didáctico en inglés.
- Asistentes conversacionales locales: integración en aplicaciones web que requieran respuestas habladas sin dependencia de APIs de terceros.
- Accesibilidad web: lectura en voz alta de contenido para usuarios con discapacidad visual, ejecutándose íntegramente en el cliente.
- Prototipado de interfaces de voz: evaluación de TTS expresivo en demos y pruebas de UX sin infraestructura de servidor.
- Investigación en TTS cuantizado: banco de pruebas para estudiar el impacto de Q4_K_M en calidad de voz y latencia en navegador.
- Generación de avisos y alertas habladas en aplicaciones web: frases cortas con entonación controlada en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de 3.300.867.136 parámetros ocupa aproximadamente 2 GB en disco (repo de 2,1 GB); la inferencia en navegador depende de la memoria disponible del dispositivo cliente.
- GPU recomendadas: no disponible; el diseño apunta a ejecución en cliente (CPU/GPU integrada o dedicada del navegador).
- Cabe en GPU de consumo: sí, en principio, dado el tamaño cuantizado Q4_K_M; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: inferencia en navegador con ONNX Runtime Web y GGUF; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Expressive Narration Browser | 3.300.867.136 | No disponible | other (no comercial) | GGUF, ONNX |
| Orpheus TTS (Canopy AI) | No disponible | No disponible | No disponible | Repositorio GitHub |
| SNAC (decodificador) | No disponible | No aplica | MIT | ONNX, GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el checkpoint adaptado se distribuye solo para investigación no comercial; los datasets de entrenamiento están bajo CC BY-NC 4.0.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación y artefactos en la voz generada, especialmente con cuantización Q4_K_M.
- No se documentan sesgos específicos, pero el ajuste con datasets de habla en inglés puede heredar sesgos de acento y estilo de esas fuentes.
- No hay información sobre longitud de contexto ni sobre el comportamiento en textos largos.
- El repositorio no incluye los datos de entrenamiento, lo que limita la reproducibilidad.
- Uso en producción comercial no permitido según la licencia "other" y la nota de no comercialidad.

## Enlaces

- Hugging Face: https://huggingface.co/chbhat/expressive-narration-browser
- Demo: https://tts.bhat.ca/
- Orpheus TTS (Canopy AI): https://github.com/canopyai/Orpheus-TTS
- Meta AI Expresso: https://speechbot.github.io/expresso/
- Skit.ai Emotional TTS: https://github.com/skit-ai/emotion-tts-dataset
- SNAC: https://github.com/hubertsiuzdak/snac
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
