# large-file-storage/cardwave-pocket-tts

## Resumen

Pocket TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por Kyutai, un laboratorio de investigación francés. Este repositorio concreto, publicado por el usuario `large-file-storage`, es una copia sin modificar de los ficheros del modelo original de Kyutai, redistribuida para que la aplicación Cardwave pueda descargarlos sin requerir autenticación en Hugging Face. No se ha alterado ningún fichero: cada uno conserva el SHA-256 del original de Kyutai.

El modelo se distribuye bajo licencia CC BY 4.0 y cubre seis idiomas: inglés, francés, alemán, portugués, italiano y español. Incluye únicamente los pesos y tokenizadores de los modelos por idioma (entre ellos el checkpoint inglés `english_18m_2026-10`), pero no incluye los ficheros de voces predefinidas de Kyutai.

Su relevancia radica en que ofrece una alternativa de TTS ligera y multilingüe con licencia permisiva, empaquetada en un repositorio de 1,2 GB y pensada para integración en aplicaciones cliente. Al ser una copia de redistribución, la referencia técnica y de autoría corresponde siempre al proyecto original de Kyutai.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre del checkpoint inglés sugiere ~18M, sin confirmación oficial) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés, francés, alemán, portugués, italiano, español |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de red, mecanismo de atención, códec de audio empleado) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). El repositorio se limita a redistribuir los pesos y tokenizadores por idioma publicados por Kyutai, sin documentación técnica adicional.

El único dato estructural disponible es la nomenclatura del checkpoint inglés (`english_18m_2026-10`), que apunta a un modelo de aproximadamente 18 millones de parámetros, coherente con la orientación "pocket" (ligera) del proyecto. Cualquier detalle sobre innovaciones técnicas debe consultarse en el repositorio oficial de Kyutai.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en seis idiomas: inglés, francés, alemán, portugués, italiano y español.
- Generación de audio a partir de texto mediante los modelos y tokenizadores incluidos por idioma.
- No incluye ficheros de voces predefinidas de Kyutai; el repositorio contiene solo modelos y tokenizadores.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades de visión o audio de entrada: no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- Lectura de textos en voz alta en aplicaciones móviles o de escritorio: el modelo permite convertir artículos, notificaciones o mensajes en audio en cualquiera de los seis idiomas soportados, con un tamaño de repositorio contenido (1,2 GB) apto para descarga en cliente.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o asistentes que necesiten narrar contenido en varios idiomas sin depender de servicios en la nube.
- Localización de contenido multimedia: generación de pistas de voz en francés, alemán, italiano, portugués o español a partir de guiones, útil para prototipos de doblaje o audiolibros.
- Asistentes conversacionales con respuesta hablada: combinación con un LLM para producir respuestas de voz en aplicaciones de atención al cliente o kioscos interactivos.
- Aprendizaje de idiomas: reproducción de frases y ejercicios en los seis idiomas cubiertos para prácticas de pronunciación.
- Prototipado rápido de interfaces de voz: al ser una copia accesible sin login y con licencia CC BY 4.0, facilita pruebas en entornos de desarrollo y demos sin fricción de autenticación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada; por el tamaño del repositorio (1,2 GB) y la nomenclatura del checkpoint (~18M de parámetros en inglés), es previsible que quepa en GPU de consumo, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probable según el tamaño, sin confirmación oficial.
- Opciones de despliegue: la librería declarada es `pocket-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS (esta copia) | no disponible (~18M según nombre del checkpoint) | no disponible | 6 | CC BY 4.0 | Hugging Face (copia de redistribución) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es una copia de redistribución: la autoría, el soporte y las actualizaciones corresponden a Kyutai, no al publicador de este repositorio.
- No incluye ficheros de voces predefinidas, por lo que la generación de voz puede requerir voces o configuración adicionales no presentes aquí.
- La model card prohíbe explícitamente la suplantación o clonación de voz sin consentimiento explícito y lícito, así como la desinformación, el fraude y la generación de contenido ilícito, difamatorio o que invada la privacidad.
- Riesgo de alucinación y errores de pronunciación: no documentado en la información disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: CC BY 4.0 exige atribución a Kyutai; es compatible con uso comercial siempre que se respete la atribución y las prohibiciones de uso indicadas.
- Para producción, conviene verificar la integridad de los ficheros (SHA-256) y consultar el repositorio oficial de Kyutai para obtener documentación técnica y soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/large-file-storage/cardwave-pocket-tts
- Modelo original: https://huggingface.co/kyutai/pocket-tts
- Modelo original sin clonación de voz: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Página del proyecto: https://kyutai.org/pocket-tts
- Repositorio GitHub: https://github.com/kyutai-labs/pocket-tts
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
