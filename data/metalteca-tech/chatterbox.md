# metalteca-tech/chatterbox

## Resumen

Chatterbox es una familia de modelos de texto a voz (TTS) de código abierto desarrollada por Resemble AI y publicada en el repositorio `metalteca-tech/chatterbox`. La última versión, Chatterbox Multilingual V3, mantiene un tamaño de 0,5B parámetros y cubre 23 idiomas, con mejoras en similitud de hablante, reducción de alucinaciones y habla más natural. Está diseñada para generación de voz zero-shot y clonación de voz entre idiomas.

El modelo se apoya en un backbone tipo Llama de 0,5B parámetros y ha sido entrenado con 0,5 millones de horas de datos depurados. Incluye control de exageración e intensidad emocional, inferencia guiada por alineación para mayor estabilidad y marcado de agua en las salidas. La licencia MIT facilita su uso comercial y su integración en productos.

Su relevancia actual radica en que ofrece una alternativa abierta a sistemas propietarios como ElevenLabs, con cobertura multilingüe amplia y un tamaño lo bastante reducido como para desplegarse en GPU de consumo. El repositorio ocupa 13,9 GB e incluye los pesos y artefactos asociados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone tipo Llama de 0,5B parámetros para TTS |
| Parámetros totales | 500M (0,5B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 23: árabe, danés, alemán, griego, inglés, español, finés, francés, hebreo, hindi, italiano, japonés, coreano, malayo, neerlandés, noruego, polaco, portugués, ruso, sueco, suajili, turco y chino |
| Licencia | MIT |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

Chatterbox utiliza un backbone tipo Llama de 0,5B parámetros como base para la generación de voz. El modelo está orientado a TTS zero-shot con clonación de voz, e incluye un mecanismo de inferencia guiada por alineación que busca mejorar la estabilidad de la generación y reducir artefactos. También incorpora control de exageración e intensidad emocional, lo que permite ajustar la expresividad del habla.

Según la model card, el modelo fue entrenado con 0,5 millones de horas de datos depurados. La versión Multilingual V3 introduce mejoras específicas en similitud de hablante, reducción de alucinaciones (continuaciones no deseadas, repeticiones y habla fuera del prompt) y naturalidad conversacional. Además del modelo multilingüe general, se publica un Single Language Pack con ajustes finos dedicados para chino, español de Latinoamérica, portugués de Brasil, español de España, portugués de Portugal e hindi. No se detallan en la información disponible los detalles de RLHF, DPO ni la composición exacta del dataset.

## Capacidades

- Generación de voz a partir de texto (TTS) en 23 idiomas.
- Clonación de voz zero-shot a partir de audio de referencia.
- Clonación de voz entre idiomas con preservación de identidad y acento.
- Control de exageración e intensidad emocional para habla expresiva o dramática.
- Ajuste mediante parámetros `exaggeration` y `cfg` (por defecto `exaggeration=0.5`, `cfg=0.5`).
- Inferencia guiada por alineación para mayor estabilidad.
- Marcado de agua en las salidas generadas.
- Script de conversión de voz incluido.
- Ajustes finos por idioma y región en el Single Language Pack.
- No se mencionan capacidades de visión, audio de entrada distinto de la referencia de voz, tool calling ni razonamiento multi-paso.

## Casos de uso

- Localización de contenidos: generar locuciones en 23 idiomas con una misma voz clonada, lo que permite mantener coherencia de marca en vídeos, cursos y audiolibros sin contratar voces nativas para cada mercado.
- Asistentes de voz y agentes conversacionales: integrar el modelo en pipelines de agentes para respuestas habladas de baja latencia, aprovechando el tamaño de 0,5B para despliegue en infraestructura propia.
- Doblaje y postproducción: clonar la voz de un actor o presentador y generar versiones en otros idiomas, reduciendo costes frente a doblaje tradicional.
- Videojuegos y medios interactivos: generar diálogos dinámicos para personajes no jugadores con control de exageración para ajustar el tono según la escena.
- Accesibilidad: convertir texto en voz natural para lectores de pantalla, audiolibros y contenido educativo, con ajustes de expresividad según el tipo de material.
- Creación de contenido para redes y publicidad: producir variaciones de una misma pieza con distintos niveles de intensidad emocional mediante el parámetro `exaggeration`.
- Atención al cliente automatizada: respuestas de voz personalizadas con la identidad sonora de la empresa, usando el Single Language Pack para mercados prioritarios como España o Latinoamérica.

## Benchmarks y rendimiento

La model card indica que el modelo ha sido comparado con sistemas propietarios como ElevenLabs y que resulta preferido en evaluaciones lado a lado, con un enlace a Podonos. Sin embargo, no se proporcionan cifras numéricas de benchmarks (por ejemplo, MOS, WER o similares) en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,5B parámetros el modelo es ligero y debería caber en GPU de consumo, aunque no se especifican cifras.
- GPU recomendadas: no disponible.
- GPU de consumo: previsiblemente compatible con tarjetas consumer, pero no se confirma en la información disponible.
- Opciones de despliegue: la librería indicada es `chatterbox`; existen demos en Hugging Face Spaces (Chatterbox y Chatterbox Multilingual TTS V3). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para el modelo abierto; la model card menciona latencia inferior a 200 ms para el servicio comercial de Resemble AI, no para el modelo autoalojado.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chatterbox Multilingual V3 | 500M | 23 | MIT | Hugging Face y Spaces |
| Chatterbox (inglés) | 500M | Inglés | MIT | Hugging Face y Spaces |
| Single Language Pack | 500M cada uno | 6 ajustes finos | MIT | Hugging Face |
| ElevenLabs | No disponible | No disponible | Propietaria | Servicio comercial |

La model card afirma que Chatterbox supera a ElevenLabs en evaluaciones comparativas, pero no se aportan métricas numéricas en la información disponible. No se dispone de datos de otros modelos TTS abiertos comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: la propia model card reconoce que versiones anteriores presentaban continuaciones no deseadas, repeticiones y habla fuera del prompt; V3 las reduce, pero no se garantiza su eliminación total.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Idiomas: aunque se cubren 23 idiomas, la calidad puede variar; para español de España, español de Latinoamérica, portugués de Portugal, portugués de Brasil, chino e hindi existen ajustes finos dedicados, lo que sugiere que el modelo general puede ser menos preciso en esos casos.
- Licencia: MIT, permisiva para uso comercial, con la obligación de mantener el aviso de copyright.
- Marcado de agua: las salidas incluyen marca de agua, lo que puede afectar a flujos que requieran audio sin trazabilidad.
- Clonación de voz: el uso de voces de terceros plantea riesgos legales y éticos que deben gestionarse con consentimiento explícito.
- Producción: no se documentan requisitos de hardware ni latencias para el modelo autoalojado; la cifra de menos de 200 ms corresponde al servicio comercial de Resemble AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metalteca-tech/chatterbox
- Demo de muestras: https://resemble-ai.github.io/chatterbox_demopage/
- Space Chatterbox: https://huggingface.co/spaces/ResembleAI/Chatterbox
- Space Chatterbox Multilingual TTS V3: https://huggingface.co/spaces/ResembleAI/Chatterbox-Multilingual-TTS-V3
- Evaluación en Podonos: https://podonos.com/resembleai/chatterbox
- Sitio de Resemble AI: https://resemble.ai
