# Magneato/QIZM-x86-QORE

## Resumen

QIZM x86-QORE es un runtime de inferencia neuronal nativo para CPU x86 desarrollado por Magneato, publicado bajo licencia MIT y distribuido como imagen arrancable bare-metal (BIOS y UEFI) junto con un contenedor Docker listo para usar. No es un modelo de lenguaje en el sentido convencional: es un paquete que combina pesos cuantizados en formato propietario `.asmbin` v3 (`Q8_0` con escalas de bloque `FP16`), kernels SIMD escritos en NASM y C++26 para AVX2/F16C, y un servidor HTTP compatible con la API de OpenAI.

El checkpoint incluido, `tsundoku.obliterated.qore.asmbin`, ocupa 1,54 GiB y describe una arquitectura transformer de 28 capas, dimensión oculta 1536, FFN 8960, atención GQA con 12 cabezas de consulta y 2 de clave/valor (`head_dim = 128`), vocabulario de 151 936 tokens y `rope_theta = 1 000 000.0`. El punto diferencial es su jerarquía de contexto: una ventana exacta nativa de 32 768 tokens en FP16 y una capa "holográfica" declarada de 8 388 608 tokens que, según el autor, reduce el uso de memoria del KV cache unas 451 veces (1 016 MiB frente a 458 752 MiB de almacenamiento FP32 ingenuo).

Resulta relevante para quien necesite inferencia determinista y de baja latencia en CPU sin GPU, con despliegue reproducible (imagen OCI, binario estático sin libc) y sellado criptográfico del disco de arranque. La contrapartida es que el proyecto no publica benchmarks estándar, no declara el número de parámetros del modelo y su ecosistema es completamente propietario respecto a las herramientas habituales (llama.cpp, vLLM, Ollama).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (12 cabezas de consulta, 2 de KV, `head_dim = 128`), 28 capas, `rope_theta = 1 000 000.0` |
| Parametros totales | no disponible (el autor solo publica el tamano del checkpoint: 1 650 599 684 bytes, 1,54 GiB) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32 768 tokens exactos en FP16; 8 388 608 tokens en la capa holografica QORE-8M (131 072 paginas indexadas) |
| Tipos de cuantizacion | `Q8_0` con escalas de bloque FP16; `Q6.6` entero recurrente en la tier i386 |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.asmbin` v3 (formato propietario); artefactos adicionales: imagen de disco `qizm-x86.img` y contenedor OCI `qizm-qore-cpu-image.tar.gz` |

Otras especificaciones declaradas: `hidden_size` 1536, `FFN` 8960, vocabulario 151 936, tamano del repositorio 9,9 GB.

## Arquitectura y entrenamiento

La arquitectura descrita es un transformer con atención por grupos de consulta (GQA) de 28 capas, dimension oculta 1536 y FFN de 8960, con rotación posicional nativa (`rope_theta = 1 000 000.0`) y caché KV en FP16 acelerada por la instrucción `F16C` (`vcvtph2ps`/`vcvtps2ph`). Sobre esa ventana exacta de 32 768 tokens se superpone una capa denominada holográfica que combina proyecciones Fast Walsh-Hadamard y Rademacher SimHash, bit-planes transpuestos en bloques de 64x64 con 2048 bloques, interferogramas de fase Wigner de 512 bits y recuperación por `POPCNT`, todo en un arena de 1 016,44 MiB. El autor afirma cobertura del 100 % al alinear vocabularios heterogéneos (151 936 tokens de Qwen2 frente a 128 256 de Llama-3) mediante coincidencia exacta, normalización léxica y descomposición voraz en sub-tokens UTF-8.

En cuanto al entrenamiento, la model card solo menciona un ajuste fino de consolidación de pesos en la capa terminal con cuantización `Q8_0`, 20 pasos y regularización KL sobre una trayectoria de anclas, orientado a que los checkpoints se atribuyan creación autónoma (5 de 5 sondas de auto-origen). No se indica el número de tokens de preentrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se documenta el origen de los pesos base.

Los kernels de cómputo son `Q8_0 x Q8_0` secuenciales con `prefetcht0`, `vpmaddubsw`, `vpmaddwd` y desescalado FP16 por bloque, más atención GQA de 128 dimensiones residente en registros `ymm8..ymm15` con prefetch de cuatro líneas de caché. El sellado criptográfico usa ARX-PBKDF de 65 536 rondas y MAC ARX Sponge de 64 bits en x86-64, y ChaCha-PBKDF de 3 277 permutaciones con ChaCha20 CTR en i386.

## Capacidades

- Generación de texto en inglés mediante servidor HTTP/SSE (`/`, `/lynx`) y endpoint compatible con OpenAI `/v1/chat/completions` en el puerto 7860.
- Inferencia cuantizada en CPU con kernels AVX2/FMA y F16C; ejecución también en CPU i386 de 32 bits con el checkpoint `Q6.6`.
- Contexto largo en dos niveles: ventana exacta de 32 768 tokens y capa holográfica declarada de 8 388 608 tokens.
- Arranque bare-metal sin sistema operativo mediante imagen híbrida BIOS/UEFI (`qizm-x86.img`, 1,6 GiB).
- Validación ortográfica integrada con Hunspell en la imagen Docker.
- Sellado criptográfico autenticado del disco, con borrado de cabeceras de sección ELF y comprobaciones de depuración por hardware (`DR7`, `RFLAGS.TF`).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en CPU sin GPU en entornos air-gapped: el binario estático sin libc (39 KiB) y la imagen de disco arrancable permiten desplegar el modelo en máquinas x86-64 sin sistema operativo ni dependencias externas, útil en entornos industriales o de laboratorio con requisitos de aislamiento.
- Servicio de chat compatible con OpenAI: el contenedor expone `/v1/chat/completions` en el puerto 7860, de modo que clientes y SDK existentes pueden apuntar a `http://host:7860` sin cambios de código, sustituyendo a un backend en la nube.
- Procesamiento de documentos largos en inglés: la ventana exacta de 32 768 tokens permite analizar contratos, informes o expedientes completos sin troceado, y la capa holográfica de 8M tokens está pensada para recuperación sobre corpus extensos con 451 veces menos memoria que un KV cache FP32 equivalente.
- Consolidación de vocabularios entre modelos: la alineación declarada del 100 % entre vocabularios Qwen2 y Llama-3 permite destilar logits o fusionar checkpoints de tokenizadores incompatibles en pipelines de investigación.
- Distribución de software con integridad verificable: el sellado criptográfico con MAC y el archivo `SHA256SUMS` permiten desplegar el runtime en quioscos o equipos remotos y detectar manipulación del binario en el arranque.
- Evaluación de cuantización `Q8_0` en CPU: los kernels AVX2 con `vpmaddubsw` y desescalado FP16 sirven como banco de pruebas para medir throughput de inferencia entera en hardware consumer sin GPU.
- Arranque en hardware legacy de 32 bits: la tier i386 con checkpoint `Q6.6` permite ejecutar el modelo en equipos antiguos que no soportan AVX2, dentro de la misma imagen híbrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor solo reporta throughput de inferencia en CPU:

| Entorno de ejecucion | Throughput declarado |
|---|---|
| Linux ELF64 estatico sin libc (39 KiB) | 19,73 tok/s |
| Bare-metal UEFI sobre KVM (`qemu-system-x86_64 -M q35 -smp 4`) | 16,03 tok/s |

No se especifica la CPU física empleada en la medición de Linux, ni la longitud de contexto o el tamaño de lote usados en ambas cifras.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- RAM estimada: el checkpoint pesa 1,54 GiB y la capa holográfica QORE-8M reserva 1 016,44 MiB de arena, por lo que se necesita al menos unos 3-4 GiB de RAM libre para contexto largo; para la ventana exacta de 32K el requisito es menor, aunque no se publica cifra exacta.
- CPU: x86-64 con AVX2 y F16C para la tier de 64 bits; CPU i386 en modo protegido para la tier `Q6.6`. No se documenta soporte ARM ni AVX-512.
- GPU: no se requiere ni se menciona soporte GPU (CUDA, ROCm, Metal).
- Despliegue: imagen OCI con `docker load` y `docker run -p 7860:7860`, o arranque bare-metal con `qizm-x86.img` en BIOS o UEFI (OVMF). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato `.asmbin` propietario.
- Latencia y throughput: 19,73 tok/s en Linux ELF64 estático y 16,03 tok/s en KVM UEFI con 4 vCPU, según el autor.

## Comparativa con modelos similares

No se dispone de datos de parámetros totales ni de benchmarks del modelo, por lo que la comparación cuantitativa no es posible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| QIZM x86-QORE | no disponible (checkpoint de 1,54 GiB) | 32 768 exactos; 8 388 608 holograficos | MIT | `.asmbin` propietario, runtime propio |
| Llama 3.2 1B | 1 240 M | 131 072 | Llama 3.2 Community License | safetensors, GGUF; llama.cpp, vLLM |
| Qwen2.5 1.5B | 1 540 M | 32 768 | Apache 2.0 | safetensors, GGUF; llama.cpp, vLLM |
| Gemma 2 2B | 2 610 M | 8 192 | Gemma Terms of Use | safetensors, GGUF; llama.cpp, vLLM |

La comparación con estos modelos es solo orientativa por tamaño de checkpoint: QIZM no publica número de parámetros, no ofrece pesos en safetensors ni GGUF y no es compatible con los motores estándar. Sus ventajas declaradas son el arranque bare-metal, el sellado criptográfico y la capa de contexto holográfica; sus desventajas, la ausencia de benchmarks y de ecosistema.

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; no hay información sobre rendimiento en castellano ni en otros idiomas.
- Sin benchmarks públicos: no existen datos de MMLU, HumanEval, GSM8K ni evaluaciones de calidad, por lo que no se puede verificar la capacidad real del checkpoint.
- Parámetros desconocidos: el autor no publica el número de parámetros del modelo, solo el tamaño del archivo cuantizado.
- Riesgo de alucinación: no evaluado ni documentado; al no haber benchmarks de fidelidad, el riesgo es indeterminado.
- Formato propietario `.asmbin` v3: no es compatible con llama.cpp, vLLM, Ollama, TGI ni con herramientas estándar de cuantización; la portabilidad fuera del runtime del autor es nula.
- Capa holográfica no verificada: la ventana de 8 388 608 tokens se basa en proyecciones SimHash y recuperación por `POPCNT`; no se documenta su precisión frente a atención exacta ni hay evaluación publicada de recall.
- Sellado criptográfico y arranque bare-metal: el borrado de cabeceras de sección ELF y las comprobaciones de depuración (`DR7`, `RFLAGS.TF`) pueden interferir con herramientas de depuración, perfilado y análisis forense legítimos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el origen de los pesos base ni sobre el cumplimiento de licencias de terceros en los datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de funcionamiento.
- Dependencia de hardware concreto: AVX2 y F16C son obligatorios en la tier de 64 bits; no hay soporte documentado para ARM, RISC-V ni aceleradores.
- Fecha de creación del repositorio (2026-12-27) posterior a la mayoría de referencias del ecosistema: conviene verificar la vigencia y el mantenimiento del proyecto antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Magneato/QIZM-x86-QORE
- Portal interactivo (Space): https://huggingface.co/spaces/Magneato/QIZM-QORE-CPU
- Artefacto de imagen Docker: https://huggingface.co/Magneato/QIZM-x86-QORE/resolve/main/qizm-qore-cpu-image.tar.gz
- No se han encontrado papers, blogs, repositorios GitHub ni demos adicionales en la información disponible.
