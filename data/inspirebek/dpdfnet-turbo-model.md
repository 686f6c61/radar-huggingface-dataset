# inspirebek/dpdfnet-turbo-model

## Resumen

DPDFNet Turbo es una exportación cuantizada del modelo de mejora de voz y supresión de ruido DPDFNet de Ceva-IP, reempaquetada por el usuario inspirebek como un motor nativo en C que funciona en un solo núcleo de CPU. El objetivo no es transcribir audio, sino limpiar la señal: separa voces de fondo y ruido ambiental (tráfico, calle) manteniendo la calidad de la voz. El resultado es un fichero de pesos de 1.416.872 bytes (frente a 8.612.812 bytes del export FP32), lo que supone una reducción de 6,1×.

La relevancia del modelo está en su eficiencia extrema: procesa audio a 273× tiempo real en un núcleo de Apple M5, a 38× en x86_64 de un solo hilo, y aproximadamente 3× tiempo real en un teléfono de gama baja (Redmi Note 8T). No requiere ONNX Runtime, ni Python en tiempo de ejecución, ni hilos. Está pensado para despliegues en dispositivos embebidos, DSP y móviles donde el presupuesto de cómputo y memoria es mínimo (63.008 bytes de estado por flujo).

Los pesos son los mismos que los del checkpoint original de DPDFNet; no se ha realizado entrenamiento adicional, solo cuantización INT4-g32 e INT8 por fila. La calidad frente a la referencia FP32 se mide en 30,33 dB de SNR, con WB-PESQ medio de 4,208 y STOI medio de 0,994 sobre dos clips de 8,9 segundos. La licencia es Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de mejora de voz DPDFNet (arquitectura original de Ceva-IP; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible (el modelo original exporta 8,4 MB en FP32; el tamaño de pesos cuantizados es 1.416.872 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en tramas de 10 ms, 16 kHz) |
| Tipos de cuantizacion | INT4-g32 mixto con INT8 por fila (fichero `baseline_mixed_pw3.bin`); export FP32 de referencia (`baseline_fp32.bin`) |
| Idiomas soportados | en (medido sobre un clip de voces en inglés; la tarea es separación de señal, no transcripción) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bin` propietario para el motor C nativo (no safetensors ni GGUF); FP32 de referencia también en `.bin` |

## Arquitectura y entrenamiento

DPDFNet es un modelo de mejora de voz (speech enhancement) desarrollado originalmente por Ceva-IP y exportado como ONNX en FP32. La arquitectura concreta no se detalla en la información disponible; el autor indica que los checkpoints originales estaban pensados para chips DSP embebidos, con 8,4 MB de pesos FP32 recargados por cada trama de 10 ms y cientos de operaciones pequeñas por segundo.

Esta release no entrena nada: toma los pesos originales y los cuantiza (INT4 con grupo de 32 y INT8 por fila), empaquetándolos en un motor C sin dependencias que usa exactamente un núcleo de CPU, sin hilos, sin ONNX Runtime y sin Python en tiempo de ejecución. La innovación técnica está en el empaquetado y el motor de inferencia, no en la red. El coste de calidad de la cuantización se mide como 30,33 dB de SNR frente a la salida FP32 de referencia.

## Capacidades

- Supresión de ruido y separación de voces de fondo en audio a 16 kHz.
- Mejora de señal para pipelines de reconocimiento automático de voz (ASR) y telecomunicaciones.
- Procesamiento en tiempo real con latencia de trama de 10 ms.
- Ejecución en un solo núcleo de CPU, sin hilos ni aceleradores.
- Funcionamiento en dispositivos de gama baja (teléfonos Android, x86_64, Linux, macOS).
- No realiza transcripción, traducción ni generación de texto: es exclusivamente un modelo de mejora de señal.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Preprocesado para ASR en movilidad: el modelo limpia la señal de entrada antes de pasarla a un motor de reconocimiento de voz, mejorando la precisión en entornos ruidosos con un coste de CPU mínimo en el propio dispositivo.
- Llamadas VoIP en dispositivos de gama baja: al procesar a 3× tiempo real en un Redmi Note 8T con un solo hilo, puede integrarse en clientes de llamada sin afectar a la batería ni a la latencia.
- Eliminación de ruido en grabaciones de campo: clips de 8,9 segundos con tráfico y voces de fondo se limpian con 30,33 dB de SNR respecto a la referencia FP32, adecuado para archivos de investigación y transcripción posterior.
- Dispositivos IoT y DSP embebidos: el estado por flujo es de 63.008 bytes y los pesos de 1,4 MB, lo que cabe en microcontroladores y chips de audio con memoria limitada.
- Sistemas de megafonía y videoconferencia en hardware antiguo: al no requerir ONNX Runtime ni Python, se despliega como binario nativo en servidores x86_64 y Linux sin dependencias.
- Aplicaciones Android de accesibilidad: el binario final se ha probado en un Redmi Note 8T con salida concordante a 49,75 dB SNR frente a la build de Apple M5, lo que garantiza portabilidad entre plataformas.
- Limpieza de datasets de audio para entrenamiento: permite filtrar ruido de fondo de corpus de voz a gran escala con un throughput de 38× tiempo real por núcleo en x86_64.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| SNR vs salida FP32 de referencia | 30,33 dB (mejor desfase 0 muestras) | Clip de 8,9 s `scenario1_voices_1_noisy.wav`, Apple M5, pesos cuantizados vs export FP32 |
| WB-PESQ vs salida FP32 de referencia | 4,402 (clip 1) / 4,014 (clip 2), media 4,208 | 2 clips × 8,9 s, 16 kHz, alineados por mejor desfase |
| STOI vs salida FP32 de referencia | 0,9984 / 0,9891, media 0,994 | Mismas condiciones |
| SI-SNR vs salida FP32 de referencia | 30,37 / 23,95 dB, media 27,16 dB | Clip 2 corregido por retardo de 320 muestras (20 ms) |
| Concordancia Redmi Note 8T vs M5 | 49,75 dB SNR | Binario Android final, 11 dic 2026 |
| Concordancia Windows x86_64 vs M5 | 49,71 dB SNR | Binario win64 final, 11 dic 2026 |
| Concordancia Linux x86_64 vs M5 | 49,71 dB SNR | Binario linux final (WSL Ubuntu), 11 dic 2026 |
| Velocidad, 1 núcleo, Apple M5 | 3,6565 ms de CPU por segundo de audio ≈ 273× tiempo real | Medido |
| Velocidad, 1 núcleo, x86 | 38× tiempo real | Windows x86_64, medido |
| WB-PESQ / STOI / SI-SNR en benchmark upstream con referencia limpia | no medido | Los valores upstream (2,87 / 0,914 / 13,84 dB) son de su propio benchmark y no son comparables |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU con pesos de 1,4 MB y estado de 63.008 bytes por flujo.
- GPU recomendadas: no aplica; el motor nativo usa exclusivamente CPU de un solo núcleo.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos teléfonos de gama baja como el Redmi Note 8T.
- Opciones de despliegue: motor C nativo incluido en el repositorio de código `inspirebek/dpdfnet-turbo` (compilación con `make -C native`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 3,6565 ms de CPU por segundo de audio en Apple M5 (273× tiempo real); 38× tiempo real en x86_64 de un solo hilo; aproximadamente 3× tiempo real en Redmi Note 8T con un solo hilo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / trama | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DPDFNet Turbo (este) | 1.416.872 bytes (INT4/INT8) | tramas de 10 ms, 16 kHz | 30,33 dB SNR vs FP32; WB-PESQ medio 4,208 vs FP32 | Apache-2.0 | Hugging Face + repo de código |
| DPDFNet original (Ceva-IP) | 8,4 MB FP32 ONNX (2,8 MB INT8) | tramas de 10 ms, 16 kHz | WB-PESQ 2,87; STOI 0,914; SI-SNR 13,84 dB (benchmark upstream con referencia limpia) | Apache-2.0 | Hugging Face (Ceva-IP/DPDFNet) |
| Otras alternativas de supresión de ruido | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa de calidad entre DPDFNet Turbo y el original no es posible con los datos disponibles: las métricas del original usan referencia limpia y las del Turbo usan la salida FP32 como referencia. La comparación válida es de tamaño (6,1× menor) y velocidad (38× frente a 10× tiempo real en x86 de un solo núcleo).

## Limitaciones y advertencias

- No es un transcriptor: la etiqueta de pipeline `automatic-speech-recognition` puede inducir a error; el modelo solo mejora la señal.
- Solo se ha medido con voces en inglés (`en`); el comportamiento con otros idiomas no está documentado.
- La calidad se ha evaluado sobre dos clips de 8,9 segundos; no hay validación sobre corpus amplios ni sobre dominios de ruido distintos de voces y tráfico.
- El formato de pesos es propietario (`.bin`) y solo funciona con el motor C del repositorio de código; no es compatible con ONNX Runtime, llama.cpp ni otras herramientas estándar.
- No se han publicado métricas WB-PESQ, STOI ni SI-SNR frente a referencia limpia para esta release, por lo que no se puede comparar directamente con el benchmark upstream del modelo original.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto reciente y poco validado por la comunidad.
- Aunque la licencia es Apache-2.0, el uso comercial debe respetar la atribución al proyecto upstream `fast-dpdfnet` y a Ceva-IP, tal como indica el autor.
- El motor no usa hilos: en sistemas con un solo núcleo disponible el rendimiento cae a aproximadamente 3× tiempo real en móviles de gama baja, lo que puede ser insuficiente para aplicaciones de muy baja latencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/inspirebek/dpdfnet-turbo-model
- Repositorio de código del motor nativo: https://huggingface.co/inspirebek/dpdfnet-turbo
- Modelo upstream DPDFNet (Ceva-IP): https://huggingface.co/Ceva-IP/DPDFNet
- Atribución upstream `fast-dpdfnet`: referenciada en el README del repositorio de código (sin URL directa en la información proporcionada)
