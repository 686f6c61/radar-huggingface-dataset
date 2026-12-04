# Emin009/hassaniya-independence-day-scratch-tts

## Resumen

Hassaniya Independence Day Speech Reader es un modelo de sintesis de voz (text-to-speech) desarrollado por el usuario Emin009 para el Nouakchott AI Build 66th Independence Day AI Challenge. Se trata de un sistema compacto de 11,67 millones de parametros que combina una arquitectura Conformer-FastSpeech2 para la generacion acustica con dos opciones de vocoder: Vocos (por defecto) y un vocoder ConvNeXt-iSTFT incluido en el repositorio. El modelo esta disenado especificamente para leer el discurso contenido en el fichero `speech.json` del reto, en idioma hassaniya (variedad arabe hablada en Mauritania).

La relevancia de este modelo es acotada y muy especifica: no es un TTS generalista, sino un artefacto de competicion orientado a una unica pieza de texto. El propio autor advierte que la calidad de salida puede degradarse con otros textos distintos del discurso para el que fue entrenado. No obstante, su publicacion bajo licencia MIT y su tamano reducido lo convierten en un ejemplo reproducible de TTS de bajo coste para una lengua de bajos recursos como el hassaniya.

El repositorio tiene un tamano de 0,0 GB (pesos muy ligeros), no registra descargas ni likes en el momento de la consulta, y fue creado y actualizado el 28 de noviembre de 2026. La etiqueta de idioma declarada en Hugging Face es `ar`, aunque el contenido objetivo es hassaniya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-FastSpeech2 (modelo acustico) + vocoder Vocos o ConvNeXt-iSTFT |
| Parametros totales | 11,67 M (modelo acustico) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hassaniya (etiqueta HF: `ar`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): `hassaniya_scratch_tts.pt`, `scratch_istft_vocoder.pt` |

## Arquitectura y entrenamiento

El modelo acustico sigue una arquitectura Conformer-FastSpeech2, es decir, un encoder Conformer (convoluciones + atencion) combinado con el decoder de FastSpeech2 para la prediccion de mel-espectrogramas a partir de texto. Sobre esa representacion intermedia actua un vocoder: por defecto se emplea Vocos (modelo externo `charactr/vocos-mel-24khz`, MIT), y de forma opcional un vocoder ConvNeXt-iSTFT con pesos incluidos en el repositorio (`scratch_istft_vocoder.pt`). La salida es audio WAV mono a 24 kHz y 16 bits.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en TTS). El nombre del repositorio ("scratch") sugiere un entrenamiento desde cero, pero este extremo no se detalla en la model card. La innovacion destacable es la ligereza del modelo (11,67 M de parametros) y la posibilidad de generar el discurso sin audio de referencia, es decir, sin clonacion de voz ni speaker embedding externo.

## Capacidades

- Sintesis de voz a partir de texto en hassaniya, orientada a la lectura del discurso de `speech.json`.
- Generacion sin audio de referencia (no requiere clonacion ni muestra de voz).
- Dos modos de vocoder: Vocos (por defecto) y ConvNeXt-iSTFT incluido.
- Control de pausas mediante la estructura del fichero `speech.json`.
- Inferencia en CPU (`--device cpu`) o GPU.
- Descarga automatica de checkpoints faltantes mediante `--hf-repo`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue: no disponible; el modelo esta orientado a hassaniya.

## Casos de uso

- Lectura del discurso del reto: el caso principal y para el que fue disenado; ejecutar `python read_speech.py` genera `speech.wav` con el discurso de 48,01 segundos.
- Reproduccion de contenido institucional en hassaniya: locucion de comunicados o discursos oficiales breves, siempre que el texto se ajuste al dominio de entrenamiento.
- Prototipado de TTS para lenguas de bajos recursos: servir de base reproducible (MIT, 11,67 M de parametros) para experimentar con sintesis en hassaniya.
- Educacion y preservacion linguistica: generar material audio para aprendizaje del hassaniya a partir de textos preparados.
- Integracion en pipelines de accesibilidad: convertir texto en audio en aplicaciones locales con recursos limitados, usando inferencia en CPU.
- Evaluacion comparativa de vocoders: el repositorio permite alternar Vocos y ConvNeXt-iSTFT para medir diferencias de calidad y latencia en un mismo modelo acustico.
- Demostraciones y hackathones: despliegue rapido en entornos sin GPU gracias a los scripts `run.sh` y `run.bat`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 11,67 M de parametros el modelo acustico cabe holgadamente en cualquier GPU consumer (menos de 1 GB en pesos, sin contar el vocoder).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (GTX 1050 en adelante); tambien funciona en CPU con `--device cpu`.
- Opciones de despliegue: scripts propios del repositorio (`read_speech.py`, `run.sh`, `run.bat`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el unico dato es la duracion del audio de ejemplo (48,01 segundos a 24 kHz).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hassaniya Independence Day Speech Reader (Emin009) | 11,67 M | no aplica | sin benchmarks publicados | MIT | Hugging Face |
| Vocos (charactr) | no disponible | no aplica | no disponible | MIT | Hugging Face (vocoder, no TTS completo) |
| FastSpeech2 (referencia original) | no disponible | no aplica | no disponible | no disponible | implementaciones publicas |

No se dispone de datos de rendimiento ni de modelos TTS comparables especificos para hassaniya en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la calidad de salida puede degradarse con textos distintos del discurso de `speech.json`.
- Modelo de proposito muy especifico: no es un TTS generalista ni robusto fuera del dominio del reto.
- Etiqueta de idioma en Hugging Face declarada como `ar`, lo que puede dificultar su descubrimiento como modelo de hassaniya.
- Sin datos publicados sobre sesgos, alucinacion acustica, cobertura fonetica ni comportamiento con texto fuera de dominio.
- No hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones subjetivas (MOS) o inteligibilidad.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte.
- El vocoder Vocos es un componente externo con su propia licencia (MIT); conviene verificar su version al desplegar.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emin009/hassaniya-independence-day-scratch-tts
- Vocoder Vocos (por defecto): https://huggingface.co/charactr/vocos-mel-24khz
