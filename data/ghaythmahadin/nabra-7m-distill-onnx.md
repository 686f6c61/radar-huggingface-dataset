# GhaythMahadin/Nabra-7M-Distill-ONNX

## Resumen

Nabra-7M-Distill (ONNX) es la exportación al formato ONNX del modelo de síntesis de voz oddadmix/Nabra-7M-Distill, un sistema text-to-speech para árabe estándar moderno (MSA) con 7,48 millones de parámetros. Lo publica GhaythMahadin y está pensado para ejecutarse íntegramente en el cliente mediante ONNX Runtime Web, con aceleración WebGPU o WASM, a través del paquete npm `nabra-tts`. La arquitectura combina un front-end fonético basado en espeak-ng (idioma `ar`) con limpieza específica de fonemas árabes, y un sintetizador de audio de la familia Kokoro/StyleTTS2 con cabecera ISTFTNet para generar la forma de onda.

El modelo resuelve el problema de la síntesis de voz árabe de baja latencia y sin dependencia de servidores: al pesar entre 16 y 30,5 MB en sus variantes fp16 y fp32, cabe en memoria de navegador y permite generar audio a 24 kHz mono en dispositivos de consumo. Es relevante para aplicaciones web que necesitan TTS on-device con privacidad de datos y sin costes de inferencia en la nube, un nicho donde la oferta para árabe es escasa.

La ficha se centra en la exportación ONNX, que replica el comportamiento del modelo PyTorch original con una diferencia media de log-espectrograma de 0,350 (idéntica al ruido de fondo de una segunda ejecución de PyTorch) en fp32 y 0,360 en fp16. No se trata de un modelo de lenguaje general, sino de un componente especializado de audio con una única voz (`af_msa`) incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural: front-end fonético (espeak-ng `ar` + `clean_phonemes`) y sintetizador estilo Kokoro/StyleTTS2 con cabecera ISTFTNet |
| Parametros totales | 7,48 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; límite de tokens de fonemas T ≤ 512 |
| Tipos de cuantizacion | fp32 (model.onnx) y fp16 (model_fp16.onnx); int8 dinámico probado y descartado |
| Idiomas soportados | árabe estándar moderno (MSA), código `ar` |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx) + voice pack binario float32 little-endian |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Tamano de ficheros | 30,5 MB (fp32), 16,0 MB (fp16), 0,5 MB (voice pack) |
| Entradas | `input_ids` int64 [1,T], `style` float32 [1,256], `speed` float32 [1] |
| Salidas | `waveform` float32 [N], `durations` int64 [T] |
| Runtime | ONNX Runtime Web (WebGPU / WASM) vía `nabra-tts` |

## Arquitectura y entrenamiento

La exportación reproduce el modelo original oddadmix/Nabra-7M-Distill, un TTS de 7,48 M de parámetros que sigue el diseño de Kokoro/StyleTTS2: un codificador de fonemas que recibe `input_ids` (con envoltura `0 … 0`), un vector de estilo de 256 dimensiones que condiciona la prosodia y un decodificador con cabecera ISTFTNet que produce la forma de onda a 24 kHz. El texto se convierte a fonemas mediante espeak-ng en idioma `ar` y se normaliza con `clean_phonemes` de `arabic_g2p.py`; los fonemas ʕ y ħ se mapean a los ids 7 y 8. El vector `style` se toma de la fila `len(phonemes) - 1` del voice pack `af_msa`, almacenado como matriz float32 de forma [510, 256].

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; la model card de esta exportación no los detalla. La innovación técnica destacable es la exportación a ONNX con validación frente a PyTorch: como la fuente ISTFTNet inyecta ruido aleatorio, las muestras no coinciden bit a bit, por lo que la comparación usa distancia media de log-espectrograma, con un suelo de ruido de 0,350 medido en una segunda ejecución de PyTorch. La cuantización int8 dinámica se probó y se descartó porque solo ahorraba un 27% y degradaba audiblemente la salida.

## Capacidades

- Síntesis de voz a partir de texto en árabe estándar moderno, con salida de audio mono a 24 kHz.
- Control de velocidad mediante el parámetro `speed` (1.0 = velocidad normal).
- Condicionamiento de estilo y prosodia a través del voice pack `af_msa` (vector de 256 dimensiones).
- Predicción de duraciones por token (`durations`), útil para alineamiento y control de temporización.
- Ejecución on-device en navegador con ONNX Runtime Web, tanto en WebGPU como en WASM.
- Inferencia en cliente sin envío de texto a servidores, lo que preserva la privacidad.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo puramente TTS.
- Multilingüe limitado: solo árabe (`ar`); no hay otras voces ni idiomas en esta exportación.

## Casos de uso

- Lectura por voz de contenido web en árabe: integrar `nabra-tts` en una aplicación web para leer artículos o noticias en MSA; el modelo cabe en el navegador (16 MB en fp16) y evita llamadas a API de TTS.
- Asistentes de accesibilidad: convertir texto de interfaces en audio para usuarios con discapacidad visual en árabe, ejecutándose localmente con WebGPU para baja latencia y sin coste por petición.
- Aplicaciones educativas de aprendizaje de árabe: generar pronunciaciones de frases y vocabulario con control de velocidad (`speed`) para adaptar el ritmo al nivel del estudiante.
- Sistemas de navegación o avisos por voz offline: usar el modelo en PWA o aplicaciones Electron con WASM para anunciar indicaciones en árabe sin conexión.
- Prototipado de doblaje y audiolibros: generar pistas de voz preliminares para vídeos o audiolibros en MSA antes de recurrir a un estudio profesional, gracias a la predicción de duraciones.
- Privacidad en aplicaciones sanitarias o financieras: sintetizar mensajes confidenciales en el cliente, de modo que el texto nunca abandone el dispositivo.
- Investigación en TTS árabe: servir como baseline ligero (7,48 M de parámetros) para comparar calidad y latencia frente a modelos mayores en experimentos de síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican a un modelo TTS). La única validación reportada es la fidelidad de la exportación ONNX frente a PyTorch:

| Metrica | Valor |
|---|---|
| Distancia media de log-espectrograma, PyTorch (suelo de ruido) | 0,350 |
| Distancia media de log-espectrograma, model.onnx (fp32) | 0,350 |
| Distancia media de log-espectrograma, model_fp16.onnx | 0,360 |
| Longitudes de salida (durations) | idénticas a PyTorch |
| Cuantización int8 dinámica | descartada (27% de ahorro, degradación audible) |

## Requisitos de hardware

- VRAM estimada: el modelo fp16 ocupa 16,0 MB y el fp32 30,5 MB; el voice pack añade 0,5 MB. Cabe holgadamente en cualquier GPU de consumo y en memoria de navegador.
- GPU recomendadas: cualquier GPU integrada o dedicada compatible con WebGPU; en servidor, A100, H100 o RTX 4090 son innecesarias por el tamaño, pero pueden usarse para servir muchas peticiones concurrentes.
- Cabe en consumer GPU: sí, en cualquier tarjeta con WebGPU (por ejemplo, RTX 3060, RTX 4090) e incluso en GPUs integradas mediante WASM.
- Opciones de despliegue: ONNX Runtime Web (WebGPU/WASM) vía `nabra-tts`; también ONNX Runtime nativo (Python, C++, Node) para servidor; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparativa numérica con alternativas como Piper, Kokoro o Coqui TTS en árabe. A continuación se comparan solo los atributos conocidos de esta exportación:

| Modelo | Parametros | Contexto/limite | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nabra-7M-Distill (ONNX) | 7,48 M | T ≤ 512 tokens de fonemas | árabe (MSA) | Apache 2.0 | ONNX |
| Alternativas de TTS árabe (Piper, Kokoro, Coqui) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta árabe estándar moderno; no hay voces dialectales ni otros idiomas en esta exportación.
- Una única voz (`af_msa`); no se documenta clonación de voz ni selección entre múltiples hablantes.
- Límite de T ≤ 512 tokens de fonemas por inferencia, lo que restringe la longitud de los textos a sintetizar en una sola llamada.
- La fuente ISTFTNet inyecta ruido aleatorio, por lo que las salidas no son deterministas y no coinciden bit a bit con PyTorch ni entre ejecuciones.
- Riesgo de artefactos o degradación en fonemas fuera del vocabulario o en texto no normalizado correctamente por `clean_phonemes`.
- La cuantización int8 dinámica degrada la calidad de forma audible, según la validación del autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los componentes subyacentes (espeak-ng y la arquitectura Kokoro/StyleTTS2) y citar la autoría.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario mínimos.
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling y no debe evaluarse con benchmarks de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/GhaythMahadin/Nabra-7M-Distill-ONNX
- Modelo base: https://huggingface.co/oddadmix/Nabra-7M-Distill
- Paquete npm: https://www.npmjs.com/package/nabra-tts
- Repositorio del proyecto: https://github.com/oddadmix/nabra-tts
- Script de exportación ONNX: https://github.com/oddadmix/nabra-tts/blob/main/export/export_onnx.py
