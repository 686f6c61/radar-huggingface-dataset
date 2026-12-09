# craigfubara/kirike-listen-web

## Resumen

Kirike-Listen v0.2 es un modelo de reconocimiento automático del habla (ASR) desarrollado por IjawConnect para las lenguas ijaw orientales, en concreto okrika, kalabari e ibani. Se distribuye empaquetado para ejecutarse íntegramente dentro del navegador mediante transformers.js y ONNX Runtime Web, de modo que el modelo se descarga una sola vez y las grabaciones se transcriben en el propio dispositivo del usuario sin enviarse a ningún servidor. Es la opción gratuita y offline de la página Listen del sitio de IjawConnect.

Técnicamente es un wav2vec 2.0 de 300 millones de parámetros con cabecera CTC, derivado del codificador Omnilingual ASR de Meta (`ylacombe/omniASR_W2V_300M_SSL`) y ajustado sobre el subconjunto kalabari del Omnilingual ASR Corpus. La edición pública se exporta a ONNX (opset 17) con pesos cuantizados a 8 bits por canal, lo que reduce el artefacto a unos 340 MB y duplica la velocidad de inferencia respecto al modelo completo sin pérdida de precisión en el conjunto de evaluación del autor.

Su relevancia es doble: por un lado, cubre lenguas de bajos recursos con muy poca representación en ASR comercial; por otro, demuestra un patrón de despliegue en el navegador con privacidad por diseño. Conviene subrayar que se trata de una versión temprana con límites explícitos: se entrenó con unas 11 horas de habla kalabari y no con okrika, y su tasa de error de caracteres ronda 0,46 en kalabari retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con cabecera CTC (transformer convolucional + atención, fine-tuning supervisado) |
| Parametros totales | 300 M (modelo base); artefacto ONNX cuantizado de aproximadamente 340 MB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio a 16 kHz mono, clips de evaluación cortados a 30 s |
| Tipos de cuantizacion | 8 bits por canal sobre pesos matriciales (ONNX); no se documentan otras variantes |
| Idiomas soportados | ijn (kalabari), okr (okrika); ibani mencionado como objetivo pero sin datos de entrenamiento declarados |
| Licencia | Apache 2.0 (versión 0.2); versiones posteriores y otros modelos de IjawConnect son propietarios |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), opset 17; configuración y vocabulario en JSON |

## Arquitectura y entrenamiento

El modelo parte del codificador wav2vec 2.0 de 300 M de Omnilingual ASR de Meta, preentrenado de forma autosupervisada, al que se añade una cabeza CTC y se ajusta de forma supervisada. La entrada es audio mono a 16 kHz normalizado a media cero y varianza unitaria en el tensor `input_values` con forma `[1, samples]`; la salida son logits `[1, frames, 33]` que se decodifican de forma voraz: mejor letra por frame, fusión de repeticiones y eliminación de los ids 29 a 32 (`[UNK]`, `[PAD]` como blank CTC, `<s>` y `</s>`), convirtiendo `|` en espacio.

El ajuste se realizó sobre la porción kalabari (`ijn_Latn`) del Omnilingual ASR Corpus de Meta (CC BY 4.0), con las transcripciones reescritas a la ortografía okrika (punto inferior en lugar de línea inferior y tonos eliminados). Se entrenaron 12 épocas en una única GPU T4. La edición pública se exportó a ONNX y se cuantizó a 8 bits por canal; según el autor, sobre 60 clips kalabari retenidos la tasa de error de caracteres es idéntica a la del modelo completo (0,686 frente a 0,686 con clips cortados a 30 s) y la inferencia es aproximadamente el doble de rápida. No se documentan fases de RLHF ni DPO, ni innovaciones como decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en kalabari y, por extensión ortográfica, salida en convención okrika con punto inferior (ị ẹ ọ ụ ḅ ḍ).
- Decodificación CTC voraz integrada en el propio artefacto ONNX, sin necesidad de servidor.
- Ejecución en navegador mediante transformers.js y onnxruntime-web 1.31.1 (motor WASM SIMD multihilo con JSEP incluido en el repositorio).
- Funcionamiento offline tras la primera descarga del modelo.
- Procesamiento local de las grabaciones: el audio no se sube a ningún servidor.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio más allá de la transcripción.
- No genera puntuación ni marcas de tono; no realiza diarización ni traducción.

## Casos de uso

- Transcripción privada en el navegador: un hablante de kalabari graba desde su móvil en la página Listen de IjawConnect y obtiene una transcripción aproximada sin que el audio salga del dispositivo, gracias al artefacto ONNX de 340 MB y a la ejecución WASM.
- Documentación lingüística de campo: investigadores que recogen muestras de kalabari pueden obtener borradores automáticos para revisión posterior por hablantes nativos, asumiendo un CER cercano a 0,46 que exige corrección manual.
- Preservación de lenguas de bajos recursos: el modelo sirve como base para ampliar cobertura a okrika e ibani, ya que su licencia Apache 2.0 permite reutilizar y ajustar los pesos públicamente.
- Aplicaciones educativas offline: herramientas de aprendizaje de ortografía okrika que convierten audio en texto con punto inferior, útiles en entornos con conectividad limitada.
- Integración en webs y PWA: al estar empaquetado para transformers.js, puede incorporarse en una aplicación web progresiva que cachee el modelo y funcione sin red.
- Prototipado de ASR para lenguas ijaw: desarrolladores que necesiten una línea base CTC en ONNX pueden usarlo como referencia y comparar con el modelo base de 300 M sin cuantizar.
- Evaluación comparativa de cuantización: útil para medir el impacto de la cuantización a 8 bits por canal en tareas ASR de bajos recursos, dado que el autor reporta paridad de CER frente al modelo completo.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| CER (modelo cuantizado) | 0,686 | 60 clips kalabari retenidos, cortados a 30 s |
| CER (modelo completo) | 0,686 | mismos 60 clips |
| CER (estimacion global del autor) | aproximadamente 0,46 | habla kalabari retenida, sin detallar conjunto |
| WER (estimacion global del autor) | aproximadamente 0,82 | habla kalabari retenida, sin detallar conjunto |
| Velocidad relativa | aproximadamente 2x | cuantizado frente a modelo completo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros sistemas ASR para lenguas ijaw.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el despliegue principal, que corre en CPU mediante WASM; el artefacto ONNX ocupa aproximadamente 340 MB y requiere memoria del orden de varios cientos de MB en el navegador.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una única T4. Para inferencia en servidor con el modelo sin cuantizar sería razonable una GPU con al menos 4-8 GB, aunque el autor no lo documenta.
- Cabe en GPU de consumo: sí, en el sentido de que el modelo cuantizado está pensado para ejecutarse en el dispositivo del usuario; no se detallan requisitos de VRAM para variantes GPU.
- Opciones de despliegue: transformers.js con onnxruntime-web (incluido en `runtime/ort-wasm-simd-threaded.jsep.wasm`); el formato ONNX es compatible con otros runtimes ONNX, aunque no se documentan recetas para vLLM, llama.cpp, Ollama o TGI (no aplicables a un ASR CTC de este tipo).
- Latencia y throughput: no disponibles; solo se indica que la versión cuantizada es aproximadamente el doble de rápida que la completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirike-Listen v0.2 | 300 M | audio 16 kHz, clips de evaluación a 30 s | CER 0,46-0,686 en kalabari | Apache 2.0 (v0.2) | Hugging Face, ONNX para navegador |
| ylacombe/omniASR_W2V_300M_SSL (base) | 300 M | audio 16 kHz | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Versiones posteriores de Kirike-Listen e IjawConnect | no disponible | no disponible | no disponible | Propietaria (Dedwen Holdings Ltd) | Solo en servidores de IjawConnect |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Entrenado con unas 11 horas de habla kalabari; no se ha entrenado con okrika, pese a que la salida se presenta en ortografía okrika.
- Precisión limitada: aproximadamente una letra de cada dos errónea en kalabari retenido (CER ≈ 0,46, WER ≈ 0,82); la salida debe revisarla un hablante.
- No genera tonos ni puntuación; las palabras cortas suelen fusionarse o dividirse incorrectamente.
- Riesgo de alucinación y de transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o con hablantes no representados.
- Sesgos derivados del corpus de entrenamiento (Omnilingual ASR Corpus) y de la reescritura ortográfica manual; no se documentan evaluaciones de sesgo.
- Licencia: la versión 0.2 es Apache 2.0, pero las versiones posteriores y el resto de modelos de IjawConnect son propietarios y solo se ejecutan en sus servidores; para uso comercial de esas versiones hay que contactar con IjawConnect.
- La copia maestra la mantiene IjawConnect de forma privada; esta edición pública es la versión para navegador.
- No apta para producción como transcriptor verificado sin revisión humana; su uso previsto es asistivo y de bajo riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/craigfubara/kirike-listen-web
- Modelo base: https://huggingface.co/ylacombe/omniASR_W2V_300M_SSL
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Página Listen de IjawConnect: https://ijawconnect.com/language/listen
- Sitio de IjawConnect: https://ijawconnect.com
- Motor onnxruntime-web 1.31.1 (MIT), incluido en `runtime/` del repositorio del modelo
