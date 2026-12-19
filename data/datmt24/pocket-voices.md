# datmt24/pocket-voices

## Resumen

Pocket Voices es una colección de modelos de síntesis de voz (text-to-speech) muy pequeños, de aproximadamente 5 millones de parámetros y entre 10 y 15 MB por archivo, desarrollados por el usuario datmt24 y publicados bajo licencia Apache-2.0. Su rasgo diferencial es que están diseñados para ejecutarse íntegramente en el navegador mediante ONNX Runtime y WebAssembly, o en la CPU de un portátil, sin necesidad de GPU ni de servicios en la nube. Cada archivo incluye varias voces y se organiza un modelo por idioma.

La entrada es fonémica (phoneme input) y la salida es audio mono a 24 kHz. En el momento de la ficha hay modelos publicados para inglés (variante estadounidense) y vietnamita (variante norteña), con voces masculinas y femeninas; hay modelos para coreano, japonés y chino en entrenamiento pero aún no publicados. El repositorio ocupa 0,2 GB e incluye pesos PyTorch en checkpoints, muestras de audio, informes de evaluación y un índice `models.json` que consume la demo.

El interés actual reside en la combinación de tamaño mínimo, ejecución local en cliente y licencia permisiva: permite añadir voz sintética a aplicaciones web, herramientas de accesibilidad o prototipos sin infraestructura de servidor, aunque las voces son sintéticas y no se basan en grabaciones de personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con entrada fonémica; no se detalla si es transformer, VITS u otra) |
| Parametros totales | Aproximadamente 5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a voz, no de lenguaje) |
| Tipos de cuantizacion | FP16 (archivo `model_fp16.onnx`); no se detallan otras cuantizaciones |
| Idiomas soportados | Inglés (EE. UU.) y vietnamita (norte); coreano, japonés y chino en entrenamiento, no publicados |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`) y pesos PyTorch en `checkpoints/<lang>/` |
| Tamano por modelo | 10-15 MB |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Voces por archivo | Varias (inglés: masculina y femenina; vietnamita: masculina y femenina desde v0.2.3) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de indicar que es un modelo de texto a voz con entrada de fonemas y salida de audio a 24 kHz. El repositorio incluye un frontend en JavaScript con normalización de texto y conversión de grafemas a fonemas (grapheme-to-phoneme) que debe ejecutarse antes del modelo; el contrato de entrada y salida se documenta en `docs/ONNX_CONTRACT.md` del repositorio de código. Cada carpeta de modelo nueva contiene `model_fp16.onnx`, un `manifest.json` con entradas, voces, tabla de símbolos y frecuencia de muestreo, y la carpeta `frontend/`.

El entrenamiento se realizó sobre voz generada por VoxCPM2 (licencia Apache-2.0) a partir de texto de fuentes públicas, sin grabaciones de personas reales. No se especifican el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La evaluación del inglés indica que la voz masculina se comprobó por escucha y la femenina mediante WER de Whisper (0 % en 10 frases); para el vietnamita se remite a `vi.md`, que contiene versiones, puntuaciones y changelog.

## Capacidades

- Síntesis de voz a partir de texto con entrada fonémica y salida de audio mono a 24 kHz.
- Múltiples voces por archivo de modelo (masculina y femenina en inglés y vietnamita).
- Ejecución en navegador mediante ONNX Runtime y WebAssembly, sin servidor.
- Ejecución en CPU de portátil, sin GPU.
- Soporte multilingüe limitado a inglés (EE. UU.) y vietnamita (norte) en los modelos publicados.
- Frontend incluido con normalización de texto y grafema a fonema en JavaScript.
- Índice `models.json` para descubrir modelos, voces y archivos desde la demo.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de contenido web en el navegador: el modelo se carga en cliente con WASM y ONNX Runtime y lee artículos o avisos sin enviar texto a un servidor, gracias a su tamaño de 10-15 MB por archivo.
- Accesibilidad en aplicaciones web: integración de voz sintética para usuarios con discapacidad visual en paneles, formularios o documentación, con la ventaja de que no requiere infraestructura de backend.
- Prototipos y demos interactivas: la demo pública en GitHub Pages y Hugging Face Spaces muestra cómo incrustar TTS en una página estática; útil para validar interfaces de voz antes de invertir en un modelo mayor.
- Aplicaciones de escritorio o CLI en CPU: el modelo puede ejecutarse en un portátil sin GPU para generar avisos hablados, resúmenes o notificaciones locales.
- Generación de audio para pruebas y datos sintéticos: al ser audio sintético etiquetable como generado por IA, sirve para pruebas de pipelines de audio, subtitulado o detección de voz sintética.
- Localización de contenido en inglés y vietnamita: un modelo por idioma permite generar locuciones en ambos idiomas con voces masculinas y femeninas sin depender de APIs externas.
- Educación y experimentación: el tamaño reducido y el código de entrenamiento abierto en `tiny-voca-vi` facilitan reproducir el pipeline de texto a fonema a audio en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una evaluación cualitativa y una métrica concreta: para la voz femenina en inglés, WER de Whisper del 0 % en 10 frases; la voz masculina se comprobó por escucha. Para el vietnamita se remite a `vi.md`, sin cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU y navegador. En GPU, el consumo sería mínimo por el tamaño de 10-15 MB en FP16.
- GPU recomendadas: no se requieren; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, con holgura, aunque no es su escenario objetivo.
- Opciones de despliegue: ONNX Runtime (incluido WebAssembly para navegador), pesos PyTorch en `checkpoints/<lang>/` para inferencia en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, los modelos TTS neuronales habituales (por ejemplo, familias VITS o Piper) suelen manejar decenas de millones de parámetros y varios cientos de MB, mientras que Pocket Voices se sitúa en torno a 5 M de parámetros y 10-15 MB por archivo con ejecución en navegador; no se aportan cifras de calidad comparativas.

## Limitaciones y advertencias

- Solo hay modelos publicados para inglés (EE. UU.) y vietnamita (norte); coreano, japonés y chino están en entrenamiento y no disponibles.
- La evaluación publicada es escasa: una comprobación por escucha y un WER de Whisper sobre 10 frases para una de las voces en inglés.
- La entrada es fonémica, por lo que es obligatorio usar el frontend de normalización y grafema a fonema incluido; no se documenta manejo directo de texto crudo.
- Todo el audio generado es sintético y debe etiquetarse como generado por IA.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero la model card prohíbe expresamente usar las voces para suplantar a personas, fraude o desinformación.
- El entrenamiento usa voz generada por VoxCPM2 a partir de texto público, no grabaciones reales; pueden existir sesgos propios del modelo generador y de las fuentes de texto.
- No se documentan límites de longitud de texto por inferencia ni comportamiento ante textos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/datmt24/pocket-voices
- Código, scripts de entrenamiento y frontends: https://github.com/datmt/tiny-voca-vi
- Demo en navegador (GitHub Pages): https://datmt.github.io/tiny-voca-vi/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/datmt24/tiny-voca-vi
- Model card completo de vietnamita: `vi.md` en el repositorio de Hugging Face
- Contrato ONNX: `docs/ONNX_CONTRACT.md` en el repositorio de código
- Licencias de terceros: `THIRD_PARTY_LICENSES.md` y `onnx/en/THIRD_PARTY_LICENSES.md` en el repositorio de Hugging Face
