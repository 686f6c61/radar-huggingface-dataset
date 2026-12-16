# mahpaoh/ViPocket-TTS-v1

## Resumen

ViPocket-TTS v1 es un modelo de síntesis de voz (text-to-speech) bilingüe vietnamita-inglés desarrollado por el usuario mahpaoh, pensado para inferencia en dispositivo (móvil y escritorio) sobre CPU. Se basa en la arquitectura MB-iSTFT-VITS (4-band PQMF más iSTFT con Conv1d) y se distribuye exportado a ONNX con un grafo sin operaciones complejas, STFT ni flujo de control, lo que facilita su ejecución en entornos sin GPU.

Con aproximadamente 10,4 millones de parámetros y una frecuencia de muestreo de 24 kHz, el modelo está orientado a un caso de uso muy concreto: generar voz natural en vietnamita, inglés y texto con cambio de código (code-switching) dentro de aplicaciones móviles o de escritorio, con un coste computacional muy bajo (RTF de 0,018 a 0,024 en CPU de 4 hilos, es decir, más de 40 veces tiempo real).

Su relevancia actual radica en que combina un tamaño reducido (variantes ONNX de 12,27 MB a 40,01 MB), licencia Apache 2.0 y soporte bilingüe con cambio de código, un escenario poco cubierto por los modelos TTS convencionales, que suelen estar especializados en un solo idioma o requerir GPU para inferencia en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MB-iSTFT-VITS (4-band PQMF + Conv1d iSTFT) |
| Parametros totales | 10.403.432 (~10,4 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | FP32, FP16 (pesos FP16 con cómputo FP32), INT8 dinámico híbrido con FP16 |
| Idiomas soportados | vietnamita (vi), inglés (en), y texto bilingüe con cambio de código |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo emplea MB-iSTFT-VITS, una variante de VITS que sustituye el generador de waveform basado en STFT por un banco de filtros PQMF de 4 bandas combinado con iSTFT implementado mediante convoluciones Conv1d. Esta elección elimina las operaciones STFT, DFT, Complex, Loop e If del grafo ONNX, lo que permite exportar el modelo a opset 17 y ejecutarlo con ONNX Runtime en CPU sin kernels especializados. La salida es audio PCM de 24 kHz (PCM16 o Float32), con un vocabulario de fonemas IPA de 84 tokens (`vipocket-v1`, con `add_blank = true`).

El entrenamiento se realizó desde cero durante 100.000 pasos (207 épocas) con batch size global de 32, precisión mixta FP16 + TF32 y decaimiento de learning rate exponencial (0,999875). El dataset consta de 14.591 enunciados (15,12 horas de audio mono a 24 kHz normalizado a -23 LUFS): 14.241 enunciados de entrenamiento (8.202 en vietnamita puro, 4.542 en inglés puro y 1.497 bilingües con cambio de código), 250 de validación y 100 de test. El muestreo estratificado por buckets fue 55 % vietnamita, 30 % inglés y 15 % bilingüe. El checkpoint publicado corresponde al paso 100.000 (val_mel_l1 = 0,4163); el autor indica que los pesos ONNX se actualizarán próximamente al paso 150.000. Los profesores de destilación fueron VieNeu-TTS-v3-Turbo (vietnamita y bilingüe) y Kokoro-82M (inglés), ambos con licencia Apache 2.0.

## Capacidades

- Síntesis de voz en vietnamita e inglés a 24 kHz, con soporte explícito de enunciados bilingües con cambio de código dentro de una misma frase.
- Control de prosodia y velocidad mediante los parámetros `noise_scale` (recomendado 0,667), `length_scale` (1,0) y `noise_scale_w` (0,45).
- Inferencia en CPU con ONNX Runtime, con variantes optimizadas para ARM64 y móvil (FP16) y para entornos con menos memoria (INT8 + FP16).
- Frontend de fonemización en TypeScript (Node 22+, sin dependencias externas) que convierte texto en IDs de tokens IPA usando el diccionario `sea_g2p.bin`.
- Suite de paridad dorada con 66 casos de prueba para validar el frontend de fonemización.
- No dispone de clonación de voz, control de emoción, tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- **Asistentes de voz en aplicaciones móviles vietnamitas**: el modelo cabe en 12-20 MB y se ejecuta en CPU con RTF inferior a 0,03, por lo que puede integrarse en apps Android o iOS para leer notificaciones, respuestas de chat o instrucciones de navegación sin depender de la nube.
- **Lectura de contenido mixto vietnamita-inglés**: al soportar cambio de código, es adecuado para locutar artículos técnicos, documentación o correos que mezclan términos en inglés (API, settings, design review) dentro de frases en vietnamita, un caso frecuente en el sector tecnológico de Vietnam.
- **Sistemas de accesibilidad para personas con discapacidad visual**: integrado en lectores de pantalla o apps de lectura, permite convertir texto de forma local y sin conexión, con latencia baja y sin coste por petición.
- **Aprendizaje de idiomas**: la variante inglesa y la vietnamita permiten generar ejercicios de pronunciación o dictados en ambos idiomas a partir de texto, con control de velocidad mediante `length_scale`.
- **Avisos y notificaciones en dispositivos IoT o embebidos**: la variante INT8 + FP16 (12,27 MB) puede ejecutarse en placas ARM con ONNX Runtime, generando avisos hablados en kioscos, terminales de transporte o electrodomésticos conectados.
- **Prototipado de interfaces conversacionales**: para equipos que desarrollan chatbots o agentes de voz en vietnamita, el modelo ofrece una alternativa local y gratuita (Apache 2.0) para pruebas de UX antes de contratar un servicio TTS en la nube.
- **Generación de audiolibros o pódcasts de bajo coste**: con 15 horas de datos de entrenamiento y una voz concreta (Ngọc Huyền), puede usarse para locutar textos largos por lotes en CPU, siempre que la calidad de la voz única sea suficiente para el proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible. El autor sí reporta métricas internas de entrenamiento e inferencia:

| Metrica | Valor |
|---|---|
| val_mel_l1 (checkpoint paso 100.000) | 0,4163 |
| RTF en CPU de 4 hilos (FP16) | 0,0183 |
| RTF en CPU de 4 hilos (INT8 + FP16) | 0,0241 |
| RTF en CPU de 4 hilos (FP32) | 0,0218 |
| Tamano ONNX FP16 | 20,22 MB |
| Tamano ONNX INT8 + FP16 | 12,27 MB |
| Tamano ONNX FP32 | 40,01 MB |

## Requisitos de hardware

- **VRAM estimada**: no aplica para inferencia en CPU; en GPU, el modelo completo en FP32 ocupa unos 40 MB de pesos, por lo que cabe en cualquier GPU con más de 100 MB de memoria libre.
- **GPU recomendadas**: no son necesarias; el modelo está diseñado para CPU. Cualquier GPU consumer (GTX 1050 o superior, RTX 4090, etc.) puede ejecutarlo con ONNX Runtime, pero el beneficio frente a CPU es marginal dado el tamaño.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer e incluso en dispositivos móviles ARM64.
- **Opciones de despliegue**: ONNX Runtime (CPUExecutionProvider, también con proveedores CUDA o CoreML), y el frontend de fonemización en Node 22+ con `sea_g2p.bin`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- **Latencia y throughput**: RTF de 0,0183 (FP16), 0,0241 (INT8 + FP16) y 0,0218 (FP32) en CPU de 4 hilos, lo que equivale a más de 40 veces tiempo real en la variante FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ViPocket-TTS v1 | ~10,4 M | 24 kHz | vi, en (bilingüe) | Apache 2.0 | ONNX | Inferencia en CPU, RTF ~0,018 |
| VieNeu-TTS-v3-Turbo | no disponible | no disponible | vietnamita | Apache 2.0 | no disponible | Profesor de destilación del modelo; orientado a vietnamita |
| Kokoro-82M | 82 M | 24 kHz | inglés y otros | Apache 2.0 | ONNX, PyTorch | Profesor de inglés; ~8 veces más parámetros |
| Kokoro-Vietnamese-Lite | no disponible | no disponible | vietnamita | Apache 2.0 | no disponible | Referencia de frontend G2P y adaptación al vietnamita |

## Limitaciones y advertencias

- **Una sola voz**: el modelo está entrenado para la voz Ngọc Huyền; no ofrece clonación, cambio de hablante ni control de emoción.
- **Dataset pequeño**: 15,12 horas de audio y 14.591 enunciados, lo que puede limitar la cobertura de estilos, acentos y dominios léxicos poco representados.
- **Checkpoint no final**: la versión publicada corresponde al paso 100.000; el autor anuncia una actualización al paso 150.000, por lo que los pesos pueden cambiar y el rendimiento actual no es necesariamente el definitivo.
- **Dependencia externa para la fonemización**: requiere descargar `sea_g2p.bin` (~62,8 MB, Apache 2.0) desde el repositorio `pnnbao97/sea-g2p`; sin ese fichero el frontend no funciona.
- **Riesgo de alucinación en TTS**: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o en nombres propios, y artefactos en textos muy largos; se recomienda segmentar las entradas.
- **Idiomas limitados**: solo vietnamita e inglés; no hay soporte para español ni para otras lenguas.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar las atribuciones a los modelos profesores (VieNeu-TTS-v3-Turbo, Kokoro-82M, sea-g2p y Kokoro-Vietnamese-Lite), todos también Apache 2.0.
- **Sin benchmarks públicos**: no hay métricas de calidad perceptual (MOS) ni comparativas formales con otros TTS, por lo que la evaluación cualitativa queda a cargo del usuario mediante las muestras de audio incluidas.

## Enlaces

- Hugging Face: https://huggingface.co/mahpaoh/ViPocket-TTS-v1
- Repositorio sea-g2p (diccionario G2P): https://github.com/pnnbao97/sea-g2p
- Release sea-g2p v0.11.0: https://github.com/pnnbao97/sea-g2p/releases/tag/v0.11.0
- Modelo profesor vietnamita: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Modelo profesor inglés: https://huggingface.co/hexgrad/Kokoro-82M
- Referencia de frontend vietnamita: https://huggingface.co/loanhviet/Kokoro-Vietnamese-Lite
