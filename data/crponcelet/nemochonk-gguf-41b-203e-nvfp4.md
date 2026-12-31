# crponcelet/NemoChonk-GGUF-41B-203E-NVFP4

## Resumen
NemoChonk-GGUF-41B-203E-NVFP4 es una versión cuantizada en GGUF para llama.cpp de NemoChonk-41B-203E-NVFP4, un modelo de mezcla de expertos (MoE) multimodal obtenido mediante poda de expertos a partir de Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview). Lo publica el usuario crponcelet como trabajo independiente, no afiliado ni respaldado por Mistral ni por NVIDIA. El modelo conserva 203 de los 512 expertos del original y mantiene los pesos NVFP4 de los expertos copiados bit a bit desde la versión vLLM, lo que permite ejecutarlo en llama.cpp sin forks ni parches.

Su relevancia radica en que comprime un modelo de ~95B parámetros totales y 7B activos hasta un archivo de 26,6 GB que cabe en una GPU de 32 GB, con ventana de contexto de 256k tokens y soporte de visión y tool calling. Es una release experimental: el autor advierte de que el recuerdo factual es débil y los benchmarks no se repitieron sobre el GGUF. Está pensado para entusiastas de IA local, desarrolladores e investigadores interesados en probar, estudiar o mejorar técnicas de poda de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con cabeza MTP; derivado de Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) mediante poda de expertos |
| Parametros totales | 40.732.185.899 (~40,7B, según metadatos del Hub); el modelo original tiene ~95B |
| Parametros activos | No disponible en la información proporcionada (el origen se denomina A7B, ~7B activos) |
| Longitud de contexto | 256k tokens (262.144) verificados con contexto relleno |
| Tipos de cuantizacion | GGUF con expertos NVFP4 (copiados de la versión vLLM), capas lineales en Q8_0, mmproj en Q8_0 y BF16; archivo principal de 26,6 GB |
| Idiomas soportados | Inglés (en) y francés (fr) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF para llama.cpp (archivo principal + mmproj de visión + draft MTP opcional) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos multimodal de la familia Mistral 5 Nano, creada por Mistral y preentrenada conjuntamente con NVIDIA en el marco de la Nemotron Coalition, según la model card original. El autor aplicó una poda que reduce los expertos de 512 a 203, manteniendo la cabeza MTP (que tiene su propio número de expertos, 128). El formato NVFP4 de los expertos fue creado por NVIDIA, y en la destilación se usaron datos Nemotron. La conversión a GGUF se realizó con el convertidor propio de llama.cpp más un pequeño parche (incluido en `conversion/`) que lee expertos NVFP4 y cabezas MTP con conteo de expertos propio; el parche solo es necesario para rehacer la conversión, no para ejecutar el modelo.

La verificación publicada por el autor indica que 368 matrices muestreadas de todas las capas MoE y de la cabeza MTP son idénticas bit a bit a las de la versión vLLM. Las capas lineales no-MoE, convertidas de FP8 a Q8_0, presentan un error relativo de aproximadamente 0,55 % en las tres capas medidas. El modelo soporta modo de razonamiento (etiquetas think y parámetro `--reasoning-effort`), muestreo recomendado con temperatura 1.0, top_p 1.0 y min_p 0.005, y decodificación especulativa mediante el draft MTP opcional. No se detalla el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades
- Generación de texto conversacional multi-turno con contexto de hasta 256k tokens.
- Razonamiento en modo think (esfuerzo de razonamiento configurable).
- Capacidades de visión: entrada de imagen y texto (pipeline image-text-to-text), con lectura de números en imágenes verificada incluso con 259k tokens de contexto.
- Tool calling y function calling (comprobado con una llamada a herramienta correcta, con y sin MTP).
- Razonamiento matemático básico y demostraciones cortas (se han verificado aritmética y una prueba matemática breve).
- Multilingüe limitado a inglés y francés.
- Decodificación especulativa mediante cabeza MTP opcional para acelerar la generación.
- API compatible con OpenAI a través de llama-server y página web integrada.

## Casos de uso
- Estudio e investigación de poda de expertos: el modelo permite experimentar con un MoE podado en llama.cpp estándar y comparar el efecto de la poda (203 expertos) frente a alternativas que conservan todos los expertos en menos bits.
- Asistente local multimodal en una estación de trabajo con GPU de 32 GB: puede atender consultas que combinan texto e imagen, como extraer datos de capturas o leer cifras de un documento fotografiado, con la ventaja de no requerir conexión a internet.
- Procesamiento de documentos largos en inglés o francés: sus 256k tokens de contexto permiten analizar informes o bases de conocimiento completas en una sola sesión, con conectores a documentos externos para compensar el débil recuerdo factual.
- Pipelines de agentes con tool calling en entornos controlados: el soporte de function calling y razonamiento multi-paso permite prototipar flujos que consultan herramientas o APIs, siempre con supervisión humana (el autor desaconseja agentes desatendidos).
- Generación aumentada por recuperación (RAG) local: al conectar el modelo a documentos propios o búsqueda se mitiga su limitación de recuerdo factual, y su contexto largo aprovecha más fragmentos recuperados.
- Pruebas comparativas de renderizado y rendimiento en llama.cpp: los archivos MTP y mmproj permiten medir el impacto de la decodificación especulativa (131 frente a 179 tokens/s según la prueba del autor) y del soporte visual en hardware concreto.

## Benchmarks y rendimiento
El autor indica que los benchmarks no se repitieron sobre el GGUF; los resultados mostrados corresponden a la versión vLLM con esfuerzo alto:

| Benchmark | NemoChonk-41B-203E-NVFP4 (vLLM) | Original (Mistral 5 Nano) |
|---|---|---|
| GPQA Diamond | 73,7 % | 90,4 % |
| HMMT 2026 | 84,8 % | 93,9 % |
| AA-Omniscience (exact) | 10,0 % | 27,0 % |

Referencia externa citada en la model card: los builds GGUF de ISTA DASLab que conservan los 512 expertos a 2,25–3,25 bits reportan 88,9 % en GPQA Diamond con un archivo de 28 GB, frente al 73,7 % de este modelo en vLLM.

## Requisitos de hardware
- VRAM estimada: el archivo principal ocupa 26,6 GB (llama.cpp mantiene 1,6 GB de embeddings de tokens en memoria del sistema). Con 256k de contexto relleno más una imagen, el pico medido es de 29,8 GiB sin MTP y 31,6 GiB con MTP.
- GPUs recomendadas: RTX PRO 6000 (único hardware probado por el autor). Cabe en GPUs de 32 GB si se omite el draft MTP a 256k o se reduce `-c`; no se ha probado en RTX 5090, Mac, AMD ni CPU.
- Consumo con contexto completo: la ventana estimada para una GPU de 32 GB obliga a renunciar al draft MTP o a recortar la longitud de contexto.
- Rendimiento medido por el autor (RTX PRO 6000, un usuario, un problema de prueba): 131 tokens/s sin MTP y 179 tokens/s con draft MTP.
- Opciones de despliegue: llama.cpp (commit `5f73971` o posterior con soporte NemoChonk) mediante `llama-server` con API compatible con OpenAI; no se han documentado vLLM, TGI ni Ollama para este GGUF.
- Ficheros auxiliares: mmproj Q8_0 de 1,8 GB (visión, el usado en los tests), mmproj BF16 de 3,4 GB (sin probar) y draft MTP de 3,0 GB opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos | Contexto | GPQA Diamond | Tamaño archivo | Licencia |
|---|---|---|---|---|---|---|
| NemoChonk-GGUF-41B-203E-NVFP4 | ~40,7B totales | 203 de 512 | 256k | 73,7 % (vLLM) | 26,6 GB | mistral-5-ecosystem-open-weight-license |
| ISTA-DASLab GGUF (referencia citada) | ~95B originales | 512 de 512 | No disponible | 88,9 % | 28 GB | No disponible en la información proporcionada |
| Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) | ~95B totales (~7B activos) | 512 de 512 | No disponible | 90,4 % | Peso completo, tamaño GGUF no disponible | Mistral 5 ecosystem open weight (versión de referencia) |
| NemoChonk-41B-203E-NVFP4 (vLLM) | ~40,7B totales | 203 de 512 | No disponible | 73,7 % | No disponible | mistral-5-ecosystem-open-weight-license |

## Limitaciones y advertencias
- Release experimental: el autor no recomienda su uso para decisiones médicas, legales, financieras o de seguridad, ni para agentes desatendidos.
- Recuerdo factual débil: no debe usarse para responder preguntas factuales de memoria; se aconseja conectarlo a documentos o búsqueda (RAG o herramientas).
- Los benchmarks publicados corresponden a la versión vLLM, no al GGUF; pueden existir pequeñas diferencias de rendimiento.
- Alucinaciones: la advertencia sobre recuerdo factual y el consejo de fijar siempre un límite de tokens (el modelo a veces razona sin concluir) indican riesgo de respuestas no fiables o divagaciones.
- La poda de expertos reduce la puntuación de forma sustancial frente al original (GPQA Diamond de 90,4 % a 73,7 %, HMMT de 93,9 % a 84,8 %, AA-Omniscience de 27,0 % a 10,0 % exacto).
- Idiomas limitados a inglés y francés; no se menciona soporte de castellano.
- Hardware probado únicamente en RTX PRO 6000; no hay datos de RTX 5090, Apple Silicon, AMD ni CPU.
- Licencia "mistral-5-ecosystem-open-weight-license" con etiqueta "other": es necesario revisar el archivo LICENSE.md para conocer restricciones de uso comercial.
- La conversión de capas lineales de FP8 a Q8_0 introduce un error relativo de ~0,55 % en las capas medidas.
- Para rehacer la conversión se necesita un parche (en `conversion/`); para ejecutar el modelo no.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/crponcelet/NemoChonk-GGUF-41B-203E-NVFP4
- Archivos del repositorio: https://huggingface.co/crponcelet/NemoChonk-GGUF-41B-203E-NVFP4/tree/main
- Discusiones y resultados de la comunidad: https://huggingface.co/crponcelet/NemoChonk-GGUF-41B-203E-NVFP4/discussions
- Versión vLLM (modelo base): https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4
- Evaluación y comparación de la versión vLLM: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4#evaluation
- Alternativa GGUF de ISTA DASLab citada en la model card: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
