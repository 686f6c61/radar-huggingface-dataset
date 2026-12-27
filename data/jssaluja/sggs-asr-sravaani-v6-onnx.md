# jssaluja/sggs-asr-sravaani-v6-onnx

## Resumen

`sggs-asr-sravaani-v6-onnx` es una exportación a ONNX con cuantización dinámica a int8 del checkpoint final promediado de `jssaluja/sravaani-sggs-v5-augkirtan-avg-a75`, un ajuste fino orientado únicamente a CTC del modelo `ARTPARK-IISc/SraVaani-1.0`. El objetivo es el reconocimiento automático de voz en panyabí con salida en escritura gurmukhi, orientado específicamente al dominio del Guru Granth Sahib (SGGS, de ahí el prefijo del identificador y el vocabulario Gurbani de 512 piezas).

La relevancia de esta versión concreta está en el formato: un único grafo ONNX de 641.525.574 bytes (~0,6 GB) que integra el frontend de audio, el encoder y la cabeza CTC, ejecutable con `onnxruntime` en CPU sin dependencias de marcos de deep learning pesados. La cuantización dinámica se aplica sobre operadores MatMul, de modo que el modelo es apto para despliegue en servidores sin GPU o en dispositivos con recursos limitados.

El repositorio tiene 90 descargas y 0 likes en el momento de la consulta, con fecha de creación el 18 de diciembre de 2026 y última actualización el 27 de diciembre de 2026. El modelo base declarado es `jssaluja/sravaani-sggs-v5-augkirtan-avg-a75`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de SraVaani-1.0 con cabeza CTC (modelo acústico CTC puro, sin decodificador autorregresivo ni modelo de lenguaje) |
| Parametros totales | No disponible en la información proporcionada (el fichero int8 pesa 641.525.574 bytes; el número exacto de parámetros no se declara) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo acústico de ventana limitada; la frecuencia de salida del encoder es de 12,5 frames por segundo) |
| Tipos de cuantizacion | int8 dinámica (dynamic quantization) sobre operadores MatMul |
| Idiomas soportados | Panyabí (`pa`, `pan`), con salida en gurmukhi |
| Licencia | No disponible |
| Formato de pesos | ONNX (`sggs-asr-sravaani-v6.int8.onnx`) + tokenizador SentencePiece (`bpe.model`) + `config.json` |
| Frecuencia de entrada | 16.000 Hz, mono, float32 PCM |
| Vocabulario | 512 piezas SentencePiece (`bpe.model`, 246.542 bytes); 513 clases de salida; blank ID = 512 |
| Firma de entrada | `audio` (`float32`, `[1, samples]`), `audio_len` (`int64`, `[1]`) |
| Firma de salida | `log_probs` (puntajes CTC por frame), `out_len`; salidas opcionales `base_log_probs` y `first_log_probs` (46 símbolos + blank ID 46) |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

Se trata de un modelo acústico CTC-only: un encoder tipo SraVaani-1.0 que recibe PCM mono a 16 kHz y emite a 12,5 frames por segundo puntajes CTC sobre 513 clases (512 piezas SentencePiece más un token blank con ID 512). El frontend, el encoder y la cabeza CTC están todos dentro del grafo ONNX, por lo que la exportación es autocontenida y no requiere componentes externos de preprocesado salvo la lectura y remuestreo del audio. La cuantización int8 dinámica se aplicó sobre los operadores MatMul, lo que reduce el peso a los 641.525.574 bytes del artefacto publicado.

El modelo deriva de `jssaluja/sravaani-sggs-v5-augkirtan-avg-a75`, un ajuste fino de `ARTPARK-IISc/SraVaani-1.0` en el que se sustituyó el vocabulario por uno SentencePiece Gurbani de 512 piezas y se entrenó con cabeza CTC; el checkpoint exportado es el promedio (avg) final de ese entrenamiento, con sufijo de inferencia del autor que menciona aumentación de datos y ponderación de kirtan (el nombre del repo indica `augkirtan-avg-a75`). El número total de tokens de entrenamiento, la composición del dataset y si hubo etapas de RLHF o DPO no se detallan: al ser un modelo CTC acústico, no emplea optimización por preferencias, y tampoco incluye modelo de lenguaje. Como innovación destacable de esta exportación, el grafo incorpora dos cabezas auxiliares opcionales, `base_log_probs` (letras sin signos vocálicos, palabras separadas por espacios) y `first_log_probs` (primera letra de cada palabra), ambas de 46 símbolos más blank, cuyos inventarios figuran en `config.json`; pueden ignorarse solicitando únicamente `log_probs` y `out_len`.

## Capacidades

- Reconocimiento automático de voz en panyabí con transcripción directa en escritura gurmukhi.
- Decodificación CTC voraz (greedy): colapso de repeticiones y eliminación de blanks con ID 512, tal como muestra el código de ejemplo de la model card.
- Vocabulario especializado en el dominio Gurbani (512 piezas SentencePiece entrenadas sobre ese registro lingüístico).
- Dos cabezas auxiliares opcionales de reconocimiento grafémico grueso: letras base de cada palabra (`base_log_probs`) y primera letra de cada palabra (`first_log_probs`), útiles como señal de verificación o búsqueda aproximada.
- Ejecución en CPU mediante `onnxruntime` con el proveedor `CPUExecutionProvider`, sin GPU.
- No soporta tool calling, function calling, comportamiento de agente, razonamiento multi-paso ni turnos conversacionales: es un modelo acústico sin modelo de lenguaje.
- No calcula timestamps por palabra ni realiza forced alignment, según la propia model card.
- No incluye detección de actividad vocal (VAD) separada ni puntuación: la salida es texto acústico crudo.

## Casos de uso

- Transcripción de recitaciones y kirtan en gurmukhi: dado que el vocabulario SentencePiece se entrenó sobre Gurbani, el modelo es adecuado para convertir grabaciones de lectura del Guru Granth Sahib en texto editable que después se contrasta con la fuente canónica.
- Emparejamiento y verificación de texto litúrgico: las cabezas auxiliares `base_log_probs` y `first_log_probs` permiten comprobar si la transcripción producida corresponde a una línea concreta del corpus antes de mostrarla al usuario, lo que reduce el riesgo de publicar texto alucinado o mal transcrito.
- Búsqueda por audio sobre corpus de himnos: el texto acústico crudo se pasa por un corrector fonético o por una búsqueda difusa sobre el índice de Gurbani para localizar la línea recitada a partir de un fragmento de audio.
- Subtitulado o índice de archivos de audio de templo (gurdwara): procesamiento por lotes en CPU de horas de grabaciones de 16 kHz mono para generar transcripciones iniciales que un revisor humano corrige.
- Despliegue en servidores sin GPU o en dispositivos de borde: al ser un grafo ONNX int8 de ~0,6 GB ejecutable con `onnxruntime` en CPU, encaja en infraestructura modesta donde no es viable cargar un modelo de voz de gran tamaño.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible para panyabí/gurmukhi con pesos con hash SHA-256 publicado, útil para comparar estrategias de cuantización o de ajuste fino CTC.
- Evaluación de calidad de cuantización: el par de artefactos (modelo base en `safetensors` y esta exportación int8) permite medir la caída de exactitud introducida por la cuantización dinámica de MatMul en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto int8 ocupa 641.525.574 bytes (~0,6 GB) en disco; se necesita memoria adicional para el grafo ONNX cargado, el tokenizador y los búferes de activación, cuyo tamaño exacto no está documentado. Es previsible que quepa en un equipo con 2-4 GB de RAM libre, aunque la cifra concreta no está publicada.
- GPU recomendadas: no disponibles ni declaradas; el modelo está pensado para `CPUExecutionProvider` de `onnxruntime`.
- ¿Cabe en GPU de consumo? No hay datos publicados de ejecución en GPU; el grafo ONNX podría cargarse en GPUs de consumo si se dispone de un proveedor compatible con las operaciones del modelo, pero la model card solo documenta CPU.
- Opciones de despliegue: `onnxruntime` (Python, con `CPUExecutionProvider`); no se documentan exportaciones a `llama.cpp`, `Ollama`, `vLLM` ni `TGI`, que además no son aplicables a un modelo acústico CTC de este tipo.
- Latencia y throughput estimados: no disponibles. La model card no aporta mediciones de tiempo por segundo de audio ni de factor de tiempo real.
- Firma de entrada/salida a tener en cuenta en el servicio: `audio` (`float32`, `[1, samples]`, 16 kHz mono) y `audio_len` (`int64`, `[1]`); salidas `log_probs` y `out_len`, con `base_log_probs` y `first_log_probs` opcionales.
- Integridad de artefactos: ONNX SHA-256 `207457332a2cf5a24bb672a3fdb0165dcceb59e1ec29140369c3d50f43a2a2e1`; tokenizador SHA-256 `c141fadc8d60f5888a3a418c75c05e11637c24113736397a8bc66db67b07551d`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `jssaluja/sggs-asr-sravaani-v6-onnx` | Encoder SraVaani-1.0 + CTC, cuantizado int8 | No disponible | No disponible | No disponible | ONNX, 0,6 GB | Salida en gurmukhi, vocabulario Gurbani de 512 piezas, solo CPU documentado |
| `jssaluja/sravaani-sggs-v5-augkirtan-avg-a75` | Encoder SraVaani-1.0 + CTC (checkpoint de origen) | No disponible | No disponible | No disponible | Repositorio de pesos de origen | Es el modelo base exacto del que deriva esta exportación; pesos sin cuantizar |
| `ARTPARK-IISc/SraVaani-1.0` | Modelo de voz SraVaani | No disponible | No disponible | No disponible | Repositorio del modelo original | Modelo base de la cadena de ajuste fino; idioma panyabí |
| `ARTPARK-IISc/SraVaani-2.0` (si existe) | No disponible | No disponible | No disponible | No disponible | No disponible | No verificado en la información proporcionada; se menciona únicamente para señalar que otras versiones de la familia no han sido contrastadas |

No se dispone de datos de benchmarks ni de especificaciones de la familia SraVaani en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- La salida es texto acústico crudo: la propia model card advierte de que debe emparejarse con el texto real de Gurbani antes de mostrarlo a usuarios finales.
- No incorpora modelo de lenguaje ni corrección contextual, por lo que los errores ortográficos y las confusiones entre palabras homófonas del gurmukhi no se corrigen automáticamente.
- No calcula timestamps por palabra ni realiza forced alignment: si se necesitan marcas temporales, hay que usar un componente externo.
- Licencia no disponible: sin términos de uso publicados no puede asumirse que el uso comercial esté permitido; conviene contactar con el autor o con los titulares de los modelos de origen (`ARTPARK-IISc/SraVaani-1.0`) antes de cualquier explotación comercial.
- Dominio restringido: el vocabulario SentencePiece de 512 piezas está entrenado sobre Gurbani; el rendimiento fuera de ese registro lingüístico (panyabí conversacional, otros dialectos, otros scripts) no está documentado y previsiblemente será inferior.
- Un solo idioma: panyabí (`pa`, `pan`). No hay multilingüismo declarado.
- No hay datos publicados de exactitud (WER/CER) ni de evaluación, de modo que la calidad real de la versión int8 frente al checkpoint sin cuantizar es desconocida.
- La cuantización dinámica int8 sobre MatMul introduce un error numérico que no está cuantificado en documentación pública.
- Sesgos: no se documentan análisis de sesgo ni la composición del corpus de entrenamiento; el dominio litúrgico concreto puede inducir sesgo hacia ese registro.
- Riesgo de alucinación relevante en ASR: un modelo CTC sin LM puede producir secuencias plausibles pero incorrectas, especialmente en audio ruidoso o con canto (el nombre del modelo sugiere entrenamiento con kirtan).
- Volumen de adopción reducido (90 descargas, 0 likes) y publicación reciente (diciembre de 2026): el ecosistema de soporte y la validación comunitaria son escasos.
- Dependencia de las operaciones ONNX: si el grafo contiene operadores no soportados por el proveedor de ejecución elegido, el despliegue en GPU puede requerir ajustes no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v6-onnx
- Modelo base (checkpoint de origen): https://huggingface.co/jssaluja/sravaani-sggs-v5-augkirtan-avg-a75/tree/38cc3559415c50dcde8a2a65895cd227efeccd04
- Modelo base original de la familia: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Ficheros del repo: `sggs-asr-sravaani-v6.int8.onnx`, `bpe.model`, `config.json`
- Paquetes necesarios para la inferencia, según la model card: `huggingface_hub`, `onnxruntime`, `sentencepiece`, `soundfile`, `numpy`
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código ni demos.
