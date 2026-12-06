# Hu-Lu/lumen-moss-nano-serena

## Resumen

Lumen · MOSS-TTS-Nano (Serena Ep2 · Q4/Q8) es un bundle ONNX de síntesis de voz (text-to-speech) derivado del modelo OpenMOSS-Team/MOSS-TTS-Nano, publicado por el usuario Hu-Lu. Se trata de un ajuste fino sobre la variante Nano de 100M de parámetros de MOSS-TTS, con una voz concreta denominada Serena (época 2), cuantizada y empaquetada para inferencia en el propio dispositivo (on-device) tanto en móvil como en escritorio. El objetivo es ofrecer TTS ligero, ejecutable en CPU pura y sin dependencia de GPU, con audio de salida a 24 kHz mono.

El bundle separa la pila en cuatro componentes ONNX: un transformer global (prefill y paso de decodificación) cuantizado a Q4-b32, un transformer local (muestreo de frame fijo) en Q8-b32, y un decodificador de códec de audio que se empareja en tiempo de ejecución con el tokenizador de audio oficial de OpenMOSS. Los pesos se distribuyen en ficheros `.onnx` pequeños (grafos) más ficheros `.data` de pesos compartidos, con un tamaño total de repositorio de 0,3 GB.

La relevancia actual reside en su perfil de rendimiento: verificado en un Apple A18 (iPhone 16) en CPU pura con 2 hilos, alcanza un RTF de 0,250 (unas 4 veces tiempo real) con 116,7 ms de latencia P50 hasta el primer audio y un pico de memoria residente de 619 MB. Esto lo sitúa como candidato para asistentes de voz locales, accesibilidad y aplicaciones de borde donde no hay GPU disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en transformers (global + local) con decodificador de codec de audio; bundle ONNX |
| Parametros totales | 100M (modelo base MOSS-TTS-Nano-100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4-b32 (transformer global), Q8-b32 (transformer local) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` + ficheros `.data` de pesos compartidos) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del MOSS-TTS-Nano de OpenMOSS-Team, una arquitectura de síntesis de voz que combina un transformer global (encargado del prefill y de los pasos de decodificación autorregresiva) con un transformer local que opera sobre frames de audio muestreados de forma fija. La salida de estos transformers se convierte en audio mediante un decodificador de codec emparejado con MOSS-Audio-Tokenizer-Nano-ONNX en una revisión concreta (`@ceff0d0749bfb3fa2d61149794ec6feef0d1e1ae`). El audio resultante es mono a 24 kHz.

El bundle está optimizado para inferencia en el borde: el transformer global se cuantiza a Q4 con bloque de 32 (fichero `moss_tts_global_shared.data`, 154.159.104 bytes) y el local a Q8 con bloque de 32 (`moss_tts_local_shared.data`, 162.143.232 bytes). Los grafos ONNX son mínimos (prefill 295.337 bytes, decode_step 303.515 bytes, local 476.936 bytes), lo que reduce el peso del código y deja el grueso en los datos de pesos. El ajuste fino corresponde a la voz Serena en su época 2; no se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida de audio mono a 24 kHz.
- Voz concreta preajustada (Serena, época 2), orientada a una identidad de voz fija.
- Inferencia en CPU pura, sin necesidad de GPU, con 2 hilos en el caso verificado.
- Ejecución on-device en móvil (Apple A18) y en escritorio mediante runtime ONNX.
- Reproducción con escalado temporal WSOLA configurable (0,90x por defecto en Lumen).
- Empaquetado con metadatos de navegador (`tts_browser_onnx_meta.json`), lo que sugiere soporte de ejecución en navegador vía ONNX Runtime Web.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en móvil: el modelo puede generar respuestas habladas en el propio dispositivo con 116,7 ms hasta el primer audio y 619 MB de pico de memoria, adecuado para un iPhone 16 sin depender de la nube.
- Lectura de textos y accesibilidad: conversión de contenido textual a voz para lectores de pantalla o aplicaciones de accesibilidad, gracias a su RTF de 0,250 que permite generar audio más rápido que tiempo real en CPU.
- Notificaciones y avisos por voz en aplicaciones de escritorio: integración mediante ONNX Runtime para anunciar eventos o estados sin infraestructura de servidor.
- Síntesis de voz en navegador: el bundle incluye metadatos para ejecución en navegador, lo que permite prototipos de TTS del lado del cliente sin backend.
- Dispositivos de borde sin GPU: altavoces inteligentes, wearables o equipos embebidos donde el presupuesto de memoria y cómputo es limitado y se requiere una voz fija.
- Generación de audio para pruebas y demos: al ser un bundle pequeño (0,3 GB) y con licencia Apache 2.0, sirve para validar pipelines de TTS en CI o entornos de desarrollo sin coste de infraestructura.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible corresponden a la verificación en Apple A18 (iPhone 16) con CPU pura, 2 hilos y WSOLA 0,90x:

| Metrica | Valor |
|---|---|
| RTF (real-time factor) | 0,250 (~4x tiempo real) |
| Latencia P50 hasta primer audio | 116,7 ms |
| Memoria residente maxima (RSS) | 619 MB |
| Hilos de CPU | 2 |
| Plataforma | Apple A18 (iPhone 16), CPU pura |

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU pura y no requiere GPU.
- Memoria RAM: pico de 619 MB RSS en el caso verificado (Apple A18, 2 hilos).
- GPU recomendadas: no disponibles; el bundle es específicamente on-device y CPU.
- ¿Cabe en GPU de consumo? No es el objetivo; el despliegue previsto es CPU en móvil y escritorio.
- Opciones de despliegue: ONNX Runtime (móvil, escritorio y navegador mediante ONNX Runtime Web), dado el formato ONNX del bundle. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF 0,250 y 116,7 ms P50 hasta el primer audio en Apple A18 con 2 hilos; no se documentan cifras para otras plataformas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos comparables, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base es OpenMOSS-Team/MOSS-TTS-Nano (100M, licencia no indicada en la información disponible) y el decodificador de audio es OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX; este bundle se diferencia por su cuantización Q4/Q8, su empaquetado ONNX y su ajuste a la voz Serena.

## Limitaciones y advertencias

- Es un ajuste fino de una única voz (Serena, época 2); no se documenta soporte multi-hablante ni cambio de voz.
- No se especifican los idiomas soportados; la información disponible no permite confirmar cobertura multilingüe.
- No se documentan datos de sesgo, calidad de voz ni tasas de error; el rendimiento cualitativo no está verificado más allá de las métricas de latencia y memoria.
- El decodificador de audio debe emparejarse con una revisión concreta del tokenizador oficial; un desajuste de versión puede degradar o romper la síntesis.
- Las cifras de rendimiento proceden de una única plataforma (Apple A18); el comportamiento en otros dispositivos no está verificado.
- Licencia Apache 2.0, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base y del tokenizador de audio por si imponen restricciones adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Hu-Lu/lumen-moss-nano-serena
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano
- Tokenizador de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
