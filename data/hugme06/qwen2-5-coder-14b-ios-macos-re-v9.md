# Hugme06/Qwen2.5-Coder-14B-iOS-macOS-RE-v9

## Resumen

Qwen2.5-Coder-14B-iOS-macOS-RE-v9 es un ajuste fino (fine-tune) especializado en ingeniería inversa de iOS y macOS, desarrollado por el usuario Hugme06 sobre el modelo base Qwen/Qwen2.5-Coder-14B-Instruct. El modelo está orientado a tareas de análisis de binarios Apple: descompilación ARM64e/ARM64, ingeniería inversa de Mach-O, análisis de kernelcache XNU, auditoría de IPA y DMG, scripting para Ghidra y Binary Ninja, y auditoría de seguridad de aplicaciones Apple.

El ajuste se realizó mediante QLoRA de 4 bits NF4 de alto rango (r=64, alpha=128, lr=8e-5, assistant_only_loss=True) sobre un currículo de 106 lecciones de ingeniería inversa Apple, con una fusión posterior en BF16 sin pérdida. El autor publica un benchmark propio de 24 sondas (20 de dominio y 4 ciegas de generalización) con un resultado global de 23/24 PASS, 114/120 hechos verificados (95,0 %) y 0 trampas de alucinación activadas.

El modelo tiene 14.770.033.664 parámetros (aproximadamente 14,7B), se distribuye en formato safetensors y también en cuantizaciones GGUF (Q4_K_M de 8,99 GB y Q8_0 de 15,70 GB), y está pensado para ejecutarse localmente en Apple Silicon mediante llama.cpp con Metal. Su relevancia radica en ofrecer un asistente especializado y ejecutable en local para tareas de seguridad ofensiva autorizada y auditoría de cadena de suministro en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-14B-Instruct; detalles internos no disponibles) |
| Parametros totales | 14.770.033.664 (aprox. 14,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa --ctx-size 8192) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; GGUF Q4_K_M (8,99 GB) y Q8_0 (15,70 GB) publicados; BF16 en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de aproximadamente 14,7B parámetros orientado a generación de código. Sobre esa base se aplicó un ajuste fino QLoRA de 4 bits NF4 con rango 64 y alpha 128, tasa de aprendizaje 8e-5 y `assistant_only_loss=True`, lo que restringe la pérdida a los turnos del asistente y evita que el modelo aprenda a imitar el formato de las preguntas del usuario.

El currículo de entrenamiento consta de 106 lecciones de ingeniería inversa Apple etiquetadas como "zero-bleed", es decir, diseñadas para no contaminar dominios adyacentes. Tras el entrenamiento, los adaptadores se fusionaron en BF16 sin pérdida. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO adicionales.

## Capacidades

- Descompilación y análisis de código Objective-C para ARM64e, incluyendo PAC (Pointer Authentication Codes) y ARC.
- Análisis de ABI Swift para ARM64, incluyendo demangling y convenciones de llamada.
- Análisis de Mach-O, fixups y dyld_shared_cache.
- Auditoría autorizada de iOS con Frida y análisis de criptografía en apps.
- Desofuscación de binarios protegidos con OLLVM en ARM64.
- Auditoría de XPC y entitlements privilegiados en macOS.
- Conocimiento de internals del runtime de Objective-C.
- Manejo de ABI ARM64 AAPCS64 y direccionamiento relativo al PC en Mach-O.
- Auditoría de Keychain y Data Protection en iOS.
- Análisis de code signing, Hardened Runtime y TCC en macOS.
- Análisis de metadatos Swift en Mach-O y witness tables.
- Flujos de depuración con LLDB en macOS e iOS.
- Auditoría de estructura de IPA, provisioning y cifrado de apps.
- Auditoría de seguridad estática de IPA según OWASP MASTG.
- Análisis de DMG, formato UDIF, cifrado con hdiutil, Gatekeeper y notarización.
- Análisis de kernelcache XNU, IOKit y mitigaciones hardware.
- Automatización con scripts Python para Ghidra y Binary Ninja.
- Análisis de vtables C++, blocks y stubs de Objective-C en ARM64e.
- Auditoría de seguridad end-to-end sobre ensamblador ARM64e.
- Capacidad de generalización a casos no vistos (4/4 en sondas ciegas del benchmark del autor).
- Soporte de conversación multi-turno (etiqueta `conversational` en los metadatos).
- Compatibilidad con text-generation-inference y endpoints compatibles (según tags del Hub).

## Casos de uso

- Auditoría de seguridad de apps iOS: el modelo puede analizar el contenido de un IPA, revisar la estructura del bundle, el provisioning profile y el estado de cifrado, y aplicar controles OWASP MASTG para detectar almacenamiento inseguro o configuraciones débiles.
- Análisis de binarios Mach-O en macOS: útil para revisar fixups, dyld_shared_cache y metadatos Swift, identificando símbolos, witness tables y convenciones de llamada en binarios compilados para ARM64/ARM64e.
- Automatización de Ghidra y Binary Ninja: el modelo puede generar scripts en Python para descompilación masiva, extracción de símbolos o etiquetado de funciones, acelerando flujos de análisis repetitivos.
- Depuración con LLDB en entornos Apple: asistencia en la redacción de comandos LLDB, breakpoints condicionales y scripts de depuración para procesos iOS/macOS.
- Análisis de kernelcache XNU y KEXT: revisión de extensiones del kernel, IOKit y mitigaciones de hardware en auditorías de plataforma.
- Revisión de cadena de suministro en DMG: verificación de Gatekeeper, notarización y cifrado con hdiutil para detectar distribución no firmada o manipulación de instaladores.
- Formación y concienciación en seguridad Apple: generación de explicaciones didácticas sobre PAC, ARC, ABI Swift o entitlements para equipos de desarrollo y seguridad.
- Análisis de ofuscación OLLVM: asistencia en la reconstrucción de flujo de control de binarios ARM64 ofuscados.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del benchmark propio del autor (24 sondas: 20 de dominio y 4 ciegas de generalización). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Resultado |
|---|---|
| Overall (24 sondas) | 23/24 PASS |
| Master (20 sondas) | 19/20 PASS |
| Core | 11/12 PASS |
| IPA/DMG | 4/4 PASS |
| Advanced | 4/4 PASS |
| Blind Unseen | 4/4 PASS (16/16 hechos, 100 %) |
| Verified Facts | 114/120 (95,0 %) |
| Hallucination Traps Triggered | 0 |

La única sonda fallida es `06_macOS_XPC_Entitlements` (3/5 hechos). El resto de sondas (ARM64e ObjC PAC/ARC, Swift ABI, Mach-O fixups, Frida, OLLVM, runtime ObjC, AAPCS64, Keychain, Hardened Runtime, metadatos Swift, LLDB, IPA, DMG, XNU kernelcache, Ghidra/Binary Ninja, vtables C++, auditoría ARM64e y las cuatro ciegas) obtuvieron PASS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB con Q4_K_M (8,99 GB de pesos) y aproximadamente 16 GB con Q8_0 (15,70 GB de pesos); en BF16 se requiere del orden de 30 GB o más.
- GPU recomendadas: Apple Silicon con Metal (M1/M2/M3/M4) para las cuantizaciones GGUF; en el ecosistema CUDA, GPUs con 24 GB o más (RTX 3090/4090, A10, L4) para Q8_0, y GPUs con 16 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB con Q4_K_M y en Apple Silicon de 24–32 GB con Q8_0; en GPUs NVIDIA de consumo, Q4_K_M cabe en RTX 4080/4090 (16–24 GB) y Q8_0 en RTX 4090 (24 GB).
- Opciones de despliegue: llama.cpp / llama-server (ejemplo del autor con `--ctx-size 8192 --jinja -ngl 99`), Ollama, text-generation-inference (según tags del Hub), transformers con safetensors y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-iOS-macOS-RE-v9 | 14,7B | No disponible | Ingeniería inversa Apple (iOS/macOS) | No disponible | Hugging Face (Hugme06) |
| Qwen2.5-Coder-14B-Instruct (base) | 14,7B | No disponible en esta ficha | Generación de código general | No disponible en esta ficha | Hugging Face (Qwen) |
| Otros fine-tunes de seguridad/RE sobre Qwen2.5-Coder | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación más directa es con el modelo base Qwen2.5-Coder-14B-Instruct, del que este fine-tune hereda arquitectura y tamaño, pero no se han publicado métricas del base en esta ficha para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un fine-tune especializado, el modelo puede mostrar sesgos hacia patrones típicos de ingeniería inversa Apple y degradar su rendimiento en dominios generales.
- Riesgo de alucinación: el autor reporta 0 trampas de alucinación activadas en su benchmark, pero se trata de una evaluación propia y no independiente; en producción conviene validar las respuestas técnicas con herramientas reales (Ghidra, LLDB, Frida).
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la información disponible; los idiomas soportados no están declarados. El ejemplo de despliegue usa 8192 tokens de contexto.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen2.5-Coder-14B-Instruct antes de desplegarlo.
- Caveat para producción: el modelo está orientado a seguridad ofensiva autorizada y auditoría; su uso debe limitarse a entornos con autorización explícita. El benchmark del autor es interno y no ha sido replicado por terceros.
- El repositorio ocupa 54,2 GB, lo que incluye safetensors en BF16 y las cuantizaciones GGUF; conviene descargar solo el formato necesario.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Hugme06/Qwen2.5-Coder-14B-iOS-macOS-RE-v9
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
