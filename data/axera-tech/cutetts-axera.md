# AXERA-TECH/CuteTTS.AXERA

## Resumen

CuteTTS.AXERA es una implementación optimizada del modelo de síntesis de voz CuteTTS-distill (desarrollado originalmente por OPPO) para su ejecución sobre aceleradores NPU de la familia AX650 de AXERA-TECH. El repositorio, publicado por AXERA-TECH, incluye los pesos convertidos a formato axmodel, scripts de conversión desde ONNX, un SDK en Python (basado únicamente en numpy) y un binario de inferencia en C++, todo ello orientado al despliegue en placas empotradas como la M4N-Dock (AX650N) o la AI Pyramid.

El modelo resuelve el problema de la síntesis de voz con clonación de timbre zero-shot en tiempo real sobre hardware de bajo consumo, sin necesidad de GPU. Con 0,2 mil millones de parámetros, soporta chino e inglés verificados en placa, genera audio a 24 kHz y ofrece modos de inferencia tanto en streaming como no streaming, con un RTF (factor de tiempo real) de 0,47 a 0,63 en C++.

Su relevancia actual radica en que demuestra que un sistema TTS con clonación de voz puede ejecutarse íntegramente en una NPU empotrada de gama media con latencia de primer paquete inferior a medio segundo, lo que habilita asistentes de voz, lectores de texto y sistemas de interacción conversacional en dispositivos sin conexión a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LM + AudioDiT head + VAE decoder (arquitectura CuteTTS) |
| Parametros totales | 0,2 B (aproximadamente 200 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (referencia de audio ≤ 5 s; generación ≤ 20,5 s por pasada) |
| Tipos de cuantizacion | axmodel (cuantización propia de la plataforma AXERA/Pulsar2); no se detallan bit-widths |
| Idiomas soportados | Chino e inglés (verificados); francés, alemán y español (no verificados) |
| Licencia | no disponible |
| Formato de pesos | axmodel (9 subgrafos), assets auxiliares en el repositorio; modelo base en safetensors (OPPOer/CuteTTS-distill) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de CuteTTS-distill de OPPO: un modelo de lenguaje que genera latentes de audio y una cabeza AudioDiT que los refina, seguida de un decodificador VAE que produce la forma de onda a 24 kHz. La variante AXERA distribuye el cómputo en 9 subgrafos axmodel que se ejecutan en la NPU, con el decodificador cargado bajo demanda. La rama CuteTTS-Lite reduce la cabeza AudioDiT a 3 capas y el decodificador VAE a 1024 dimensiones, ejecutándose en un único núcleo NPU de forma serial.

El entrenamiento original corresponde a CuteTTS-distill (destilación de un modelo mayor), e incluye clonación de timbre zero-shot a partir de una referencia de audio de hasta 5 segundos. La conversión a AXERA emplea calibración con voz real y la herramienta Pulsar2 para exportar ONNX a axmodel. En la variante Lite, el tamaño de los subgrafos se reduce (dit_step de 75 MB a 38 MB; vae_dec_l80 de 61 MB a 27 MB) manteniendo una similitud profesor-alumno de 0,984 a 0,987.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz, mono, en chino e inglés verificados.
- Clonación de timbre zero-shot a partir de una muestra de referencia de hasta 5 segundos.
- Generación en streaming (paquetes de 1,28 s) y no streaming.
- Segmentación automática de textos largos por frases (cada segmento ≤ 18 s) mediante la opción `--split`, permitiendo longitudes arbitrarias.
- Control de parámetros de inferencia: CFG, semilla aleatoria y número máximo de patches (1 patch ≈ 160 ms).
- SDK en Python (solo numpy) y binario en C++ para despliegue empotrado.
- Soporte multilingüe limitado: chino e inglés verificados; francés, alemán y español sin verificar.

## Casos de uso

- Asistentes de voz empotrados: el modelo puede ejecutarse íntegramente en una NPU AX650N sin GPU ni nube, generando respuestas habladas con una latencia de primer paquete de 0,48 s, adecuado para dispositivos de interacción por voz en tiempo real.
- Lectura de textos largos (accesibilidad): con la opción `--split`, el modelo segmenta y sintetiza documentos de cualquier longitud manteniendo el timbre clonado de una referencia, útil en lectores de pantalla o dispositivos de apoyo.
- Clonación de voz personalizada en dispositivos: a partir de una muestra de referencia de hasta 5 s, se puede generar audio con el timbre del usuario para aplicaciones de comunicación aumentativa.
- Sistemas de navegación o información en vehículos y kioscos: el bajo consumo y la ejecución local permiten integrar avisos hablados dinámicos sin dependencia de conectividad.
- Prototipado de interfaces conversacionales: el SDK en Python y el binario en C++ permiten integrar el TTS en pipelines de agentes de voz locales, con control de CFG y semilla para reproducibilidad.
- Demostraciones y evaluación de TTS en hardware empotrado: el repositorio incluye muestras de audio generadas en placa (`samples/listen`), lo que facilita comparar calidad y latencia antes de desplegar en producción.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (medidos en placa AX650, C++ y Python):

| Modelo | Idioma | Audio | Total | RTF | TTFA | DiT | LM decode | SIM profesor-alumno |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| CuteTTS-distill | Chino | 7,52 s | 7,40 s | 0,984 | 1,37 s | 724 ms | 855 ms | – |
| CuteTTS-Lite | Chino | 7,20 s | 5,03 s | 0,699 | 1,14 s | 361 ms | 816 ms | 0,9842 |
| CuteTTS-distill | Inglés | 8,32 s | 7,31 s | 0,879 | 1,30 s | 800 ms | 946 ms | – |
| CuteTTS-Lite | Inglés | 8,64 s | 5,52 s | 0,639 | 0,93 s | 432 ms | 976 ms | 0,9871 |

Cifras globales declaradas: RTF de 0,47 a 0,63 en C++ (frases de 3 a 10 s) y de 0,40 a 0,59 en Python; TTFA de 0,48 s y TTFT de 0,17 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Plataformas soportadas: AX650N y AX8850 (M4N-Dock / 爱芯派 Pro, AI Pyramid, tarjeta aceleradora M.2 LLM-8850).
- No requiere GPU; la inferencia se ejecuta en la NPU del SoC AXERA.
- Espacio en disco: repositorio de 2,4 GB (incluye 9 axmodel y assets).
- Despliegue mediante el binario C++ `cutetts_ax650` o el SDK Python `cutetts_ax` incluidos en el repositorio.
- Script de arranque: `run_ax650.sh` (C++ por defecto; opción `--python` para el SDK).
- Latencia y throughput: RTF 0,47–0,63 (C++) y TTFA 0,48 s; en modo NPU1 serial (Lite) RTF 0,639–0,699 y TTFA 0,93–1,14 s.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto / referencia | Licencia | Plataforma |
|---|---|---|---|---|---|
| CuteTTS.AXERA | 0,2 B | Chino, inglés (verificados) | Referencia ≤ 5 s; generación ≤ 20,5 s por pasada | no disponible | NPU AX650/AX8850 |
| CuteTTS-distill (OPPO) | 0,2 B | no disponible | no disponible | no disponible | GPU/CPU genérica |
| CuteTTS-Lite (rama AXERA) | 0,2 B | Chino, inglés | Igual que AXERA | no disponible | NPU AX650 (NPU1 serial) |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Idiomas verificados únicamente chino e inglés; francés, alemán y español no han sido validados en placa.
- La generación por pasada está limitada a 20,5 s; textos más largos requieren la opción `--split` (segmentación por frases).
- La referencia de audio para clonación no debe superar los 5 s.
- Licencia no especificada: es necesario contactar con el autor antes de un uso comercial.
- Riesgo de alucinación y artefactos en la síntesis, especialmente con textos fuera de dominio o referencias de baja calidad.
- Las cifras de RTF varían según la configuración de núcleos NPU (serial frente a multicore); no deben mezclarse.
- Dependencia de la plataforma AXERA y del formato axmodel: no es portable a GPU convencionales sin reconversión.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/CuteTTS.AXERA
- Rama CuteTTS-Lite en Hugging Face: https://huggingface.co/AXERA-TECH/CuteTTS.AXERA/tree/cutetts-lite
- GitHub (código, scripts de conversión, C++): https://github.com/AXERA-TECH/CuteTTS.AXERA
- Rama CuteTTS-Lite en GitHub: https://github.com/AXERA-TECH/CuteTTS.AXERA/tree/cutetts-lite
- Modelo base: https://huggingface.co/OPPOer/CuteTTS-distill
- Documentación Pulsar2 (conversión ONNX a axmodel): https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- Repositorio de la plataforma AXERA: https://github.com/AXERA-TECH
- M4N-Dock (爱芯派 Pro): https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- AI Pyramid: https://docs.m5stack.com/zh_CN/ai_hardware/AI_Pyramid-Pro
- Tarjeta M.2 LLM-8850: https://docs.m5stack.com/zh_CN/ai_hardware/LLM-8850_Card
- Scripts de conversión: https://github.com/AXERA-TECH/CuteTTS.AXERA/tree/main/model_convert
