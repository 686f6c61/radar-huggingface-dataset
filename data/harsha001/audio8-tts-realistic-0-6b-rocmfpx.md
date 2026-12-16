# Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX

## Resumen

Audio8-TTS-Realistic-0.6b-ROCmFPX es una conversión a GGUF del modelo de síntesis de voz Edge0/Audio8-TTS-Realistic-0.6b, publicada por el usuario Harsha001 para el fork ROCmFPX de llama.cpp. Se trata de un sistema text-to-speech multilingüe de aproximadamente 497 millones de parámetros que genera audio a 44,1 kHz a partir de texto en 25 idiomas, incluyendo castellano, inglés, chino, japonés, coreano y árabe, entre otros.

La conversión está pensada para ejecutarse sin Python ni PyTorch: el runtime es C++ nativo basado en ggml, con soporte para CPU, Vulkan (orientado a AMD Strix Halo y otras GPU) y CUDA. El repositorio distribuye tres cuantizaciones del modelo de texto (Q8_0, Q6_K y Q4_0 ROCmFP4) más un fichero mmproj en BF16 que contiene el predictor de códigos y el decodificador de audio, requisito imprescindible para cualquier inferencia.

Su relevancia actual radica en que permite desplegar TTS de calidad razonable en hardware modesto, incluidos equipos con GPU integrada AMD, con un consumo de VRAM inferior a 1 GB en las cuantizaciones más agresivas. Como contrapartida, el autor ha anunciado que los ficheros del repositorio se eliminarán en las próximas semanas, por lo que el modelo debe descargarse antes de esa fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto tipo Qwen2 (24 capas) + predictor de codigos (4 capas) + decodificador de audio arktts |
| Parametros totales | 497.473.504 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_0 (ROCmFP4 para Strix Halo); mmproj en BF16 |
| Idiomas soportados | zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX) |

## Arquitectura y entrenamiento

El modelo se compone de tres módulos encadenados. El primero es un modelo de texto de arquitectura similar a Qwen2 con 24 capas, empaquetado como un GGUF estándar de llama.cpp, que lee el texto de entrada y selecciona el token de habla principal de cada trama de audio a una tasa de 21,5 tramas por segundo. El segundo es un predictor de códigos de 4 capas pequeñas, incluido en el fichero mmproj, que completa los otros 9 códigos de cada trama. El tercero es un decodificador de audio del códec arktts, también en el mmproj, que convierte los 10 códigos por trama en audio PCM a 44,1 kHz.

Los ajustes de muestreo (top-k 50, top-p 0,9, temperatura 0,7 y la regla RAS contra repeticiones) siguen la implementación de referencia en PyTorch. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor de la conversión publica una comparación de fidelidad frente a la referencia en PyTorch mediante teacher forcing sobre una frase en inglés de 113 tramas: el fichero F32 alcanza un coseno de logits de texto de 0,9999993 y 114/114 aciertos semánticos, mientras que Q6_K_ROCMFPX baja a 0,99949 y 105/114, y Q4_0 a 0,9952 y 93/114. El decodificador de audio coincide con PyTorch con un coseno de 0,9999998.

## Capacidades

- Síntesis de voz multilingüe en 25 idiomas, incluido castellano, con salida a 44,1 kHz.
- Generación de hasta aproximadamente 47 segundos de audio por llamada (1024 tramas).
- Reproducibilidad determinista mediante semilla (`-s <seed>`).
- Ejecución nativa en C++ sobre ggml, sin dependencias de Python ni PyTorch.
- Soporte de CPU, Vulkan (AMD Strix Halo y otras GPU) y CUDA.
- No soporta clonación de voz a partir de grabaciones de referencia en este runtime; el modelo habla con su propia voz.
- No dispone de conmutador de idioma: el idioma viene determinado por el texto de entrada.

## Casos de uso

- Locución de artículos y boletines: el modelo puede convertir textos largos en audio dividiéndolos en fragmentos de hasta 47 segundos, adecuado para generar versiones en audio de contenidos escritos en cualquiera de los 25 idiomas soportados.
- Asistentes de voz en local: al ejecutarse sobre CPU o GPU integrada AMD con menos de 1 GB de VRAM, permite integrar TTS en aplicaciones de escritorio o dispositivos sin conexión a servicios en la nube.
- Accesibilidad: generación de lecturas en voz alta de documentos para usuarios con discapacidad visual, con la ventaja de que el procesamiento ocurre íntegramente en el equipo del usuario.
- Prototipado de interfaces conversacionales: útil para probar flujos de voz en aplicaciones antes de contratar un servicio TTS comercial, gracias a la licencia Apache 2.0 y a la ausencia de dependencias pesadas.
- Generación de audiolibros y pódcast sintéticos: la salida a 44,1 kHz y el control por semilla permiten producir narraciones reproducibles y consistentes entre ejecuciones.
- Integración en pipelines de CI/CD para pruebas de audio: el runtime en C++ y la reproducibilidad por semilla facilitan pruebas automatizadas de regresión en la generación de voz.
- Educación y aprendizaje de idiomas: permite generar ejemplos de pronunciación en los 25 idiomas disponibles para materiales didácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente publica una comparación de fidelidad frente a la referencia en PyTorch mediante teacher forcing:

| Fichero de texto (mmproj BF16) | Coseno de logits de texto | Aciertos semánticos | Aciertos del predictor de códigos |
|---|---|---|---|
| F32 (mmproj F32) | 0,9999993 | 114 / 114 | 1010 / 1017 |
| BF16 | 0,999997 | 114 / 114 | 1008 / 1017 |
| Q8_0 | 0,99987 | 113 / 114 | 963 / 1017 |
| Q6_K_ROCMFPX | 0,99949 | 105 / 114 | 930 / 1017 |
| Q4_0_ROCMFP4_STRIX | 0,9952 | 93 / 114 | 720 / 1017 |

El autor indica que Whisper transcribe palabra por palabra la salida libre de todos los ficheros del repositorio en inglés (dos frases, varias semillas); otros idiomas no se probaron. La velocidad solo se midió en una CPU ocupada, sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada: entre 0,35 GB (Q4_0) y 0,52 GB (Q8_0) para el modelo de texto, más 0,58 GB del mmproj en BF16; en total, aproximadamente 0,93 GB en la configuración más ligera y 1,1 GB en la más pesada.
- GPU recomendadas: el autor orienta la conversión a AMD Strix Halo (GPU integrada) mediante Vulkan; también funciona en CUDA y en CPU.
- Cabe en cualquier GPU de consumo moderna, así como en equipos sin GPU dedicada mediante ejecución en CPU.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (commit `8a705e2f7` o posterior), con el binario `llama-tts`; requiere compilación con `-DGGML_VULKAN=ON` para Vulkan.
- Latencia y throughput: no disponibles; el autor solo indica que la velocidad se midió en una CPU ocupada y solicita cifras de la comunidad para GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros modelos TTS de tamaño similar (por ejemplo, variantes de Kokoro, Piper o XTTS). Los únicos datos objetivos disponibles son los del propio repositorio: 497 millones de parámetros, 25 idiomas, licencia Apache 2.0 y formato GGUF para llama.cpp. Cualquier comparación de calidad o latencia con alternativas requeriría mediciones propias, que no constan en la información disponible.

## Limitaciones y advertencias

- Los ficheros del repositorio se eliminarán en una o dos semanas según el aviso del 13 de diciembre de 2026; el README permanecerá como documentación.
- No soporta clonación de voz: el modelo habla siempre con su propia voz.
- No hay conmutador de idioma; el idioma se deduce del texto de entrada.
- La cuantización Q4_0 reduce notablemente la fidelidad (93/114 aciertos semánticos frente a 114/114 en F32), por lo que no es recomendable para producción si la calidad es prioritaria.
- Los ficheros ROCmFPX requieren el fork ROCmFPX de llama.cpp en el commit `8a705e2f7` o posterior; no funcionan con llama.cpp estándar.
- Solo se ha verificado la inteligibilidad de la salida en inglés; el resto de idiomas no se ha probado.
- No se han publicado mediciones de latencia o throughput en GPU.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o artefactos de audio no evaluado sistemáticamente; no hay datos sobre sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base Edge0/Audio8-TTS-Realistic-0.6b, que según el autor es asimismo Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
