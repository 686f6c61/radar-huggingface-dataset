# Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX

## Resumen

Audio8-TTS-Realistic-0.6b-ROCmFPX es una distribucion en formato GGUF del modelo de sintesis de voz Edge0/Audio8-TTS-Realistic-0.6b, publicada por el usuario Harsha001 para el fork ROCmFPX de llama.cpp. El modelo original es un sistema TTS multilingue de aproximadamente 0,5 mil millones de parametros (497.473.504 en safetensors) que convierte texto en audio a 44,1 kHz mediante un esquema de tokens de audio en dos etapas. Esta version empaqueta los pesos en cuantizaciones de 8, 6 y 4 bits junto con un fichero mmproj que contiene el predictor de codigos y el decodificador de audio.

La relevancia de esta publicacion es de infraestructura: permite ejecutar un modelo TTS sin Python ni PyTorch, usando un runtime nativo en C++ sobre ggml, con soporte para CPU, Vulkan (incluida la APU AMD Strix Halo) y CUDA. Esto reduce la barrera de despliegue en entornos sin stack de aprendizaje profundo y abre la puerta a inferencia local en hardware de consumo.

No obstante, el autor ha anunciado que los ficheros de pesos se eliminaran en las proximas semanas (aviso del 13 de diciembre de 2026), dejando el repositorio unicamente como documentacion. Quien necesite los pesos debe descargarlos antes de esa fecha. El modelo esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (24 capas) para el modelo de texto, mas predictor de codigos (4 capas) y decodificador de audio arktts, ambos en el fichero mmproj |
| Parametros totales | 497.473.504 (modelo de texto, safetensors); el predictor y el decodificador se distribuyen aparte en mmproj BF16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (0,52 GB), Q6_K ROCmFPX (0,45 GB, recomendada), Q4_0 ROCmFP4 STRIX (0,35 GB, para Strix Halo); mmproj en BF16 (0,58 GB) |
| Idiomas soportados | zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX); el modelo base en safetensors |

## Arquitectura y entrenamiento

El sistema se compone de tres modulos. El modelo de texto, con arquitectura tipo Qwen2 de 24 capas y empaquetado como GGUF de llama.cpp estandar, lee el texto de entrada y selecciona el token de voz principal de cada trama de audio, a una tasa de 21,5 tramas por segundo. Un predictor de codigos de 4 capas, incluido en el mmproj, completa los otros 9 codigos de cada trama. Finalmente, un decodificador de audio basado en el codec arktts, tambien en el mmproj, transforma los 10 codigos por trama en audio PCM a 44,1 kHz.

La decodificacion sigue los ajustes de muestreo de la referencia: top-k 50, top-p 0,9, temperatura 0,7 y una regla RAS contra repeticiones. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica de esta distribucion es el formato ROCmFPX, que incorpora escalas por tensor y kernels especificos para AMD, y la verificacion por teacher forcing frente a la referencia en PyTorch: el fichero Q6_K ROCmFPX alcanza un coseno de logits de texto de 0,99949 y coincide en 105 de 114 selecciones semanticas principales.

## Capacidades

- Sintesis de voz a partir de texto en 24 idiomas, incluidos chino, ingles, japones, coreano, aleman, frances, espanol, italiano, ruso, arabe, finlandes, hindi, indonesio, malayo, neerlandes, noruego, polaco, portugues, sueco, tailandes, turco, vietnamita y cantonés.
- Generacion de audio a 44,1 kHz con una duracion maxima de aproximadamente 47 segundos por llamada (1024 tramas).
- Reproducibilidad determinista mediante semilla: la misma semilla produce el mismo audio.
- Deteccion automatica del idioma a partir del texto de entrada; no existe un parametro de cambio de idioma.
- Ejecucion nativa en C++ sobre ggml, sin dependencias de Python ni PyTorch.
- Compatibilidad con CPU, Vulkan (AMD Strix Halo y otras GPU) y CUDA.
- No soporta clonacion de voz en este runtime: el modelo habla con su propia voz.
- No dispone de tool calling, capacidades de agente ni vision.

## Casos de uso

- Narracion de articulos y documentacion tecnica: el modelo puede convertir texto largo en audio por fragmentos de hasta 47 segundos, encadenando llamadas sucesivas con la misma semilla para mantener consistencia de voz en ingles y otros idiomas europeos.
- Accesibilidad para lectores de pantalla en aplicaciones de escritorio: al ejecutarse sobre CPU o Vulkan sin Python, puede integrarse en clientes nativos que necesiten sintesis local sin enviar texto a servicios en la nube.
- Generacion de audiolibros en varios idiomas: la cobertura de 24 idiomas permite producir versiones localizadas de un mismo texto cambiando unicamente el idioma de la entrada.
- Pruebas automatizadas de interfaces de voz: la reproducibilidad por semilla facilita la generacion de fixtures de audio estables para tests de regresion en pipelines de CI.
- Prototipado en hardware AMD Strix Halo: la cuantizacion Q4_0 ROCmFP4 STRIX esta pensada especificamente para estas APU, lo que permite desplegar TTS en equipos compactos sin GPU dedicada.
- Locucion para videos y podcasts de bajo volumen: la generacion local evita costes por caracter y permite iterar sobre el texto sin depender de APIs externas.
- Educacion de idiomas: la sintesis multilingue con una sola voz permite generar ejemplos de pronunciacion en idiomas como finlandes, polaco o tailandes, aunque la calidad por idioma no esta verificada mas alla del ingles.

## Benchmarks y rendimiento

El autor publica una comparacion por teacher forcing frente a la referencia en PyTorch (frase de prueba en ingles, 113 tramas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

| Modelo de texto (mmproj BF16) | Coseno de logits de texto | Selecciones semanticas | Selecciones del predictor de codigos |
|---|---|---|---|
| F32 (mmproj F32) | 0,9999993 | 114 / 114 | 1010 / 1017 |
| BF16 | 0,999997 | 114 / 114 | 1008 / 1017 |
| Q8_0 | 0,99987 | 113 / 114 | 963 / 1017 |
| Q6_K ROCmFPX | 0,99949 | 105 / 114 | 930 / 1017 |
| Q4_0 ROCmFP4 STRIX | 0,9952 | 93 / 114 | 720 / 1017 |

El decodificador de audio alcanza un coseno de 0,9999998 frente a PyTorch. Whisper transcribe palabra por palabra la salida libre de todos los ficheros del repositorio en ingles (dos frases, varias semillas). El resto de idiomas no se ha probado. No se han publicado cifras de latencia ni throughput en GPU; el autor solo midio velocidad en una CPU con carga.

## Requisitos de hardware

- VRAM estimada: inferior a 1,2 GB en total, sumando el modelo de texto (0,35-0,52 GB) y el mmproj BF16 (0,58 GB). Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte Vulkan o CUDA; el autor menciona explicitamente AMD Strix Halo para la variante Q4_0 ROCmFP4 STRIX. En el ecosistema NVIDIA, una RTX 3060 o superior es mas que suficiente.
- CPU: viable en exclusiva, ya que el runtime es nativo en C++ sobre ggml; el autor solo ha medido velocidad en CPU con carga, sin cifras publicadas.
- Opciones de despliegue: ROCmFPX (fork de llama.cpp) con el binario `llama-tts`; requiere el commit `8a705e2f7` o posterior. No se menciona soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El autor solicita cifras de la comunidad para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Audio8-TTS-Realistic-0.6b ROCmFPX (esta ficha) | ~0,5 B (texto) + predictor y decodificador | No disponible | 24 | Apache 2.0 | GGUF / llama.cpp-ROCmFPX |
| Edge0/Audio8-TTS-Realistic-0.6b (original) | ~0,5 B | No disponible | 24 | Apache 2.0 | safetensors / PyTorch |
| Kokoro TTS | ~0,08 B | No disponible | Limitado (principalmente ingles y algunos mas) | Apache 2.0 | ONNX / PyTorch |
| XTTS-v2 (Coqui) | ~0,47 B | No disponible | 17 | Coqui Public Model License (no comercial) | PyTorch |

La comparativa con Kokoro y XTTS-v2 se ofrece como referencia de categoria; no se dispone de datos de benchmarks cruzados en la informacion proporcionada. La ventaja principal de esta distribucion frente a XTTS-v2 es la licencia Apache 2.0, que permite uso comercial, y la ejecucion sin Python.

## Limitaciones y advertencias

- Los ficheros de pesos se eliminaran en una o dos semanas segun el aviso del 13 de diciembre de 2026; el repositorio quedara solo como documentacion.
- La clonacion de voz no esta soportada en este runtime; el modelo usa una voz fija.
- La duracion maxima por llamada es de aproximadamente 47 segundos de audio; textos mas largos requieren fragmentacion manual.
- La verificacion de calidad se limita al ingles; el resto de los 24 idiomas no se ha probado y puede presentar artefactos o pronunciacion incorrecta.
- La cuantizacion Q4_0 ROCmFP4 STRIX degrada notablemente la fidelidad (93/114 selecciones semanticas frente a 114/114 en F32), por lo que no es recomendable para produccion si la calidad es prioritaria.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir ruidos, repeticiones o palabras inexistentes, mitigado parcialmente por la regla RAS.
- Requiere un fork especifico de llama.cpp (ROCmFPX) y un commit minimo; no es compatible con llama.cpp upstream ni con Ollama sin adaptacion.
- No se han publicado datos sobre sesgos de voz, acento o genero; la unica voz disponible puede no ser adecuada para todos los contextos.
- El autor no ha medido latencia ni throughput en GPU, por lo que el rendimiento en produccion es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
