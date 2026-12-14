# Hugme06/Qwen3.5-9B-iOS-macOS-RE-v10b

## Resumen

Qwen3.5-9B-iOS-macOS-RE-v10b es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Hugme06 y publicado en Hugging Face. Está especializado en ingeniería inversa y auditoría de seguridad de plataformas Apple: iOS y macOS, incluyendo binarios ARM64/ARM64e, Mach-O, XNU kernelcache, Swift, Objective-C, IPA y DMG. El modelo conserva la arquitectura híbrida 3:1 de Gated DeltaNet y atención del Qwen3.5-9B original, con una ventana de contexto de 262 000 tokens, y añade capacidad de procesamiento image-text-to-text (torre de visión congelada durante el ajuste).

El ajuste se realizó mediante LoRA en BF16 completo (r=64, alpha=128, learning rate 1.4e-4, 4 épocas) sobre las 248 proyecciones del modelo de lenguaje, incluidas las proyecciones `in_proj_a` e `in_proj_b` de DeltaNet. El autor publica una batería propia de 24 pruebas ("Strict 24-Probe Ultimate Benchmark") en la que reporta 21/24 en modo directo y 23/24 combinando modo directo y modo thinking, con 112/120 hechos verificados y cero trampas de alucinación.

Su relevancia radica en que cubre un nicho muy concreto —análisis de seguridad y reversing en el ecosistema Apple— con cuantizaciones GGUF pensadas para ejecutarse en un Mac Mini M4 de 16 GB de memoria unificada, lo que permite usar el modelo junto a Xcode, Ghidra o Binary Ninja en la misma máquina. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia y los idiomas no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 3:1 Gated DeltaNet + atención (base Qwen3.5-9B) |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 262 000 tokens (según la model card) |
| Tipos de cuantizacion | BF16 (LoRA), GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors, GGUF |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repo | 41,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, cuya arquitectura combina capas de Gated DeltaNet con capas de atención en una proporción 3:1, lo que reduce el coste computacional del contexto largo frente a un transformer denso clásico. El ajuste fino se aplicó con LoRA en BF16 (r=64, alpha=128, learning rate 1.4e-4, 4 épocas) sobre las 248 proyecciones del modelo de lenguaje, incluidas las proyecciones específicas de DeltaNet (`in_proj_a` e `in_proj_b`). La torre de visión se mantuvo congelada, por lo que las capacidades multimodales provienen del modelo base sin especialización adicional.

La model card no detalla el volumen ni la composición del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO. El autor sí publica una evaluación propia de 24 sondas ("Strict 24-Probe Ultimate Benchmark") que cubre descompilación ObjC ARM64e con PAC y ARC, ABI de Swift en ARM64, Mach-O y dyld_shared_cache, auditoría de cifrado con Frida, deobfuscación OLLVM, XPC y entitlements en macOS, runtime de Objective-C, Keychain y Data Protection en iOS, Hardened Runtime y TCC, metadatos Swift, flujos con LLDB, estructura y auditoría de IPA, internals de DMG y hdiutil, Gatekeeper y notarización, XNU kernelcache y KEXT, scripting en Ghidra y Binary Ninja, vtables de C++, blocks y stubs ObjC, auditoría end-to-end de ensamblador ARM64e y cuatro pruebas ciegas de generalización. Los resultados reportados son 21/24 en modo directo (con 20/20 en el bloque Master al combinar modos), 112/120 hechos verificados y 0 trampas de alucinación.

## Capacidades

- Generación de texto técnico especializado en ingeniería inversa y auditoría de seguridad de iOS y macOS.
- Análisis de binarios ARM64 y ARM64e: descompilación de Objective-C con PAC y ARC, ABI de Swift, vtables de C++, blocks y stubs ObjC.
- Análisis de formatos Mach-O, dyld_shared_cache, RPATH y auditoría de dylibs.
- Auditoría de paquetes IPA (estructura, provisioning, cifrado, OWASP MASTG) y de imágenes DMG (UDIF, hdiutil, Gatekeeper, notarización).
- Análisis de XNU kernelcache, KEXT, IOKit y mitigaciones hardware.
- Soporte de scripting para Ghidra y Binary Ninja en Python.
- Flujos de depuración con LLDB en macOS e iOS.
- Auditoría de Keychain y Data Protection en iOS, y de Hardened Runtime y TCC en macOS.
- Modo thinking (etiquetas think) además del modo directo, con `enable_thinking` configurable.
- Capacidad multimodal image-text-to-text heredada del modelo base (torre de visión congelada).
- Compatible con endpoints y con el pipeline de transformers.

## Casos de uso

- Auditoría de seguridad de apps iOS antes de publicación: el modelo puede analizar la estructura de un IPA, revisar el provisioning profile, comprobar el cifrado del binario y contrastar hallazgos con OWASP MASTG en una sola conversación con contexto largo.
- Análisis de binarios Mach-O y dyld_shared_cache: permite interpretar fixups, RPATH y dependencias de dylibs para detectar configuraciones inseguras o cadenas de carga sospechosas.
- Reversing asistido de código Objective-C y Swift en ARM64e: descompilación con reconocimiento de PAC, ARC y convenciones de llamada AAPCS64, útil para investigadores que trabajan con muestras ofuscadas o binarios de terceros.
- Automatización de Ghidra y Binary Ninja: generación de scripts en Python para extraer funciones, renombrar símbolos o volcar metadatos de forma repetible en pipelines de análisis.
- Análisis de kernelcache y KEXT en XNU: revisión de IOKit y mitigaciones hardware para investigación de vulnerabilidades en el kernel de Apple.
- Auditoría de DMG y cadena de suministro en macOS: verificación de notarización, Gatekeeper y cifrado UDIF en procesos de distribución de software.
- Soporte a equipos de bug bounty y respuesta a incidentes: el modelo actúa como asistente técnico en sesiones multi-turno con hasta 262 000 tokens de contexto, suficiente para mantener el hilo de un análisis largo sin perder referencias.
- Ejecución local en un Mac Mini M4 de 16 GB: con la cuantización Q6_K (7,36 GB) puede convivir con Xcode, Ghidra o Binary Ninja en la misma máquina, lo que evita enviar binarios sensibles a servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en su "Strict 24-Probe Ultimate Benchmark" (evaluación propia, no un benchmark estándar):

| Metrica | Modo directo | Mejor de (directo / thinking) |
|---|---|---|
| Pruebas superadas | 21/24 | 23/24 |
| Bloque Master | 18/20 | 20/20 (100%) |
| Bloque Core | 11/12 | No disponible |
| Bloque IPA/DMG | 4/4 (22/22 hechos, 100%) | No disponible |
| Bloque Adv | 3/4 | No disponible |
| Generalización ciega | 3/4 | No disponible |
| Hechos verificados | 112/120 (93,3%) | No disponible |
| Trampas de alucinación | 0 | No disponible |

Pruebas fallidas en modo directo: `04_Frida_iOS_Crypto_Audit` (4/6 hechos), `17_XNU_Kernelcache_KEXT_PAC` (3/5) y `22_Blind_Swift_Async_Mangle` (2/4). En modo thinking, el autor reporta 6/6 en `04_Frida_iOS_Crypto_Audit` y 5/5 en `17_XNU_Kernelcache_KEXT_PAC`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia según las cuantizaciones publicadas: Q4_K_M 5,68 GB, Q6_K 7,36 GB, Q8_0 9,53 GB.
- Objetivo declarado por el autor: Mac Mini M4 con 16 GB de memoria unificada; la Q6_K deja aproximadamente 8,5 GB libres para el resto del sistema y herramientas.
- GPU recomendadas: Apple Silicon (M4 Mac Mini es el objetivo explícito del autor); no se especifican requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada. No hay datos para GPUs de consumo discretas.
- Opciones de despliegue: llama.cpp con backend Metal (`llama-server`), transformers; el autor incluye un comando de ejemplo con `--ctx-size 16384 --jinja -ngl 99`.
- Latencia y throughput: no disponibles. El autor describe la Q4_K_M como "ultra-fast daily driver" junto a Xcode, Ghidra y Binary Ninja, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-iOS-macOS-RE-v10b | 9B (no verificado) | 262 000 | Reversing iOS/macOS | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | 262 000 | Generalista multimodal | No disponible | Hugging Face |
| Otros fine-tunes de reversing | No disponible | No disponible | Reversing | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (fine-tunes especializados en reversing de Apple) en la información proporcionada. Frente al modelo base, la diferencia principal es la especialización por LoRA en dominios Apple y la publicación de cuantizaciones GGUF optimizadas para Mac Mini M4.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene consultar al autor o al modelo base antes de integrarlo en producción.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe fuera del inglés técnico.
- Los benchmarks son una evaluación propia del autor con 24 sondas, no un benchmark estándar revisado por terceros; los resultados deben interpretarse con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El recuento de parámetros no está verificado y el tamaño del repo (41,4 GB) incluye safetensors y varias cuantizaciones GGUF, no solo un conjunto de pesos.
- Riesgo de alucinación en binarios ofuscados o muestras fuera de dominio: aunque el autor reporta 0 trampas en su batería, no hay evidencia independiente.
- La torre de visión se congeló durante el ajuste, por lo que las capacidades multimodales no están especializadas en reversing.
- Tres pruebas de la batería fallan en modo directo (Frida iOS crypto audit, XNU kernelcache/KEXT PAC y Swift async mangle ciego); para esos casos conviene activar el modo thinking o revisar manualmente.
- El contexto de 262 000 tokens es teórico; en la práctica el autor sugiere `--ctx-size 16384` para el despliegue en Mac Mini M4 por consumo de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Hugme06/Qwen3.5-9B-iOS-macOS-RE-v10b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
