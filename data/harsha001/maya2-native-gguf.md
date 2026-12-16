# Harsha001/Maya2-Native-GGUF

## Resumen

Maya2 Native GGUF es la conversion a formato GGUF de maya-research/maya2-native, un modelo de sintesis de voz (text-to-speech) multilingue orientado a lenguas indicas y al ingles. Lo publica el usuario Harsha001 y esta pensado para ejecutarse sobre ROCmFPX, un fork de llama.cpp con runtime nativo en C++ (ggml), sin dependencias de Python ni PyTorch, lo que permite inferencia en CPU, Vulkan (AMD Strix Halo y otras GPU) y CUDA.

El modelo genera audio a 24 kHz a partir de texto en doce idiomas (asames, bengali, ingles, gujarati, hindi, kannada, malayalam, marati, oriya, punyabi, tamil y telugu) y ofrece 20 voces predefinidas. Su relevancia actual radica en que lleva un modelo TTS de arquitectura basada en codec neuronal (Mimi de Kyutai) a un runtime ligero y portable, con cuantizaciones de 4 a 8 bits y precision completa, y con verificaciones de fidelidad frente a la referencia en PyTorch.

El repositorio ocupa 13,6 GB e incluye varios backbones y dos proyecciones multimodales (mmproj) que contienen el decodificador de profundidad y el decodificador de audio Mimi. La licencia del modelo es Apache 2.0, aunque el decodificador de audio Mimi esta bajo CC-BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo Qwen3 de 28 capas + decodificador de profundidad (44 capas transformer en 11 grupos) + codec de audio Mimi (Kyutai) |
| Parametros totales | 1.812.042.752 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_0 (ROCmFP4-FAST con atencion y salida en 8 bits), Q4_K_M (archivos previos al 20 de noviembre) |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 (modelo); Mimi CC-BY 4.0; runtime ROCmFPX sobre llama.cpp MIT |
| Formato de pesos | GGUF (backbone y mmproj separados) |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas encadenadas. El backbone, basado en Qwen3 con 28 capas, lee el texto de entrada y predice el codigo 0 de cada trama de audio. El decodificador de profundidad, formado por 44 capas transformer pequenas organizadas en 11 grupos, predice los codigos 1 a 31 de cada trama. Finalmente, el codec Mimi de Kyutai convierte los 32 codigos por trama en audio a 24 kHz. El muestreo y la regla de parada siguen al motor de referencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Si se documenta el proceso de cuantizacion y su fidelidad frente a la referencia en PyTorch mediante teacher forcing sobre una frase de prueba en ingles de 54 tramas: F32/F32 alcanza una coseno de logits de backbone de 0,9999998 y 55/55 coincidencias en la eleccion top; BF16/BF16 obtiene 0,999997 y 55/55; Q8_0/Q8_0 obtiene 0,9997 y 54/55; y Q4_K_M/Q8_0 obtiene 0,986 y 50/55. En generacion libre, Whisper transcribe la salida de todas las cuantizaciones palabra por palabra en ingles.

## Capacidades

- Sintesis de voz multilingue en doce idiomas: asames, bengali, ingles, gujarati, hindi, kannada, malayalam, marati, oriya, punyabi, tamil y telugu.
- Seleccion de voz mediante prefijo en el prompt (`{Nombre}:`), con 20 voces disponibles: Ahana, Vaidehi, Malini, Charvi, Jahnavi, Anirban, Nakul, Vasant, Siddhant, Satvik, Abhay, Nivedita, Ishwari, Ritvik, Vrinda, Sreekar, Kayal, Shaunak, Akshat y Tanushree. La voz por defecto es Ahana.
- Generacion determinista reproducible mediante semilla (`-s <seed>`).
- Salida de audio a 24 kHz en formato WAV.
- Ejecucion nativa en C++ sobre ggml, sin Python ni PyTorch, en CPU, Vulkan y CUDA.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento extendido.

## Casos de uso

- Audiolibros y narracion en lenguas indicas: el modelo sintetiza texto en hindi, tamil, telugu, bengali y otras ocho lenguas con voces diferenciadas, lo que permite producir narraciones largas sin depender de servicios en la nube.
- Atencion al cliente por voz en India: con doce idiomas y veinte voces se pueden generar avisos y respuestas habladas para call centers o IVR en la lengua del usuario, ejecutando el modelo en local sobre hardware modesto.
- Accesibilidad y lectura de pantalla: integrado en un lector que convierta notificaciones o articulos en audio en tiempo real; el rendimiento de unas 3,2 veces tiempo real en una GB10 con CUDA lo hace viable para lectura interactiva.
- Generacion de contenido para video y redes: producir locuciones con voces concretas (por ejemplo Vaidehi o Anirban) y semilla fija para mantener consistencia entre tomas.
- Sistemas embebidos y equipos AMD Strix Halo: al ejecutarse sobre Vulkan con cuantizaciones de 4 a 8 bits, cabe en un mini-PC con GPU integrada sin GPU dedicada ni stack de Python.
- Prototipado de asistentes conversacionales multilingues: combinado con un LLM que genere el texto de respuesta, el TTS cierra el bucle de voz en entornos sin conectividad o con requisitos de privacidad.
- Evaluacion e investigacion en TTS indico: los archivos GGUF permiten reproducir la referencia en PyTorch con un runtime ligero y comparar fidelidad entre cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion y velocidad:

| Backbone / mmproj | Coseno logits backbone | Coseno logits profundidad | Coseno audio | Coincidencias top |
|---|---|---|---|---|
| F32 / F32 | 0,9999998 | 0,9999999 | 0,9999999 | 55 / 55 |
| BF16 / BF16 | 0,999997 | 0,99999 | 0,9999995 | 55 / 55 |
| Q8_0 / Q8_0 | 0,9997 | 0,9995 | 0,99999 | 54 / 55 |
| Q4_K_M / Q8_0 | 0,986 | 0,994 | 0,99999 | 50 / 55 |

En velocidad, sobre una NVIDIA GB10 con CUDA y Q4_K_M se alcanzan aproximadamente 40 tramas por segundo, unas 3,2 veces mas rapido que tiempo real (el modelo genera 12,5 tramas por segundo de audio). No hay cifras oficiales para Vulkan en Strix Halo; la model card indica que provienen de la comunidad.

## Requisitos de hardware

- VRAM estimada: entre 1,3 GB (Q4_0 con mmproj Q8_0) y unos 5,1 GB en BF16 (backbone de 3,6 GB mas mmproj de 1,5 GB). La combinacion recomendada Q8_0 mas mmproj Q8_0 ronda los 2,7 GB.
- GPU recomendadas: NVIDIA GB10 (medida oficial con CUDA), cualquier GPU AMD con soporte Vulkan (incluida la iGPU Strix Halo) y GPU NVIDIA con CUDA. No se publican cifras para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, gracias a las cuantizaciones de 4 y 8 bits; el archivo Q4_0 de 1,3 GB mas el mmproj Q8_0 de 0,8 GB caben en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: ROCmFPX (fork de llama.cpp con el binario `llama-tts`), compilado con `-DGGML_VULKAN=ON` para Vulkan o con CUDA. Los backbones ROCmFPX con escalas por tensor requieren ese fork; los archivos BF16 y Q8_0/Q4_K_M previos al 20 de noviembre pueden usarse con llama.cpp estandar.
- Latencia y throughput: unas 40 tramas por segundo en GB10 con CUDA y Q4_K_M (3,2 veces tiempo real). No hay datos de latencia para CPU ni para Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Maya2 Native GGUF | 1,81 mil millones | no disponible | 12 (indic + ingles) | Apache 2.0 (Mimi CC-BY 4.0) | GGUF |
| maya-research/maya2-native | 1,81 mil millones | no disponible | 12 (indic + ingles) | Apache 2.0 | PyTorch (referencia) |
| Kokoro TTS | no disponible | no disponible | varios | Apache 2.0 | ONNX / PyTorch |
| XTTS-v2 (Coqui) | no disponible | no disponible | 17 | Coqui Public Model License (no comercial) | PyTorch |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada. La ventaja diferencial de Maya2 Native GGUF frente a la referencia en PyTorch es la ejecucion sin Python ni PyTorch y el soporte de Vulkan/CUDA en un runtime C++; frente a alternativas como XTTS-v2, la licencia Apache 2.0 del modelo evita restricciones no comerciales, aunque el decodificador Mimi mantiene CC-BY 4.0.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de robustez; al ser un modelo entrenado para lenguas indicas, la cobertura y calidad pueden variar entre idiomas.
- Riesgo de alucinacion o artefactos en la sintesis: la propia model card senala que el habla es muestreada y que distintos archivos producen muestras distintas incluso con la misma semilla; en la prueba con Whisper sobre el archivo de 8 bits se oyo "With a quick brown fox" en lugar de "The quick brown fox" (2 de 37 palabras).
- La tabla de fidelidad por teacher forcing no se ha repetido para los archivos ROCmFPX del 20 de noviembre, por lo que su calidad solo esta verificada de forma cualitativa.
- Los backbones ROCmFPX (Q8_0, Q6_K, Q4_0) requieren el fork ROCmFPX y no funcionan en llama.cpp estandar.
- Licencia: el modelo es Apache 2.0, pero el decodificador de audio Mimi es CC-BY 4.0 y exige atribucion; el runtime ROCmFPX hereda la licencia MIT de llama.cpp.
- No hay datos publicados de longitud de contexto, composicion del dataset de entrenamiento ni evaluaciones formales de calidad (MOS, WER) por idioma.
- El repositorio incluye en la model card una promocion de otro modelo (DeepSeek-V4.1-Flash-1214) sin relacion tecnica con este; debe ignorarse como fuente de especificaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Maya2-Native-GGUF
- Modelo base: https://huggingface.co/maya-research/maya2-native
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Codec Mimi (Kyutai): https://huggingface.co/kyutai/mimi
