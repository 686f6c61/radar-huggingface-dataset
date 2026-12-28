# nativelda/hush-dpdfnet

## Resumen

Hush (DPDFNet) es un paquete de modelos binarios de mejora de voz y eliminación de ruido derivados de [`Ceva-IP/DPDFNet`](https://huggingface.co/Ceva-IP/DPDFNet), convertidos por el usuario `nativelda` al formato propietario HUSH v1, con alineación de 64 bytes, para el denoiser en Go con SIMD y cero dependencias de Soren. El repositorio no contiene pesos estándar de Hugging Face ni un pipeline de transformers, sino cuatro artefactos binarios `.hush` (dos variantes de frecuencia de muestreo y dos niveles de cuantización: fp32 y q8).

Los modelos incluidos son `16k-dpdfnet4` (voz a 16 kHz, 286 tensores) y `48k-dpdfnet8` (audio a 48 kHz, 424 tensores), en versiones fp32 y q8 (cuantización entera de 8 bits aplicada parcialmente: 87/286 y 145/424 tensores Q8, respectivamente). Su relevancia radica en el despliegue de reducción de ruido en tiempo real en CPU sin frameworks de deep learning, con un RTF de 0,564 para la variante 16 kHz a un hilo, y tamaños de binario entre 3,04 MB y 14,58 MB.

La model card no publica información sobre la arquitectura interna más allá del nombre DPDFNet, ni sobre el conjunto de entrenamiento, licencias de los binarios convertidos más allá de la declaración `apache-2.0`, o métricas de calidad de la señal (PESQ, STOI, SDR). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los binarios pueden no estar cargados o que el repositorio está vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (familia de modelos de mejora de voz; estructura interna no detallada en la model card) |
| Parametros totales | No disponible (se indica el numero de tensores: 286 en `16k-dpdfnet4`, 424 en `48k-dpdfnet8`) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (modelo de procesamiento de audio, no de texto) |
| Tipos de cuantizacion | fp32 y q8 (int8 parcial: 87/286 y 145/424 tensores Q8) |
| Idiomas soportados | No disponibles (modelo agnostico al idioma; procesa señal de voz) |
| Licencia | apache-2.0 |
| Formato de pesos | `.hush` (formato binario HUSH v1, alineado a 64 bytes; no se distribuyen safetensors ni GGUF) |

Detalles específicos de los artefactos:

| Archivo | Modelo base | Cuantizacion | Tamano (MB) | Tensores Q8 |
|---|---|---:|---:|---:|
| `dpdfnet4_16k_fp32.hush` | `16k-dpdfnet4` | fp32 | 11,46 | 0/286 |
| `dpdfnet4_16k_q8.hush` | `16k-dpdfnet4` | q8 | 3,04 | 87/286 |
| `dpdfnet8_48k_fp32.hush` | `48k-dpdfnet8` | fp32 | 14,58 | 0/424 |
| `dpdfnet8_48k_q8.hush` | `48k-dpdfnet8` | q8 | 3,85 | 145/424 |

## Arquitectura y entrenamiento

La model card identifica los modelos como DPDFNet, un nombre que sugiere una arquitectura híbrida que combina estimación espectral o filtrado en el dominio de la frecuencia con redes neuronales (los detalles concretos no están descritos en la información disponible). El origen declarado es el repositorio `Ceva-IP/DPDFNet`; el proceso llevado a cabo en este repositorio es de conversión a binarios HUSH v1 con alineación de 64 bytes para su uso por el denoiser de Soren implementado en Go con instrucciones SIMD.

No se proporcionan datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, la función de pérdida, ni si hubo etapas de ajuste fino o post-entrenamiento. Tampoco se detalla qué tensores se cuantizan a int8 en las variantes q8 ni la estrategia de cuantización (por ejemplo, cuantización per-channel o per-tensor). Los benchmarks publicados son únicamente de rendimiento en CPU, no de calidad de la señal.

## Capacidades

- Mejora de voz y eliminación de ruido (denoising) en señal de audio.
- Procesamiento de audio a 16 kHz (`16k-dpdfnet4`) y a 48 kHz (`48k-dpdfnet8`).
- Ejecución en CPU con implementación SIMD, sin dependencias externas más allá del runtime Go de Soren.
- Cuantización parcial a int8 que reduce el tamaño de los binarios un 73 % (16 kHz) y un 74 % (48 kHz) respecto a fp32.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades de thinking.
- No hay soporte declarado de audio bidireccional ni de transcripción; la capacidad es exclusivamente de mejora de señal.

## Casos de uso

- Reducción de ruido en clientes VoIP y videollamadas en el cliente: el modelo `16k-dpdfnet4` puede integrarse en aplicaciones Go para limpiar la señal de micrófono antes de codificar con Opus, manteniendo un RTF de 0,564 a un hilo y un tamaño de binario de 3,04 MB en q8, adecuado para dispositivos de borde.
- Preprocesado de entrada para reconocedores de voz (ASR): aplicar la variante 16 kHz sobre la señal entrante antes de pasarla a un motor de transcripción reduce el ruido de fondo y puede mejorar la tasa de acierto en entornos ruidosos, sin añadir latencias significativas (5,6 ms de media por fragmento en un hilo).
- Limpieza de grabaciones de podcasts y audio a 48 kHz: la variante `48k-dpdfnet8` cubre la frecuencia completa de 48 kHz, por lo que puede aplicarse a locuciones pregrabadas antes de la masterización, con un RTF de 1,586 a un hilo.
- Atención telefónica y centros de contacto: ejecutar el denoiser en el servidor de media dentro de un gateway en Go para limpiar las grabaciones de las conversaciones antes de almacenarlas o de analizarlas con modelos de calidad.
- Procesado por lotes de archivos de audio: con el modo q8 (3,04 MB y 3,85 MB) se pueden desplegar múltiples instancias en el mismo nodo CPU para procesar lotes de grabaciones sin GPU, manteniendo el pico de memoria residente en torno a 313 MB por proceso.
- Integración en dispositivos de audio con recursos limitados: los binarios alineados a 64 bytes y el uso de SIMD permiten cargar el modelo directamente en memoria para su ejecución en sistemas embebidos o gateways de borde sin Python ni frameworks de aprendizaje profundo.
- Como etapa de preprocesado en pipelines de captura de datos: filtrar ruido estacionario (ventiladores, tráfico) antes de construir datasets de voz para entrenamiento posterior.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de rendimiento en CPU. Se midió el tiempo medio, P95, P99, el factor de tiempo real (RTF, donde menor que 1 indica procesamiento más rápido que tiempo real) y el pico de RSS de memoria por proceso.

| Modelo | Hilos | Media (ms) | P95 (ms) | P99 (ms) | RTF | RSS pico (MB) |
|---|---:|---:|---:|---:|---:|---:|
| `16k-dpdfnet4` | 1 | 5,637 | 7,042 | 7,502 | 0,564 | 312,8 |
| `16k-dpdfnet4` | 4 | 7,732 | 12,091 | 14,378 | 0,773 | 313,3 |
| `48k-dpdfnet8` | 1 | 15,864 | 20,003 | 21,538 | 1,586 | 313,4 |
| `48k-dpdfnet8` | 4 | 17,406 | 25,551 | 30,467 | 1,741 | 313,6 |

Observaciones: en ambos modelos, el rendimiento con 4 hilos es peor que con 1 hilo (RTF 0,773 frente a 0,564 en 16 kHz; 1,741 frente a 1,586 en 48 kHz), lo que indica que la paralelización con hilos no aporta beneficio con estas cargas o que existe contención. La variante 48 kHz no alcanza tiempo real con un hilo (RTF 1,586), por lo que en streaming en vivo sería necesaria una ventana mayor de procesamiento o reducir la tasa.

No hay benchmarks de calidad (PESQ, STOI, DNSMOS o WER tras reconocimiento).

## Requisitos de hardware

- No requiere GPU: el despliegue está diseñado para CPU con instrucciones SIMD (conjunto concreto no disponible; los tags indican `simd`).
- Memoria residente medida: aproximadamente 313 MB de pico por proceso para cualquiera de los cuatro modelos; gran parte de ese pico probablemente corresponde al runtime y no al propio modelo.
- Almacenamiento: 3,04 MB (`16k` q8), 11,46 MB (`16k` fp32), 3,85 MB (`48k` q8) y 14,58 MB (`48k` fp32).
- Despliegue: no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (el formato `.hush` es propio y requiere el runtime de Soren en Go). No hay pesos en safetensors ni GGUF.
- Latencia/throughput: con 1 hilo, 5,637 ms de media para 16 kHz y 15,864 ms para 48 kHz; con 4 hilos, 7,732 ms y 17,406 ms respectivamente.
- No cabe en GPU porque no se ha diseñado para ella; en hardware tipo Raspberry Pi o equipos de gama baja, la viabilidad dependerá de la disponibilidad de SIMD (no confirmada en la información disponible).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| `nativelda/hush-dpdfnet` (16 kHz fp32) | DPDFNet convertido a formato HUSH v1 | 11,46 MB | apache-2.0 | Repositorio Hugging Face | RTF 0,564 con 1 hilo |
| `Ceva-IP/DPDFNet` (origen) | DPDFNet nativo | No disponible | No disponible | Repositorio Hugging Face | Modelo original; formato no indicado |
| `nativelda/hush-dpdfnet` (48 kHz fp32) | DPDFNet convertido a formato HUSH v1 | 14,58 MB | apache-2.0 | Repositorio Hugging Face | RTF 1,586 con 1 hilo |

No se dispone de información sobre otros modelos comparables en la información proporcionada; no se han publicado métricas de calidad que permitan comparar con alternativas convencionales de reducción de ruido (por ejemplo, RNNoise o similares).

## Limitaciones y advertencias

- La model card no documenta las métricas de calidad de la señal (PESQ, STOI, SDR), por lo que no es posible evaluar su eficacia frente a otros denoisers con los datos disponibles.
- No se especifica qué fracción de los tensores está cuantizada en las variantes q8 (87/286 y 145/424) ni el impacto de la cuantización en la calidad de salida.
- El rendimiento empeora al pasar de 1 a 4 hilos, por lo que la configuración multiproceso debe validarse antes de usarla en producción.
- La variante de 48 kHz supera el tiempo real con un hilo (RTF 1,586), lo que limita su uso en streaming sin ajustes.
- El formato `.hush` es específico del runtime de Soren en Go; no es compatible con el ecosistema estándar de inferencia (PyTorch, ONNX, llama.cpp) y su uso queda atado a esa implementación.
- El repositorio no declara idiomas soportados ni restricciones de uso comercial más allá de la licencia apache-2.0, aunque los binarios derivan de `Ceva-IP/DPDFNet` y se desconoce el tratamiento de la licencia del modelo original.
- No hay soporte de pipeline de Hugging Face ni scripts de inferencia de referencia documentados.
- El repositorio presenta 0 descargas y 0 likes y un tamaño reportado de 0.0 GB; la disponibilidad efectiva de los binarios no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativelda/hush-dpdfnet
- Modelo original: https://huggingface.co/Ceva-IP/DPDFNet

No se dispone de enlaces adicionales (papers, blogs, demos o repositorios de código) en la información proporcionada.
