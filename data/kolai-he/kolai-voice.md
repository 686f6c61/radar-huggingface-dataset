# kolai-he/KolAI-Voice

## Resumen
KolAI-Voice es un archivo de estilo de voz (style embedding) para el sistema de síntesis de voz BlueV3 / BlueTTS 3.0.1, desarrollado por el usuario kolai-he. No es un modelo TTS completo: se trata de una única voz de hombre en hebreo, `voices/jonathan_pro_dp.json`, que se usa tal cual en producción en un servicio de buzón de voz telefónico. El archivo es un blend matemático de tres estilos internos de BlueV3 (`Jonathan`, `Daniel` y `David`): el timbre procede de `Jonathan` y la parte de duración/prosodia es la media de los tres.

El interés de esta ficha es acotado pero claro: documenta un estilo de voz concreto que combina calidad de producción validada (mismo SHA-256 en producción y en público) con una cadena de herramientas abiertas para hebreo, complementarias a KolAI-Nikud (G2P/nikud) y KolAI-STT (transcripción telefónica). Es relevante ahora porque permite reproducir una voz hebrea determinista sin clonación de personas reales y sin dependencias privadas.

Advertencia importante: el repositorio no contiene pesos de un modelo generativo, sino un JSON de estilo. Sin el modelo BlueV3 no hace nada. Toda la síntesis la produce BlueTTS (MIT en código; comprobar la licencia de los pesos del decodificador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio: archivo de estilo (style embedding en JSON) para el modelo TTS BlueV3 / BlueTTS 3.0.1 |
| Parametros totales | No disponible (el archivo publicado es un JSON de estilo, no pesos de red) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (TTS por frase); no disponible el límite de longitud de entrada de BlueV3 |
| Tipos de cuantizacion | No aplica al archivo de estilo |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | MIT (archivo de estilo); estilos fuente derivados de hablantes de LibriTTS-R, CC BY 4.0 |
| Formato de pesos | JSON (`voices/jonathan_pro_dp.json`), SHA-256 `ad5269c4141aeb6a8c4a8aea868f276c3bc74c44baf48dc21dcac6b8d7f9b454` |

## Arquitectura y entrenamiento
KolAI-Voice no es una red neuronal entrenada, sino un vector de estilo para BlueTTS, el sistema TTS de Maxim Melichov. El estilo combina el timbre del estilo integrado `Jonathan` de BlueV3 con una parte de duración y prosodia promediada sobre tres estilos integrados (`Jonathan`, `Daniel`, `David`). Es, por tanto, una mezcla matemática de vectores de estilo existentes: no se grabó ni clonó a ninguna persona real para producirlo.

Los estilos integrados de BlueV3 provienen de hablantes de inglés del corpus LibriTTS-R (CC BY 4.0; atribución a Koizumi et al., 2023). El repositorio solo publica el archivo de estilo; el modelo BlueV3 no está incluido. Los ajustes de producción documentados por el autor son `total_step=16`, `cfg_scale=3.5` y `pace_blend=0.15`, con una latencia aproximada de 110 ms por frase en GPU CUDA. El flujo de trabajo se complementa con kolai-he/KolAI-Nikud para el nikud y el G2P del hebreo. No se documentan datos de entrenamiento propios ni fases de RLHF o DPO.

## Capacidades
- Síntesis de voz masculina en hebreo mediante BlueV3 usando el estilo `jonathan_pro_dp`.
- Voz determinista y reproducible: el mismo SHA-256 del JSON se usa en producción y en público.
- Estilo de prosodia y duración mezclado (timbre de `Jonathan` + prosodia media de `Jonathan`, `Daniel` y `David`).
- Integración con el servidor GPU HebVoice (Docker, Vast.ai) vía API HTTP `POST /tts` con el campo `voice: "jonathan_pro_dp"`.
- Flujo completo en hebreo combinado con KolAI-Nikud (G2P/nikud y acento) y KolAI-STT (transcripción telefónica con faster-whisper).
- No soporta: visión, tool calling, razonamiento multi-paso, agentes, ni generación de texto. No es un LLM.

## Casos de uso
- Buzón de voz telefónico en hebreo: es exactamente su caso de producción. El estilo se carga en el servidor HebVoice y responde llamadas con una voz fija y estable, a unos 110 ms por frase en GPU CUDA.
- Avisos y notificaciones de voz en hebreo: generar mensajes de recordatorio o alerta por lotes con BlueV3 y este estilo, aprovechando la reproducibilidad del JSON para mantener identidad de marca idéntica entre entornos.
- Atención telefónica automatizada en hebreo: combinar KolAI-STT para transcribir la entrada del usuario con este estilo para responder, cerrando el bucle voz-a-texto-a-voz.
- Locución de contenidos educativos o de acceso a la información en hebreo: la prosodia promediada de tres estilos aporta una lectura más neutra, adecuada para narración larga por frases.
- Demos y prototipado rápido: el notebook de Google Colab `HebVoice_demo.ipynb` permite probar la voz sin infraestructura propia antes de desplegar.
- Evaluación comparativa de estilos TTS en hebreo: al ser un JSON de estilo, se puede intercambiar y comparar contra otros estilos de BlueV3 manteniendo el mismo modelo y configuración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento documentado es operativo: aproximadamente 110 ms por frase en GPU CUDA con `total_step=16`, `cfg_scale=3.5` y `pace_blend=0.15`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende de BlueV3, no incluido en este repositorio).
- GPU recomendada: se documenta uso en GPU CUDA con ~110 ms por frase; no se especifica un modelo concreto de GPU.
- ¿Cabe en GPU de consumo? No disponible; debe consultarse el repositorio de BlueV3.
- Opciones de despliegue: servidor HebVoice (Docker, Vast.ai, API HTTP `POST /tts`), notebook de Google Colab (`HebVoice_demo.ipynb`) y la integración nativa con BlueTTS / BlueV3.
- Latencia y throughput estimados: ~110 ms por frase en GPU CUDA; no se publican cifras de throughput ni de uso de memoria.
- Carga del recurso: únicamente leer `voices/jonathan_pro_dp.json`; requiere tener el modelo BlueV3 operativo en paralelo.

## Comparativa con modelos similares
No disponible. No hay datos de benchmarks ni de otros estilos o sistemas TTS hebreos comparables en la información proporcionada.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KolAI-Voice | Estilo de voz (JSON) para BlueV3 | No disponible (no es un modelo) | No aplica | MIT | HF: kolai-he/KolAI-Voice |
| Otros estilos de BlueV3 | Estilo de voz | No disponible | No aplica | Depende de BlueV3 | HF: notmax123/BlueV3-onnx |
| Modelos TTS hebreos alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El repositorio no contiene ningún modelo generativo: sin BlueV3 / BlueTTS 3.0.1 instalado, el archivo no produce audio.
- Licencia y uso comercial: el estilo es MIT, pero los pesos del decodificador de BlueV3 tienen su propia licencia, que debe revisarse; los estilos fuente derivan de LibriTTS-R (CC BY 4.0) y exigen atribución (Koizumi et al., 2023).
- No clona a personas reales: es una mezcla de tres estilos de hablantes ingleses de LibriTTS-R, sin grabaciones propias.
- Limitado a hebreo (`he`); no se documenta soporte multilingüe.
- No es un LLM: no hace razonamiento, tool calling, agentes ni generación de texto.
- Requiere un paso de G2P/nikud adecuado (el autor usa KolAI-Nikud) para evitar errores de pronunciación en hebreo sin vocalizar.
- Rendimiento y calidad dependen íntegramente de los ajustes de BlueV3 (`total_step`, `cfg_scale`, `pace_blend`) y de la versión del modelo.
- Riesgo de alucinación: no procede en el sentido de texto generado, pero la salida puede presentar artefactos de audio propios del TTS si los ajustes no son los de producción.
- Sin garantías de mantenimiento: el autor indica que es un proyecto independiente y no una versión oficial de BlueTTS; se publica "tal cual".

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kolai-he/KolAI-Voice
- BlueTTS en GitHub: https://github.com/maxmelichov/BlueTTS
- Modelo BlueV3 en Hugging Face: https://huggingface.co/notmax123/BlueV3-onnx
- Bluetts portal: https://bluetts.com
- Catálogo de origen: https://huggingface.co/showf/hebvoice
- KolAI-Nikud: https://huggingface.co/kolai-he/KolAI-Nikud
- KolAI-STT: https://huggingface.co/kolai-he/KolAI-STT
- Servidor HebVoice: https://github.com/showf68/hebvoice
- Demo en Google Colab: https://colab.research.google.com/github/showf68/hebvoice/blob/main/colab/HebVoice_demo.ipynb
- Portal del proyecto: https://showf68.github.io/
- Perfil de Maxim Melichov: https://huggingface.co/notmax123
