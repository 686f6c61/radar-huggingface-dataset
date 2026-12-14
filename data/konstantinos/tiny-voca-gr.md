# Konstantinos/tiny-voca-gr

## Resumen

tiny-voca-gr es un modelo de síntesis de voz (text-to-speech) para griego moderno con dos voces fijas, masculina (`M`) y femenina (`F`). Lo desarrolla Konstantinos Perifanos y adapta la arquitectura tiny-voca, un diseño de tan solo 4,53 millones de parámetros pensado para inferencia ligera. A diferencia del checkpoint original en inglés, este modelo se entrenó desde inicialización aleatoria sobre el corpus griego STOMA, por lo que no hereda los pesos ingleses.

Su relevancia radica en la relación entre tamaño y calidad: con 4,53 M de parámetros ocupa la tercera posición de diez modelos griegos en la clasificación de voces fijas del Open TTS Leaderboard (versión 1.7.3, 24 de noviembre de 2026), con un WER compuesto de 14,26 y un RTFx de 49,3 medido en CPU. Es, con diferencia, el modelo más pequeño de esa comparativa, lo que lo hace apto para despliegues en CPU, dispositivos embebidos o entornos con memoria muy limitada.

El modelo no clona voces ni acepta un hablante de referencia: genera audio únicamente con las dos voces entrenadas. Depende de eSpeak NG para la fonemización del griego y de un adaptador de inferencia propio publicado en el Hub, por lo que no funciona a través de la Inference API alojada de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca (adaptación; red neuronal para síntesis de voz con prosodia predicha por el modelo) |
| Parámetros totales | 4,53 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentación por frases; se excluyeron utterances con longitud de tokens excesiva) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | griego moderno (`el`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `inference.pt` (checkpoint PyTorch) |

## Arquitectura y entrenamiento

El modelo adapta la arquitectura tiny-voca, un sistema TTS de dos voces y 4,5 M de parámetros. El checkpoint liberado corresponde al paso 104.000 de entrenamiento, con entrenamiento adversarial sobre la forma de onda iniciado en el paso 8.000. La entrada de texto se convierte a fonemas griegos mediante eSpeak NG; el adaptador griego verifica la salida completa de versión de eSpeak almacenada en el checkpoint, incluida la ruta de datos, de modo que una instalación distinta puede fallar esa comprobación aunque declare eSpeak NG 1.51.

Los datos provienen del corpus STOMA (revisión `fcb947d49abd2736701d8ce3786136812bac85fa`), restringido a los hablantes principales `M` y `F`. Tras filtrar utterances con fonemas no soportados o longitud de tokens excesiva, los conjuntos anotados quedaron en 7.343 grabaciones de entrenamiento, 392 de validación y 407 de prueba. No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado sobre pares texto-audio, con la citada fase adversarial sobre la onda.

## Capacidades

- Síntesis de voz en griego moderno a partir de texto, con salida en formato WAV a la frecuencia de muestreo configurada en el modelo.
- Dos voces fijas seleccionables por etiqueta: `M` (masculina) y `F` (femenina).
- Fonemización del griego mediante eSpeak NG, con normalización de texto previa incluida en el adaptador (`normalize_text`).
- Procesamiento por frases (`sentences`), lo que permite sintetizar textos de longitud arbitraria concatenando segmentos.
- Inferencia en CPU (`device="cpu"` en el ejemplo oficial) y, presumiblemente, en GPU mediante el mismo cargador.
- No soporta clonación de voz, tool calling, agentes, visión, audio de entrada ni modos de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura de contenidos en griego para accesibilidad: convertir artículos, documentación o avisos en audio para usuarios con discapacidad visual, aprovechando que el modelo corre en CPU y no requiere GPU dedicada.
- Asistentes de voz embebidos: integrar el modelo en dispositivos con recursos limitados (Raspberry Pi, routers, electrónica de consumo) gracias a sus 4,53 M de parámetros y a un checkpoint de tamaño reducido.
- Audiolibros y pódcast automatizados en griego: sintetizar textos largos por frases y alternar las voces `M` y `F` para narraciones con varios personajes.
- Avisos y anuncios públicos: generar mensajes pregrabados para transporte, aeropuertos o servicios municipales en griego, con dos voces claramente diferenciadas.
- Prototipado de interfaces conversacionales: validar flujos de voz en griego antes de invertir en modelos TTS comerciales de mayor tamaño y coste.
- Investigación en TTS de bajos recursos: servir como línea base reproducible (checkpoint, corpus y revisión documentados) para experimentos con otras lenguas o corpus pequeños.
- Pruebas de integración en pipelines de CI: al ser determinista en voces y ligero, permite tests automáticos de generación de audio sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados del Open TTS Leaderboard (versión 1.7.3, 24 de noviembre de 2026), categoría de voces fijas en griego. WER y RTFx son el compuesto de los benchmarks MiniMax y ZTTS2-Eval-Mini (clean):

| Puesto | Modelo | WER ↓ | RTFx ↑ | Tamaño (B) |
|---:|---|---:|---:|---:|
| 1 | Supertone/supertonic-3 | 11,04 | 78,5 | 0,1 |
| 2 | k2-fsa/OmniVoice | 13,51 | 32,3 | 0,81 |
| 3 | ComputationalLinguisticsPlatform/tiny-voca-gr | 14,26 | 49,3 | 0,0045 |
| 4 | openbmb/VoxCPM2 | 15,29 | 1,9 | 2,38 |

El leaderboard se generó en CPU (CPU del host H200) y advierte que el RTFx no es directamente comparable con modelos generados en GPU.

Métricas de validación del propio entrenamiento (prosodia predicha por el modelo): mel loss 0,575, STFT loss 1,315 y error de tono de 1,26 semitonos. Son diagnósticos específicos de la receta, no una puntuación de escucha humana; no se publica evaluación formal por oyentes.

## Requisitos de hardware

- VRAM: no disponible con precisión; con 4,53 M de parámetros el checkpoint es de pocos megabytes y cabe holgadamente en cualquier GPU consumer, e incluso en memoria de sistema para inferencia en CPU.
- GPU recomendadas: ninguna en particular; el ejemplo oficial usa CPU. Cualquier GPU con soporte PyTorch (RTX 3060 en adelante, A100, H100) puede ejecutarlo, pero no aporta ventajas claras frente a CPU para este tamaño.
- GPU consumer: sí, en cualquier modelo; también funciona sin GPU.
- Despliegue: el modelo no se sirve mediante la Inference API alojada de Hugging Face porque requiere código de inferencia propio. El adaptador se instala con `pip install "git+https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr"` y el checkpoint se descarga con `hf_hub_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: RTFx de 49,3 en CPU según el leaderboard, es decir, aproximadamente 49 veces más rápido que tiempo real en esa configuración.
- Requisito externo: eSpeak NG instalado (versión 1.51 con la ruta de datos concreta usada en entrenamiento) y Python 3.11 o 3.12.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | WER (leaderboard) | RTFx | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-voca-gr | 4,53 M | Griego | 14,26 | 49,3 (CPU) | CC BY 4.0 | Hugging Face, código propio |
| Supertone/supertonic-3 | 0,1 B | Griego (categoría) | 11,04 | 78,5 | no disponible | Hugging Face |
| k2-fsa/OmniVoice | 0,81 B | Griego (categoría) | 13,51 | 32,3 | no disponible | Hugging Face |
| openbmb/VoxCPM2 | 2,38 B | Griego (categoría) | 15,29 | 1,9 | no disponible | Hugging Face |

tiny-voca-gr es el modelo más pequeño de la comparativa por dos órdenes de magnitud frente a VoxCPM2, con un WER intermedio y un RTFx superior al de OmniVoice y VoxCPM2 en la medición en CPU.

## Limitaciones y advertencias

- Solo dos voces fijas: no clona ni acepta un hablante de referencia.
- La pronunciación depende de las reglas del fonemizador eSpeak NG para griego; texto mixto latino-griego, abreviaturas, números y grafías poco habituales pueden pronunciarse incorrectamente.
- El adaptador comprueba la versión completa de eSpeak, incluida la ruta de datos; instalaciones distintas pueden fallar la comprobación aunque reporten eSpeak NG 1.51.
- No se ha publicado evaluación formal de escucha humana; las métricas de validación son diagnósticos de la receta.
- Riesgo de artefactos prosódicos y de alucinación acústica (ruidos, alargamientos) fuera de la distribución del corpus STOMA, especialmente en frases muy largas o con puntuación atípica.
- Sesgos: al entrenarse solo con los hablantes `M` y `F` de STOMA, las voces reflejan el registro y el acento de esos hablantes; no se documenta cobertura de variedades dialectales del griego.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar el modelo, el corpus STOMA y la arquitectura tiny-voca según el BibTeX de la model card.
- El repositorio figura con 0 GB y 0 descargas en el momento de la consulta, y el ID de Hugging Face (`Konstantinos/tiny-voca-gr`) difiere del `repo_id` usado en el código (`ComputationalLinguisticsPlatform/tiny-voca-gr`); conviene verificar cuál es el repositorio activo antes de integrarlo.
- No es servible mediante la Inference API alojada: requiere ejecutar el código de inferencia propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Konstantinos/tiny-voca-gr
- Repositorio referenciado en el código de inferencia: https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr
- Arquitectura tiny-voca (GitHub): https://github.com/n4ze3m/tiny-voca
- Corpus STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- Resultados en griego (versión 1.7.3): https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?version=1.7.3&languages=el
