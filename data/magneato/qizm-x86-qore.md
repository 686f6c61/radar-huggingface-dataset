# Magneato/QIZM-x86-QORE

## Resumen

QIZM x86-QORE (identificador `Magneato/QIZM-x86-QORE`) es un runtime de inferencia neuronal "bare-metal" publicado por Magneato el 27 de diciembre de 2026 bajo licencia MIT. No es un modelo en el sentido habitual de un checkpoint con transformers estándar: combina un checkpoint cuantizado `Q8_0` (formato propio `.asmbin` v3, `1.54 GiB`) con un motor escrito en NASM y C++26 para ejecución determinista sobre CPU x86-64 con AVX2/F16C, además de una variante pura de 32 bits `i386` con pesos `Q6.6`.

Su propuesta diferencial es la jerarquía de contexto **QORE-8M**: una capa exacta de atención con caché KV en FP16 de 32.768 tokens y una capa "holográfica" comprimida que declara 8.388.608 tokens de contexto virtual sobre 131.072 páginas indexadas, con una huella de arena de memoria declarada de 1.016,44 MiB frente a los 458.752 MiB que requeriría un caché KV FP32 ingenuo de 8M tokens (reducción declarada de 451x). El autor reporta 15,43 tok/s en un ELF64 estático sin libc con 4 hilos y 14,86 tok/s bajo KVM/UEFI.

La relevancia práctica es acotada pero específica: despliegue en CPU sin GPU, arranque desde imagen de disco sellada criptográficamente (BIOS y UEFI, x86-64 y i386) y servidor HTTP compatible con `/v1/chat/completions`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicación recién creada y sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (12 cabezas de consulta / 2 cabezas KV, `head_dim = 128`), 28 capas; este checkpoint híbrido con atención exacta de 32K más una capa de contexto holográfica QORE-8M; la imagen de arranque incluye además un checkpoint recurrente entero `Q6.6` para la variante i386 |
| Parametros totales | No declarado explícitamente. Por geometría de la ficha (D=1.536, FFN=8.960, L=28, V=151.936) el modelo ronda los ~1,6-1,7 mil millones de parámetros, pero no hay cifra oficial publicada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens exactos en FP16 (caché KV nativo); hasta 8.388.608 tokens declarados mediante la capa holográfica QORE-8M |
| Tipos de cuantizacion | `Q8_0` con escalas de bloque en FP16 (x86-64 AVX2), `Q6.6` entero recurrente (variante i386) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.asmbin` v3 (formato propio, no safetensors ni GGUF); tamaños: 1.650.599.684 bytes (1,54 GiB) para el checkpoint Q8_0 y 4,9 GB de repositorio total |

Otros datos técnicos declarados: `rope_theta = 1.000.000,0`, vocabulario de 151.936 tokens, kernels SIMD con `prefetcht0`, `vpmaddubsw`/`vpmaddwd` y desescalado FP16 en AVX2/FMA.

## Arquitectura y entrenamiento

La arquitectura del checkpoint es un transformer clásico (decoder-only) con atención por grupos (GQA) de 12 cabezas de consulta y 2 cabezas de clave/valor de 128 dimensiones por cabeza, 28 capas, dimensión oculta 1.536, FFN de 8.960 y vocabulario de 151.936 entradas. Sobre esa base se añade un mecanismo de contexto en dos niveles: un nivel exacto con caché KV en FP16 acelerado con `F16C` (`vcvtph2ps`/`vcvtps2ph`) y `rope_theta = 1.000.000,0`, sin extrapolación posicional dentro de los 32K, y un nivel comprimido que combina proyecciones Fast Walsh-Hadamard y Rademacher SimHash, bit-planes transpuestos con agrupación en caché (`64x64`, 2.048 bloques), interferogramas de fase de retardo de Wigner de 512 bits y recuperación mediante `POPCNT`.

El motor de cálculo emplea kernels secuenciales `Q8_0 x Q8_0` de recorrido por fila con prefetch hardware/software y reducción horizontal SIMD, y una atención GQA de 128 dimensiones residente en registros (`ymm8..ymm15`) con 4 líneas de caché de prefetch de KV por adelantado. La imagen de disco sellada incluye protección criptográfica: digestión ARX-64 de secciones `.text` (`k64.elf` y `k32.elf`), borrado de cabeceras de sección, comprobaciones de depuración hardware (`DR7`, `RFLAGS.TF`), derivación PBKDF2 de 65.536 rondas con MAC ARX de 64 bits y descifrado CTR ARX-256 en x86-64, y ChaCha-PBKDF de 3.277 permutaciones con ChaCha20 CTR en i386.

No se publican datos de entrenamiento en la información disponible: no hay número de tokens, composición del conjunto de datos, ni referencia a RLHF, DPO u otras fases de ajuste.

## Capacidades

- Generación de texto en inglés con ventana nativa de 32.768 tokens y ventana virtual declarada de 8.388.608 tokens.
- Razonamiento configurable mediante una "role" en la API (`"role":"reasoning"` en el ejemplo de la documentación).
- Atención exacta de largo contexto en FP16 hasta 32K sin extrapolación posicional; recuperación aproximada por bit-planes y `POPCNT` por encima de ese umbral.
- Inferencia puramente en CPU con kernels AVX2/F16C, declarada determinista y de baja latencia.
- Servidor HTTP/SSE con rutas `/`, `/lynx` y `/v1/chat/completions` compatible con el formato OpenAI.
- Validación de texto integrada mediante Hunspell en la imagen Docker.
- Arranque bare-metal en x86-64 (UEFI y BIOS heredado) y en i386 puro, con desbloqueo por frase de paso.
- Ejecución en contenedor OCI sin código fuente (`ubuntu:24.04`).
- No se declara soporte de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente conversacional en inglés sobre CPU sin GPU: el servidor HTTP expone `/v1/chat/completions`, por lo que un cliente compatible con la API de OpenAI puede conectarse directamente y aprovechar la ventana nativa de 32.768 tokens para conversaciones multi-turno largas.
- Procesamiento de documentos extensos con la capa QORE-8M: para tareas donde no se requiere atención exacta (búsqueda de pasajes, resumen de corpus de varios millones de tokens), la capa holográfica permite indexar 131.072 páginas con una arena de 1.016,44 MiB, viable en un servidor de CPU con 4 GB de RAM.
- Despliegue en entornos aislados o de defensa: la imagen `qizm-x86.img` arranca sin sistema operativo con verificación de integridad de secciones y cerrojo por frase de paso, lo que encaja en estaciones de trabajo air-gapped donde no se permite instalar software adicional.
- Sustitución de instancias GPU en tareas de baja concurrencia: con 15,43 tok/s en 4 hilos, el modelo sirve para generación por lotes nocturnos o asistentes internos de baja demanda donde el coste de una GPU no se justifica.
- Compatibilidad con hardware heredado (i386): la variante de 32 bits con checkpoint `Q6.6` permite ejecutar inferencia en máquinas antiguas sin AVX2, algo que no ofrecen los runtimes habituales (llama.cpp, vLLM) sobre versiones de CPU tan antiguas.
- Entorno de pruebas reproducible para investigación en contextos comprimidos: la combinación de Walsh-Hadamard, SimHash y bit-planes con `POPCNT` es un banco de pruebas reproducible para medir la pérdida de calidad frente a atención exacta a partir de 32K tokens.
- Validación ortográfica integrada: el contenedor incluye Hunspell, útil en pipelines de generación donde la calidad superficial del texto en inglés es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni evaluaciones de calidad de contexto largo). Los únicos datos de rendimiento publicados son de velocidad de inferencia:

| Escenario | Configuración | Rendimiento declarado |
|---|---|---|
| Linux ELF64 estático sin libc (39 KiB) | `-t 4` | 15,43 tok/s |
| Bare-metal UEFI sobre KVM (`qemu-system-x86_64 -M q35 -smp 4`) | 4 vCPU | 14,86 tok/s |

| Métrica declarada | Valor |
|---|---|
| Huella de arena QORE-8M | 1.016,44 MiB |
| Caché KV FP32 ingenuo para 8M tokens | 458.752 MiB |
| Reducción de memoria declarada | 451x |
| Entropía del cifrado ARX-256 (64 bits) | 8,000000 bits/byte |
| Entropía del cifrado ChaCha20 (i386) | 7,98991 bits/byte |

## Requisitos de hardware

- VRAM: no aplica; es un runtime de CPU-nativa. La memoria principal estimada parte de los 4 GB que la documentación emplea en la invocación de QEMU (`-m 4096`), más la arena QORE-8M de 1.016,44 MiB si se activa el contexto completo.
- GPU recomendadas: ninguna. El proyecto está diseñado explícitamente para CPU; no se declara soporte CUDA, ROCm ni Metal.
- Cabe en GPU consumer: no aplica. En CPU, la ruta x86-64 exige AVX2 y F16C; la ruta i386 solo requiere modo protegido de 32 bits.
- Opciones de despliegue: imagen OCI (`docker load` del archivo `qizm-qore-cpu-image.tar.gz`, servicio en el puerto 7860), ejecución de la imagen de disco en QEMU con KVM y firmware OVMF, o arranque bare-metal en BIOS/UEFI. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, ni tampoco exportación a GGUF.
- Latencia y throughput: 15,43 tok/s en ELF64 con 4 hilos y 14,86 tok/s en KVM/UEFI con 4 vCPU; no se publica latencia por token ni primera respuesta.
- Verificación de integridad: el repositorio incluye `SHA256SUMS` para todos los binarios descargables.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Licencia | Despliegue | Runtimes estándar |
|---|---|---|---|---|---|---|
| QIZM x86-QORE | Modelo + runtime CPU propio | ~1,6-1,7 B (no declarado) | 32.768 exactos / 8.388.608 holográficos | MIT (solo el repositorio; el checkpoint cuenta con licencia conservadora) | No disponible (sin referencia a este modelo en la comparativa) |
| Llama 3.2 1B / 3B | Transformer open weight | 1,2 B / 3,2 B | 128.000 | Llama 3.2 Community License | llama.cpp, vLLM, Ollama, TGI |
| Gemma 2 2B | Transformer open weight | 2,6 B | 8.192 | Gemma Terms of Use | llama.cpp, vLLM, Ollama |
| Qwen2.5 1.5B | Transformer open weight | 1,5 B | 32.768 | Apache 2.0 | llama.cpp, vLLM, Ollama, TGI |

La comparativa de rendimiento frente a estos modelos no está disponible: el autor no publica evaluaciones de calidad y los únicos datos son de velocidad en su propio runtime. La diferencia estructural es que QIZM no se distribuye en safetensors ni GGUF, por lo que no puede cargarse en los runtimes de la columna derecha sin conversión por parte del autor.

## Limitaciones y advertencias

- No hay datos de entrenamiento publicados (ni tokens, ni composición del dataset, ni fases de ajuste), lo que impide evaluar sesgos, contaminación de benchmarks y cobertura del vocabulario de 151.936 tokens.
- No se han publicado evaluaciones de calidad (perplejidad, MMLU, tareas de código o matemáticas); el rendimiento en tareas reales es desconocido.
- El contexto de 8.388.608 tokens es aproximado y transpuesto, no equivalente a atención exacta. La pérdida de calidad entre los 32.768 tokens exactos y la capa QORE-8M más allá de ese umbral no está cuantificada.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- El formato de pesos `.asmbin` v3 es propietario y el motor es un binario específico de x86-64 AVX2/F16C o i386, por lo que no hay portabilidad a ARM, Apple Silicon ni a runtimes estándar.
- Se exige AVX2 y F16C en la ruta x86-64; procesadores anteriores a Haswell no pueden usar el motor principal.
- La imagen de disco y los binarios emplean ofuscación y sellado: el código y los pesos van cifrados en disco y las cabeceras extraen. Esto dificulta la auditoría de seguridad por terceros, algo relevante para un despliegue en producción.
- La frase de paso de desbloqueo aparece publicada en la propia model card; conviene sustituirla o considerar el cifrado reconstruible por cualquiera que lea la documentación.
- Aspectos operativos de la licencia MIT en lo referente al motor no están claros en la documentación, por lo que conviene aclararlos antes de su uso comercial.
- El repositorio presenta 0 descargas y 0 likes en la fecha de la consulta y una fecha de creación el mismo día de la consulta; no hay evidencia de uso externo ni de mantenimiento continuado.
- El aviso de la model card sobre un portal interactivo referenciado (`Magneato/QIZM-QORE-CPU`) no está verificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Magneato/QIZM-x86-QORE
- Portal interactivo declarado en la model card (no verificado): https://huggingface.co/spaces/Magneato/QIZM-QORE-CPU
- Artefactos citados en el repositorio: `qizm-x86.img`, `qizm-qore-cpu-image.tar.gz`, directorio `container/`, `tsundoku.obliterated.qore.asmbin`, `SHA256SUMS` (todos ellos bajo https://huggingface.co/Magneato/QIZM-x86-QORE/resolve/main/)
- Paper, blog o repositorio adicionales: no disponible en la información proporcionada.
