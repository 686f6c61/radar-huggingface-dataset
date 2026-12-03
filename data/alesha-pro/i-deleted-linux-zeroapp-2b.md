# alesha-pro/I-Deleted-Linux-ZeroApp-2B

## Resumen

I-Deleted-Linux-ZeroApp-2B es un ajuste fino del modelo MiniCPM5-2B (2.516.756.480 parámetros) desarrollado por el usuario alesha-pro. El modelo está especializado en generar código ensamblador x86-64 en formato NASM a partir de instrucciones en lenguaje natural, con el objetivo de crear aplicaciones gráficas interactivas (juegos arcade, demos de partículas, fractales) que se ejecutan directamente sobre hardware sin sistema operativo convencional. Forma parte del proyecto Zero-App OS v2.1, un núcleo escrito íntegramente en NASM de 113 KB que arranca en bare-metal y ejecuta el código generado por el modelo en un sandbox Ring-3 con aislamiento hardware.

El modelo se distribuye en dos formatos: pesos completos en BF16 (safetensors, 4,7 GiB) y una cuantización Q8_0 (2,50 GiB) tanto en GGUF estándar para llama.cpp como en un formato empaquetado propietario (`.zappm`) para su mapeo directo en memoria NVDIMM. El entrenamiento combina SFT con 120 pasos de GRPO (Group Relative Policy Optimization) ejecutados contra 16 oráculos QEMU KVM en vivo, lo que permite al modelo autocorregir errores de compilación y fallos de ejecución mediante parches quirúrgicos de 10 a 20 tokens.

La relevancia del proyecto reside en su enfoque radical: demuestra que un modelo de 2B parámetros puede generar código de bajo nivel funcional (ensamblador x86-64) en un dominio extremadamente especializado, con un bucle de retroalimentación hardware-in-the-loop que captura excepciones de CPU reales (`#PF`, `#UD`, `#DE`) y las utiliza para reparar el código generado en aproximadamente 0,3 segundos. El modelo soporta inglés y ruso, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos completos), Q8_0 (GGUF y `.zappm`) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0), `.zappm` (imagen NVDIMM empaquetada) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de MiniCPM5-2B, un transformer de 2.516.756.480 parámetros. El ajuste fino se realizó en tres fases según la model card: una fase inicial de SFT que, según el autor, colapsó en prompts no vistos (0 de 32 compilaciones correctas) porque el modelo de 2B se quedaba atrapado desenrollando bucles de memoria hasta alcanzar el límite de tokens. Para corregirlo se ejecutaron 120 pasos de GRPO (Group Relative Policy Optimization) contra 16 oráculos QEMU KVM en vivo: cada rollout candidato debía ensamblarse limpiamente dentro del micro-ensamblador Ring-0, sobrevivir 60 frames en Ring-3 sin fallos, dibujar animación multicolor y responder a entrada de teclado y ratón. Finalmente se aplicó un pase SFT adicional orientado a arcade (v2.1). El entrenamiento se realizó sobre 4x RTX 3090.

La innovación técnica principal no reside en la arquitectura del modelo sino en el bucle de entrenamiento e inferencia: el sistema operativo captura excepciones de CPU reales (page fault `#PF`, opcode inválido `#UD`, división por cero `#DE`), extrae la línea exacta que falló y la dirección `CR2`, y realimenta esa información al modelo local para que genere un parche quirúrgico de 10 a 20 tokens en aproximadamente 0,3 segundos. El código generado se ejecuta en un sandbox Ring-3 con política W^X (write-xor-execute) y aislamiento hardware.

## Capacidades

- Generación de código ensamblador x86-64 en sintaxis NASM a partir de descripciones en lenguaje natural.
- Generación de aplicaciones gráficas interactivas completas: juegos arcade (Flappy Bird, Tetris, Arkanoid, Pong, Dino runner) y sandbox de partículas (falling sand).
- Generación de demos gráficas: fractales de Mandelbrot con paletas de 27-28 colores, efecto Matrix rain, olas oceánicas.
- Autocorrección de código mediante parches quirúrgicos a partir de información de fallos hardware (dirección `CR2`, línea exacta del fallo).
- Generación de código que responde a entrada de teclado (teclas de flecha, espacio, ESC) y ratón.
- Soporte de conversación multi-turno (tag `conversational`).
- Capacidades multilingües limitadas a inglés y ruso.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso general fuera del dominio de generación de ensamblador.

## Casos de uso

- Generación de juegos retro en bare-metal: el modelo produce el código ensamblador completo de un juego arcade (por ejemplo, Flappy Bird en 1.595 tokens, 230 instrucciones, 1.074 bytes) que el núcleo ensambla y ejecuta directamente en Ring-3, sin sistema operativo ni dependencias externas.
- Reparación automática de código de bajo nivel: cuando una aplicación generada provoca un page fault o un opcode inválido, el sistema captura la excepción y el modelo genera un parche de 10-20 tokens en aproximadamente 0,3 segundos, permitiendo recuperación en caliente sin reinicio.
- Investigación en OSDev y generación de código máquina: sirve como banco de pruebas para estudiar cómo modelos pequeños se comportan en la generación de ensamblador x86-64 y en tareas de programación de sistemas.
- Educación en arquitectura de computadores: permite a estudiantes observar en vivo la relación entre instrucciones de ensamblador, fallos de CPU (page faults, opcodes inválidos) y su corrección, dentro de un entorno aislado y reproducible en QEMU.
- Demostraciones de inferencia en CPU sin GPU: el modelo Q8_0 se mapea en memoria NVDIMM y se ejecuta íntegramente en CPU con AVX2/FMA/F16C, lo que permite desplegarlo en hardware modesto (por ejemplo, un Intel Xeon E5-2670 v3 de 2014).
- Prototipado de sandboxes de ejecución segura: el diseño Ring-3 con W^X y captura de excepciones en Ring-0 puede servir de base para sistemas de ejecución de código generado por IA con aislamiento hardware.
- Generación de demos gráficas y fractales: el modelo puede producir código de renderizado de Mandelbrot u otros efectos visuales que se ejecutan a 60 Hz en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas cualitativas del proceso de entrenamiento: la fase de SFT puro logró 0 de 32 compilaciones correctas en prompts no vistos, mientras que tras 120 pasos de GRPO con 16 oráculos QEMU KVM el autor indica que el problema se resolvió, sin proporcionar cifras finales de tasa de éxito. Tampoco se reportan métricas de latencia o throughput más allá de la mención de parches en aproximadamente 0,3 segundos y renderizado a 60 Hz.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo bare-metal, ya que el modelo Q8_0 (2,50 GiB) se mapea en RAM física vía NVDIMM y se ejecuta en CPU. Para uso con transformers en BF16 se requieren aproximadamente 5 GB de VRAM (pesos de 4,7 GiB más overhead).
- GPU recomendadas: el entrenamiento se realizó en 4x RTX 3090. Para inferencia con llama.cpp o transformers, una RTX 3090 o superior es suficiente; el modelo también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6 GB de VRAM para la cuantización Q8_0, o 8 GB para BF16.
- Opciones de despliegue: llama.cpp (GGUF Q8_0), transformers (safetensors BF16), Zero-App OS (`.zappm` sobre QEMU KVM o Proxmox VE con NVDIMM). El tag `text-generation-inference` sugiere compatibilidad con TGI.
- Requisitos de CPU para el modo bare-metal: x86-64 con AVX2, FMA y F16C (el autor cita un Intel Xeon E5-2670 v3 de 2014 como hardware válido).
- Latencia y throughput: no se proporcionan cifras de tokens por segundo. Se menciona un tiempo de parche de aproximadamente 0,3 segundos y renderizado a 60 Hz de las aplicaciones generadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I-Deleted-Linux-ZeroApp-2B | 2.516.756.480 | No disponible | Ensamblador x86-64 / OSDev | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-2B (base) | 2.516.756.480 (aproximado) | No disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos generalistas de ~2B (por ejemplo, Qwen2.5-1.5B, Gemma-2-2B) | ~1.500-2.000 millones | 32K-128K (segun modelo) | Generacion de texto, codigo, razonamiento | Apache 2.0 / Gemma license | Hugging Face |

La comparación directa con modelos generalistas de tamaño similar es limitada porque I-Deleted-Linux-ZeroApp-2B está altamente especializado en un dominio estrecho (generación de ensamblador x86-64 para un sandbox concreto) y no se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan una comparación cuantitativa. Su base, MiniCPM5-2B, es el punto de referencia natural, pero tampoco se dispone de sus resultados de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy estrecho: generación de ensamblador x86-64 para el entorno Zero-App OS. Su rendimiento fuera de ese dominio (texto general, código de alto nivel, razonamiento) no está documentado y probablemente sea limitado.
- El autor reporta que el SFT puro colapsó en prompts no vistos (0 de 32 compilaciones), lo que indica una tendencia del modelo base a entrar en bucles de desenrollado de memoria; el ajuste con GRPO mitiga pero no necesariamente elimina este comportamiento.
- Riesgo de alucinación inherente a la generación de código de bajo nivel: instrucciones inválidas, accesos a memoria incorrectos o bucles infinitos pueden provocar fallos de CPU, aunque el sistema está diseñado para capturarlos y parchearlos.
- El modelo solo soporta inglés y ruso; no se ha documentado soporte para castellano ni otros idiomas.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar su uso en conversaciones o generaciones largas.
- El formato `.zappm` y el núcleo Zero-App OS son específicos del proyecto y requieren QEMU KVM o Proxmox VE con configuración NVDIMM; no son portables a otros entornos sin adaptación.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo depende de MiniCPM5-2B como base, por lo que conviene verificar las condiciones de la licencia del modelo base para usos derivados.
- No se han publicado evaluaciones independientes de seguridad, sesgos o robustez; el modelo no ha pasado por procesos documentados de alineamiento general (RLHF/DPO) más allá del GRPO específico para la tarea de ensamblador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alesha-pro/I-Deleted-Linux-ZeroApp-2B
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Código fuente del OS en NASM: https://github.com/alesha-pro/llm.asm
