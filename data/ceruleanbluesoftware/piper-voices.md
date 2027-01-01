# CeruleanBlueSoftware/piper-voices

## Resumen

Piper Voices de Cerulean Blue Software es un paquete de tres voces en inglés para el sistema de síntesis de voz Piper, publicado como modelos ONNX listos para inferencia local. Lo desarrolla Cerulean Blue Software, un estudio que lo creó para sus propios juegos y software accesible y lo comparte bajo licencia CC-BY-4.0. El paquete reúne 98 hablantes en total: una voz narrativa masculina estadounidense de calidad media, un conjunto de seis personajes británicos (tres mujeres y tres hombres) y un conjunto de 91 hablantes estadounidenses para poblar escenas con múltiples personajes.

El problema que resuelve es disponer de voces TTS diversas y multicarácter sin depender de servicios en la nube ni de APIs de pago, con huella de disco reducida (el repositorio completo ocupa 0,2 GB). Cada voz se distribuye como un archivo `.onnx` acompañado de su `.onnx.json` de configuración, y las voces multispeaker permiten seleccionar el hablante por número. Es relevante para desarrolladores de videojuegos, aplicaciones accesibles y generación de audiolibros que necesitan TTS offline, reproducible y con atribución clara.

No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto en la documentación proporcionada; los datos disponibles se limitan a la naturaleza ONNX/Piper de los modelos, la calidad declarada ("medium"), el número de hablantes y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos Piper en formato ONNX (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por utterance, no modelo de contexto largo) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Inglés (en): variantes en_US y en_GB |
| Licencia | CC-BY-4.0 (Creative Commons Attribution 4.0) |
| Formato de pesos | ONNX (`.onnx`) con fichero de configuración `.onnx.json` |

## Arquitectura y entrenamiento

Los modelos se distribuyen como tres paquetes de voz Piper en formato ONNX, pensados para el sistema [Piper](https://github.com/OHF-Voice/piper1-gpl). Piper es un sistema TTS ligero orientado a inferencia local; la model card no detalla la arquitectura concreta de la red (tipo de encoder/decoder, vocoder, etc.), por lo que este dato queda como no disponible. Las voces se etiquetan como de calidad "medium".

El paquete cubre 98 hablantes repartidos en tres modelos: `en_US-cerulean_blue_software_narrator-medium` (un hombre estadounidense, tono calmado y estable, orientado a narración), `en_GB-cerulean_blue_software_characters-medium` (seis personajes británicos: tres mujeres y tres hombres) y `en_US-cerulean_blue_software_characters-medium` (91 hablantes estadounidenses). No se han publicado datos sobre volumen de entrenamiento, composición del dataset, procesos de ajuste (RLHF/DPO) ni innovaciones técnicas. Cada voz incluye en su carpeta un fichero `MODEL_CARD` donde se listan las grabaciones utilizadas para el entrenamiento, y una carpeta `samples` con una grabación corta por hablante cuyo número identifica al speaker.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Tres voces diferenciadas por acento y propósito: narración en inglés estadounidense, personajes en inglés británico y personajes en inglés estadounidense.
- Soporte multispeaker: selección de hablante por número (1 narrador en la voz de narración, 6 en la británica, 91 en la estadounidense).
- Salida en formato ONNX ejecutable localmente con Piper.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es un modelo exclusivamente TTS.
- Capacidad multilingüe limitada al inglés (en_US y en_GB).

## Casos de uso

- Videojuegos con muchos personajes: la voz `en_US-cerulean_blue_software_characters-medium` ofrece 91 hablantes estadounidenses para dar voz a NPC distintos sin coste por llamada a API, seleccionando el speaker por número en el archivo `.onnx.json`.
- Narración de audiolibros y textos largos: la voz `narrator-medium` está diseñada para narración con tono calmado y estable, adecuada para lectores de pantalla y contenido narrativo en inglés.
- Software accesible: integración en lectores de pantalla y aplicaciones de asistencia que requieren TTS offline y sin dependencia de red, ejecutable con Piper en local.
- Doblaje de personajes británicos: la voz `en_GB-cerulean_blue_software_characters-medium` aporta tres voces femeninas y tres masculinas con acento británico para escenas o producciones ambientadas en el Reino Unido.
- Prototipado rápido de interfaces de voz: los ficheros `samples` permiten escuchar cada hablante antes de integrarlo, lo que facilita la selección de voces en fases de diseño.
- Generación de contenido educativo o divulgativo en inglés: al ser CC-BY-4.0 con atribución, se puede usar en materiales publicados, cursos o vídeos citando a Cerulean Blue Software y las grabaciones de entrenamiento listadas en el `MODEL_CARD`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, latencia, throughput) ni comparaciones con otras voces Piper o sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,2 GB, por lo que el peso de cada voz individual es muy reducido y cabe en hardware modesta.
- GPU recomendadas: no disponible en la documentación. Piper está diseñado para ejecutarse en CPU, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del paquete (0,2 GB para las tres voces).
- Opciones de despliegue: Piper (`piper1-gpl`), con los ficheros `.onnx` y `.onnx.json`; no se documentan otros runtimes (vLLM, llama.cpp, TGI no aplican a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Hablantes | Licencia | Formato |
|---|---|---|---|---|---|
| Piper Voices (Cerulean Blue Software) | TTS Piper medium | en (US/GB) | 98 en 3 voces | CC-BY-4.0 | ONNX |
| Otras voces oficiales de Piper | TTS Piper | múltiples | variable | según voz | ONNX |
| Sistemas TTS comerciales en la nube | TTS SaaS | múltiples | variable | propietaria | API |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas concretas; la comparativa se limita a características declaradas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenadas con grabaciones de hablantes concretos, las voces reflejan las características de esas grabaciones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en TTS el riesgo es de pronunciación incorrecta o entonación artificial en textos no vistos.
- Limitaciones de idioma: solo inglés (en_US y en_GB); no hay soporte para castellano ni otros idiomas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial, pero exige atribución a Cerulean Blue Software (https://ceruleanbluesoftware.com) y a las grabaciones de entrenamiento listadas en el fichero `MODEL_CARD` de cada voz.
- Advertencia de la model card: son voces sintéticas; las personas cuyas grabaciones se usaron no grabaron estas líneas ni han respaldado su uso.
- Caveat de producción: calidad declarada "medium"; no hay métricas publicadas de naturalidad ni latencia, por lo que conviene evaluar con los `samples` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/CeruleanBlueSoftware/piper-voices
- Piper (repositorio): https://github.com/OHF-Voice/piper1-gpl
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Sitio del autor: https://ceruleanbluesoftware.com
