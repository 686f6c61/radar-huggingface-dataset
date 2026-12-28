# beacondata/Hy4.1-Flash-Uncensored

## Resumen
Hy4.1-Flash-Uncensored es un paquete de cuantizaciones GGUF publicadas por el usuario beacondata sobre el modelo base tencent/Hy4.1-flash, un modelo MoE de 224.000 millones de parametros con vision, modo de razonamiento (etiquetas think) y tool calling. El paquete no modifica los pesos originales: en su lugar distribuye una rejilla de variantes cuantizadas junto con un vector de control de rechazo de rango 3 (1,6 MB, 42 capas) que se aplica en tiempo de inferencia, un drafter de decodificacion especulativa DFly2.1 y un codificador de vision en BF16.

Completa el conjunto un motor de inferencia denominado Tundra v0.1.0, orientado a GPUs Ampere (RTX 3090, A6000) que sirve una API compatible con OpenAI y permite streaming de la tabla de n-gramos (Engram) desde NVMe para reducir el consumo de RAM del sistema en unos 59 GB.

Su relevancia ahora es que propone ejecutar un MoE de 224B con contexto de 256K en una sola GPU de 24 GB mediante cuantizacion agresiva y offload por SSD, además de ofrecer la eliminacion del filtrado de rechazo sin reentrenamiento ni perdida de pesos. El repositorio pesa 697,8 GB y el autor pide descargar solo las carpetas de la variante elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision (etiqueta image-text-to-text); capas de n-gramos Engram; modo de razonamiento think; decodificador especulativo DFly2.1 |
| Parametros totales | 224B (según el autor); parametros activos: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | Variantes GGUF propias (Maya-XS-8GB, Maya-XS, Maya-S, Maya-M, Maya-L) y AngelSlim (IQ2_AH, Q3_K, Q4_K_M); vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" con enlace a LICENSE) |
| Formato de pesos | GGUF (repo en libreria gguf) |

Datos adicionales de tamano de tronco por variante: Maya-XS-8GB 43,6 GB; Maya-XS 44,8 GB; Maya-S 53,0 GB; Maya-M 68,4 GB; Maya-L 89,5 GB; AngelSlim/IQ2_AH 71,6 GB; AngelSlim/Q3_K 92,0 GB; AngelSlim/Q4_K_M 105,0 GB. Carpeta Engram: tabla de n-gramos de 63 GB. Drafter DFly2.1 Q8_0: 908 MB. Vector de control: 1,6 MB.

## Arquitectura y entrenamiento
Del modelo base no se aportan datos de entrenamiento en la informacion disponible: ni tokens, ni composicion del dataset, ni si hubo RLHF, DPO o RL. Si se confirman tres elementos de arquitectura: es un MoE de 224B con ventana de 256K, un codificador de vision BF16 integrado en el repositorio principal y una tabla de n-gramos de 63 GB (Engram) que Tundra puede transmitir directamente desde SSD.

Sobre la capa de modificacion de comportamiento, el paquete aplica un vector de control de rechazo de rango 3 sobre 42 capas que actua tanto en respuestas instantaneas como durante el razonamiento con etiquetas think. Se activa o desactiva con el flag `--cvec`, de modo que el comportamiento censurado puede recuperarse sin substituir los pesos. La decodificacion especulativa la aporta el drafter DFly2.1-Q8_0, que el autor describe como sin perdida de calidad en la salida. No hay informacion sobre atencion lineal, paralelismo experto o detalles de la torre de vision.

## Capacidades
- Generacion de texto y razonamiento de varios pasos con modo de pensamiento (etiquetas think).
- Codigo y matematicas: no hay detalles tecnicos en la informacion proporcionada, aunque el autor menciona que el paquete preserva la calidad de "coding and reasoning IQ" del modelo base.
- Entrada de imagen y texto (pipeline image-text-to-text) con codificador de vision BF16 habilitado automaticamente.
- Tool calling / function calling, indicado en las etiquetas del autor.
- Uso como agente en flujos multi-turno con contexto largo (hasta 256K).
- Escritura de decisiones y cambios de comportamiento generados mediante vector de control, no por edicion de pesos.
- Servido como API compatible con OpenAI (`/v1/chat/completions`), integrable con Open WebUI, Cursor, Claude Code, SillyTavern o clientes Python.
- Idiomas: no disponible.

## Casos de uso
- Atencion al cliente automatizada: la ventana de 256K permite arrastrar histórico extenso de conversaciones e incluir documentos o capturas de pantalla gracias a la entrada multimodal, y el servidor compatible con OpenAI se integra en backends existentes.
- Asistente de programacion integrado en el IDE: el tool calling y el servido en `/v1/chat/completions` permiten conectarlo a Cursor o Claude Code para sugerencias con contexto grande de repositorio.
- Procesamiento de documentos con imagenes: el codificador de vision BF16 permite extraer informacion de diagramas, capturas y paginas escaneadas dentro de un pipeline image-text-to-text.
- Agentes de varios pasos con tool use: el modo de razonamiento y el soporte de function calling lo hacen utilizable en flujos donde el modelo necesita planificar y llamar a herramientas antes de responder.
- Entornos de investigacion sobre seguridad y filtrado de rechazo: el vector de control conmutable (`--cvec`) permite comparar el comportamiento con y sin moderacion manteniendo pesos identicos.
- Escenarios de bajo presupuesto de VRAM con offload: la variante Maya-XS-8GB sobre una sola RTX 3090 con 64 GB de RAM y NVMe permite atender cargas de contexto largo (hasta 256K) sin comprar hardware de datacenter.
- Desarrollos que requieren mantener datos dentro del entorno local: el despliegue en Tundra con pesos en NVMe permite servir el modelo on-premise sin dependencia de APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son de rendimiento de inferencia declarados por el autor con Tundra v0.1.0 sobre RTX 3090:

| Configuracion | Variante | Generacion | Prefill |
|---|---|---|---|
| 1x RTX 3090 (24 GB), 256K | Maya-XS-8GB / Maya-S | 27-35 tok/s | mas de 1.100 tok/s |
| 2x RTX 3090 (48 GB) | Maya-XS-8GB | 139 tok/s | no disponible |
| 2x RTX 3090 (48 GB) | Maya-S | 95 tok/s | no disponible |
| 4x RTX 3090 (96 GB) | Maya-S | 147 tok/s | no disponible |
| 4x RTX 3090 (96 GB) | AngelSlim/Q3_K | 117 tok/s a 256K | no disponible |
| Maximo declarado | 1x a 4x RTX 3090 | hasta 160 tok/s | hasta 1.992 tok/s |

El autor atribuye además 2-3x de aceleracion en generacion al drafter DFly2.1 con calidad exacta, y una concordancia de token top-1 del 96,5% o superior en Q4_K_M respecto a precision completa. Son afirmaciones del autor no verificadas de forma independiente.

## Requisitos de hardware
- VRAM estimada: depende de la variante. Con una RTX 3090 de 24 GB el autor garantiza ejecucion mediante offload a RAM y NVMe; Maya-XS-8GB (43,6 GB) y Maya-S (53,0 GB) caben enteros en VRAM con 2 tarjetas (48 GB) y en 4 tarjetas ambos Maya-S y AngelSlim/Q3_K (92 GB).
- RAM del sistema: 64 GB son suficientes para contexto completo de 256K gracias al streaming de Engram desde NVMe, que ahorra unos 59 GB de RAM.
- GPU recomendadas: RTX 3090 y RTX A6000 (sm_86, Ampere) son el objetivo declarado; el motor Tundra esta orientado a Ampere. No se mencionan H100, A100 ni RTX 4090.
- Requisitos software: driver NVIDIA actual, Python 3.10+, glibc 2.34+ y bibliotecas CUDA 12.8 en Linux; paquetes precompilados para Windows 10/11 x64.
- Almacenamiento: se recomienda NVMe por el streaming de Engram; el repositorio completo ocupa 697,8 GB, pero la descarga de Maya-S con Engram, drafter, vision y vector es de 119,5 GB.
- Opciones de despliegue: Tundra v0.1.0 con paralelismo tensor nativo (`--tp 2`, `--tp 4`) y soporte de 1, 2 y 4 GPUs. No hay referencia en la informacion disponible a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (27-160 tok/s en generacion, prefill de hasta 1.992 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4.1-Flash-Uncensored (este paquete) | 224B MoE | 256K | tencent-hy-license | Vision, thinking, tool calling; vector de control conmutable; motor Tundra |
| tencent/Hy4.1-flash | 224B MoE | 256K | tencent-hy-license | Modelo base oficial; sin vector de control ni drafter incluidos en este repo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: propio de un modelo de 224B con cuantizacion agresiva en variantes de 2-3 bits (IQ2_AH, Maya-XS-8GB); el autor reporta que Q4_K_M mantiene mas del 96,5% de concordancia top-1, sin datos para las demas.
- El paquete elimina el filtrado de rechazo por defecto si se usa `--cvec`. Esto puede producir contenido inapropiado y responsabiliza al operador; conviene desactivarlo en entornos con requisitos de moderacion.
- La licencia tencent-hy-license es "other": hay que revisar `LICENSE` antes de uso comercial o redistribucion; el paquete no altera los pesos, pero anade componentes propios cuya licencia no se detalla en la informacion disponible.
- No hay informacion sobre idiomas soportados ni sobre rendimiento multilingue.
- Los requisitos de hardware asumen Ampere: no se confirma compatibilidad con Ada (RTX 4090) o Hopper.
- El motor Tundra v0.1.0 es de version temprana (0.1.0) y se distribuye como binario precompilado solo para Linux x86_64 y Windows x64; no hay build para ARM.
- El repositorio tiene 697,8 GB: descargar el conjunto completo puede ser inviable. Las cifras de rendimiento proceden del autor, sin verificacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/beacondata/Hy4.1-Flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Motor Tundra (repositorio): https://github.com/alesha-pro/Tundra
- Releases de Tundra v0.1.0: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
- Descarga Linux x86_64 (CUDA 12.8): https://github.com/alesha-pro/Tundra/releases/download/v0.1.0/tundra-0.1.0-linux-x86_64-cuda12.8.tar.gz
- Descarga Windows x86_64 (CUDA 12.8): https://github.com/alesha-pro/Tundra/releases/download/v0.1.0/tundra-0.1.0-windows-x86_64-cuda12.8.zip
- Segundo repositorio citado en el README: https://huggingface.co/alesha-pro/Hy4.1-Flash-Uncensored
