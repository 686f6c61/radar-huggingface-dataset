# CristianRojaas/parakeet-tdt-0.6b-v3-onnx-int8

## Resumen

`parakeet-tdt-0.6b-v3-onnx-int8` es una cuantizacion INT8 en formato ONNX del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v3, publicada por el usuario CristianRojaas. El modelo original de NVIDIA emplea arquitectura FastConformer con decodificacion TDT (Token-and-Duration Transducer) y esta disenado para transcripcion multilingue; esta derivada concreta se orienta a inferencia en CPU.

La aportacion principal de esta version no es el modelo en si, sino la correccion de un fallo de la exportacion INT8 previa: en procesadores x86-64 con AVX2 o AVX-512 pero sin VNNI, las sumas intermedias de ONNX Runtime se desbordaban con pesos enteros con signo y el modelo producia texto sin sentido. Aqui los pesos se almacenan como UINT8 con punto cero 128, lo que elimina el problema y reduce drasticamente la tasa de error en esas plataformas (de cerca del 100 % de palabras erroneas a alrededor del 3-5 %).

El repositorio ocupa 0,7 GB e incluye el codificador, el decodificador conjunto y el extractor de caracteristicas `nemo128.onnx`. Esta pensado para integrarse en el proyecto AI-Voice-InterConnector, que lo usa para transcribir espanol e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 / UINT8 (punto cero 128) |
| Idiomas soportados | es, en, multilingual (el modelo base admite 25 idiomas; solo se ha medido en es y en) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | ONNX (encoder-model.int8.onnx, decoder_joint-model.int8.onnx, nemo128.onnx, vocab.txt) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v3, un sistema de reconocimiento automatico del habla basado en FastConformer con decodificacion TDT. TDT predice simultaneamente el token y su duracion, lo que permite emitir varios tokens por paso de decodificacion y reduce la latencia frente a un transducer clasico. El codificador es un transformer convolucional con atencion completa, y el decodificador conjunto combina prediccion de red recurrente y proyeccion de duracion.

Esta derivada no reentrena el modelo: solo modifica la cuantizacion y la forma de calcularla respecto a la exportacion ONNX de partida de `istupakov`. Los cambios son tres: (1) los pesos INT8 de las multiplicaciones de matrices y de la red recurrente del decodificador pasan a UINT8 con punto cero 128, representando los mismos valores; (2) las 48 convoluciones puntuales del codificador se calculan como multiplicaciones INT8 por canal en lugar de descomprimir sus pesos en cada ejecucion; (3) el extractor de caracteristicas `nemo128.onnx` recorta su salida a la longitud util. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en espanol e ingles, con soporte multilingue heredado del modelo base (25 idiomas, aunque solo medidos es y en).
- Transcripcion de audio en inferencia por CPU mediante ONNX Runtime.
- Funcionamiento correcto en procesadores x86-64 con AVX2 o AVX-512 sin VNNI, donde la exportacion INT8 previa fallaba.
- Compatibilidad con ARM64 (Linux) y Apple Silicon (macOS), con precision ligeramente inferior en la muestra medida.
- No se mencionan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de voz en tiempo real en aplicaciones de escritorio: el modelo esta pensado para AI-Voice-InterConnector y puede ejecutarse en CPU sin GPU, lo que lo hace adecuado para dictado o asistentes locales en espanol e ingles.
- Subtitulado y transcripcion de reuniones en equipos sin GPU: al caber en 0,7 GB y funcionar en AVX2 sin VNNI, permite transcribir audio en portatiles y servidores modestos.
- Procesamiento por lotes de grabaciones en servidores x86-64 sin VNNI: evita la compra de hardware especifico para ASR y reduce coste de infraestructura.
- Integracion en pipelines de atencion al cliente: transcripcion de llamadas para analisis de calidad o generacion de resumenes aguas abajo.
- Herramientas de accesibilidad: transcripcion en vivo de audio para personas con discapacidad auditiva en aplicaciones de escritorio.
- Investigacion y prototipado en ASR multilingue: base cuantizada para experimentar con transcripcion es/en sin requerir GPU.

## Benchmarks y rendimiento

Palabras erroneas (WER) con ONNX Runtime 1.28.0 en un AMD Ryzen 7 5825U (AVX2 sin VNNI), comparando con la exportacion INT8 anterior del mismo repositorio:

| Conjunto | Palabras | INT8 de 2025 | Este modelo |
|---|---:|---:|---:|
| FLEURS `es_419`, 600 grabaciones de test | 15.501 | 3,70 % | 2,96 % |
| FLEURS `en_us`, 75 grabaciones de dev | 1.605 | 7,41 % | 5,42 % |
| EdAcc, 120 fragmentos de hablantes de espanol en ingles | 2.053 | 18,85 % | 15,05 % |

Comparacion en cuatro entornos con 48 grabaciones de FLEURS (24 por idioma):

| Procesador | Exportacion de partida, es / en | Este modelo, es / en |
|---|---:|---:|
| AMD Ryzen 7 5825U (AVX2), Windows | 100,00 % / 98,47 % | 3,16 % / 4,96 % |
| Intel Xeon Platinum 8223CL (AVX-512 sin VNNI), Linux | 100,00 % / 98,47 % | 3,16 % / 4,96 % |
| Intel Xeon, familia 6 modelo 85 revision 7, Windows | 3,32 % / 5,53 % | 3,16 % / 4,96 % |
| ARM64, Linux | 3,49 % / 4,58 % | 3,82 % / 5,34 % |
| Apple M4 Pro, macOS | 3,32 % / 4,96 % | 3,65 % / 5,15 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo es de ASR y no de generacion de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU via ONNX Runtime. El repositorio ocupa 0,7 GB.
- GPU recomendadas: no disponible; el modelo no esta orientado a GPU.
- Cabe en consumer GPU: no aplica (inferencia en CPU).
- Opciones de despliegue: ONNX Runtime (version 1.28.0 usada en las pruebas); el proyecto AI-Voice-InterConnector lo integra directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Plataformas verificadas: AMD Ryzen 7 5825U (AVX2, Windows), Intel Xeon Platinum 8223CL (AVX-512 sin VNNI, Linux), Intel Xeon familia 6 modelo 85 (Windows), ARM64 (Linux) y Apple M4 Pro (macOS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (parakeet-tdt-0.6b-v3-onnx-int8) | 0,6 B | no disponible | es, en, multilingual | CC-BY 4.0 | ONNX INT8/UINT8 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | 25 idiomas | CC-BY 4.0 | no disponible | Hugging Face |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6 B | no disponible | multilingue | CC-BY 4.0 | ONNX INT8 | Hugging Face |

La diferencia clave entre las tres variantes es el formato de cuantizacion y la plataforma de destino: la exportacion de `istupakov` falla en x86-64 sin VNNI, mientras que esta version corrige ese comportamiento y mantiene precision comparable en ARM y Apple Silicon.

## Limitaciones y advertencias

- Solo se ha medido en espanol e ingles, aunque el modelo original admite 25 idiomas.
- Donde la exportacion de partida funciona (ARM, Apple Silicon), la precision de esta version es ligeramente inferior en la muestra pequena medida.
- Con habla muy larga y continua, el modelo original puede saltarse palabras tras una abreviatura; esta version no lo corrige.
- Riesgo de alucinacion en ASR: no se documenta, pero al ser un modelo de transcripcion el riesgo se manifiesta como sustituciones o omisiones de palabras, no como texto inventado.
- Licencia CC-BY 4.0: permite uso comercial con atribucion; es obra derivada del modelo original de NVIDIA y de la exportacion de `istupakov`, por lo que la atribucion debe incluir ambos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por parte de terceros.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/CristianRojaas/parakeet-tdt-0.6b-v3-onnx-int8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportacion ONNX de partida: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Proyecto AI-Voice-InterConnector: https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentacion de cuantizacion de ONNX Runtime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
