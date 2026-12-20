# kolai-he/KolAI-Voice

## Resumen

KolAI-Voice es un fichero de estilo de voz (style embedding) en formato JSON para el sistema de síntesis de voz BlueV3 / BlueTTS 3.0.1, orientado a hebreo. No es un modelo de pesos completo: el repositorio contiene únicamente `voices/jonathan_pro_dp.json`, un vector de estilo que define el timbre y la prosodia de una voz masculina. El autor, kolai-he, lo publica tal cual se usa en producción en un servicio de buzón de voz telefónico, sin variante privada.

La voz es un blend matemático de estilos integrados de BlueV3: el timbre proviene del estilo `Jonathan` y la parte de duración/prosodia es la media de tres estilos (`Jonathan`, `Daniel`, `David`). No se grabó ni clonó a ninguna persona real. Los estilos base proceden de hablantes de inglés del corpus LibriTTS-R (CC BY 4.0).

Su relevancia es acotada pero concreta: proporciona una voz hebrea reproducible, con hash SHA-256 fijado, para pipelines TTS en producción, acompañada del resto de la familia KolAI (Nikud para G2P y STT para transcripción telefónica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Style embedding (JSON) para BlueV3 / BlueTTS 3.0.1; no incluye pesos del decoder |
| Parametros totales | no disponible (fichero de estilo, no modelo de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | MIT |
| Formato de pesos | JSON (`voices/jonathan_pro_dp.json`); SHA-256 `ad5269c4141aeb6a8c4a8aea868f276c3bc74c44baf48dc21dcac6b8d7f9b454` |

## Arquitectura y entrenamiento

KolAI-Voice no es una red neuronal entrenada de forma independiente, sino un vector de estilo derivado por combinación lineal de estilos integrados en BlueV3. El timbre corresponde al estilo `Jonathan` de BlueV3 y el componente de duración/prosodia resulta de promediar los estilos `Jonathan`, `Daniel` y `David`. Los estilos base de BlueV3 provienen de hablantes de inglés del corpus LibriTTS-R (CC BY 4.0, Koizumi et al., 2023).

El fichero se trasladó desde el catálogo `showf/hebvoice` sin modificaciones (idéntico byte a byte); solo se conservó la voz de producción. El modelo BlueV3 en sí no está incluido en el repositorio: su código es MIT, pero los pesos del decoder tienen su propia licencia que debe verificarse por separado. Para el preprocesado fonético en hebreo (nikud y G2P) el autor recomienda `kolai-he/KolAI-Nikud`.

## Capacidades

- Síntesis de voz (text-to-speech) en hebreo con voz masculina.
- Control de prosodia y duración mediante el vector de estilo combinado.
- Integración con el servidor GPU HebVoice (Docker, Vast.ai, API HTTP) que carga el estilo como `jonathan_pro_dp`.
- Ajuste de inferencia configurable: `total_step=16`, `cfg_scale=3.5`, `pace_blend=0.15`.
- Compatibilidad con el pipeline de G2P hebreo de `kolai-he/KolAI-Nikud` para generar nikud y estrés antes de la síntesis.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un fichero de estilo TTS.

## Casos de uso

- Buzón de voz telefónico en producción: es exactamente el escenario para el que se publica el fichero; el servicio instala este JSON como voz por defecto y sintetiza mensajes de voz en hebreo.
- Atención telefónica automatizada en hebreo: integrado en el servidor HebVoice con API HTTP (`POST /tts`), permite generar respuestas habladas en tiempo real con latencia de unos 110 ms por frase en GPU CUDA.
- Sistemas IVR y avisos automáticos: la voz es estable y reproducible (hash fijado), adecuada para mensajes pregrabados dinámicamente en centralitas y notificaciones.
- Accesibilidad y lectura de texto en hebreo: conversión de texto a voz para aplicaciones que necesitan una voz masculina consistente en hebreo.
- Doblaje y generación de contenido en hebreo: producción de locuciones para vídeo o audio con una voz que no depende de grabaciones de personas reales, lo que simplifica la gestión de derechos.
- Prototipado rápido en Colab: el notebook `HebVoice_demo.ipynb` permite probar la síntesis sin infraestructura propia antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (depende de los pesos del decoder de BlueV3, que no se incluyen en este repositorio).
- GPU recomendadas: no disponible; el autor reporta unos 110 ms por frase en una GPU CUDA con `total_step=16`, `cfg_scale=3.5` y `pace_blend=0.15`.
- Cabe en GPU consumer: no disponible; el despliegue de referencia es un servidor GPU con Docker en Vast.ai.
- Opciones de despliegue: servidor HebVoice (Docker, Vast.ai, API HTTP), demo en Google Colab; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un fichero de estilo TTS).
- Latencia y throughput estimados: aproximadamente 110 ms por frase en GPU CUDA según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| KolAI-Voice | Style embedding para BlueV3 | Hebreo | MIT | Hugging Face (kolai-he/KolAI-Voice) |
| showf/hebvoice | Catálogo de voces (origen del fichero) | Hebreo | no disponible | Hugging Face (showf/hebvoice) |
| Estilos integrados de BlueV3 (Jonathan, Daniel, David) | Estilos base del sistema | Inglés (LibriTTS-R) | CC BY 4.0 (datos de origen) | Incluidos en BlueV3 |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el fichero de estilo; sin los pesos del decoder de BlueV3 el fichero no es funcional por sí solo.
- La licencia de los pesos del decoder de BlueV3 es independiente del MIT del código y debe revisarse antes de uso comercial.
- Los estilos base provienen de hablantes de inglés de LibriTTS-R (CC BY 4.0); la atribución a LibriTTS-R (Koizumi et al., 2023) es obligatoria.
- La voz es un blend matemático de estilos existentes, no una grabación de una persona real; su naturalidad en hebreo depende de la calidad del G2P (KolAI-Nikud) y del modelo BlueV3.
- Solo soporta hebreo; no hay cobertura multilingüe.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado fuera del despliegue del autor.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero la calidad de la pronunciación depende de la corrección del nikud generado aguas arriba.

## Enlaces

- Hugging Face: https://huggingface.co/kolai-he/KolAI-Voice
- Catálogo de origen: https://huggingface.co/showf/hebvoice
- KolAI-Nikud (G2P hebreo): https://huggingface.co/kolai-he/KolAI-Nikud
- KolAI-STT (transcripción telefónica): https://huggingface.co/kolai-he/KolAI-STT
- Servidor HebVoice: https://github.com/showf68/hebvoice
- Demo en Colab: https://colab.research.google.com/github/showf68/hebvoice/blob/main/colab/HebVoice_demo.ipynb
- Portal del autor: https://showf68.github.io/
