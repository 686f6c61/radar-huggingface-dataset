# MezzoImmersion/mezzo-voice-packs

## Resumen

Mezzo voice packs es un repositorio de artefactos (no un modelo entrenado desde cero) que empaqueta checkpoints de voz para síntesis de voz (text-to-speech) destinados a la aplicación de aprendizaje de idiomas Mezzo. El contenido principal es una exportación a ONNX de Kokoro-82M v1.0 en precisión completa, junto con los 54 perfiles de voz del modelo, el fichero de tokens y léxicos de pronunciación de inglés estadounidense y británico. Lo publica la organización MezzoImmersion y está pensado para ejecutarse en dispositivos móviles mediante el runtime sherpa-onnx.

El problema que resuelve es de despliegue: ofrece un paquete listo para usar en `sherpa-onnx` con las voces y los léxicos ya alineados, de modo que la app no tenga que exportar ni reconciliar los ficheros por su cuenta. La relevancia práctica está en el soporte multilingüe declarado (inglés, español, francés, italiano y portugués): los sonidos de español, francés, italiano y portugués se resuelven dentro de la aplicación, mientras que aquí solo se incluyen los datos de pronunciación del inglés.

El repositorio ocupa aproximadamente 0,4 GB y se publica bajo licencia Apache 2.0, con las dependencias de Kokoro-82M y sherpa-onnx también bajo Apache 2.0 y los léxicos ampliados con datos del CMU Pronouncing Dictionary bajo su licencia de estilo BSD. El autor catalogado es MezzoImmersion; el modelo base Kokoro-82M es de hexgrad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (se infiere un modelo de TTS neuronal tipo Kokoro, sin detalle de capas en la model card) |
| Parametros totales | no disponible (el nombre del fichero indica Kokoro-82M v1.0; el numero exacto no se detalla) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (text-to-speech) |
| Tipos de cuantizacion | no disponible; el fichero `model.onnx` se describe como "full precision" |
| Idiomas soportados | ingles (variantes en-US y en-GB), espanol, frances, italiano y portugues |
| Licencia | Apache 2.0 (CMU Pronouncing Dictionary bajo licencia de estilo BSD, fichero `LICENSE-cmudict`) |
| Formato de pesos | ONNX (`model.onnx`), `voices.bin`, `tokens.txt`, `lexicon-us-en.txt`, `lexicon-gb-en.txt` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo: no se indican datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO. Lo que sí se especifica es el origen: el paquete es una exportación a ONNX preparada para sherpa-onnx del modelo Kokoro-82M v1.0 (hexgrad), identificada en la card como `kokoro-multi-lang-v1_0` y publicada en los releases de modelos TTS de k2-fsa.

La aportación técnica del repositorio es el trabajo sobre léxicos, no sobre pesos: Mezzo añade a `lexicon-us-en.txt` unos 32.000 términos que faltaban en el original (formas en `-s`, `-ed` e `-ing` derivadas de su forma base americana, y el resto tomadas de la lista británica) y, a ambos léxicos, unas 73.000 entradas procedentes del CMU Pronouncing Dictionary (principalmente nombres propios como Burnham, Starmer o Netanyahu), convertidas de ARPAbet al conjunto de sonidos de Kokoro.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en cinco idiomas declarados: inglés, español, francés, italiano y portugués.
- Puede ejecutarse en dispositivos móviles mediante `sherpa-onnx`, sin requerir GPU dedicada.
- Uso de las 54 voces de Kokoro contenidas en `voices.bin`.
- Pronunciación de inglés americano y británico suplementada con aproximadamente 105.000 entradas adicionales respecto al léxico original.
- Resolución de la pronunciación de español, francés, italiano y portugués dentro de la app Mezzo, sin datos de pronunciación incluidos en el repositorio.
- No se documentan: generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni modo de razonamiento o etiquetas think.

## Casos de uso

- Aprendizaje de idiomas en móvil: el paquete se carga en la app Mezzo a través de `sherpa-onnx` para leer frases y ejercicios con voces naturales en cinco idiomas idiomáticos, y la resolución de pronunciación local evita llamadas de red.
- Lectura de texto por voz en clientes English-first: el léxico americano y británico ampliado con formas verbales en `-s`, `-ed` e `-ing` cubre conjugaciones frecuentes que el léxico original no resolvía, reduciendo errores de pronunciación en frases cotidianas.
- Pronunciación de nombres propios: la incorporación de unas 73.000 entradas del CMU Pronouncing Dictionary (nombres de personas y lugares) permite que noticias, listados y documentos con nombres propios se sinteticen de forma reconocible.
- Selección de voz en una app multiplataforma: con 54 voces en `voices.bin`, la app puede ofrecer varias voces por idioma y dejar que el usuario elija timbre sin descargar modelos adicionales.
- Accesibilidad y lectura en pantalla sin conexión: al ser un `.onnx` de precisión completa empaquetado en 0,4 GB, puede embeberse o descargarse una vez y ejecutarse localmente en teléfonos para lectura asistida.
- Evaluación de sherpa-onnx en pipelines TTS: el paquete sirve como conjunto de referencia reproducible (pesos, voces, tokens y léxicos coherentes entre sí) para probar el runtime k2-fsa en un dispositivo objetivo.
- Prototipado de asistentes de voz multilingües: para demos donde solo se necesita síntesis en en/es/fr/it/pt, el conjunto permite arrancar sin integrar los léxicos por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se indica VRAM ni huella de memoria para inferencia en la información proporcionada; el repositorio completo ocupa 0,4 GB y el checkpoint es ONNX en precisión completa.
- Orientado explícitamente a ejecución en teléfono con `sherpa-onnx`, por lo que el modelo base (Kokoro-82M según el nombre del fichero) es compatible con CPU móvil; no se confirma oficialmente que quepa en GPU de consumo concreta.
- GPU recomendadas: no disponible.
- Opciones de despliegue: `sherpa-onnx` (runtime de destino declarado). No se documentan comandos ni soporte en su ficha para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de rendimiento comparables con otros modelos TTS; la comparativa se limita a los orígenes declarados.

| Aspecto | Mezzo voice packs | Kokoro-82M (hexgrad) | kokoro-multi-lang-v1_0 (sherpa-onnx) |
|---|---|---|---|
| Naturaleza | Paquete de artefactos con léxicos modificados | Modelo base TTS | Exportación ONNX de referencia para sherpa-onnx |
| Parametros | Según nombre de fichero, Kokoro-82M; no detallado | 82M (según el nombre) | no disponible en la ficha |
| Voces | 54 (`voices.bin`) | 54 (según la card de Mezzo) | no disponible en la ficha |
| Idiomas | en (US/GB), es, fr, it, pt | no disponible en la ficha de Mezzo | según idioma del release; no detallado |
| Licencia | Apache 2.0 + BSD (CMU) | Apache 2.0 | Apache 2.0 |
| Diferenciador | ~32.000 y ~73.000 entradas añadidas a los léxicos en inglés | Modelo original | Exportación original sin las ampliaciones de léxico |

## Limitaciones y advertencias

- No es un modelo nuevo: es una redistribución/reempaquetado de Kokoro-82M v1.0 exportado por k2-fsa con léxicos modificados. Cualquier limitación del modelo base aplica igualmente.
- Los léxicos modificados solo cubren inglés (US y GB). La pronunciación de español, francés, italiano y portugués depende de la lógica de la app Mezzo y no se puede evaluar ni reutilizar desde este repositorio.
- Las ampliaciones de léxico se generan por reglas (formas `-s`/`-ed`/`-ing` derivadas de la forma base; conversión de ARPAbet al inventario de sonidos de Kokoro), por lo que pueden introducir pronunciaciones incorrectas no verificadas.
- El repositorio solo aporta un `.onnx` en precisión completa; no hay versiones cuantizadas documentadas, lo que limita el ahorro de memoria en dispositivos especialmente restringidos.
- No hay información sobre sesgos del modelo base, tasa de alucinación fonética ni calidad objetiva medida (MOS u otros).
- Licencia: Apache 2.0 para el conjunto, con obligación de conservar la licencia de estilo BSD del CMU Pronouncing Dictionary (`LICENSE-cmudict`) al redistribuir los léxicos derivados.
- Repositorio recién publicado (creado el 16 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni pruebas de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MezzoImmersion/mezzo-voice-packs
- Modelo base Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Releases de modelos TTS de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
