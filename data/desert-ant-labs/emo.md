# desert-ant-labs/emo

## Resumen

Emo es un modelo de clasificacion de texto multilingue desarrollado por Desert Ant Labs que sugiere emojis a partir de texto corto. Dado un fragmento como "Dentist appointment" o "reservar un volo per Tokyo", devuelve una distribucion de probabilidad sobre un vocabulario de 812 emojis y expone las mejores sugerencias con su nivel de confianza. El modelo esta disenado para ejecutarse en dispositivo (on-device) en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

Su relevancia radica en el despliegue: los pesos en formato Ant Kernels (int8) ocupan 10,3 MB y, junto con el tokenizador Unigram (0,75 MB), suman aproximadamente 11 MB de descarga. Esto permite integrar sugerencia de emojis sin llamadas a servidor, con latencia baja y funcionamiento offline. Soporta 22 idiomas, incluidos CJK, arabe, tailandes e hindi, y esta afinado para entradas cortas de intencion como tareas pendientes, eventos de calendario, notas y borradores de mensajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (formato Ant Kernels) |
| Idiomas soportados | 22: ar, cs, da, de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, uk, vi, zh |
| Licencia | desert-ant-labs-source-available (source-available, con licencia comercial a escala) |
| Formato de pesos | Ant Kernels (`ant/emo.antk`, int8); Core ML generado por el SDK de Swift en Apple; tokenizador Unigram (`emo_tokenizer.bin`) y metadatos JSON |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, numero de capas, dimensiones ni regimen de entrenamiento). La informacion disponible indica que se distribuye como un artefacto int8 de 10,3 MB en formato Ant Kernels, que el SDK de Swift compila a Core ML para plataformas Apple y que Android, Linux, Windows y Node nativo ejecutan directamente sobre el runtime de Ant Kernels. El navegador utiliza una compilacion WebAssembly de dichos kernels. El tokenizador es de tipo Unigram y ocupa 0,75 MB.

No se especifican en la informacion proporcionada el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla del propio formato de pesos y del pipeline de despliegue multiplataforma.

## Capacidades

- Clasificacion de texto en 812 clases (emojis), devolviendo probabilidad por clase y permitiendo recuperar las N mejores sugerencias.
- Sugerencia de emojis a partir de texto corto que expresa una intencion ("Pay my bills", "reservar un volo", "犬の散歩").
- Soporte multilingue en 22 idiomas, incluidos arabe, chino simplificado y tradicional, japones, coreano, hindi, tailandes, vietnamita y ucraniano.
- Parametro de tono de piel en la API (`skinTone`), que adapta la sugerencia a variantes con modificador de tono.
- Ejecucion on-device sin conexion, con descarga y cache de pesos gestionada por el SDK.
- API nativa en Swift, Kotlin y JavaScript/TypeScript (navegador via WebAssembly y Node nativo para linux-x64, linux-arm64 y darwin-arm64).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; la tarea es exclusivamente de clasificacion.

## Casos de uso

- Autocompletado de emojis en apps de mensajeria: al escribir un borrador corto, el SDK devuelve las mejores sugerencias con confianza y la interfaz las ofrece como botones rapidos. La ventana de 11 MB y la ejecucion local evitan latencia de red y problemas de privacidad.
- Creacion de tareas y recordatorios: en apps de to-do o notas, al introducir "Dentist appointment" o "Pagar la factura" se sugiere el emoji adecuado para la lista, mejorando el reconocimiento visual de las entradas.
- Calendario y planificacion: al crear un evento, el modelo propone un emoji representativo a partir del titulo, con soporte para 22 idiomas en una misma base de usuarios.
- Teclados y barras de sugerencias en movil: integracion en teclados de terceros para ofrecer un emoji contextual antes de que el usuario abra el selector completo.
- Procesamiento de notas en local: clasificacion de notas breves para etiquetarlas visualmente en aplicaciones de productividad que operan offline.
- Normalizacion de etiquetas en sistemas de gestion: asignacion de un emoji canonico a categorias de tickets o registros introducidos por usuarios en distintos idiomas, facilitando la lectura rapida en paneles.
- Filtrado y enriquecimiento de borradores en clientes de correo: sugerir un emoji para el asunto a partir del texto inicial, con la opcion de tono de piel configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo: el artefacto int8 ocupa 10,3 MB y el tokenizador 0,75 MB; el consumo de memoria es del orden de decenas de MB, adecuado para moviles y equipos de escritorio.
- GPU dedicada: no aplica; el modelo esta pensado para CPU/NPU/GPU integrada mediante Core ML en Apple y Ant Kernels en el resto de plataformas.
- Compatibilidad con GPU de consumo: no disponible como requisito; no se documenta uso de CUDA ni de aceleradores NVIDIA.
- Plataformas de despliegue: iOS, macOS, tvOS, visionOS (Core ML via SDK Swift), Android (SDK Kotlin), Linux, Windows y Node nativo (Ant Kernels), y navegador via WebAssembly.
- Frameworks de servidor tipo vLLM, llama.cpp, Ollama o TGI: no disponibles; el modelo no se distribuye en formatos GGUF ni safetensors y su runtime es el SDK propietario de Desert Ant Labs.
- Latencia y throughput: no se publican cifras en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa de categoria, Emo se posiciona frente a soluciones de sugerencia de emojis basadas en reglas o en modelos de lenguaje de proposito general, pero no se han facilitado parametros, contextos ni resultados de benchmark de esas alternativas para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Licencia | Despliegue on-device |
|---|---|---|---|---|
| Emo (desert-ant-labs) | no disponible | no disponible | source-available | si (Ant Kernels / Core ML) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta afinado para texto corto que expresa una intencion; con textos largos las sugerencias se vuelven mas ruidosas.
- Los significados de los emojis son imprecisos y es habitual encontrar empates cercanos entre las primeras sugerencias, por lo que conviene presentar varias opciones al usuario.
- La calidad varia por idioma: el propio autor advierte de un rendimiento algo inferior en los idiomas de menores recursos del conjunto.
- La licencia es source-available, no open source: es gratuita para la mayoria de aplicaciones, pero exige licencia comercial a escala. Deben revisarse los terminos completos antes de un uso en produccion.
- No se documentan sesgos especificos, pero al tratarse de un clasificador multilingue sobre significados culturalmente variables de emojis, es esperable variacion entre idiomas y regiones.
- No se dispone de informacion sobre el regimen de entrenamiento ni sobre evaluaciones de robustez, por lo que no puede estimarse el riesgo de alucinacion o de clasificaciones erroneas mas alla de lo indicado en la model card.
- El modelo no genera texto ni razona: cualquier expectativa de uso como asistente conversacional queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/emo
- Pesos version v0.8.0: https://huggingface.co/desert-ant-labs/emo/tree/v0.8.0
- Demo: https://desertant.com/models/emo/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Avisos de terceros: https://huggingface.co/desert-ant-labs/emo/blob/main/THIRD_PARTY_NOTICES.md
- Contacto de licencias: licensing@desertant.com
- Sitio del autor: https://desertant.com
