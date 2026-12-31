# mlpupil/chotu-v03-bilingual-ckpt

## Resumen

Chotu-TTS v0.3 Bilingual es un checkpoint de síntesis de voz (text-to-speech) para inglés y mandarín, desarrollado por el usuario de Hugging Face `mlpupil` como variante bilingüe del proyecto upstream Chotu-TTS v0.3 de KingNish24. Resuelve un problema muy concreto: disponer de un TTS bilingüe con cambio de código (code-switching) entre inglés y chino que se ejecute íntegramente en el navegador o en dispositivos de borde, sin backend GPU ni PyTorch.

El modelo se distribuye exclusivamente en formato ONNX con grafo de streaming, con un tamaño de artefacto de 1,25 MB en cuantización int8 y 992 KB en la variante mínima int8, y vectores de voz de 896 bytes por hablante (10 voces en total). Mantiene compatibilidad estricta con el upstream: `vocab.json` de 179 símbolos sin diferencias y grafo ONNX de streaming sin cambios.

Su relevancia ahora radica en la combinación de latencia ultrabaja (1,9–2,8 ms de tiempo hasta el primer audio y 220–236× tiempo real sobre CPU Apple M5 Pro, con salida a 24 kHz) y despliegue 100 % cliente mediante `onnxruntime-web` con WASM SIMD, lo que habilita TTS local en WebGPU/WASM y en móvil sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz con grafo ONNX de streaming stateful (buffers `enc_kv`, `dec_kv`, `stem_buf`, `conv_buf`, `phase_state`, `ola_tail`); arquitectura interna detallada no disponible |
| Parametros totales | No disponible (el repo ocupa 0,1 GB; el artefacto int8 pesa 1,25 MB y el fp32 3,69 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica como contexto de texto; el streaming procesa ventanas de `commit=8` con `lookahead=8` fonemas |
| Tipos de cuantizacion | int8 (1,25 MB), int8_min (0,992 MB), fp32 (3,69 MB) |
| Idiomas soportados | Inglés (americano y británico) y mandarín, con code-switching ZH + EN |
| Licencia | other |
| Formato de pesos | ONNX (streaming, con estado) + vectores de voz `.bin` en `float32[224]`; `vocab.json` de 179 símbolos |

## Arquitectura y entrenamiento

El checkpoint se presenta como una variante bilingüe estrictamente compatible con Chotu-TTS v0.3. El grafo ONNX de streaming conserva la interfaz de entrada y salida del upstream: por cada fragmento recibe `phoneme_chunk` (`int64[1, W]`, con BOS y EOS `0`), `voice_vec` (`float32[1, 224]`) y `commit_len` (`int64[1]`), junto con una serie de buffers de estado inicializados a cero (`enc_kv`, `dec_kv`, `enc_pos`, `dec_pos`, `stem_buf`, `conv_buf`, `phase_state`, `ola_tail`, `noise_pos`) que se arrastran entre pasos a partir de las salidas `new_*`. La salida es `audio` en `float32[1, N]` a 24 000 Hz, pensada para alimentar directamente un `AudioWorklet` mediante un ring buffer.

En cuanto al entrenamiento, el autor indica que se realizó en Rust puro con la librería `tensa` (`tensa-chotu-tts`), con soporte de Metal 4.1 y CUDA. La variante `v13_s2_clean` congela el vocoder del upstream Chotu-TTS v0.3 (el autor lo describe como libre de "buzz" y sin degradación del inglés) y lo combina con un entrenamiento profundo de la etapa 2 del predictor bilingüe y una calibración nativa del `dur_head` para pausas y cadencia. El detalle del corpus de entrenamiento queda truncado en la información disponible; se menciona únicamente un corpus público de entrenamiento sin especificar nombre, número de tokens ni composición. No se informa de uso de RLHF, DPO ni de datos sintéticos.

## Capacidades

- Síntesis de voz en inglés (americano y británico) y en mandarín, con soporte de cambio de código ZH + EN dentro de una misma frase.
- Streaming por fragmentos con `commit=8` y `lookahead=8` fonemas, con estado persistente entre pasos.
- Diez voces predefinidas: dos de mandarín (`zf_wenjing`, femenina; `zm_zheyuan`, masculina), seis de inglés americano (`af_heart`, `af_bella`, `af_nicole`, `am_adam`, `am_fenrir`, `am_michael`) y dos de inglés británico (`bf_emma`, `bm_lewis`).
- Control de pausas y cadencia mediante el `dur_head` nativo.
- Inferencia sin PyTorch: ONNX Runtime en Python o `onnxruntime-web` con WASM SIMD en navegador.
- Ejecución 100 % en cliente: no requiere backend GPU; el autor cita un bucle de reproducción con `AudioWorklet` y ~5 ms hasta el primer audio.
- Conversión de grafemas a fonemas (G2P) bilingüe incluida en `bilingual_frontend.py`; para navegador, el autor propone `pinyin-pro` para mandarín y un léxico CMUdict/espeak-ng WASM para inglés.
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de texto en navegador sin servidor: el modelo int8_min de 992 KB y los vectores de voz de 896 bytes permiten incrustar un lector de artículos o documentación en una web estática, ejecutando el grafo con `onnxruntime-web` sobre WASM SIMD y reproduciendo el audio en un `AudioWorklet`.
- Asistentes de voz locales en aplicaciones móviles o de escritorio: la latencia de 1,9–2,8 ms hasta el primer audio y el streaming por bloques de 8 fonemas permiten respuestas habladas casi inmediatas en interfaces conversacionales sin conexión a un servidor TTS.
- Anuncios y avisos de navegación para mercados bilingües chino-inglés: el soporte de code-switching ZH + EN permite emitir instrucciones como nombres propios o marcas en inglés dentro de frases en mandarín sin cambiar de voz.
- Accesibilidad y lectura de pantalla: con diez voces y cadencia calibrada por `dur_head`, es adecuado para leer documentos largos por fragmentos, manteniendo el estado de decodificación entre bloques para no cortar la prosodia.
- Prototipado y evaluación de frontends G2P: el paquete incluye `bilingual_frontend.py` y un `vocab.json` de 179 símbolos cerrado, lo que permite validar tablas de conversión pinyin-IPA y léxicos ingleses de forma determinista sin entrenar nada.
- Generación de audio en pipelines de CI o entornos sin GPU: al ser un único ONNX de ~1 MB que corre en CPU, se puede invocar en tests automatizados, generación de avisos de compilación o demos de integración continua sin aprovisionar aceleradores.
- Clips de demostración bilingües y datos sintéticos controlados: el repo incluye muestras WAV de 10 clips (`v13_s2_int8_samples/` y `v13_s2_int8_min_samples/`) útiles para comparar calidad entre cuantizaciones antes de elegir variante.
- Empaquetado en aplicaciones de borde con presupuesto de disco y memoria ajustado: el artefacto fp32 de referencia son 3,69 MB y el int8 1,25 MB, cifras compatibles con plugins de navegador, extensiones y binarios embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por el autor son métricas de latencia y velocidad en su propia máquina (CPU Apple M5 Pro): 1,9–2,8 ms de tiempo hasta el primer audio y 220–236× tiempo real con salida a 24 kHz. No hay cifras de MOS, simil矯ud de hablante, WER ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: al ser un modelo ONNX con artefactos de 0,992 MB a 3,69 MB, no requiere VRAM dedicada; la inferencia se describe sobre CPU.
- GPU recomendadas: no se especifica ninguna. El autor reporta la medición sobre CPU Apple M5 Pro; el entrenamiento usó Metal 4.1 y CUDA, no la inferencia.
- Compatibilidad con GPU de consumo: irrelevante por tamaño; cabe en cualquier CPU actual y en navegador mediante WASM SIMD.
- Opciones de despliegue: ONNX Runtime en Python (`infer_onnx.py`), `onnxruntime-web` con WASM SIMD en Chrome, Safari y Firefox, y ejecución sin PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,9–2,8 ms TTFA y 220–236× tiempo real a 24 kHz sobre Apple M5 Pro; en navegador, el autor cita ~5 ms hasta el primer audio con `AudioWorklet`. No se publican cifras para otras CPUs ni para GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto / streaming | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chotu-TTS v0.3 Bilingual (este) | No disponible (repo 0,1 GB; ONNX 0,992–3,69 MB) | Streaming stateful, 24 kHz, ventanas 8+8 fonemas | other | ONNX + `.bin` | 10 voces, ZH + EN con code-switching |
| Chotu-TTS v0.3 upstream | No disponible en la información proporcionada | Streaming ONNX, 24 kHz | No disponible | ONNX | Base de este checkpoint; `vocab.json` idéntico |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se ha encontrado información comparativa |

## Limitaciones y advertencias

- Licencia "other": las condiciones concretas no se detallan en la información disponible, por lo que no se puede confirmar el uso comercial sin consultar los términos del repositorio y del proyecto upstream.
- Sesgos y cobertura de idiomas: el autor documenta únicamente inglés (americano y británico) y mandarín. No hay información sobre otros acentos, variedades del chino (cantonés, por ejemplo) ni sobre sesgos de género o de hablante.
- Voces limitadas: solo 10 voces predefinidas; el control de estilo se restringe a la cadencia del `dur_head`, sin indicaciones de emoción o estilo.
- El entrenamiento y los datos: la sección de procedencia del corpus aparece truncada en la información disponible; no se puede verificar la composición, el tamaño ni las licencias del dataset de entrenamiento.
- Calidad y "buzz": la afirmación de vocoder congelado "sin buzz" procede del autor y no está respaldada por métricas objetivas publicadas.
- Despliegue en navegador: requiere implementar el G2P bilingüe en cliente (`pinyin-pro` más tabla pinyin-IPA, y léxico CMUdict/espeak-ng WASM), lo que introduce trabajo adicional y posibles divergencias de pronunciación frente a `bilingual_frontend.py`.
- Madurez y adopción: el repositorio es reciente (creado el 27 de diciembre de 2026) y registra 0 descargas en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- La inferencia de este tipo no genera texto ni razonamiento; no debe evaluarse con benchmarks de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlpupil/chotu-v03-bilingual-ckpt
- Demo en navegador (Space): https://huggingface.co/spaces/mlpupil/chotu-tts-bilingual
- Repositorio upstream Chotu-TTS: https://github.com/KingNish24/chotu-tts
- Librería de entrenamiento `tensa`: https://github.com/tyrchen/tensa
