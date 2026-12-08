# bragigmbh/kitten-tts-2-mini-sherpa

## Resumen

Kitten TTS 2 mini sherpa es un paquete de pesos para síntesis de voz (text-to-speech) derivado del modelo KittenML/kitten-tts-2-mini, desarrollado originalmente por KittenML y republicado por Bragi GmbH. El objetivo del paquete no es entrenar un modelo nuevo, sino adaptar los pesos originales para que el runtime de sherpa-onnx los cargue mediante su configuración Kokoro (`OfflineTtsKokoroModelConfig`), de modo que el modelo pueda desplegarse en entornos de inferencia ligeros basados en ONNX.

El modelo se distribuye en formato ONNX cuantizado a int8, con un peso de aproximadamente 82,7 MB para el grafo principal y 23,5 MB para el fichero de vectores de estilo (`voices.bin`). El repositorio completo ocupa unos 0,1 GB. Se trata de un modelo TTS de tamaño reducido, pensado para síntesis en local o en servidores modestos, y soporta 16 idiomas —entre ellos inglés, alemán, francés y español—, sin incluir chino.

La relevancia de este paquete reside en su interoperabilidad: al exponer la misma interfaz de entradas y salidas que un modelo Kokoro, permite reutilizar el ecosistema de sherpa-onnx (front-end espeak-ng, gestión de hablantes y estilos) sin necesidad de adaptar código. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque conviene tener en cuenta que el fonemizador espeak-ng incluido en el runtime es GPL-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal convertido a ONNX con disposición Kokoro (no se detalla la arquitectura interna original) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `model.int8.onnx`) |
| Idiomas soportados | 16 idiomas, incluidos en/de/fr/es; sin chino |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`), más `voices.bin`, `tokens.txt` y `speakers.json` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original KittenML/kitten-tts-2-mini ni sobre sus datos de entrenamiento, número de tokens o procesos de ajuste (RLHF/DPO). Lo que sí documenta la model card es el proceso de conversión: los pesos originales (revisión `8e89ae2a718ee4bb893c67d67657e520e6112faf`) se transformaron mediante el script `convert_kitten2_mini_to_sherpa_kokoro.py` para producir un grafo ONNX con la misma interfaz de entradas y salidas que un modelo Kokoro, añadiendo metadatos Kokoro para que sherpa-onnx lo reconozca.

El paquete incluye cuatro artefactos: el modelo int8, un fichero `voices.bin` con un vector de estilo por cada par (idioma, voz), un `tokens.txt` con los 114 tokens de Kokoro más 6 símbolos IPA, y un `speakers.json` con el mapa de identificadores de hablante. El front-end de fonemización no forma parte del repositorio: debe aportarse `espeak-ng-data` (por ejemplo, desde una release Kokoro de sherpa-onnx). Cabe señalar que el front-end espeak-ng difiere del G2P misaki que usa el paquete `kittentts` para inglés, lo que puede producir diferencias en la pronunciación.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 16 idiomas, incluidos inglés, alemán, francés y español.
- Selección de voz y estilo mediante vectores de estilo predefinidos en `voices.bin`, con mapa de hablantes en `speakers.json`.
- Fonemización basada en espeak-ng a través de sherpa-onnx (símbolos IPA incluidos en el vocabulario).
- Inferencia en formato ONNX cuantizado a int8, apta para ejecución en CPU.
- Integración directa con el runtime sherpa-onnx 1.13.8 mediante la configuración Kokoro.
- No se documentan capacidades de clonación de voz, control emocional explícito, tool calling ni razonamiento multi-paso (no aplicables a un modelo TTS).

## Casos de uso

- Lectura de artículos y documentos en local: el modelo puede convertir texto a voz en el dispositivo del usuario gracias a su tamaño reducido (unos 82,7 MB en int8) y a la inferencia ONNX en CPU, sin depender de servicios en la nube.
- Asistentes de voz para aplicaciones de escritorio o móviles: al integrarse con sherpa-onnx, puede embeberse en aplicaciones que necesiten respuestas habladas en varios idiomas (en/de/fr/es) con una latencia baja y un consumo de memoria contenido.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla y de contenidos web en 16 idiomas, con selección de voz mediante los vectores de estilo incluidos.
- Generación de audiolibros o pódcast automatizados: síntesis por lotes de textos largos, con la posibilidad de alternar voces e idiomas según el contenido.
- Sistemas de anuncios y avisos en entornos físicos (aeropuertos, estaciones, comercios): generación dinámica de mensajes hablados en varios idiomas sobre hardware de bajo coste.
- Pruebas y prototipado de pipelines TTS: al compartir interfaz con Kokoro, permite sustituir un modelo Kokoro por este paquete en un pipeline existente de sherpa-onnx sin reescribir la integración, útil para comparar calidades y voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX int8 de unos 82,7 MB, es previsible que funcione en CPU con un consumo de memoria del orden de cientos de MB, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponible; el paquete está orientado a sherpa-onnx, que prioriza ejecución en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se documenta compatibilidad GPU específica.
- Opciones de despliegue: sherpa-onnx (versión 1.13.8 documentada) con la configuración `OfflineTtsKokoroModelConfig`; requiere aportar `espeak-ng-data` de una release Kokoro de sherpa-onnx.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| bragigmbh/kitten-tts-2-mini-sherpa | no disponible | no disponible | 16 (sin chino) | Apache-2.0 | ONNX int8 |
| KittenML/kitten-tts-2-mini (original) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |
| Modelos Kokoro de sherpa-onnx (p. ej. kokoro-int8-multi-lang-v1_0) | no disponible | no disponible | multilingüe (no detallado) | no disponible | ONNX int8 |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el front-end de fonemización: es necesario aportar `espeak-ng-data` de forma externa; sin él, el modelo no puede ejecutarse.
- El uso de espeak-ng como fonemizador difiere del G2P misaki empleado por el paquete `kittentts` para inglés, por lo que la pronunciación puede no coincidir con la del modelo original.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo TTS, el riesgo principal es la pronunciación incorrecta de palabras y nombres propios, no la generación de contenido falso.
- No se detalla el soporte real por idioma ni la calidad en cada uno de los 16 idiomas; el español figura entre los soportados, pero no se aportan muestras ni métricas.
- El modelo no incluye chino, lo que limita su uso en aplicaciones que requieran ese idioma.
- La licencia de los pesos es Apache-2.0 y permite uso comercial, pero el runtime sherpa-onnx con espeak-ng incorpora componentes GPL-3; conviene revisar la distribución del binario final si se integra en productos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- No se dispone de información sobre el rendimiento en producción (latencia, throughput, estabilidad) ni sobre la calidad subjetiva de las voces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bragigmbh/kitten-tts-2-mini-sherpa
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia de release Kokoro de sherpa-onnx para `espeak-ng-data`: `kokoro-int8-multi-lang-v1_0` (en el ecosistema sherpa-onnx)
