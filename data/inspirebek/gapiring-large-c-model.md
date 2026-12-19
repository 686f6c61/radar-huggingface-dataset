# inspirebek/gapiring-large-c-model

## Resumen

Gapiring Large C Model es un empaquetado optimizado del modelo de síntesis de voz (text-to-speech) en uzbeko `islomov/gapi-uz-gapiring-v2`, publicado por el usuario inspirebek. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales a ficheros binarios personalizados en cuantización int4 (y convoluciones int8 para el decodificador Mimi), pensados para un motor propio escrito en C. El objetivo declarado es ofrecer la misma calidad de voz que el modelo Large original pero con un 37 % menos de tamaño y capacidad de ejecutarse en CPU débiles, incluidos teléfonos de gama baja.

El modelo mantiene la arquitectura del original (language model, text-conditioner, flow-LM y decodificador Mimi) y se distribuye como cuatro ficheros de pesos más tokenizador, metadatos y embeddings de dos voces (f1 y m1). Según el autor, la paridad de calidad se midió con ASR CER (0,2522 frente a 0,2565 del ONNX int8 original) y la velocidad en Apple M5 llega a 21,8× tiempo real con un solo hilo. Es relevante porque demuestra una vía práctica de desplegar TTS de calidad completa en dispositivos con recursos muy limitados sin depender de ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con language model, text-conditioner, flow-LM y decodificador Mimi (arquitectura base de `islomov/gapi-uz-gapiring-v2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (grupo 128) en language model, text-conditioner y flow-LM; int8 en convoluciones del decodificador Mimi |
| Idiomas soportados | uzbeko (verificado y optimizado); inglés declarado pero no medido |
| Licencia | cc-by-4.0 |
| Formato de pesos | Packs binarios personalizados para motor C (no ONNX): `weights_main.bin`, `weights_textcond.bin`, `weights_flow.bin`, `weights_mimi8.bin`; tokenizador en `tokenizer.json` |
| Tamano total de pesos | 217,4 MB (4 ficheros) |
| Voces incluidas | 2 (f1, m1) como embeddings `.raw` de 266.240 bytes cada uno |
| Repo | 0,2 GB |
| Libreria | other (motor C propio + wrapper Python `pocket_c.py`) |

## Arquitectura y entrenamiento

El modelo deriva íntegramente de los pesos de `islomov/gapi-uz-gapiring-v2` (Gapiring Large v2). El autor indica explícitamente que no se usó ningún sustituto Edge/Nano: todos los packs proceden de los pesos Large. La arquitectura subyacente combina un language model principal, un text-conditioner, un flow-LM y un decodificador Mimi, que es el componente de audio de la familia Moshi/Mimi. Los pesos se han recuantizado a int4 con grupo 128 para los tres primeros bloques (formato GAPW3 Layout B) y a int8 para las convoluciones del decodificador Mimi (formato GAPM8v2).

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO; el modelo hereda el entrenamiento del base. La innovación técnica destacable es el empaquetado binario específico para un motor C optimizado: usa AVX2 como base en x86_64, AVX-VNNI automáticamente si está disponible, unidades matriciales SME en Apple Silicon y arm64 en Android. El motor sostiene unos 53,7 ms de cómputo por frame de audio de 80 ms en un Snapdragon 675 a 4 hilos (ruta síncrona).

## Capacidades

- Síntesis de voz (TTS) en uzbeko a partir de texto, con dos voces incluidas (f1 y m1).
- Generación de audio completo en formato WAV mediante el CLI `gap_tts` o el wrapper Python `pocket_c.py`.
- Ejecución en CPU sin GPU: macOS (Apple Silicon), Linux y Windows x86_64, y Android arm64.
- Optimización para hardware débil: funciona en teléfonos de gama baja como Snapdragon 675.
- Inferencia multihilo configurable (el benchmark usa 1 y 4 hilos según plataforma).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (es un modelo TTS puro).
- El inglés aparece en los ejemplos upstream, pero el autor marca explícitamente que no lo ha medido ni lo reclama como soportado.

## Casos de uso

- **Lectura de textos en uzbeko en dispositivos móviles de gama baja:** el motor C sostiene 53,7 ms de cómputo por frame de 80 ms en un Snapdragon 675 a 4 hilos, lo que permite integrar TTS de calidad Large en aplicaciones Android sin depender de la nube ni de GPU.
- **Síntesis de ficheros de audio en servidores pequeños:** con 217,4 MB de pesos y 358 MB de RAM pico, cabe en VPS modestos; el autor recomienda esta vía para síntesis de ficheros ya listos (no conversacional) en x86, donde completa las 6 utterances un 6,2 % antes que el ONNX original.
- **Integración en pipelines de accesibilidad:** generación de locuciones para lectores de pantalla o avisos de navegación en uzbeko, aprovechando la ventana de latencia baja en Apple Silicon (21,8× tiempo real con 1 hilo).
- **Prototipado de asistentes de voz en uzbeko:** el wrapper Python `pocket_c.py` permite probar el pipeline desde Python, aunque requiere los ficheros ONNX originales presentes para la comprobación de metadatos de inicialización.
- **Despliegue en entornos sin ONNX Runtime:** al ser packs binarios propios, se puede evitar la dependencia de ONNX Runtime en sistemas embebidos o restringidos donde esa librería no está disponible o es demasiado pesada.
- **Generación por lotes de contenido educativo o noticias en uzbeko:** el throughput en Apple M5 (2.509 ms para 54,65 s de audio) hace viable producir audiolibros o boletines por lotes en un portátil.

## Benchmarks y rendimiento

Datos publicados por el autor (comparación frente al Gapiring Large v2 original en ONNX int8):

| Metrica | Original ONNX int8 | Este modelo (packs C) |
|---|---|---|
| ASR CER medio (menor es mejor) | 0,2565 | 0,2522 |
| Rango CER por utterance (6 utterances) | no publicado | 0,149 a 0,396 |
| Tiempo de síntesis, 6 utterances (Apple M5) | 7.581,2 ms (2 hilos) | 2.509,2 ms (1 hilo) |
| Tiempo de síntesis, 6 utterances (AMD EPYC, 1 hilo) | 29,49 s | 27,67 s (−6,2 %) |
| Latencia hasta primer audio (AMD EPYC, 1 hilo) | 148 ms | 379 ms (2,6× más lento) |
| Factor tiempo real | 7,65× | 21,8× |
| Tamano total de pesos | 345,9 MB | 217,4 MB |
| RAM pico en benchmark | 786,8 MB | 358,1 MB |
| Bucle por frame en teléfono (Snapdragon 675) | no medido | 53,7 ms a 4 hilos (síncrono) |

Condiciones declaradas: los datos de velocidad provienen de dos ejecuciones en el mismo Mac con Apple M5 y la misma carga de 6 utterances, con calentamiento previo; el original usó 2 hilos y generó unos 58 s de audio, mientras que este modelo usó 1 hilo y generó 54,65 s. La calidad se midió en un entorno aparte con faster-whisper large-v3-turbo sobre Modal. Los números de AMD EPYC son la mediana de 3 ejecuciones en caliente con 1 hilo cada una. El autor advierte que el resultado de M5 no se generaliza a servidores x86: en EPYC el modelo tarda más en empezar a sonar (379 ms frente a 148 ms), por lo que para conversación en vivo en x86 recomienda el ONNX original.

## Requisitos de hardware

- **VRAM/RAM:** 358 MB de RAM pico medida en benchmark; no requiere GPU en ninguna plataforma documentada.
- **GPU recomendadas:** no aplica; el motor está diseñado para CPU. Usa AVX2/AVX-VNNI en x86_64, SME en Apple Silicon y arm64 en Android.
- **¿Cabe en consumer?** Sí: funciona en teléfonos de gama baja (Snapdragon 675 medido) y en portátiles Apple Silicon.
- **Opciones de despliegue:** CLI C `gap_tts` (compilado con `cc -O3 -ffast-math -march=native -std=gnu11`), wrapper Python `pocket_c.py` (requiere además los ficheros ONNX originales para la comprobación de metadatos) y motor embebible en Android arm64. No es compatible con ONNX Runtime, vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** 21,8× tiempo real en Apple M5 con 1 hilo; 27,67 s para 6 utterances en AMD EPYC con 1 hilo; primer audio a 379 ms en EPYC y 148 ms en el original ONNX; 53,7 ms por frame de 80 ms en Snapdragon 675 a 4 hilos.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Calidad (ASR CER) | Latencia primer audio | Licencia | Formato |
|---|---|---|---|---|---|
| Gapiring Large C Model (este) | 217,4 MB | 0,2522 | 379 ms (EPYC) | cc-by-4.0 | Packs C int4/int8 |
| Gapiring Large v2 ONNX int8 (base) | 345,9 MB | 0,2565 | 148 ms (EPYC) | no disponible en la informacion | ONNX int8 |
| Gapiring Edge/Nano | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor señala explícitamente que no se usó ningún sustituto Edge/Nano y que la comparación relevante es contra el propio modelo base en ONNX int8. No hay datos publicados de otros modelos TTS en uzbeko en la información disponible.

## Limitaciones y advertencias

- **Solo uzbeko verificado:** el inglés aparece en ejemplos upstream pero el autor no lo ha medido; no debe asumirse soporte real de inglés.
- **No es ONNX:** los packs binarios son específicos del motor C del autor y no se pueden cargar con ONNX Runtime ni con herramientas estándar de TTS.
- **Latencia de primer audio peor en x86:** 379 ms frente a 148 ms del original en AMD EPYC; para conversación en vivo en servidores x86 el autor recomienda el ONNX original.
- **El benchmark de M5 no se generaliza a x86:** el autor lo advierte de forma explícita.
- **Bug corregido de ruido en pausas:** una versión temprana tenía un fallo de cableado en el resblock de Mimi (residual añadido post-ELU en lugar de pre-ELU) que producía ruido tonal en pausas (suelo de −63,9 dBFS frente a −76,1 dBFS del original); corregido en el repo de código, con suelo medido de −75,9 dBFS con convoluciones fp32 y −71,6 dBFS con int8.
- **El wrapper Python requiere los ficheros ONNX originales** para la comprobación de metadatos de inicialización, aunque el CLI C solo necesita los packs de este repo.
- **Riesgo de alucinación y sesgos:** no hay información publicada sobre sesgos del modelo base ni sobre fidelidad textual en entradas largas.
- **Licencia cc-by-4.0:** permite uso comercial con atribución; no hay restricciones adicionales documentadas, pero conviene verificar la licencia del modelo base `islomov/gapi-uz-gapiring-v2`, que no se detalla en la información disponible.
- **Repo con 0 descargas y 0 likes:** proyecto muy reciente (creado el 11 de diciembre de 2026) y sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspirebek/gapiring-large-c-model
- Modelo base: https://huggingface.co/islomov/gapi-uz-gapiring-v2
- Repositorio de código del motor C: no disponible como URL directa en la información proporcionada (el README indica clonar el repo de código junto al del modelo y compilar `gap_tts.c` con `cengine/gapiring_main.c`)
- Paper, blog o demo: no disponible en la información proporcionada
