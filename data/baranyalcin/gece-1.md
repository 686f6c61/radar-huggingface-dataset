# baranyalcin/Gece-1

## Resumen

Gece-1 es un modelo compacto de síntesis de voz (text-to-speech) para turco, desarrollado por baranyalcin y publicado en Hugging Face bajo licencia CC BY 4.0. Con solo 9,8 millones de parámetros (6,8M para el modelo acústico y 3,0M para el decodificador) y un tamaño de 40 MB en formato ONNX, el modelo está diseñado para ejecutarse completamente offline en CPU, lo que lo hace apto para entornos con recursos muy limitados. Genera audio mono a 48 kHz y, según el autor, funciona aproximadamente 5 veces más rápido que el tiempo real en la CPU de un portátil con dos hilos.

La arquitectura combina un transformer con flow matching en la parte acústica y un decodificador al estilo HiFi-GAN. El modelo dispone de una única voz femenina y está entrenado exclusivamente para turco. Su relevancia radica en la eficiencia: consigue una síntesis inteligible en un tamaño de apenas 40 MB, lo que permite integrarlo en asistentes locales, herramientas de accesibilidad y prototipos sin depender de servicios en la nube. En la evaluación Freya-TR-Eval obtiene un WER del 2,71 % y un CER del 0,60 %, con una naturalidad UTMOS de 2,99 sobre 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching y decodificador estilo HiFi-GAN |
| Parametros totales | 9,8M (modelo acústico 6,8M; decodificador 3,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribución en ONNX y safetensors) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo se compone de dos módulos: un modelo acústico de 6,8M de parámetros basado en un transformer con flow matching, y un decodificador de 3,0M de parámetros con arquitectura inspirada en HiFi-GAN que convierte las representaciones acústicas en audio a 48 kHz. Los pesos del decodificador proceden del modelo Okur de Ahmet Hakan Besel (CC BY 4.0) y se utilizan sin modificaciones.

No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens, la duración del audio utilizado ni si hubo etapas de ajuste fino con RLHF o DPO. El repositorio ocupa 0,1 GB e incluye los grafos ONNX con sus ajustes de ejecución y los pesos en safetensors acompañados de archivos de configuración JSON.

## Capacidades

- Generación de voz a partir de texto en turco, con salida mono a 48 kHz.
- Voz única femenina y un solo hablante.
- Inferencia completamente offline sobre CPU, sin necesidad de GPU.
- Ejecución con formato ONNX y también pesos en PyTorch (safetensors).
- Interfaz de línea de comandos mediante el paquete `gece` y API en Python a través del repositorio GitHub.
- Demo interactiva en navegador alojada como Space de Hugging Face.

## Casos de uso

- Asistentes de voz locales para aplicaciones de escritorio: el modelo puede sintetizar respuestas en turco sin conexión y con un consumo de recursos mínimo, adecuado para equipos sin GPU.
- Herramientas de accesibilidad: lectura de textos en pantalla para usuarios con discapacidad visual, aprovechando la ligereza del modelo para ejecutarse en segundo plano en CPU.
- Prototipado rápido de interfaces conversacionales: la instalación mediante `pip install gece` y su CLI permiten generar audio en segundos durante fases de diseño.
- Sistemas embebidos y dispositivos de bajo consumo: los 40 MB en ONNX y la ejecución en CPU con dos hilos facilitan su despliegue en hardware limitado.
- Generación de avisos y notificaciones habladas en turco para aplicaciones industriales o de automoción con requisitos de privacidad (procesamiento local).
- Investigación en síntesis de voz de bajo coste: el modelo sirve como punto de partida para experimentos con flow matching y decodificadores ligeros en lenguas de recursos medios.
- Educación y aprendizaje de turco: producción de audio de apoyo para material didáctico generado automáticamente.

## Benchmarks y rendimiento

Evaluación en Freya-TR-Eval (495 frases en turco, tres tomas cada una):

| Metrica | Gece-1 |
|---|---|
| Word error rate (WER) | 2,71 % |
| Character error rate (CER) | 0,60 % |
| Frases sin errores de palabra | 83,8 % |
| Naturalidad (UTMOS, sobre 5) | 2,99 |

Comparativa con modelos abiertos de menos de 50M de parámetros (PatientDesk re-run):

| Modelo | Parametros | WER % (menor es mejor) | UTMOS (mayor es mejor) |
|---|---|---|---|
| Antalia-2 Mini | 7,6M | 1,09 | 3,18 |
| Gece-1 | 9,8M | 2,71 | 2,99 |
| Piper (dfki) | 16M | 3,41 | 3,71 |
| Coqui GlowTTS | 28M | 10,93 | 3,09 |
| Meta MMS-TTS | 36M | 6,38 | 3,79 |

Nota: Gece-1 se evaluó con los mismos scripts (faster-whisper large-v3 sobre audio limitado a 8 kHz y UTMOS22 sobre audio de banda completa). UTMOS se entrenó en inglés, por lo que debe interpretarse como una orientación aproximada.

## Requisitos de hardware

- Inferencia en CPU con 2 hilos: aproximadamente 5 veces más rápido que el tiempo real en el CPU de un portátil, según el autor.
- El modelo completo ocupa 40 MB en ONNX, por lo que puede ejecutarse en cualquier equipo con unos pocos cientos de MB de RAM disponible.
- No requiere GPU; cabe en cualquier GPU de consumo si se desea acelerar la inferencia.
- Despliegue mediante ONNX Runtime (grafo ONNX incluido) o PyTorch con los pesos safetensors; también existe el paquete `gece` con CLI y el repositorio GitHub para integración en Python.
- Latencia y throughput detallados: no disponibles (solo la referencia de 5x tiempo real en CPU con 2 hilos).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | WER % | UTMOS | Disponibilidad |
|---|---|---|---|---|---|---|
| Gece-1 | 9,8M | Turco | CC BY 4.0 | 2,71 | 2,99 | Hugging Face, ONNX y safetensors |
| Antalia-2 Mini | 7,6M | Turco | No disponible en la información | 1,09 | 3,18 | No disponible en la información |
| Piper (dfki) | 16M | Turco | No disponible en la información | 3,41 | 3,71 | No disponible en la información |
| Coqui GlowTTS | 28M | Turco | No disponible en la información | 10,93 | 3,09 | No disponible en la información |
| Meta MMS-TTS | 36M | Turco | No disponible en la información | 6,38 | 3,79 | No disponible en la información |

## Limitaciones y advertencias

- Una única voz femenina y un solo idioma (turco); no admite otros idiomas ni clonación de voz.
- Las frases completas funcionan mejor que las entradas muy cortas, que pueden resultar menos claras.
- La naturalidad (UTMOS 2,99) es el principal punto de mejora según el autor y queda por debajo de alternativas como MMS-TTS (3,79) o Piper (3,71).
- UTMOS está entrenado en inglés, por lo que la métrica de naturalidad debe leerse como aproximada.
- Riesgo de errores de pronunciación o inteligibilidad en textos con abreviaturas, extranjeros o puntuación atípica; no hay datos específicos sobre sesgos.
- Uso responsable: informar de que la voz es sintética, no suplantar identidades ni emplear el modelo para fraude o engaño.
- Licencia CC BY 4.0: el uso comercial está permitido con atribución al autor y a Ahmet Hakan Besel por los pesos del decodificador.
- El modelo se distribuye "tal cual", sin garantía.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; base de usuarios muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baranyalcin/Gece-1
- Demo en navegador: https://huggingface.co/spaces/baranyalcin/Gece-1-demo
- Repositorio GitHub: https://github.com/baranylcn/gece-tts
- Dataset Freya-TR-Eval: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- Re-evaluación PatientDesk: https://huggingface.co/datasets/PatientdeskAI/freya-tr-eval-rerun
- Decodificador Okur (Ahmet Hakan Besel): https://huggingface.co/ahakan/okur-tts
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
