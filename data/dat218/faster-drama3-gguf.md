# dat218/faster-drama3-GGUF

## Resumen

faster-drama3-GGUF es una cuantización en formato GGUF del modelo de síntesis de voz fishaudio/drama-3, publicada por el usuario dat218 para su uso con el motor de inferencia faster-drama3 (desarrollado por Creeper5261). El modelo base es un sistema text-to-speech con capacidad de clonación de voz y estructura de mezcla de expertos: 40 capas de backbone, 256 expertos por capa y 8 expertos activados por paso. Resuelve el problema de ejecutar TTS de alta fidelidad en hardware de consumo con poca VRAM, mediante un diseño híbrido que mantiene los expertos frecuentes en GPU y ejecuta el resto en CPU en paralelo.

La relevancia actual radica en sus cifras medidas: en un RTX 4060 Laptop con 4 GiB de presupuesto de VRAM, la cuantización Q4_K alcanza 2,06× tiempo real en streaming estable y 1,87× en la petición completa, con un tiempo hasta el primer audio de 168 ms en caliente. En un RTX 4090 bajo Linux llega a 8,09× en streaming y 17,09× combinado con ocho peticiones concurrentes. El repositorio ocupa 65,3 GB y ofrece dos cuantizaciones (Q4_K por defecto y Q8_0 opcional) con licencia Fish Audio Community License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en backbone de 40 capas con 256 expertos por capa (MoE) y 8 expertos activados por paso, más un módulo "Tower" que genera tramas de audio por etapas (C0–C9) |
| Parametros totales | no disponible |
| Parametros activos | 8 de 256 expertos por paso en cada una de las 40 capas del backbone (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (por defecto) y Q8_0 (opcional); el repo incluye un aviso de los expertos enrutados cuantizados específicamente |
| Idiomas soportados | no disponible en la model card (los benchmarks citan lineas en chino e ingles) |
| Licencia | Fish Audio Community License v1.0 (campo `license: other`, con enlace al archivo LICENSE del repo) |
| Formato de pesos | GGUF (ficheros `drama3-Q4_K.gguf` y `drama3-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base fishaudio/drama-3 emplea una arquitectura de mezcla de expertos con 40 capas de backbone y 256 expertos por capa, de los que se seleccionan ocho en cada paso. La cuantización de dat218 mantiene disponibles los 256 expertos, pero el motor faster-drama3 reparte la carga: los expertos frecuentes residen en la GPU y el resto se ejecuta en CPU en paralelo, evitando transferencias de pesos en cada fallo de caché. Además, el motor solapa tramas adyacentes: cuando C0 y C1 están listos, el siguiente paso del backbone puede comenzar mientras el módulo Tower termina C2–C9, manteniendo el orden del audio resultante.

El motor incluye tres optimizaciones adicionales orientadas a inferencia en producción: caché del audio codificado y del estado de prefijo de una referencia de voz reutilizable entre líneas, historial de generación y estado de muestreo independientes por petición, y compartición de pesos entre sesiones. Los benchmarks publicados se realizaron con el modo SSD desactivado y la variante "compact Tower". No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO al modelo base.

## Capacidades

- Text-to-speech con clonación de voz (voice cloning): acepta referencias de voz reutilizables entre peticiones.
- Streaming de audio en tiempo real con latencias de primer paquete de decenas de milisegundos en GPU de gama alta (33 ms en RTX 4090).
- Generación de voz sin referencia de voz (los benchmarks principales se ejecutaron sin referencia).
- Multi-hilo: soporta múltiples sesiones concurrentes compartiendo el mismo modelo (hasta ocho streams concurrentes en RTX 4090).
- Reproducción multilingüe implícita en los benchmarks (chino e inglés), aunque no se publica lista oficial de idiomas.
- Compatibilidad con Windows y Linux (incluido WSL2), con instalación mediante pip (`pip install faster-drama3`).
- Modo "compact Tower" para reducir el consumo de VRAM, y limitación configurable del presupuesto de VRAM (`--vram-mib`).

## Casos de uso

- **Asistentes de voz en portátil**: con un RTX 4060 Laptop de 8 GB y 4 GiB de presupuesto de VRAM, Q4_K mantiene 2,06× tiempo real en streaming y 168 ms hasta el primer audio, suficiente para un asistente conversacional local sin latencia perceptible.
- **Servicio de TTS multiusuario**: en RTX 4090 con Linux, el motor alcanza 17,09× combinado con ocho streams largos concurrentes (716 ms de mediana hasta el primer audio), lo que permite servir a varios usuarios desde una sola GPU.
- **Atención al cliente automatizada con voces recurrentes**: la caché de estado de prefijo y de audio codificado de referencias de voz reduce el coste de reutilizar la misma voz en cada respuesta; en el benchmark de ocho sesiones rotando voces cacheadas se obtuvo 87 ms de mediana hasta el primer audio y 15,03× combinado.
- **Generación de audiolibros o contenido bajo demanda**: la generación completa de una línea (por ejemplo, "The last train leaves at seven.") se ejecuta en pocas centenas de milisegundos en hardware de consumo, lo que hace viable la síntesis por lotes desde un portátil.
- **Pipelines de doblaje o localización**: la capacidad de clonar voces y alternar idiomas (chino e inglés en los benchmarks) permite generar pistas de audio para múltiples idiomas manteniendo la identidad vocal.
- **Agentes conversacionales integrados en aplicaciones de escritorio**: el paquete `faster-drama3` se instala mediante pip en Windows y Linux; la CLI `fd3 generate` permite invocar el modelo desde scripts o desde un proceso de aplicación.
- **Prototipado con presupuesto de memoria estricto**: el parámetro `--vram-mib 4096` permite fijar el límite de VRAM; el modelo está pensado para entornos donde no hay margen para un TTS en GPU completo.

## Benchmarks y rendimiento

Rendimiento de Q4_K en un solo stream (benchmarks del motor faster-drama3, según la model card):

| GPU · SO | Plan de GPU | Petición completa | Stream estable | Primer audio | VRAM extra |
|---|---:|---:|---:|---:|---:|
| RTX 4060 Laptop · Windows | 4 GiB | 1,87× | 2,06× | 168 ms | 3.938 MiB |
| RTX 4060 Laptop · Windows | 6 GiB | 2,10× | 2,30× | 163 ms | 5.973 MiB |
| RTX 4060 Laptop · WSL2 | 4 GiB | 1,83× | 1,99× | 181 ms | 3.970 MiB |
| RTX 4060 Laptop · WSL2 | 6 GiB | 2,01× | 2,19× | 165 ms | 5.996 MiB |
| RTX 4090 · Linux | Residente en GPU | 7,55× | 8,09× | 33 ms | 20.797 MiB |

Comparativa Q4_K frente a Q8_0 en RTX 4060 Laptop · Windows (mismo build y mismo Turbo Tower):

| Presupuesto VRAM | Expertos enrutados | Petición completa | Estable | Primer PCM | Dos streams combinados |
|---|---:|---:|---:|---:|---:|
| 4 GiB | Q4_K | 1,99× | 2,19× | 143 ms | 2,27× |
| 4 GiB | Q8_0 | 1,37× | 1,54× | 205 ms | 1,61× |
| 6 GiB | Q4_K | 2,15× | 2,37× | 142 ms | 2,46× |
| 6 GiB | Q8_0 | 1,53× | 1,73× | 209 ms | 1,83× |

Rendimiento con modelo compartido y peticiones concurrentes:

| GPU · SO | Carga | Throughput combinado | Mediana hasta primer audio |
|---|---|---:|---:|
| RTX 4060 Laptop · Windows | Dos streams, 4 GiB, RC4 | 2,19× | 228 ms |
| RTX 4090 · Linux | Ocho tomas largas concurrentes | 17,09× | 716 ms |
| RTX 4090 · Linux | Ocho sesiones rotando voces cacheadas | 15,03× | 87 ms |

Notas de la medición: 1× significa tiempo real; la petición completa incluye el procesamiento del prompt hasta el último paquete de audio; el stream estable comienza tras el primer paquete; el primer audio es la mediana en caliente; la VRAM extra es el pico de la tarjeta muestreado sobre la línea base. Las pruebas se realizaron con nueve peticiones en caliente (dos líneas en chino y una en inglés) sin referencia de voz. No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K porque el modelo es de TTS.

## Requisitos de hardware

- **VRAM estimada**: 3.938 MiB de VRAM extra con presupuesto de 4 GiB (Q4_K, RTX 4060 Laptop); 5.973 MiB con presupuesto de 6 GiB; 20.797 MiB en modo residente en GPU (RTX 4090). Con Q8_0 los requisitos son mayores: la model card indica que 8 de 12 peticiones Q8_0 "hot" se atascaron con 6 GiB en Windows, mientras que con Q4_K no se atascó ninguna.
- **GPU recomendadas**: RTX 4060 Laptop (8 GB), RTX 4090 (Linux) son las gamas con datos medidos. Se esperan GPU con drivers NVIDIA compatibles en Windows y Linux x86-64; la model card no lista otras tarjetas.
- **Cabe en GPU de consumo**: sí, en una GPU de portátil de 8 GB con presupuesto de 4 GiB. El requisito de RAM del sistema fue de 48 GB en las pruebas, aunque no se indica si es imprescindible o solo la configuración de prueba.
- **Opciones de despliegue**: el paquete oficial `faster-drama3` (pip y ZIP 0.1.0 para Windows), CLI `fd3` y servidor HTTP; no se mencionan soporte en vLLM, Ollama ni llama.cpp en la model card, aunque el formato es GGUF.
- **Latencia y throughput**: primer audio de 33 ms en RTX 4090 y 142–168 ms en RTX 4060 Laptop; throughput de 2,06× a 8,09× tiempo real en stream y de 15,03× a 17,09× con ocho sesiones concurrentes en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faster-drama3-GGUF (este) | no disponible (MoE 256 expertos, 40 capas) | no disponible | 2,06× tiempo real en RTX 4060 Laptop 4 GiB; 8,09× en RTX 4090 | Fish Audio Community License v1.0 | Hugging Face, pip y ZIP |
| fishaudio/drama-3 (modelo base) | no disponible | no disponible | no disponible | Fish Audio Community License v1.0 | Hugging Face |
| Otras opciones de TTS cuantizadas en GGUF | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información disponible es el propio modelo base fishaudio/drama-3, del que esta versión GGUF es una cuantización optimizada para inferencia de baja VRAM mediante el motor faster-drama3.

## Limitaciones y advertencias

- **Licencia restrictiva**: la Fish Audio Community License v1.0 (etiquetada como `other`) no es una licencia de código abierto estándar; es necesario revisar el archivo LICENSE antes de cualquier uso comercial. La model card no detalla las restricciones.
- **Cambio en la salida al cambiar cuantización**: la model card advierte de que cambiar entre Q4_K y Q8_0 puede alterar los códigos generados y la duración del audio, incluso con el mismo prompt y semilla.
- **Calidad de Q8_0 insuficiente en 4–6 GiB**: en el caso Q8_0, 205 ms medianos hasta el primer PCM y proporción de peticiones atascadas al 6 GiB sugieren que Q8_0 no es adecuado para entornos con memoria limitada; la propia model card recomienda Q4_K para dos voces en vivo en portátil.
- **Idiomas no documentados oficialmente**: la model card no publica lista de idiomas soportados; las pruebas solo citan chino e inglés, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- **Naturaleza generativa de audio**: se trata de un modelo de TTS, por lo que no se aplican métricas estándar de LLM; no hay evidencia publicada sobre sesgos del modelo base ni sobre riesgo de alucinación en texto (no aplica).
- **Dependencia del motor**: las cifras de rendimiento dependen de faster-drama3 y de flags específicos (`--compact-tower`, `--vram-mib`); no se documenta el comportamiento en otros runners GGUF.
- **No se indica si se requiere internet o token de Hugging Face**: la model card afirma que no hace falta cuenta ni token para descargar, pero la verificación de integridad SHA-256 es manual.
- **Exactitud de las cifras**: los benchmarks se realizaron con builds anteriores del modelo base, los tiempos de carga y escritura de ficheros quedan excluidos, y no se reportan varianzas ni número de repeticiones más allá de las nueve peticiones en caliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dat218/faster-drama3-GGUF
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Repositorio GitHub de faster-drama3: https://github.com/Creeper5261/faster-drama3
- Guía en chino: https://github.com/Creeper5261/faster-drama3/blob/main/README.zh-CN.md
- Documentación de benchmarks: https://github.com/Creeper5261/faster-drama3/blob/main/docs/benchmark.md#q4_k-and-q8_0-routed-experts
- Documentación del runtime: https://github.com/Creeper5261/faster-drama3/blob/main/docs/runtime.md#q8_0-routed-experts
- Demos en Spaces (Windows, Linux y fuente): https://huggingface.co/spaces/dat218/faster-drama3
- Release 0.1.0 (ZIP Windows): https://github.com/Creeper5261/faster-drama3/releases/tag/v0.1.0
- Fichero Q4_K: https://huggingface.co/dat218/faster-drama3-GGUF/resolve/main/drama3-Q4_K.gguf?download=true
- Fichero Q8_0: https://huggingface.co/dat218/faster-drama3-GGUF/resolve/main/drama3-Q8_0.gguf?download=true
- Sumas SHA-256: https://huggingface.co/dat218/faster-drama3-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/dat218/faster-drama3-GGUF/blob/main/LICENSE
- Aviso legal (Notice): https://huggingface.co/dat218/faster-drama3-GGUF/resolve/main/Notice
