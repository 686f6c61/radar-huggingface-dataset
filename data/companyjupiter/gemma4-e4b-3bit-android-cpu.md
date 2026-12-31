# companyjupiter/Gemma4-E4B-3bit-Android-CPU

## Resumen

Jupiter Offline — Universal Android ARM64 CPU Edition es un paquete de inferencia en dispositivo, distribución no oficial de la comunidad (Team Jupiter), del modelo text-only Gemma 4 E4B reconstruido a partir del checkpoint original `google/gemma-4-E4B-it` en BF16 (15,99 GB). No está afiliado ni respaldado por Google ni por Samsung. Su objetivo es ejecutar el modelo íntegramente en CPU ARM64 de teléfonos Android 8.0+ (API 26+), sin NPU, GPU ni runtime externo (ni LiteRT-LM ni llama.cpp), mediante un motor propio de 225 KB y 369 KB de APK.

La arquitectura conserva la estructura del checkpoint original de Gemma 4 E4B: aproximadamente 8.000 millones de parámetros totales, con un núcleo de cómputo activo de unos 4,5B parámetros y unos 3,5B en embeddings por capa (PLE, Per-Layer Embeddings) y vocabulario. El núcleo activo se cuantiza a PhaseGPTQ INT4 (2,09 GB residentes en RAM) y los embeddings se mantienen en INT8 sobre disco con `mmap` (3,56 GB), lo que deja el footprint activo en unos 2,20 GB de `VmRSS`.

La relevancia actual radica en el equilibrio entre calidad, tamaño y velocidad: según el autor, la actualización del 31 de diciembre de 2026 desde 3-bit MLP a PhaseGPTQ INT4 reduce la KL de vocabulario completo de 0,300 a 0,066 (4,55× mejor), sube el Top-1 en 9,69 puntos hasta el 92,37 % y acelera la decodificación sostenida un 23,1 % en Galaxy S26, alcanzando 66,96 tok/s con `i8mm` y 43,62 tok/s con `dotprod`. El repositorio ocupa 9,4 GB y la descarga total de los 8 ficheros de modelo es de 5,85 GB (~5,8 bpw sobre los 8B parámetros), con una licencia declarada Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E4B; núcleo de cómputo de 42 capas con PLE (Per-Layer Embeddings) y embeddings de vocabulario |
| Parametros totales | ~8.000 millones (~8,0B) |
| Parametros activos | ~4,5B (núcleo de cómputo activo); ~3,5B en embeddings + PLE + vocabulario, consultados por token |
| Longitud de contexto | No disponible en la documentación proporcionada |
| Tipos de cuantizacion | PhaseGPTQ INT4 (FWHT-256 + offline D=±1 Fold + Slim/GPTAQ Q4_G128) para el núcleo; INT8 para embeddings y PLE; head de 64K (172 MB); MTP drafter de 28 MB; vocabulario 9 MB |
| Idiomas soportados | No disponible (la model card indica text-only y paquete multilingüe citado en transcripciones en coreano; los idiomas declarados en el repositorio figuran como no disponibles) |
| Licencia | Apache 2.0 (licencia declarada en el repositorio; el modelo base pertenece a Google) |
| Formato de pesos | Paquete propio de 8 ficheros descargados por la app APK; el núcleo se denomina `model/e4b_core.bin`; no se usa safetensors ni GGUF en esta distribución |

## Arquitectura y entrenamiento

El modelo reconstruye el checkpoint BF16 original `google/gemma-4-E4B-it` (15,99 GB) separando dos bloques con estrategias de cuantización distintas: los 42 capas del núcleo de cómputo (~4,5B parámetros), que se cuantizan a PhaseGPTQ INT4 (2,09 GB residentes en RAM), y el conjunto de embeddings + PLE + vocabulario (~3,5B), que se preserva en INT8 (3,56 GB) sobre disco y se mapea en memoria con `mmap`. A ello se suman 0,20 GB para head de 64K, drafter MTP y vocabulario. La suma total es de 5,85 GB (~5,8 bpw) frente a los 15,99 GB originales.

La innovación técnica reciente es la sustitución del esquema 3-bit MLP por PhaseGPTQ INT4 con transformada FWHT-256, plegado offline D=±1 y cuantización Slim/GPTAQ Q4_G128. El autor reporta una reducción de 4,55× en la KL de vocabulario completo (de 0,300 a 0,066) y una mejora de 9,69 puntos en Top-1 hasta el 92,37 % (media de 3 semillas), sin cambios en el APK ni en los binarios. La decodificación utiliza un drafter MTP de 28 MB (K=3, precisión media 2,17 tokens) para acelerar la generación especulativa, y el motor selecciona automáticamente entre tres niveles de ISA ARM64 (`i8mm`, `dotprod`, `NEON`) según `/proc/cpuinfo`, con tres binarios PIE que enlazan únicamente `libc.so` y `libdl.so`.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Esta distribución se limita a cuantizar y empacar el checkpoint existente; no describe un proceso de reentrenamiento.

## Capacidades

- Generación de texto en dispositivo, íntegramente offline tras la descarga inicial.
- Ejecución en CPU ARM64 pura: sin GPU ni NPU, con selección automática de ISA (`i8mm`, `dotprod`, `NEON`).
- Decodificación acelerada con MTP drafter (opcional, se puede desactivar; con drafter OFF el baseline medido es de 22,73 tok/s en Galaxy S26).
- Privacidad por diseño: la app solo usa el permiso `INTERNET` para la descarga inicial de 5,85 GB; los binarios no contienen símbolos `socket`, `connect` ni `execve`.
- Descarga reanudable con HTTP Range y barras de progreso de porcentaje y MB/s.
- Carga en caliente muy rápida: 0,13 s en Galaxy S26 y 0,09 s en Galaxy S21.
- Modo avión funcional una vez completada la descarga.
- Compatibilidad con Android 8.0 o superior (API 26+), arquitectura `arm64-v8a`, 4 GB de RAM recomendados y ~6 GB de almacenamiento libre.
- Texto-only: la distribución no incluye capacidades multimodales (visión o audio), a diferencia del paquete `.litertlm` de Google AI Edge Gallery.

## Casos de uso

- Asistente personal offline en teléfono: el modelo corre en modo avión con 2,20 GB de RAM activa y 50,4 tok/s en Galaxy S26 (32t, MTP ON), adecuado para respuestas conversacionales en local sin enviar datos a servidores ni depender de conectividad.
- Chat con contexto y registro privado: la ausencia de `socket`/`connect`/`execve` en los binarios y la falta de telemetría hacen que el modelo sea apropiado para aplicaciones sensibles (notas personales, salud, trabajo), siempre que el almacenamiento se considere seguro.
- Asistencia en zonas sin cobertura: el paquete funciona íntegramente en modo avión (verificado en Galaxy S21 con 13,05–13,54 tok/s y 0,09 s de carga), por lo que encaja en escenarios de campo o viaje sin conectividad.
- Resúmenes y extracción de información en dispositivo: para documentos cortos introducidos manualmente, el costo de 2,20 GB de RAM y la carga en 0,13 s permiten un uso interactivo repetido dentro de una app Android.
- Pruebas y desarrollo de apps Android: el APK de 369 KB con descarga automática de modelos sirve como base para integrar un LLM local en toy apps, prototipos o demos sin empaquetar 15 GB de pesos.
- Generación de texto en dispositivos de gama media (2019–2021): en Galaxy S21 (Exynos 2100, 2021) se sostienen 13,05–13,54 tok/s, lo que permite completar respuestas cortas en un tiempo interactivo aceptable.
- Auditoría de privacidad y cumplimiento: la combinación de Apache 2.0, binarios sin llamadas de red y ausencia de servidor hace del paquete un candidato para entornos con requisitos estrictos de tratamiento local de datos, sujeto a las restricciones de la licencia de Gemma 4 base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos resultados reportados son métricas de cuantización y de rendimiento de inferencia.

| Metrica | 3-bit MLP (anterior) | PhaseGPTQ INT4 (actual) |
|---|---|---|
| KL de vocabulario completo | 0,300 | 0,066 (4,55× mejor) |
| Top-1 | 82,68 % (inferido) | 92,37 % (+9,69 %p, 3 semillas) |
| Decodificación sostenida Galaxy S26 (3 rondas) | baseline | +23,1 % |
| Tamano del núcleo | no aplica | 2,09 GB |
| Tamano total | no disponible | 5,85 GB |

| Dispositivo | ISA | Decodificación | Carga en caliente |
|---|---|---|---|
| Galaxy S26 (32t, MTP ON) | `i8mm` | 50,43 tok/s | 0,13 s |
| Galaxy S26 (80t, MTP ON) | `i8mm` | 47,48 tok/s | 0,13 s |
| Galaxy S26 (MTP OFF) | `i8mm` | 22,73 tok/s | 0,13 s |
| Galaxy S26 (sostenido) | `i8mm` | 66,96 tok/s | no disponible |
| Galaxy S26 (sostenido) | `dotprod` | 43,62 tok/s | no disponible |
| Galaxy S26 (sostenido) | `NEON` | 14,08 tok/s | no disponible |
| Galaxy S21 (2021, modo avión) | no disponible | 13,05–13,54 tok/s | 0,09 s |

El autor indica que la coincidencia de tokens entre las tres ISA es del 100 % exacta y que el drafter MTP (K=3) acierta una media de 2,17 tokens por paso.

## Requisitos de hardware

- VRAM/RAM: no se usa GPU; se requiere RAM para el núcleo en memoria (2,20 GB de `VmRSS` activos) y ~6 GB de almacenamiento libre para los 8 ficheros de modelo (5,85 GB).
- CPU: ARM64 (`arm64-v8a`), Android 8.0 o superior. Los mejores resultados se obtienen con ARMv8.6+ (`i8mm`: Snapdragon 8 Gen 1+, Exynos 2200+, Dimensity 9000+, Tensor G2+), con soporte intermedio en ARMv8.2+ (`dotprod`: Snapdragon 855/865/888, Exynos 990/2100) y funcionamiento básico por `NEON`.
- Consumer: sí, en teléfonos Android de gama media y alta. No se menciona soporte para escritorio, servidores, RTX 4090/A100/H100 ni GPU.
- Despliegue: exclusivamente mediante el APK de 369 KB `TJ_E4B_Public.apk` (versión `TJ_E4B_Public`); no hay soporte declarado para vLLM, llama.cpp, Ollama, TGI u otros motores.
- Latencia y throughput: según las cifras del apartado anterior. El APK recomienda Wi-Fi y progreso con reanudación HTTP Range para la descarga inicial.

## Comparativa con modelos similares

| Aspecto | `google/gemma-4-E4B-it` (BF16) | Google AI Edge Gallery (`LiteRT-LM`) | Este release (`TJ_E4B_Public`) |
|---|---|---|---|
| Paquete en disco | 15,99 GB (`model.safetensors`) | 3,49 GB (`gemma-4-E4B-it.litertlm`, GPU 3,36 GB) | 5,85 GB (8 ficheros, PhaseGPTQ INT4) |
| Núcleo activo (~4,5B) | ~9 GB BF16 | INT4 (~2,24 GB) | 2,09 GB PhaseGPTQ INT4 |
| Embeddings + PLE (~3,5B) | ~7 GB BF16 | Comprimido en bundle multimodal | 3,56 GB INT8 (`mmap`) + 0,20 GB head/drafter/vocab |
| RAM activa | ~18–19 GB | ~1,5–2,5 GB | ~2,20 GB |
| Runtime | PyTorch/Transformers | LiteRT-LM | 225 KB binario propio; sin runtime externo |
| Backend | GPU de escritorio | GPU | CPU ARM64 pura |
| Capacidades | Texto (según checkpoint) | Multimodal | Text-only |
| Licencia | Gemma 4 (Google) | LiteRT-LM / Gemma | Apache 2.0 declarada |
| Estado de soporte | Oficial | Oficial | No oficial (comunidad) |

## Limitaciones y advertencias

- Distribución no oficial de la comunidad (Team Jupiter); no está afiliada ni respaldada por Google LLC ni por Samsung Electronics. No debe confundirse con el paquete `.litertlm` de Google AI Edge Gallery.
- Es un derivado cuantizado del checkpoint `google/gemma-4-E4B-it`; la licencia Apache 2.0 declarada en el repositorio debe verificarse frente a los términos reales del modelo base, que pertenecen a Google, antes de cualquier uso comercial.
- Es texto-only: no incorpora capacidades multimodales (visión o audio) que sí ofrece el paquete LiteRT-LM.
- La cuantización introduce pérdida de calidad: aunque PhaseGPTQ INT4 reporta 92,37 % de Top-1 frente a 82,68 % del 3-bit anterior, no se publican benchmarks de tareas que permitan comparar con el modelo BF16 original; persiste un riesgo de alucinación no medido cuantitativamente.
- La longitud de contexto, los idiomas soportados y los datos de entrenamiento no están documentados en la información disponible; no hay resultados de sesgos ni evaluaciones de seguridad.
- La arquitectura exige 2,20 GB de RAM activa más 5,85 GB de almacenamiento libre y ~6 GB durante la descarga; teléfonos con menos de 4 GB de RAM podrían tener problemas.
- La verbalización de la descarga inicial a 5,85 GB depende de conectividad estable; la descarga se reanuda con Range, pero depende de un servidor externo y de un permiso `INTERNET` puntual.
- El rendimiento depende fuertemente de la ISA: 50,43 tok/s en `i8mm` frente a 14,08 tok/s en `NEON`; dispositivos antiguos o ARMv8.0 tendrán latencias mucho mayores.
- No se ofrece soporte para despliegue en servidores ni motores estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la reutilización fuera del APK.
- No se ha confirmado el estado de salud/seguridad de las dependencias descargadas en tiempo de ejecución ni la reproducibilidad de los números del autor (305 descargas, 0 likes en el momento de la ficha).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/companyjupiter/Gemma4-E4B-3bit-Android-CPU
- APK de instalación (`TJ_E4B_Public.apk`, ~369 KB): https://huggingface.co/companyjupiter/Gemma4-E4B-3bit-Android-CPU/resolve/main/release_bin/TJ_E4B_Public.apk?download=true
- Página de benchmarks y descargas del autor: https://jupiter-offline.vercel.app
- Checkpoint original referenciado en la model card: `google/gemma-4-E4B-it` (no se proporciona URL directa en la información disponible)
