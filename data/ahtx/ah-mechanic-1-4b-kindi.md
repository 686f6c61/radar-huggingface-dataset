# ahtx/AH-Mechanic-1-4B-Kindi

## Resumen

AH-Mechanic-1-4B-Kindi (también conocido como Mechanic v6) es un adaptador LoRA de tipo PEFT desarrollado por ahtx para el modelo ternario Bonsai 2 Ternary 4B de Prism ML, derivado a su vez de Qwen3.5-4B. Su propósito es actuar como agente de administración de sistemas Linux: ejecuta un comando bash, lee la salida y decide el siguiente paso, lo que lo hace útil para diagnosticar discos llenos, reparar servicios que no arrancan, arreglar tareas cron rotas o interpretar logs.

La peculiaridad del modelo es que el adaptador no se fusiona con los pesos base, sino que se aplica en tiempo de ejecución mediante Kindi, el motor de inferencia del autor, porque un modelo ternario no puede almacenar una actualización LoRA. Está pensado para GPUs de bajo coste, desde una Quadro K420 de 2 GB hasta una RTX 3080, con un consumo de memoria en torno a 1,9 GB más 116 MB del adaptador.

El modelo es relevante porque demuestra que es posible obtener capacidades de agente sobre hardware muy limitado: con cuantización ternaria, un adaptador de rango 32 y un motor especializado, alcanza un 73,2 % de éxito en un banco de 200 tareas de sandbox, frente al 62,7 % del Qwen3.5-4B sin entrenar en bf16. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con pesos ternarios; adaptador LoRA sobre 12 tipos de proyección |
| Parametros totales | 4B (modelo base); adaptador de 259.787.008 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (19.968 en Quadro K420 de 2 GB) |
| Tipos de cuantizacion | Ternaria (PTQ1_0, formato GGUF del modelo base); adaptador en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador en safetensors (PEFT); modelo base en GGUF (Ternary-Bonsai-2-4B-PTQ1_0.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 aplicado sobre los 12 tipos de proyección del modelo de lenguaje. No hay pesos fusionados: el modelo base es ternario y no puede almacenar la actualización, por lo que Kindi aplica el adaptador en tiempo de ejecución. El adaptador solo encaja con el archivo `Ternary-Bonsai-2-4B-PTQ1_0.gguf` de prism-ml (sha256 `56711263ec9a9ffeaa74a3a0e58dece8127cf9268404746c721113ca76994d60`), no con los pesos bf16 de Qwen3.5-4B.

Los conjuntos de datos de entrenamiento, tanto de un solo turno como multi-turno, fueron construidos desde cero por el autor. El adaptador se entrenó sobre una copia exacta del modelo base ternario, en precisión completa, para que encajase exactamente con él. No se realizaron cambios en la arquitectura. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto orientada a tareas de administración de sistemas Linux.
- Ejecución de comandos bash de uno en uno, lectura de la salida y decisión del siguiente paso (bucle de agente).
- Tool calling / function calling con un esquema de herramienta bash definido por el autor.
- Razonamiento multi-paso dentro de un entorno controlado (máximo 12 comandos por tarea en el benchmark).
- Diagnóstico de problemas concretos: discos llenos, servicios que no arrancan, tareas cron rotas, lectura de logs.
- Capacidades multilingües limitadas: solo inglés declarado.
- Modo thinking disponible en el modelo base, pero el autor recomienda desactivarlo para uso como agente.

## Casos de uso

- Diagnóstico de disco lleno: el modelo ejecuta comandos como `du`, `df` o `find` de forma secuencial, interpreta la salida y localiza los directorios que consumen espacio antes de proponer borrados, gracias a su bucle de agente con hasta 12 comandos.
- Reparación de servicios que no arrancan: inspecciona el estado con `systemctl`, lee los logs con `journalctl` y propone la corrección, adecuado por su entrenamiento específico en tareas de sysadmin.
- Corrección de tareas cron rotas: revisa el crontab, comprueba rutas y permisos, y valida la sintaxis, un escenario realista incluido explícitamente en la model card.
- Lectura y resumen de logs: procesa salidas de logs dentro de la ventana de contexto de 32.768 tokens para identificar errores y patrones.
- Agente CLI con confirmación humana: integrado con la herramienta `mechanic` del autor, que muestra cada comando y pide confirmación antes de ejecutarlo, lo que reduce el riesgo de comandos destructivos.
- Automatización en contenedores desechables: ejecución desatendida en contenedores Ubuntu 24.04 o máquinas virtuales efímeras, donde un error no compromete el sistema anfitrión.
- Despliegue en hardware de bajo coste: servir el modelo en una Quadro K420 de 2 GB o una Quadro K1200 de 4 GB para tareas de administración en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados en el banco de sandbox de 200 tareas del autor, con muestreo por defecto de Kindi (temperatura 0,7, top-p 0,8, top-k 20; media de 3 ejecuciones):

| Sandbox, 200 tareas, % de éxito | Ejecución 1 | Ejecución 2 | Ejecución 3 | Media |
|---|---|---|---|---|
| Mechanic v6 (Kindi) | 75,0 | 71,0 | 73,5 | **73,2** |
| Qwen3.5-4B sin entrenar (bf16) | 61,5 | 66,0 | 60,5 | 62,7 |

Con decodificación greedy (una ejecución cada uno), ambos modelos empatan con 73,0. El muestreo reduce la puntuación de Qwen3.5-4B unos 10 puntos, mientras que Mechanic v6 se mantiene estable. El autor indica que AH-Mechanic-1-4B (bf16 o GGUF) alcanza un 82,0 % en greedy y es la opción para hardware donde este modelo no encaja o va lento.

Rendimiento medido por el autor con Kindi y el adaptador:

| Tarjeta | Contexto | Escritura (tokens/s) | Lectura (tokens/s) |
|---|---|---|---|
| Quadro K420, 2 GB | 19.968 tokens | 8,7 | 11,6 |
| Quadro K1200, 4 GB | 32.768 tokens | 35,0 | 70 |
| GeForce RTX 3080, 10 GB | 32.768 tokens | 108 | 1.244 |

La velocidad de escritura se mide sobre 64 tokens generados; la de lectura sobre prompts de 512 y 2.048 tokens.

## Requisitos de hardware

- VRAM estimada: unos 1,9 GB para el modelo base más unos 116 MB para el adaptador (aproximadamente 2,0 GB en total).
- GPU mínima: NVIDIA con 2 GB o más; no cabe en una tarjeta de 1 GB. Funciona desde una Quadro K420 de 2 GB.
- GPU recomendadas: Quadro K420 (2 GB), Quadro K1200 (4 GB), GeForce RTX 3080 (10 GB).
- Cabe en GPU de consumo: sí, en tarjetas con al menos 2 GB de VRAM.
- Opciones de despliegue: Kindi 0.7.2 o superior (requisito imprescindible; versiones anteriores no cargan adaptadores). Ofrece API compatible con OpenAI en `http://localhost:8093/v1` y modo chat en terminal.
- Latencia y throughput: ver tabla de rendimiento; desde 8,7 tokens/s en Quadro K420 hasta 108 tokens/s en RTX 3080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (sandbox 200 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AH-Mechanic-1-4B-Kindi (Mechanic v6) | 4B (ternario) + LoRA | 32.768 | 73,2 % muestreo; 73,0 % greedy | Apache 2.0 | Hugging Face; requiere Kindi |
| AH-Mechanic-1-4B | 4B (bf16 o GGUF) | No disponible | 82,0 % greedy | No disponible en la información | Hugging Face |
| Qwen3.5-4B sin entrenar (bf16) | 4B | No disponible | 62,7 % muestreo; 73,0 % greedy | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El modelo puede cometer errores y un comando incorrecto puede dañar un sistema; el autor recomienda confirmar antes de ejecutar cada comando.
- La ejecución desatendida solo debe hacerse en un contenedor o máquina virtual desechable.
- Riesgo de opciones poco comunes: hay que revisar comandos con opciones raras y programas que el modelo pueda no conocer.
- Solo se ha probado en contenedores Ubuntu 24.04; el comportamiento en otras distribuciones no está verificado.
- El adaptador solo encaja con un archivo base concreto (`Ternary-Bonsai-2-4B-PTQ1_0.gguf`); no funciona con los pesos bf16 de Qwen3.5-4B.
- Requiere Kindi 0.7.2 o superior; no es compatible con otros motores de inferencia según la información disponible.
- Idioma limitado al inglés.
- El banco de pruebas es propio del autor y las tareas, aunque retenidas, son similares en tipo a las de entrenamiento; una ejecución puede variar varios puntos.
- No se han publicado datos sobre sesgos, alucinación en dominios ajenos a sysadmin ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahtx/AH-Mechanic-1-4B-Kindi
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Modelo predecesor: https://huggingface.co/ahtx/AH-Mechanic-1-4B
- Página del proyecto: https://amirhusain.com/mechanic
- Motor de inferencia Kindi: https://amirhusain.com/kindi
- Agente CLI mechanic: https://github.com/ahtx/mechanic
