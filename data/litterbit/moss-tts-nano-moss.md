# litterbit/moss-tts-nano-moss

## Resumen

MOSS-TTS-Nano-100M CPU es un paquete de pesos cuantizados para el motor de síntesis de voz [dsh-moss-tts](https://github.com/litterbit/dsh-moss-tts), derivado del modelo original MOSS-TTS-Nano-100M (Apache-2.0). El autor del paquete es litterbit, que no tiene relación con los autores originales del modelo MOSS. Se trata de un TTS bilingüe chino-inglés de 100 millones de parámetros que genera audio a 48 kHz estéreo con tramas de 80 ms y 16 canales de vector quantization (VQ) de 1024 códigos cada uno.

La relevancia de este paquete reside en que permite ejecutar un TTS de calidad en CPU sin dependencias de Python ni de `transformers`: el LLM se convierte a int8 (Q8_0, reempaquetado 4×4), el decodificador y el codificador de audio a fp16, y todos los tensores se reescriben en el contenedor propietario `.moss`. No hay reentrenamiento: la arquitectura, los valores de los parámetros y la plantilla de prompt pública se mantienen intactos.

El resultado es un conjunto de pesos de 163,8 MB que, según el autor, sintetiza 5,12 segundos de voz en 764 ms (RTF 0,149) en un i5-14600KF, con un primer bloque de 93-114 ms. Incluye 18 voces integradas y permite crear voces propias a partir de 5-15 segundos de audio de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 estilizada de 12 capas (d=768, RoPE) + cabeza local de 1 capa para emisión de códigos por canal; decodificador de audio con upsampling 4+2+2+4 (patch 4/2/2/2/240) |
| Parametros totales | 100 M (modelo original MOSS-TTS-Nano-100M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLM en int8 Q8_0 (32 elementos por grupo de escala, reempaquetado 4×4); decodificador y codificador en fp16; activaciones de decodificación en fp32 (prefill en int8) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.moss` (contenedor propietario del motor dsh-moss-tts); no cargable con `transformers` |

## Arquitectura y entrenamiento

El modelo subyacente es un TTS autorregresivo de 100 M de parámetros con una arquitectura GPT-2 de 12 capas y dimensión 768 con RoPE, que predice códigos VQ de audio. La representación de audio usa 16 canales VQ de 1024 códigos cada uno, con una trama temporal de 80 ms, y el decodificador de audio convierte la secuencia 16×T en una señal de 48 kHz estéreo mediante una jerarquía de upsampling de capas 4+2+2+4 con patches 4/2/2/2/240. El front-end de texto incluye su propia tokenización (sentencepiece exportado como `tokenizer.mossvocab`, 427 KB) y no depende de Python.

Este paquete concreto no introduce cambios en el entrenamiento: es una conversión numérica del modelo original. El autor reporta que, con teacher forcing y comparando contra la referencia fp16 en el mismo corpus in-domain, la configuración por defecto (pesos int8 + activaciones fp32 en decodificación) produce un 5,2 % de volteo de códigos y una KL de 0,00145, lo que describe como indistinguible al oído. La cuantización adicional de activaciones a int8 sube al 8,7 % de volteo y KL 0,0042, con una mejora de velocidad del 15 %. Bajar los pesos a Q4 resulta inviable (64-86 % de volteo, KL 0,44-1,16, con cambios de sonoridad). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) bilingüe chino-inglés con salida a 48 kHz estéreo.
- Generación en streaming: primer bloque de audio disponible en 93-114 ms para una locución de 5,12 s.
- Clonación de voz a partir de 5-15 segundos de audio WAV PCM de referencia, mediante el codificador incluido (`moss_clone.exe`).
- 18 voces integradas predefinidas (Junhao, Xiaoyu, Ava, Trump, Bella, Mei, Nathan, entre otras).
- Inferencia íntegra en CPU, sin GPU ni Python, a través del motor C++ `dsh-moss-tts`.
- Interfaz HTTP y stdio para integración en servicios y pipelines.
- Interfaz web local de prueba y escucha.
- Verificación de integridad mediante `--selftest` y sumas SHA-256 por archivo.

## Casos de uso

- **Locución de artículos y boletines en chino e inglés**: el modelo genera audio de alta fidelidad (48 kHz estéreo) para convertir textos en podcasts o resúmenes hablados, con la ventaja de ejecutarse en CPU y no requerir infraestructura GPU.
- **Atención al cliente con respuestas de voz**: integrado vía HTTP o stdio en un servicio de IVR, el motor puede sintetizar respuestas en tiempo casi real (RTF 0,149), lo que permite conversaciones fluidas en entornos sin GPU.
- **Accesibilidad y lectores de pantalla**: aplicaciones de escritorio que necesiten leer texto en voz alta en Windows pueden empaquetar el ejecutable y los pesos (159 MB en el zip completo) y funcionar sin conexión ni dependencias externas.
- **Generación de voces personalizadas para contenidos**: creadores que quieran una voz propia pueden grabar 5-15 segundos de referencia y generar un archivo `.mossclone` de pocos KB, reutilizable en múltiples síntesis sin reentrenamiento.
- **Prototipado y demos en entornos con recursos limitados**: investigadores que evalúen pipelines de TTS pueden desplegar el modelo en un portátil o en un servidor sin GPU, con una latencia de primer bloque inferior a 120 ms.
- **Sistemas embebidos o de borde con x86**: al no depender de Python ni de CUDA, el motor puede integrarse en dispositivos industriales o kioscos con CPU Intel que requieran síntesis de voz local y determinista.
- **Generación de audio para videojuegos o aplicaciones interactivas**: la baja latencia y el streaming por bloques permiten sintetizar diálogos dinámicos en tiempo de ejecución sin cargar un modelo grande en memoria.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización y de velocidad, pero no benchmarks estándar de calidad de voz (MOS, WER, etc.) ni comparaciones con otros TTS.

| Configuracion | Volteo de codigos | KL | Notas |
|---|---|---|---|
| int8 pesos + fp32 activaciones de decodificacion (por defecto) | 5,2 % | 0,00145 | Indistinguible al oído según el autor |
| int8 pesos + int8 activaciones | 8,7 % | 0,0042 | 15 % más rápido |
| Pesos Q4 | 64-86 % | 0,44-1,16 | No viable; cambia la sonoridad |

| Metrica de velocidad (i5-14600KF, 4+6 hilos, solo CPU) | Valor |
|---|---|
| LLM | 7,4 ms por trama |
| Decodificador | 6,2 ms por trama |
| Primer bloque (locución de 5,12 s) | 93-114 ms |
| Tiempo total (locución de 5,12 s) | 764 ms |
| RTF | 0,149 |
| Fallback escalar sin AVX2 | 16,7 ms por trama |

No se han publicado resultados de benchmarks estándar de calidad de voz (MOS, CMOS, WER) en la información disponible.

## Requisitos de hardware

- **VRAM**: no requiere GPU; la inferencia es exclusivamente en CPU. El conjunto de pesos ocupa 163,8 MB en disco y debe caber en RAM junto con las activaciones.
- **GPU recomendadas**: no aplica; el motor no usa GPU.
- **CPU**: el autor reporta pruebas en un Intel i5-14600KF con 4+6 hilos. Se recomienda soporte AVX2; sin él, el rendimiento cae a 16,7 ms por trama (frente a 7,4 ms con AVX2 en el LLM).
- **Cabe en hardware de consumo**: sí, en cualquier PC x86 con Windows (el paquete de release es `MossTTS-win-x64-full.zip`). No se documentan builds para Linux o macOS en la información disponible.
- **Opciones de despliegue**: motor C++ propietario `dsh-moss-tts` (ejecutable `moss_tts.exe`), interfaz web local, API HTTP y stdio. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos en formato `.moss` no se cargan con `transformers`.
- **Latencia y throughput**: RTF 0,149 en el hardware de referencia; primer bloque de 93-114 ms para una locución de 5,12 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros modelos TTS en la información proporcionada. A continuación se comparan características estructurales con alternativas conocidas del mismo segmento (TTS ligero), marcando los datos no verificados.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|
| MOSS-TTS-Nano-100M CPU (este paquete) | 100 M | no disponible | zh, en | Apache-2.0 | `.moss`, motor C++ CPU |
| Piper TTS | no disponible | no disponible | múltiples | MIT (motor) / varias por voz | ONNX, CPU |
| Coqui TTS (modelos ligeros) | variable | no disponible | múltiples | MPL-2.0 / varias | PyTorch, CPU/GPU |
| Kokoro-82M | 82 M | no disponible | en (principalmente) | Apache-2.0 | PyTorch/ONNX, CPU/GPU |

La comparación de rendimiento y calidad con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad restringida**: los pesos en formato `.moss` solo se cargan con el motor `dsh-moss-tts`; no funcionan con `transformers`, vLLM, llama.cpp ni otras herramientas estándar.
- **Idiomas limitados**: solo chino e inglés; no se documenta soporte para castellano ni otros idiomas.
- **Plataforma**: el paquete de release documentado es para Windows x64; no se confirma soporte para Linux o macOS.
- **Riesgo de alucinación y artefactos**: como todo TTS autorregresivo, puede producir pronunciaciones erróneas, omisiones o artefactos acústicos, especialmente en texto fuera del dominio de entrenamiento o en nombres propios.
- **Clonación de voz**: la función de clonación a partir de audio de referencia plantea riesgos de suplantación y uso indebido; no se documentan salvaguardas éticas en la información disponible.
- **Sesgos**: no se documentan sesgos específicos del modelo original ni del proceso de cuantización.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor del paquete no está afiliado ni respaldado por los autores originales de MOSS; conviene revisar `NOTICE` y `LICENSE` del repositorio.
- **Cuantización Q4 no viable**: el propio autor desaconseja bajar de int8 Q8_0, ya que degrada la señal de forma audible.
- **Métricas de calidad ausentes**: no hay evaluaciones MOS, CMOS o WER publicadas, por lo que la calidad perceptual no puede verificarse de forma independiente con los datos disponibles.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/litterbit/moss-tts-nano-moss
- Motor y web: https://github.com/litterbit/dsh-moss-tts
- Descargas y notas de versión: https://github.com/litterbit/dsh-moss-tts/releases/latest
- Interfaz HTTP / stdio: https://github.com/litterbit (enlace truncado en la model card; consultar el repositorio del motor)
- Lock de modelo (trust root): https://github.com/litterbit/dsh-moss-tts/blob/main/scripts/model_lock.json
