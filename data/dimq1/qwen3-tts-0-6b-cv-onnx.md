# DimQ1/Qwen3-TTS-0.6B-CV-ONNX

## Resumen
Qwen3-TTS-0.6B-CV-ONNX es una conversión a ONNX Runtime del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice de Qwen (equipo de Alibaba), junto con su códec de audio a 12 Hz. La publica el usuario DimQ1 en Hugging Face y está pensada para el motor de streaming en .NET DimQ1/qwen3-tts-onnx, compatible con CPU, CUDA y WebGPU sobre ONNX Runtime 1.32.

El modelo original tiene 0,6 mil millones de parámetros y resuelve la generación de voz personalizada («custom voice») en inglés, ruso y chino, con salida en streaming. Esta versión añade cuantizaciones específicas por backend: int8 con bloques para WebGPU y CUDA, y una mezcla int8/GPTQ 6-bit optimizada con AVX2 para CPU nativa.

Su relevancia actual radica en que ofrece despliegue de TTS neuronal sin depender de Python ni de frameworks de investigación: los pesos ONNX y las tablas de embeddings cuantizadas permiten ejecutar síntesis en tiempo real en GPUs de consumo, en navegador vía WebGPU o en CPU de escritorio, con un repositorio de 6,5 GB que incluye voces predefinidas, léxico de pronunciación y el decodificador de códec con variantes fusionadas.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz neuronal (talker + code predictor + códec de audio a 12 Hz); pesos en formato ONNX |
| Parámetros totales | 0,6 B (según el modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (MatMulNBits, bloque 16/32), GPTQ 6-bit bloque 16 con act-order (solo predictor de códec en CPU), fp16 en tablas de embeddings (escalas por bloque de 32) y variante fp32 para WebGPU |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con precisión int8/fp16 por carpeta), tablas de embeddings `.q8.bin`, tokenizador, `voices.json`, `lexicon.json`, `generation_config.json` |

## Arquitectura y entrenamiento
Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada. La conversión ONNX conserva la arquitectura del modelo original: un componente «talker» (generador de tokens de audio) más un «code predictor» que produce los libros de códigos del códec de voz de 12 Hz. El repositorio incluye además el decodificador del códec (`codec_pre`, `codec_post_stream` con estado, y variantes con Snake fusionado y Winograd), con una fila cero extra (código 2048) para el modo opcional `--codebooks`.

Las optimizaciones destacadas de la conversión son: (1) cuantización int8 en bloques para CPU con rotación Hadamard de bloque 32 en las entradas de las proyecciones y el predictor de códec en GPTQ 6-bit con act-order; (2) `MatMulNBits` int8 con cómputo fp16 en CUDA y captura de grafos CUDA para los módulos `talker_explicit.onnx` y `cp_frame_explicit.onnx`, que ejecutan la atención sin GroupQueryAttention; (3) `cp_frame_static.onnx` para captura de grafos en WebGPU; y (4) tablas de embeddings cuantizadas a int8 con bloque 32 y una escala fp16 por bloque de 32 valores, que reducen a la mitad el tamaño con un KL de 0,0002 respecto a fp16.

La configuración de muestreo del repositorio cambia a temperatura 0,7 / 0,7 (frente a 0,9 / 0,9 del original), y el motor nativo de CPU añade reparación de repeticiones cuando el modelo se queda atascado en un punto del texto.

## Capacidades
- Generación de voz (text-to-speech) en streaming, con salida de audio continua y latencia inicial reducida.
- Voces personalizables: el repositorio incluye `voices.json` con voces mixtas creadas a partir de altavoces integrados (`warm_female`, `deep_male`, `ryan_plus` y otros).
- Soporte multilingüe para inglés, ruso y chino.
- Control de pronunciación mediante `lexicon.json` (reemplazos por palabra completa antes de la tokenización; por ejemplo, `съешь` → `съЕшь`).
- Decodificación del códec de audio a 12 Hz con variantes de streaming y modo opcional de libros de códigos.
- Compatibilidad con los tres backends de ONNX Runtime: CPU nativa (AVX2), CUDA (grafos CUDA) y WebGPU.
- No se mencionan capacidades de tool calling, razonamiento, visión o audio de entrada.

## Casos de uso
- Síntesis de voz en aplicaciones .NET: el repositorio está diseñado para el motor de streaming DimQ1/qwen3-tts-onnx, de modo que un servicio de escritorio puede integrar TTS neuronal sin Python y con tiempos de primera muestra en el rango de 122–483 ms según backend.
- Generación de audio en el navegador: la carpeta `int8` con `MatMulNBits` y `cp_frame_static.onnx` permite ejecutar TTS vía WebGPU en clientes web, con RTF medido de 0,64 en GTX 1660 Ti.
- Asistentes de voz y respuesta interactiva: con streaming y latencias de primera muestra bajas (122–134 ms en CUDA), es adecuado para asistencia conversacional en inglés, ruso y chino.
- Atención al cliente con voz sintética personalizada: las voces mixtas de `voices.json` permiten asignar timbres consistentes a distintos flujos sin entrenar un modelo nuevo.
- Generación de locuciones corregidas en pronunciación: el léxico `lexicon.json` corrige palabras concretas como abreviaturas o extranjerismos antes de la tokenización, útil en herramientas de accesibilidad y lectores de pantalla.
- Procesamiento en GPU de consumo: los benchmarks del autor muestran inferencia en GTX 1660 Ti con RTF 0,28 en CUDA, lo que permite desplegar TTS en estaciones de trabajo modestas.
- Evaluación y migración de modelos: al incluir cuantizaciones por backend y configuraciones de sampling, sirve para comparar calidad (CER/WER) frente al modelo fp32 original antes de pasar a producción.

## Benchmarks y rendimiento
El autor publica dos evaluaciones: una con el sampling original (0,9 / 0,9) y una con 0,7 / 0,7 más reparación, ambas sobre textos retenidos.

Rendimiento por backend (sampling 0,9 / 0,9; Parakeet ASR, 6 frases EN/RU por 2 semillas; GTX 1660 Ti / i7-10750H; referencia fp32 con CER 1,35 % y WER 2,65 %):

| Config | Stream RTF | Primera muestra | CER | WER |
|---|---|---|---|---|
| CUDA int8-fp16 | 0,28 | 122–134 ms | 0,48 % | 0,76 % |
| WebGPU int8 | 0,64 | 297 ms | 0,00 % | 0,00 % |
| CPU q6 | 1,21 | 483 ms | 0,63 % | 1,52 % |

Efecto del muestreo y reparación (pesos fp32; 1728 frases por columna, 6 voces, 3 semillas):

| Métrica | fp32, 0,9 / 0,9 | fp32, 0,7 / 0,7 + reparación |
|---|---|---|
| WER, frases en ruso | 3,48 % | 2,69 % |
| WER, frases en inglés | 1,00 % | 0,91 % |
| WER, respuestas cortas en ruso | 10,05 % | 7,67 % |
| WER, respuestas cortas en inglés | 15,60 % | 7,37 % |
| Frases perdidas (Parakeet / Qwen3-ASR 1.7B) | 65 / 42 | 29 / 13 |

## Requisitos de hardware
- Tamaño del repositorio: 6,5 GB, incluyendo tres carpetas de precisión, voces y decodificador de códec.
- Memoria: no se indica VRAM exacta; dado el tamaño de 0,6 B y las cuantizaciones int8, el despliegue cabe en GPUs de consumo como la GTX 1660 Ti (medida por el autor) y previsiblemente en GPUs con ≥4–6 GB, aunque el valor no está publicado.
- Aceleración: CPU con AVX2 (carpeta `q6`), CUDA (carpeta `int8-fp16`, grafos CUDA) y WebGPU (carpeta `int8`).
- Despliegue: ONNX Runtime 1.32 con el motor DimQ1/qwen3-tts-onnx; descarga con `hf download DimQ1/Qwen3-TTS-0.6B-CV-ONNX --local-dir models`.
- Latencia y rendimiento: RTF de 0,28 en CUDA, 0,64 en WebGPU y 1,21 en CPU; primera muestra entre 122 ms y 483 ms según backend (datos del autor en GTX 1660 Ti / i7-10750H).
- No se publica información sobre vLLM, llama.cpp, Ollama o TGI (no son aplicables al formato ONNX de un modelo TTS).

## Comparativa con modelos similares
| Modelo | Parámetros | Idiomas | Formatos | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| DimQ1/Qwen3-TTS-0.6B-CV-ONNX (este) | 0,6 B | en, ru, zh | ONNX int8/fp16/fp32, tablas q8.bin | Apache 2.0 | RTF 0,28–1,21 según backend; WER 0,76–1,52 % en la prueba publicada | Hugging Face, 0 descargas; motor .NET en GitHub |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6 B | en, ru, zh | no disponible en la información | Apache 2.0 | Referencia fp32: CER 1,35 %, WER 2,65 % | Modelo original en Hugging Face |
| Qwen/Qwen3-TTS-Tokenizer-12Hz | No disponible | N/A (códec) | no disponible | no disponible | N/A | Hugging Face |

No se han publicado comparativas con otros modelos TTS (por ejemplo, modelos de 0,5–1 B de otros proveedores) en la información disponible.

## Limitaciones y advertencias
- Solo se declaran tres idiomas (en, ru, zh); no se garantiza calidad en castellano ni en otros idiomas.
- El modelo original está entrenado para «custom voice»; el catálogo de voces es limitado y depende de `voices.json` y de los altavoces integrados.
- Riesgo de repeticiones y frases perdidas: el propio autor documenta 29–65 frases perdidas por cada 1728 según el ASR pero solo con reparación en el motor nativo de CPU; sin reparación, las cifras empeoran y en CUDA/WebGPU no se aplica esa reparación.
- El rendimiento se midió en hardware concreto (GTX 1660 Ti, i7-10750H) y con el sampling antiguo; los números no son extrapolables sin verificar.
- Las cuantizaciones int8/GPTQ introducen degradación medida (CER/WER entre 0,00 % y 1,52 % en la prueba del autor), no siendo equivalente al fp32 de referencia.
- Aunque la licencia es Apache 2.0, los pesos derivan del modelo de Qwen y se remite a la model card original para condiciones de uso e intención declarada.
- Repositorio recién creado (0 descargas, 0 likes): no hay evidencia comunitaria de estabilidad ni soporte mantenido.
- No hay datos de sesgos demográficos ni de alucinaciones en TTS en la información proporcionada; por tratarse de un modelo de voz, las principales incidencias conocidas son artefactos prosódicos, errores de pronunciación y pérdida de frases.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DimQ1/Qwen3-TTS-0.6B-CV-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Tokenizador de códec base: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Motor de streaming .NET: https://github.com/DimQ1/qwen3-tts-onnx
- Sección «Fewer lost phrases» del motor: https://github.com/DimQ1/qwen3-tts-onnx#fewer-lost-phrases
