# kazu44ttaka/Irodori-TTS-v4.1-Small-MF-Yomi-GGUF

## Resumen

Irodori-TTS-v4.1-Small-MF-Yomi-GGUF es una distribución cuantizada en formato GGUF de un modelo de síntesis de voz (text-to-speech) en japonés, resultado de fusionar los pesos de dos variantes del modelo Irodori-TTS v4.1 Small: la variante MeanFlow (MF), destilada para requerir pocos pasos de muestreo, y la variante Yomi, afinada para mejorar la lectura de kanjis difíciles. El autor de la fusión y de los ficheros GGUF es el usuario de Hugging Face kazu44ttaka, mientras que los modelos de origen fueron desarrollados por Aratako (Irodori-TTS y el códec) y takuma104 (Yomi).

El modelo resuelve un problema concreto: combinar la velocidad de inferencia de la destilación MeanFlow (4-6 pasos en lugar de decenas) con la mejora en la pronunciación de kanjis poco frecuentes que aporta el afinado Yomi. No se ha realizado ningún entrenamiento nuevo; los pesos se han combinado tensorialmente y posteriormente se han cuantizado a Q8_0 para su uso con los motores speech.cpp y audio.cpp.

Con aproximadamente 866 millones de parámetros y un tamaño de repositorio de 2,6 GB, está pensado para síntesis de voz en tiempo real, clonación de voz con referencia y diálogo hablado (lo usa el proyecto MaAI-SDS). Su relevancia actual radica en que ofrece inferencia de baja latencia en GPU de consumo (se reportan 73-100 ms hasta el primer audio en una RTX 5070 Ti Laptop) manteniendo una pronunciación mejorada del japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con DiT (Diffusion Transformer) y muestreo MeanFlow; codificador de texto basado en ModernBERT (25 capas); códec Semantic-DACVAE-Japanese-32dim |
| Parametros totales | 865.924.994 (~866 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (matrices), F32 (normas y sesgos) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT (incluye el códec MIT y su base Apache-2.0) |
| Formato de pesos | GGUF (dos ficheros: uno para speech.cpp, otro para audio.cpp) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS completo compuesto por varias piezas: un codificador de texto basado en ModernBERT (25 capas), proyectores de texto y de caption, un predictor de duración, un codificador de hablante, un DiT (Diffusion Transformer) que genera el audio latente y un códec de audio (Semantic-DACVAE-Japanese-32dim) que lo convierte en forma de onda. La variante MF incorpora destilación MeanFlow, que permite generar audio con muy pocos pasos de muestreo (típicamente 4 o 6) en lugar de decenas, reduciendo la latencia.

No hubo entrenamiento en esta ficha: la fusión copia los 41 tensores que Yomi modificó (las 4 capas superiores de ModernBERT de las 25, la norma final, los proyectores de texto y caption y sus normas) dentro de los pesos de MF, que son idénticos a v4.1 Small en todo lo relativo a texto y caption salvo el DiT. Sobre el GGUF Q8_0 de MF publicado por sakasegawa se sobrescribieron los 53 tensores GGUF correspondientes (con `Wqkv` dividido en q/k/v y `Wi` en act/gate), manteniendo los tipos Q8_0 para matrices y F32 para normas y sesgos. El fichero para audio.cpp se construyó del mismo modo desde el GGUF de audio-cpp, conservando el layout de PyTorch. Los pesos del DiT son idénticos bit a bit a los del merge previo en PyTorch (summerAIO/Irodori-TTS-v4.1-Small-LUNA), y los del lado de texto coinciden salvo redondeo en coma flotante.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto.
- Clonación de voz mediante audio de referencia WAV; sin referencia, la voz puede variar entre frases.
- Control del número de pasos de inferencia (4 o 6 recomendados) para equilibrar latencia y calidad.
- Lectura mejorada de kanjis difíciles y poco frecuentes (por ejemplo 屡々, 踵, 樋, 百舌鳥, 股引, 滾々).
- Soporte de captions y otras opciones heredadas del modelo MF.
- Inferencia en tiempo real orientada a diálogo hablado (integrado en MaAI-SDS).
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Diálogo hablado en tiempo real: con 73-100 ms hasta el primer audio en speech.cpp sobre GPU, es adecuado para asistentes conversacionales que necesitan respuestas de voz de baja latencia, como demuestra su uso en MaAI-SDS.
- Lectura de textos con kanjis complejos: la fusión con Yomi mejora la pronunciación de palabras poco frecuentes (4 de 6 aciertos frente a 1 de 6 del MF base en la prueba del autor), útil en narración de documentos técnicos o literarios.
- Clonación de voz para doblaje o audiolibros: permite fijar una voz de referencia mediante WAV y generar múltiples frases con timbre estable.
- Integración en aplicaciones de escritorio o servidores ligeros: los GGUF funcionan con speech.cpp y audio.cpp, lo que facilita el despliegue local sin depender de frameworks de deep learning pesados.
- Prototipado de interfaces de voz en japonés: al ser MIT y caber en GPU de consumo, es apto para pruebas rápidas de UX conversacional.
- Generación de avisos o locuciones automatizadas en japonés: la baja latencia y el tamaño contenido (1,21-1,37 GB por fichero) permiten ejecución en portátiles con GPU moderada.

## Benchmarks y rendimiento

Datos aportados por el autor (prueba puntual con seis frases que contienen palabras que el modelo base suele leer mal, transcritas con ReazonSpeech; no es un benchmark formal):

| Motor / GPU | Modelo | Primer audio | Frase completa | Palabras difíciles correctas |
|---|---|---:|---:|---:|
| speech.cpp, RTX 5070 Ti Laptop (Vulkan) | v4.1 Small MF, 4 pasos | 122 ms | 313 ms | 1 / 6 |
| speech.cpp | v4.1 Small MF, 6 pasos | 114 ms | 248 ms | 1 / 6 |
| speech.cpp | Este modelo, 4 pasos | 73 ms | 198 ms | 4 / 6 |
| speech.cpp | Este modelo, 6 pasos | 100 ms | 227 ms | 4 / 6 |
| audio.cpp 0.9.6, CUDA | v4.1 Small MF, 4 pasos | 190 ms | 916 ms | 1 / 6 |
| audio.cpp 0.9.6, CUDA | Este modelo, 4 pasos | 183 ms | 920 ms | 4 / 6 |
| audio.cpp 0.9.6, CUDA | Este modelo, 6 pasos | 203 ms | 945 ms | 4 / 6 |

Con el código de referencia en PyTorch (FP32) los mismos pesos fusionados leen 5 de 6 a 6 pasos y 6 de 6 a 12 pasos, por lo que parte del error restante (屡々, 樋) podría atribuirse a la cuantización Q8_0. El propio autor advierte que es una comprobación pequeña y que el benchmark de LUNA encontró al MF simple ligeramente mejor en su conjunto de 10 frases difíciles (CER 24,6 % frente a 28,1 %), de modo que la mejora no está consolidada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con ficheros Q8_0 de 1,21 GB (speech.cpp) y 1,37 GB (audio.cpp), el uso de memoria es moderado y cabe holgadamente en GPU de consumo.
- GPU recomendadas: RTX 5070 Ti Laptop (medición del autor), así como cualquier GPU consumer reciente con soporte Vulkan o CUDA; para servidores, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con 1,2-1,4 GB de pesos en Q8_0.
- Opciones de despliegue: speech.cpp 0.8.0 o superior (probado con 0.11.1) y audio.cpp (probado con 0.9.6); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer audio de 73-100 ms y frase completa de 198-227 ms en speech.cpp con Vulkan; 183-203 ms y 920-945 ms respectivamente en audio.cpp con CUDA (mediciones del autor en una RTX 5070 Ti Laptop).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (MF + Yomi, GGUF) | ~866 M | ja | MIT | GGUF (Q8_0) | Mejora de lectura de kanjis y pocos pasos |
| Irodori-TTS-v4.1-Small-MF (Aratako) | ~866 M | ja | MIT | PyTorch / GGUF | Base MeanFlow; peor lectura de kanjis difíciles |
| Irodori-TTS-v4.1-Small-Yomi (takuma104) | ~866 M | ja | MIT | PyTorch | Mejor lectura, sin la destilación MeanFlow |
| summerAIO/Irodori-TTS-v4.1-Small-LUNA | ~866 M | ja | MIT | PyTorch | Misma combinación con parche de velocidad en CPU |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS (por ejemplo, modelos comerciales o de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües.
- Es un modelo TTS: no genera texto, no razona, no hace tool calling ni procesamiento multimodal de entrada.
- Riesgo de alucinación acústica: puede producir pronunciaciones incorrectas o inestabilidad de voz sin referencia; el propio autor señala que la voz puede cambiar entre frases si no se aporta un WAV de referencia.
- La cuantización Q8_0 introduce errores adicionales en la lectura de kanjis difíciles (屡々, 樋) respecto a FP32.
- La mejora de pronunciación no está consolidada: el benchmark de LUNA obtuvo resultados peores en su conjunto de frases difíciles.
- Restricciones éticas heredadas: prohibido clonar o imitar la voz de una persona sin consentimiento explícito y generar discurso engañoso o desinformación.
- Licencia MIT permite uso comercial, pero el códec base (facebook/dacvae) es Apache-2.0 y debe respetarse su atribución.
- No hay datos publicados sobre longitud de contexto, sesgos demográficos o robustez ante entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazu44ttaka/Irodori-TTS-v4.1-Small-MF-Yomi-GGUF
- Modelo base MF: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Modelo base Yomi: https://huggingface.co/takuma104/Irodori-TTS-v4.1-Small-Yomi
- Merge previo en PyTorch (LUNA): https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-LUNA
- GGUF de MF (sakasegawa): https://huggingface.co/sakasegawa/Irodori-TTS-v4.1-Small-MF-GGUF
- GGUF para audio.cpp: https://huggingface.co/audio-cpp/audio.cpp-gguf
- Códec: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio del códec base: https://github.com/facebookresearch/dacvae
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- audio.cpp: https://github.com/0xShug0/audio.cpp
- MaAI-SDS: https://github.com/MaAI-Kyoto/MaAI-SDS
