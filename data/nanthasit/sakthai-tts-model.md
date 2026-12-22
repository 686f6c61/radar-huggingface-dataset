# Nanthasit/sakthai-tts-model

## Resumen

SakThai TTS es un modelo de síntesis de voz (text-to-speech) derivado de Kokoro-82M y empaquetado en formato GGUF (Q8_0, 141 MB) por el desarrollador Nanthasit, dentro de su familia de modelos SakThai. Su propósito es ofrecer síntesis de voz multilingüe completamente local y offline, sin depender de APIs en la nube, con inferencia exclusiva en CPU.

El modelo cuenta con 81,7 millones de parámetros y cubre 15 idiomas (inglés, japonés, coreano, chino, francés, español, portugués, italiano, alemán, polaco, ruso, árabe, hindi, bengalí y tailandés) con un total de 54 voces repartidas en 9 grupos de idioma. Su reducido tamaño permite ejecutarlo en hardware muy limitado, incluida una Raspberry Pi, con un consumo aproximado de 180-300 MB de RAM.

Es relevante ahora porque demuestra que la síntesis de voz de calidad razonable puede ejecutarse íntegramente en el dispositivo, lo que resulta útil para aplicaciones de privacidad, accesibilidad (interfaces sin pantalla), sistemas embebidos y despliegues sin conectividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS neuronal; arquitectura interna detallada no disponible en la información proporcionada) |
| Parámetros totales | 81.731.256 (~81,7 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q8_0 (141.322.336 bytes) |
| Idiomas soportados | en, ja, ko, zh, fr, es, pt, it, de, pl, ru, ar, hi, bn, th |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0); modelo base hexgrad/Kokoro-82M |
| Librería | kokoro |
| Pipeline | text-to-speech |
| Frecuencia de muestreo | 24 kHz (según el widget de inferencia) |
| Voces | 54 voces en 9 grupos de idioma |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

SakThai TTS es una cuantización GGUF Q8_0 del modelo base hexgrad/Kokoro-82M. La información proporcionada no detalla la arquitectura interna de Kokoro-82M (tipo de red, mecanismo de atención, códec vocálico, etc.), por lo que no se puede describir con precisión técnica más allá de que se trata de un modelo neuronal de text-to-speech de 81,7 M de parámetros.

En cuanto al entrenamiento, la model card referencia tres datasets del autor: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-kaggle-notebooks. No se especifican el número de tokens, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO. El modelo base es Kokoro-82M, por lo que la mayor parte del conocimiento proviene de ese modelo upstream; el trabajo del autor consiste en el empaquetado GGUF y la integración en el pipeline SakThai. Para tailandés, la model card indica que se usa espeak-ng como fallback de G2P (grafema a fonema), lo que sugiere que el soporte de ese idioma es parcial y depende de reglas externas.

## Capacidades

- Síntesis de voz (text-to-speech) en 15 idiomas: inglés, japonés, coreano, chino, francés, español, portugués, italiano, alemán, polaco, ruso, árabe, hindi, bengalí y tailandés.
- 54 voces en 9 grupos de idioma (por ejemplo, `af_bella`, `af_heart`).
- Inferencia exclusiva en CPU, sin GPU ni API en la nube.
- Funcionamiento completamente offline y local (privacidad de los datos de entrada).
- Salida de audio a 24 kHz.
- Integración mediante la librería `kokoro` (KPipeline) y mediante el archivo GGUF.
- No se documentan capacidades de clonación de voz, control de emoción, tool calling, agentes ni razonamiento; no disponibles.

## Casos de uso

- Lectura de texto en pantalla para accesibilidad: el modelo puede convertir texto en voz en tiempo real en un único núcleo de CPU, lo que permite integrarlo en lectores de pantalla y dispositivos de asistencia para personas con discapacidad visual.
- Interfaces sin pantalla (screenless): asistentes de voz para dispositivos embebidos (por ejemplo, electrodomésticos o terminales de voz) que necesitan respuestas habladas sin conexión a internet.
- Sistemas embebidos y Raspberry Pi: con 141 MB de GGUF y ~200 MB de RAM, es adecuado para dispositivos con recursos muy limitados que requieren síntesis de voz local.
- Aplicaciones con requisitos de privacidad: la síntesis se ejecuta íntegramente en la máquina del usuario, por lo que el texto sensible no abandona el dispositivo; útil en entornos sanitarios, legales o corporativos.
- Atención al cliente en kioscos offline: avisos y respuestas habladas en varios idiomas sin depender de servicios cloud, con coste operativo nulo por inferencia.
- Educación y aprendizaje de idiomas: generación de pronunciaciones en 15 idiomas con voces nativas o aproximadas, útil para aplicaciones de práctica de idiomas offline.
- Narración de contenidos y audiolibros locales: conversión de artículos, documentación o guiones a audio en el propio equipo, sin cuotas de API.
- Integración en pipelines de agentes SakThai: como etapa de voz del pipeline SakThai, convirtiendo las respuestas de texto de los modelos de la familia en audio.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (model-index). No se han publicado otros resultados en la información disponible.

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| Speech Quality (MOS) — Kokoro-82M Paper (MOS inglés upstream) | MOS | 3,87 | Resultado upstream de Kokoro-82M en inglés; `verified: false` |

Rendimiento declarado en la model card: aproximadamente 2x tiempo real en un único núcleo de CPU, con ~200 MB de RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU (0 VRAM).
- RAM: mínimo 180 MB libres; recomendado 300 MB libres.
- CPU: mínimo 1 núcleo a 1,5 GHz; recomendado 2+ núcleos a 2,0 GHz o más.
- Disco: mínimo 150 MB; recomendado 300 MB.
- GPU recomendadas: no disponibles; el modelo no requiere GPU y está orientado a CPU.
- Cabe en GPU de consumo: sí, por tamaño (141 MB), aunque la model card no documenta despliegue en GPU.
- Hardware validado: Raspberry Pi (Raspberry Pi OS Bookworm), Linux, macOS y Windows.
- Opciones de despliegue: librería `kokoro` (KPipeline) con Python (`pip install kokoro>=0.9.2 soundfile`); archivo GGUF Q8_0 descargable directamente; demo en Hugging Face Spaces. No se documenta soporte en vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: ~2x tiempo real en un solo núcleo de CPU (dato del autor).
- Nota: no hay inferencia serverless en la Inference API de Hugging Face para este paquete GGUF personalizado.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo base declarado es hexgrad/Kokoro-82M, del que SakThai TTS es una cuantización GGUF Q8_0; no se dispone de cifras de otros sistemas TTS para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El único resultado de calidad (MOS 3,87) es el dato upstream de Kokoro-82M en inglés y está marcado como no verificado; no hay evaluación propia del modelo cuantizado ni de los 15 idiomas.
- El soporte de tailandés depende de un fallback de G2P con espeak-ng, por lo que la calidad de pronunciación en ese idioma puede ser inferior.
- No se documentan sesgos conocidos, pero al ser un modelo TTS hereda los sesgos de las voces y datos del modelo base.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo relevante es de pronunciación incorrecta o prosodia deficiente en idiomas con soporte parcial.
- No hay inferencia serverless en la Inference API de Hugging Face; es necesario ejecutarlo localmente o usar el Space demo (que puede tardar 30-60 s en despertar por el tier gratuito).
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base hexgrad/Kokoro-82M.
- No se documentan límites de longitud de texto de entrada ni de contexto; no disponibles.
- La cuantización Q8_0 puede introducir una ligera pérdida de calidad frente a los pesos originales del modelo base; no se ha cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-tts-model
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Spaces: https://huggingface.co/spaces/Nanthasit/sakthai-tts
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Descarga directa del GGUF: https://huggingface.co/Nanthasit/sakthai-tts-model/resolve/main/kokoro-82m-q8_0.gguf
- Dataset Nanthasit/sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset Nanthasit/sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset Nanthasit/sakthai-kaggle-notebooks: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks
