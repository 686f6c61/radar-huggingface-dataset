# fbmacagba/bytestts-fr-css10

## Resumen

BytesTTS voice fr-css10 es una voz de síntesis de voz (text-to-speech) en francés, de un solo hablante, basada en la arquitectura VITS y distribuida como modelo ONNX. No es un modelo entrenado desde cero: se trata de una conversión de los pesos de Coqui TTS `tts_models/fr/css10/vits`, un modelo originalmente contribuido por Neongecko.com Inc. y entrenado sobre el corpus CSS10 French. La conversión la firma el usuario fbmacagba como parte del proyecto BytesTTS, que proporciona el runtime y el manifiesto de carga.

El modelo resuelve un problema muy concreto: ofrecer una voz francesa ligera (unos 70,9 MB en `model.onnx`) que pueda ejecutarse en local sin depender de espeak-ng ni de un frontend fonemizador externo, ya que opera directamente sobre caracteres. Esto lo hace atractivo para integrar TTS en aplicaciones de escritorio, dispositivos con recursos limitados o pipelines que necesitan una dependencia mínima.

Es relevante ahora porque el ecosistema Coqui TTS quedó en una situación de mantenimiento incierta y muchas voces clásicas siguen siendo útiles; esta conversión a ONNX con verificación SHA-256 y comprobación de fidelidad frente al original (relación señal-error de al menos 50 dB) facilita su uso en entornos modernos de inferencia. La licencia BSD-3-Clause y los datos de entrenamiento en dominio público (CSS10, CC0) simplifican su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible (el artefacto ONNX ocupa 70.926.577 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx` sin variantes cuantizadas) |
| Idiomas soportados | frances (fr) |
| Licencia | BSD-3-Clause (modelo); datos CSS10 en CC0-1.0 |
| Formato de pesos | ONNX (`model.onnx`) con `config.json`, `speakers.json` y `voice.json` |
| Frecuencia de muestreo | 22.050 Hz, mono, 16 bits |
| Hablantes | 1 (`gilles`, por defecto) |
| Entrada de texto | basada en caracteres (sin fonemas, no requiere espeak-ng) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado conjuntamente, segun el paper arXiv:2106.06103. En esta ficha el modelo no se ha reentrenado: los pesos proceden del checkpoint de Coqui TTS `tts_models--fr--css10--vits` (release `v0.8.0_models`, SHA-256 `e946732aaef60b3e6462064b5f0e0286bc48ffa324474d0bde578ba60e566219`) y se han convertido a ONNX.

El proceso de conversión se realizó en un sandbox aislado sin red, tras un escaneo de pickle y con `torch.load(weights_only=True)`. Cada peso se validó contra el port en PyTorch de VITS de BytesTTS y después se exportó a ONNX desde safetensors. La fidelidad se comprobó en dos etapas: el port coincide con la salida de Coqui TTS con duraciones idénticas y una relación señal-error de al menos 60 dB, y el modelo ONNX coincide con el port con duraciones idénticas y al menos 50 dB. Los datos de entrenamiento originales son CSS10 French, de Kyubyong Park y Thomas Mulc (2019), con audio de LibriVox leído por Gilles G. Le Blanc en dominio público.

## Capacidades

- Síntesis de voz en francés a partir de texto, con una única voz masculina (`gilles`).
- Lectura basada en caracteres: no necesita espeak-ng ni un fonemizador externo.
- Salida de audio WAV mono a 22.050 Hz, 16 bits.
- Carga mediante el runtime BytesTTS (`BytesTTS.load("fr-css10")` o `BytesTTS.load_path(directory)`), con verificación SHA-256 de cada fichero contra `voice.json`.
- Uso por línea de comandos (`bytestts say "..." --voice fr-css10 -o out.wav`) y por API de Python.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es exclusivamente un modelo TTS.
- No tiene capacidades multimodales de entrada (no procesa visión ni audio), solo texto a audio.
- Limitación funcional relevante: no lee dígitos, ya que su alfabeto no los incluye y se omiten; los números deben escribirse con palabras.
- Las comillas tipográficas (’) se interpretan como `'`.

## Casos de uso

- Lectura por voz de artículos y textos en francés en aplicaciones de escritorio o lectores de pantalla: el modelo es ligero (unos 71 MB) y no requiere dependencias de fonemización, lo que simplifica su empaquetado en aplicaciones locales.
- Asistentes de voz en dispositivos con recursos limitados: al ejecutarse como ONNX y no necesitar espeak-ng, encaja en entornos embebidos o de borde donde el espacio y las dependencias son críticos.
- Generación de audiolibros o contenido narrado a partir de texto plano en francés: la voz única y consistente de `gilles` es adecuada para narraciones largas, siempre que los números se escriban con palabras.
- Pruebas de accesibilidad y prototipado de interfaces de voz: permite validar flujos de TTS en francés sin depender de servicios en la nube, con licencia BSD-3-Clause compatible con uso comercial.
- Pipelines de generación de audio por lotes: la API de Python y la CLI permiten integrar la síntesis en scripts de producción, con verificación de integridad de ficheros mediante SHA-256.
- Educación y aprendizaje de francés: la voz puede emplearse para generar material de escucha a partir de textos, con la advertencia de que no debe usarse para suplantar o engañar.
- Sustitución de Coqui TTS en proyectos heredados: al ser una conversión fiel del checkpoint original (fidelidad verificada), permite migrar a un runtime ONNX sin cambiar la voz resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la conversión: relación señal-error de al menos 60 dB entre el port de BytesTTS y Coqui TTS, y de al menos 50 dB entre el modelo ONNX y el port, con duraciones idénticas en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del artefacto (unos 71 MB) el modelo es muy ligero y cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime debería ser suficiente, incluidas RTX 4090, RTX 3060 o incluso GPUs integradas.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: runtime BytesTTS (Python y CLI) sobre ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Hablantes | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|---|
| BytesTTS fr-css10 (este) | VITS | fr | 1 | ONNX | BSD-3-Clause | Caracteres, sin espeak-ng |
| Coqui TTS `tts_models/fr/css10/vits` | VITS | fr | 1 | PyTorch (checkpoint) | BSD-3-Clause | Fonemas (requiere frontend) |
| neongeckocom/tts-vits-css10-fr | VITS | fr | 1 | PyTorch | BSD-3-Clause | Fonemas (requiere frontend) |

Las tres opciones comparten origen y pesos; la diferencia principal es el formato y el runtime. No se dispone de datos de benchmarks para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- No lee dígitos: el alfabeto del modelo no los incluye y se omiten, por lo que los números deben escribirse con palabras (por ejemplo, "deux euros cinquante" en lugar de "2,50 €").
- Las comillas tipográficas (’) se leen como `'`.
- Voz única y de un solo hablante (`gilles`); no permite cambio de hablante ni clonación.
- Solo francés; no soporta otros idiomas.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero la síntesis puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento (CSS10, audiolibros de LibriVox).
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un único lector de audiolibros, el estilo y la prosodia están limitados a ese registro.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución; debe conservarse el aviso de copyright de Neongecko.com Inc. y la atribución a CSS10 y LibriVox indicada en la model card.
- Advertencia ética explícita del autor: la voz solo habla como el hablante con el que fue entrenada; no debe usarse para engañar a personas.
- BytesTTS no está afiliado ni respaldado por Neongecko.com Inc., Coqui ni los autores de CSS10.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbmacagba/bytestts-fr-css10
- Repositorio BytesTTS: https://github.com/jared0565/bytesTTS
- Paper VITS: https://arxiv.org/abs/2106.06103
- Repositorio de Neongecko con la voz original: https://huggingface.co/neongeckocom/tts-vits-css10-fr
- Dataset CSS10 French: https://www.kaggle.com/datasets/bryanpark/french-single-speaker-speech-dataset
- Paper CSS10: Park, Kyubyong and Mulc, Thomas, "CSS10: A Collection of Single Speaker Speech Datasets for 10 Languages", Interspeech, 2019.
