# daliusd/lt_LT-sau-medium

## Resumen

`lt_LT-sau-medium` es una voz sintética para el sintetizador de voz Piper, desarrollada por Dalius Dobravolskas (usuario `daliusd` en Hugging Face) para el lituano. Se trata de un modelo de texto a voz de un único hablante, afinado a partir de la voz polaca `pl_PL-darkman-medium` de Piper, y entrenado con grabaciones del hablante SAU pertenecientes al corpus SING (Lithuanian Text-to-Speech Synthesis Corpus) de CLARIN-LT. El objetivo es ofrecer una voz lituana de calidad razonable que funcione sin conexión en un ordenador convencional, algo poco cubierto hasta ahora en el ecosistema Piper, donde el lituano no contaba con voces propias entrenadas desde cero.

Técnicamente es un modelo neuronal de síntesis (arquitectura Piper, basada en VITS con normalización por flujo) distribuido en formato ONNX a 22.050 Hz, con un tamaño de repositorio de 0,9 GB que incluye también el checkpoint final de entrenamiento (`lt_LT-sau-medium-e849.ckpt`). Requiere Piper 1.9 o superior, versión que incorpora el fonemizador lituano. Su relevancia actual radica en que cubre un idioma de baja representación en TTS con licencia permisiva para uso comercial (NewGenLTU Open RAIL-D 1.0), aunque con obligaciones explícitas de etiquetado de audio sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS con normalizacion por flujo), inferencia en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a voz; entrada por fragmentos de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | lituano (`lt`) |
| Licencia | NewGenLTU Open RAIL-D 1.0 |
| Formato de pesos | ONNX (`lt_LT-sau-medium.onnx` + `.onnx.json`) y checkpoint PyTorch (`lt_LT-sau-medium-e849.ckpt`) |

Datos adicionales: frecuencia de muestreo de 22.050 Hz, un solo hablante, biblioteca `piper`, tamaño del repositorio 0,9 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Piper, un sistema de síntesis neuronal de extremo a extremo con normalización por flujo, exportado a ONNX para inferencia ligera en CPU. Se afinó desde `pl_PL-darkman-medium` (polaco, dataset CC0), en su versión reentrenada en noviembre de 2026 a partir de `nl_BE-rdh-medium` (flamenco, dataset CC0); según la model card, no desciende de la voz *lessac*, cuyas grabaciones restringen el uso comercial.

Los datos de entrenamiento proceden del hablante SAU del corpus SING de CLARIN-LT: 9.811 clips que suman 12,6 horas tras recortar silencios. A los transcripts se les añadieron marcas de acento y se revisaron contra diccionarios, de modo que la voz puede aprovechar el estrés explícito en el texto. El entrenamiento duró 850 épocas con tamaño de lote 32, y la voz publicada corresponde a la época final (849). Los valores por defecto de `length_scale` (1,1) y `noise_w` (0,5) se eligieron a oído, porque los valores estándar de Piper (1,0 y 0,8) recortaban a menudo los finales de frase.

## Capacidades

- Síntesis de voz en lituano a partir de texto, en un único hablante (SAU), a 22.050 Hz.
- Inferencia completamente local y sin conexión mediante Piper 1.9 o superior, que incluye el fonemizador lituano.
- Soporte de marcas de acento explícitas en el texto de entrada mediante el script `piper_accented.py`, lo que permite desambiguar homógrafos (*namõ* frente a *nãmo*).
- Ajuste opcional `--tune-circumflex` para afinar duraciones y evitar confusiones entre *klaũsė* y *kláusė*, así como el recorte de la *ą̃* final acentuada.
- Generación por fragmentos de texto en formato de línea de comandos (`piper -m ... -i text.txt -f out.wav`).
- No dispone de clonación de voz, control de emociones, multi-hablante, tool calling ni capacidades multimodales.

## Casos de uso

- Lectura de noticias o artículos en lituano para webs y aplicaciones: el modelo convierte texto plano en audio WAV a 22.050 Hz, y su licencia permite uso comercial siempre que se etiquete el audio como generado por IA.
- Asistentes de voz para personas con discapacidad visual en entornos lituanoparlantes: al ejecutarse íntegramente en ONNX sobre CPU, puede integrarse en aplicaciones de escritorio sin depender de servicios en la nube.
- Audiolibros y narración de contenido largo: con marcas de acento añadidas por `kirtis` y el ajuste `--tune-circumflex`, la pronunciación de homógrafos mejora notablemente frente al uso por defecto.
- Sistemas de megafonía o avisos en instituciones públicas lituanas: síntesis local sin conexión, adecuada para entornos con requisitos de privacidad.
- Prototipado de interfaces conversacionales en lituano: permite validar flujos de voz en investigación de interacción hombre-máquina antes de invertir en voces comerciales.
- Generación de datasets de audio sintético para entrenamiento de modelos de reconocimiento de voz en lituano, uso explícitamente permitido por el apartado 5(v) de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS, WER de reconocimiento sobre el audio generado ni comparaciones numéricas con otras voces.

## Requisitos de hardware

- Inferencia en CPU: Piper está diseñado para ejecutarse en tiempo real o más rápido en ordenadores convencionales; la model card indica explícitamente que funciona "en un ordenador normal" sin conexión. No se publican cifras de latencia ni de throughput.
- VRAM: al ser un modelo ONNX de síntesis, puede ejecutarse en CPU sin GPU; no se documenta consumo de VRAM.
- GPU recomendadas: no disponible; no es necesario GPU para el uso previsto.
- Compatibilidad con GPU de consumo: irrelevante en la práctica, ya que el despliegue típico es en CPU.
- Opciones de despliegue: Piper 1.9 o superior (`pip install "piper-tts>=1.9"`), el script `piper_accented.py` y el paquete `onnx` para el modo con acentos.
- Repositorio: 0,9 GB, incluyendo el checkpoint de entrenamiento; la voz en sí son los archivos `lt_LT-sau-medium.onnx` y `lt_LT-sau-medium.onnx.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lt_LT-sau-medium` | Piper ONNX (un hablante) | Lituano | no disponible | NewGenLTU Open RAIL-D 1.0 | Hugging Face |
| `pl_PL-darkman-medium` | Piper ONNX | Polaco | no disponible | CC0 (dataset) | rhasspy/piper-voices |
| `nl_BE-rdh-medium` | Piper ONNX | Flamenco | no disponible | CC0 (dataset) | rhasspy/piper-voices |
| Otras voces lituanas de Piper | no disponible | Lituano | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada otras voces lituanas comparables dentro del ecosistema Piper; los modelos base citados sirven solo como referencia de la cadena de afinado.

## Limitaciones y advertencias

- Sin marcas de acento en el texto, los homógrafos y las palabras ausentes de la lista de Piper pueden acentuarse de forma incorrecta.
- Los números y las abreviaturas deben escribirse con letras; no hay normalización automática de texto.
- Sin `--tune-circumflex`, las secuencias *aũ, aĩ, eĩ* pueden sonar como *áu, ái, éi*, y una *ą̃* final acentuada puede recortarse.
- Todo el audio generado es sintético: la licencia exige etiquetarlo como generado por máquina cuando se publique, y el Reglamento de IA de la UE puede exigirlo también.
- La licencia NewGenLTU Open RAIL-D 1.0 prohíbe desinformación, suplantación de personas y usos ilícitos; obliga a notificar a los usuarios cuando hablan con una máquina y a transmitir las mismas restricciones a cualquier derivado.
- El apartado 5(v) limita el uso del corpus y sus derivados a entrenamiento de modelos, desarrollo de tecnología del lenguaje y producción de datasets de entrenamiento.
- El hablante es anónimo; no debe intentarse su identificación.
- El corpus fue creado por UAB "Intelektika" y la Universidad de Vilna para la Agencia Estatal de Soluciones Digitales de Lituania con financiación de la UE; ninguna de estas entidades ha fabricado ni respalda este modelo.
- No se han publicado datos de calidad objetiva (MOS, inteligibilidad) ni de parámetros del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daliusd/lt_LT-sau-medium
- Corpus SING (CLARIN-LT): https://hdl.handle.net/20.500.11821/98
- Repositorio de investigación y entrenamiento: https://github.com/daliusd/lithuanian-tts-research
- Script `piper_accented.py`: https://github.com/daliusd/lithuanian-tts-research/blob/main/synthesis/piper_accented.py
- Instrucciones de síntesis: https://github.com/daliusd/lithuanian-tts-research/blob/main/synthesis/README.md
- Herramienta kirtis para marcar acentos: https://github.com/Algiras/kirtis
- Documentación de licencias de Piper: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md
- Licencia NewGenLTU Open RAIL-D: https://sitti.vdu.lt/newgenltu-openrail-d-license/
- Blog con muestras en lituano: https://blogas.ffff.lt/posts/sau-lietuviskas-balsas/
- Modelo base: https://huggingface.co/rhasspy/piper-voices
