# mikethecoder/chatterbox-tts

## Resumen

Chatterbox TTS es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por Resemble AI, distribuido en el repositorio `mikethecoder/chatterbox-tts` bajo licencia MIT. Se trata de la versión multilingüe V3 de la familia Chatterbox, un modelo de 500 millones de parámetros construido sobre una arquitectura Llama que cubre 23 idiomas y soporta clonación de voz zero-shot. Resuelve el problema de generar voz natural y expresiva en múltiples idiomas sin necesidad de entrenamiento específico por hablante.

Su relevancia actual radica en que combina tres características poco habituales en TTS open source: cobertura multilingüe amplia (23 idiomas, incluidos español, árabe, hindi, japonés y swahili), control de exageración emocional y marcado de agua (watermarking) en las salidas de audio. El modelo se entrenó con 0,5 millones de horas de datos limpios y, según el autor, supera a ElevenLabs en evaluaciones comparativas ciegas. El repositorio ocupa 13,9 GB e incluye pesos, scripts de conversión de voz y recursos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Llama de 0,5B (transformer) para TTS |
| Parametros totales | 500M (0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 23: ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de 13,9 GB; librería `chatterbox`) |

## Arquitectura y entrenamiento

Chatterbox emplea un backbone Llama de 0,5B parámetros adaptado a síntesis de voz, con inferencia guiada por alineamiento (alignment-informed inference) para mejorar la estabilidad. El entrenamiento se realizó sobre 0,5 millones de horas de datos de audio limpiados. El modelo incorpora control de exageración emocional (parámetro `exaggeration`) y clasificador libre de guía (CFG, parámetro `cfg`), que permiten ajustar la expresividad y el ritmo de la voz generada.

La versión V3 introduce mejoras específicas sobre V2: mayor similitud de hablante entre idiomas, reducción de alucinaciones (continuaciones no deseadas, repeticiones y habla fuera de guion) y una generación más natural y conversacional. Además del modelo multilingüe general, se publica un Single Language Pack con finetunes dedicados para chino, español latinoamericano, portugués brasileño, español de España, portugués de Portugal e hindi. Todas las salidas de audio incorporan watermarking.

## Capacidades

- Generación de voz a partir de texto en 23 idiomas.
- Clonación de voz zero-shot a partir de una referencia de hablante.
- Control de exageración emocional e intensidad mediante el parámetro `exaggeration`.
- Ajuste de ritmo y fidelidad mediante el parámetro `cfg` (valores bajos como 0,3 mejoran el ritmo si el hablante de referencia es rápido).
- Inferencia estable con alineamiento para reducir artefactos.
- Marcado de agua en el audio generado.
- Script de conversión de voz incluido en el repositorio.
- Finetunes específicos por idioma y dialecto en el Single Language Pack.
- No se documenta soporte de tool calling, agentes ni visión (es un modelo exclusivamente TTS).

## Casos de uso

- Doblaje y localización de contenido audiovisual: el modelo puede generar voces en 23 idiomas manteniendo la identidad del hablante original gracias a la clonación zero-shot y a la mejora de similitud entre idiomas de V3, lo que permite reutilizar una misma voz en versiones dobladas.
- Asistentes de voz y agentes conversacionales: con 0,5B parámetros y latencia potencialmente baja, es adecuado para integrarse en pipelines de agentes que necesitan respuestas habladas en tiempo real multilingües.
- Audiolibros y narración: el control de exageración y CFG permite ajustar la expresividad según el género del texto, desde narración neutra hasta lectura dramática.
- Videojuegos y personajes: la clonación de voz y el control emocional permiten generar diálogos de personajes con voces consistentes y variaciones de intensidad.
- Accesibilidad y lectura de contenido: generación de audio para artículos, documentación o interfaces en español y otros idiomas, con voces personalizadas para cada usuario.
- Publicidad y contenido corto: la evaluación del autor frente a ElevenLabs y el control de exageración lo orientan a piezas donde la expresividad importa, como anuncios o vídeos cortos.
- Atención al cliente automatizada: generación de respuestas habladas multilingües con la misma voz de marca en todos los idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. El autor afirma que el modelo supera a ElevenLabs en evaluaciones comparativas ciegas (side-by-side) y ofrece un enlace a Podos, pero no se proporcionan cifras concretas de métricas como MOS, WER o similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 500M parámetros, la inferencia en precisión completa rondaría los 2 GB de pesos, más overhead de activaciones y vocoder.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, el modelo es compatible con GPU consumer de gama media-alta (RTX 3060/4070 en adelante) y con GPUs de datacenter (A100, H100) para despliegues de alto rendimiento.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se documenta la cifra exacta.
- Opciones de despliegue: la librería `chatterbox` es la vía principal; se ofrece una demo en Hugging Face Spaces con Gradio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son orientadas a LLM, no a TTS).
- Latencia y throughput: no disponibles para el modelo open source. El servicio comercial de Resemble AI anuncia latencia inferior a 200 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chatterbox Multilingual V3 | 500M | 23 | MIT | Hugging Face, demo Gradio |
| Chatterbox (original) | 500M | Inglés | MIT | Hugging Face, demo Gradio |
| Single Language Pack | 500M cada uno | 6 finetunes | MIT | Hugging Face |
| ElevenLabs | No disponible (cerrado) | Múltiples | Propietaria | API comercial |

No se dispone de datos de benchmarks numéricos para comparar rendimiento cuantitativo con alternativas. La única comparación aportada por el autor es cualitativa: preferencia en evaluaciones ciegas frente a ElevenLabs.

## Limitaciones y advertencias

- Riesgo de alucinación en TTS: aunque V3 reduce continuaciones no deseadas y repeticiones, el modelo puede generar habla fuera de guion en entradas problemáticas.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse con 0,5M horas de datos, puede heredar sesgos de acento, género y registro de las fuentes.
- Cobertura de idiomas desigual: los 23 idiomas no tienen necesariamente la misma calidad; el Single Language Pack existe precisamente porque algunos idiomas requieren finetunes dedicados.
- Watermarking obligatorio: todas las salidas incorporan marca de agua, lo que puede ser un inconveniente en flujos que requieran audio sin marcar.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las condiciones de los datos de entrenamiento y del watermarking.
- El repositorio pertenece a un usuario (`mikethecoder`) y no al espacio oficial de Resemble AI; conviene verificar que los pesos coinciden con la versión oficial antes de usarlos en producción.
- No se documentan requisitos de hardware ni latencias para el modelo open source, por lo que la planificación de producción requiere medición propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mikethecoder/chatterbox-tts
- Página de demos de Resemble AI: https://resemble-ai.github.io/chatterbox_demopage/
- Space de Chatterbox (inglés): https://huggingface.co/spaces/ResembleAI/Chatterbox
- Space de Chatterbox Multilingual TTS V3: https://huggingface.co/spaces/ResembleAI/Chatterbox-Multilingual-TTS-V3
- Evaluación comparativa en Podos: https://podonos.com/resembleai/chatterbox
- Sitio de Resemble AI: https://resemble.ai
