# fbmacagba/bytestts-es-css10

## Resumen

BytesTTS es-css10 es una voz de síntesis de voz (text-to-speech) para castellano, monoaltavoz, construida sobre la arquitectura VITS y distribuida como modelo ONNX. No es un modelo entrenado desde cero: se trata de una conversión de los pesos de Coqui TTS `tts_models/es/css10/vits`, un modelo que Coqui atribuye a Neongecko.com Inc. y que fue entrenado sobre el corpus CSS10 Spanish. La conversión a ONNX la firma el usuario fbmacagba dentro del proyecto BytesTTS, sin reentrenamiento alguno.

El modelo resuelve un problema muy concreto: ofrecer una voz en castellano ligera (unos 71 MB de pesos), ejecutable en local sin dependencias de fonemización externa, ya que lee caracteres directamente y no requiere espeak-ng. Está pensado para integrarse en aplicaciones que necesitan generar audio hablado en español con baja huella de recursos, no para síntesis de alta fidelidad ni para clonación de voz.

Su relevancia actual es la de un componente práctico y de licencia permisiva (BSD-3-Clause) dentro del ecosistema de TTS open source: permite disponer de una voz española funcional en entornos con recursos limitados, aunque con limitaciones de entrada muy marcadas (no lee dígitos) y con un único hablante. La longitud de contexto, el número de parámetros y los datos de entrenamiento detallados no se especifican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX en precisión original) |
| Idiomas soportados | español (es) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`model.onnx`), acompañado de `config.json`, `speakers.json` y `voice.json` |
| Frecuencia de muestreo | 22.050 Hz, mono, 16 bits |
| Tamano del repositorio | 0,1 GB (modelo de 70.926.577 bytes) |
| Numero de hablantes | 1 (`tux`, predeterminado) |
| Entrada | caracteres (no fonemas) |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo end-to-end que combina un codificador de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado de forma conjunta, tal como describe el artículo arXiv:2106.06103. En este caso no hay innovación arquitectónica propia: el modelo es el checkpoint original de Coqui TTS para `es/css10/vits`, convertido a ONNX.

El entrenamiento original se realizó sobre el corpus CSS10 Spanish de Kyubyong Park y Thomas Mulc (Interspeech 2019), formado por audiolibros de LibriVox en dominio público leídos por el locutor Tux, con dedicación CC0. No se dispone de datos sobre número de tokens, composición exacta del dataset ni sobre si hubo ajuste por RLHF o DPO (en un modelo TTS estos mecanismos no aplican del modo habitual). La conversión se realizó abriendo el checkpoint en un entorno aislado sin red, tras un escaneo de pickle y con `torch.load(weights_only=True)`; cada peso se verificó contra el port en PyTorch de VITS de BytesTTS y se exportó a ONNX desde safetensors. El port coincide con la salida de Coqui TTS con duraciones idénticas y una relación señal-error de al menos 60 dB, y el modelo ONNX coincide con el port con al menos 50 dB.

## Capacidades

- Síntesis de voz en castellano a partir de texto escrito, con un único hablante (`tux`).
- Lectura a nivel de carácter, sin necesidad de espeak-ng ni de un fonemizador externo.
- Salida de audio WAV mono a 22.050 Hz, 16 bits.
- Control de velocidad de habla (los ejemplos se generan a velocidad 1.0).
- Carga mediante la librería BytesTTS (`BytesTTS.load`) o directamente desde un directorio local (`BytesTTS.load_path`), con verificación SHA-256 de cada archivo contra `voice.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo TTS, no un modelo de lenguaje.
- No soporta visión ni audio de entrada.
- No soporta otros idiomas distintos del español.
- No lee dígitos: su alfabeto no los incluye y los omite; los números deben escribirse con palabras.

## Casos de uso

- Lectura de textos largos en aplicaciones de accesibilidad: el modelo convierte artículos o documentos en audio en castellano para usuarios con discapacidad visual, con la ventaja de ejecutarse en local y no requerir servicios en la nube.
- Asistentes de voz embebidos en dispositivos con recursos limitados: al ocupar unos 71 MB y no necesitar espeak-ng, encaja en Raspberry Pi o sistemas empotrados que deban responder oralmente en español.
- Generación de avisos y locuciones pregrabadas en aplicaciones móviles: permite sintetizar mensajes dinámicos (siempre que los números se escriban con palabras) sin depender de una API externa.
- Prototipado rápido de interfaces conversacionales: útil para validar flujos de voz en español antes de invertir en un modelo TTS de mayor calidad o en un servicio comercial.
- Audiolibros y contenido educativo de dominio público: la licencia BSD-3-Clause y el origen CC0 de los datos facilitan la redistribución del audio generado en proyectos abiertos.
- Pruebas automatizadas de pipelines de audio: sirve como generador determinista de voz para tests de integración de sistemas de reconocimiento de voz o de procesamiento de audio.
- Sistemas de navegación o domótica que emiten instrucciones breves en castellano: la baja latencia esperada de un modelo VITS pequeño y la ejecución local lo hacen adecuado para respuestas habladas en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de fidelidad de la conversión: coincidencia con Coqui TTS con duraciones idénticas y relación señal-error de al menos 60 dB para el port en PyTorch, y de al menos 50 dB para el modelo ONNX respecto al port.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (unos 71 MB en ONNX), la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas GTX 1050, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU consumer y también en CPU: el tamaño y la ausencia de dependencias externas permiten inferencia en CPU en dispositivos de gama baja.
- Opciones de despliegue: ONNX Runtime a través de la librería BytesTTS (`bytestts say` o la API de Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Hablantes | Licencia | Formato | Contexto/entrada |
|---|---|---|---|---|---|---|
| BytesTTS es-css10 (este modelo) | VITS | Español | 1 | BSD-3-Clause | ONNX | Caracteres, sin dígitos |
| Coqui TTS `tts_models/es/css10/vits` | VITS | Español | 1 | BSD-3-Clause | PyTorch | Fonemas/caracteres según configuración |
| neongeckocom/tts-vits-css10-es | VITS | Español | 1 | BSD-3-Clause | PyTorch | No disponible |
| Piper (voces es_ES) | VITS | Español | 1 | MIT (mayoritariamente) | ONNX | Fonemas |

La comparación se limita a modelos de la misma familia (VITS en español); no se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No lee dígitos: cualquier número debe escribirse con palabras; de lo contrario se omite en el audio.
- Las comillas tipográficas (’) se leen como apóstrofo simple (').
- Un solo hablante (`tux`), sin posibilidad de cambio de voz ni de clonación.
- Solo español; no soporta otros idiomas.
- Es una conversión de pesos, no un reentrenamiento: hereda las limitaciones y sesgos del modelo original de Coqui/Neongecko y de los audiolibros de LibriVox usados como datos.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o entonación poco natural en textos complejos, siglas o palabras fuera del dominio de entrenamiento; no se documentan evaluaciones al respecto.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright de Neongecko.com Inc. y la atribución indicada en la model card; además, se debe mantener la atribución a CSS10 Spanish (CC0) y a LibriVox.
- El autor advierte explícitamente que la voz solo habla como el locutor con el que fue entrenada y que no debe usarse para engañar a personas.
- BytesTTS no está afiliado ni respaldado por Neongecko.com Inc., Coqui ni los autores de CSS10.
- Para producción, conviene verificar la integridad de los archivos contra `voice.json` antes de cargar el modelo, tal como hace la librería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbmacagba/bytestts-es-css10
- Repositorio de BytesTTS: https://github.com/jared0565/bytesTTS
- Paper de VITS: https://arxiv.org/abs/2106.06103
- Modelo original de Neongecko: https://huggingface.co/neongeckocom/tts-vits-css10-es
- Dataset CSS10 Spanish: https://www.kaggle.com/datasets/bryanpark/spanish-single-speaker-speech-dataset
- Coqui TTS: https://github.com/coqui-ai/TTS
- LibriVox: https://librivox.org
