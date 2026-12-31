# experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch

## Resumen
LFM3-1.7B-Base-q8kv-ExecuTorch es una distribucion cuantizada del modelo base LiquidAI/LFM3-1.7B-Base, preparada por experimentalmachines para ejecucion en CPU mediante ExecuTorch y el backend XNNPACK. Su particularidad es que almacena la KV cache en 8 bits en lugar de 32, manteniendo los pesos cuantizados a 4 bits (esquema `8da4w-gptq`) identicos a los de su release previo con cache de 32 bits. El objetivo es reducir el consumo de memoria y acelerar la generacion en dispositivos Android y equipos sin GPU dedicada.

El repositorio ofrece cinco variantes `.pte` con ventanas de contexto de 2k, 4k, 8k, 16k y 32k tokens, con anchos de cache fijados dentro de cada archivo. Todos los ficheros rondan 1,24-1,27 GB, lo que facilita el despliegue en moviles y sistemas embebidos con presupuesto de RAM limitado.

Es relevante por dos motivos: demuestra una ruta concreta de inferencia on-device con ExecuTorch 1.5.1 o superior, y documenta abiertamente un compromiso de calidad medible: la cache de 8 bits reproduce el primer token original mas de 5 puntos porcentuales menos que la version de 32 bits en el conjunto de prueba del autor. Para proyectos con margen de error reducido, la propia model card recomienda los ficheros de 32 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-1.7B-Base) |
| Parametros totales | 1,7 mil millones (segun denominacion del modelo base) |
| Parametros activos | No disponible (la informacion no indica que sea MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens, segun variante `.pte`; la ventana esta fijada dentro de cada archivo |
| Tipos de cuantizacion | Pesos: `8da4w-gptq` (4 bits con GPTQ); KV cache: int8 (`q8kv`) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (`other`, con archivo LICENSE heredado sin cambios del modelo base) |
| Formato de pesos | `.pte` (formato ExecuTorch para el backend XNNPACK); el repo no distribuye safetensors ni GGUF |
| Libreria | executorch |
| Version minima de runtime | ExecuTorch 1.5.1 o superior, con op custom `llama::custom_quantized_sdpa` y kernels cuantizados |
| Tamano del repositorio | 6,3 GB (cinco ficheros `.pte` de ~1,24-1,27 GB) |
| Revision del modelo base | `545fc8f4c7b5` de LiquidAI/LFM3-1.7B-Base |

## Arquitectura y entrenamiento
El repositorio no contiene un entrenamiento propio: es una derivacion cuantizada del modelo底座 LiquidAI/LFM3-1.7B-Base. La model card no detalla la arquitectura interna del modelo base (tipo de capa, atencion, composicion de datos o si se aplico RLHF/DPO), por lo que estos datos deben consultarse en la ficha de LiquidAI.

Sobre la parte realmente trabajada por el autor, la innovacion reside en el pipeline de exportacion a ExecuTorch: los pesos se cuantizan a 4 bits con GPTQ (`8da4w-gptq`) y la KV cache se almacena en int8 en lugar de fp32. Las operaciones de cuantizacion se ejecutan mediante los kernels `llama::custom_quantized_sdpa` y el backend XNNPACK orientado a CPU. El autor indica que los pesos de 4 bits son exactamente los mismos que en su release `experimentalmachines/LFM3-1.7B-Base-ExecuTorch` de cache de 32 bits, de modo que la unica diferencia tecnica entre ambos artefactos es el ancho de la cache. Los cinco ficheros comparten pesos y difieren solo en la ventana de contexto fijada en tiempo de exportacion.

## Capacidades
- Generacion de texto autoregresiva en CPU (backend XNNPACK), con pipeline `text-generation`.
- Ejecucion on-device en Android y en x86 mediante ExecuTorch 1.5.1 o superior (el autor indica que cinco de sus ficheros de cache de 8 bits, de cinco familias de modelos, tambien corrieron en 1.6.0 y 1.7.0 en x86).
- Ventanas de contexto seleccionables de 2.048 a 32.768 tokens segun el fichero utilizado.
- Uso de memoria reducido frente a la variante de cache de 32 bits, segun la model card.
- Compatibilidad con las apps openweights y ExecuServe (en ExecuServe el nombre corto del modelo termina en `-q8kv`).
- No se documentan soporte de tool calling, function calling, razonamiento multi-paso, capacidades de vision, audio, thinking mode ni multilingueismo en la informacion disponible. Al ser una derivacion de un modelo `Base`, no se indica ajuste por instrucciones.

## Casos de uso
- Inferencia de texto en Android sin GPU: el modelo se empaqueta como `.pte` de ~1,24 GB y se ejecuta con los kernels XNNPACK de ExecuTorch, lo que permite autocompletado, resumen o generacion en aplicaciones moviles donde no hay acelerador grafico dedicado.
- Asistentes embebidos con ventana moderada: la variante de 2k (1,24 GB) encaja en dispositivos con poca RAM y cubre dialogos cortos o clasificacion de texto extenso en una sola pasada.
- Procesamiento de documentos largos en cliente: las variantes de 16k (1,25 GB) y 32k (1,27 GB) permiten cargar articulos, contratos o registros completos en contexto con un sobrecoste de memoria muy pequeno frente a la de 2k, gracias a la KV cache en int8.
- Prellenado y generacion con mayor velocidad en ventanas largas: el autor reporta en su estudio que la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, con las mayores ganancias en ventanas largas; es adecuado para demos interactivas en movil donde la latencia perceptual importa.
- Prototipado en x86 sin GPU: el flujo con ExecuTorch 1.5.1 permite validar el comportamiento cuantizado en escritorio antes de empaquetar la aplicacion Android, reutilizando las mismas herramientas de despliegue.
- Evaluacion comparativa de cuantizacion de cache: el propio repositorio publica la metodologia (141 prompts de retencion del primer token y 1160 tokens a lo largo de respuestas) y los ficheros de ambas caches, lo que sirve como banco de pruebas reproducible para estudiar el impacto de una KV cache de 8 bits frente a 32 bits.
- Aplicaciones donde la calidad de distribucion importa mas que el primer token, por ejemplo generacion libre con prompts abiertos: la perdida medida a lo largo de respuestas es pequena (89,0 % de tokens coincidentes y KL medio 0,108 frente a 88,7 % y 0,112 de la cache de 32 bits), lo que encaja con tareas de continuacion de texto sin instrucciones estrictas.

## Benchmarks y rendimiento
La informacion disponible no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares). El autor publica solo mediciones de fidelidad respecto al modelo original en fp32, en x86 con ExecuTorch 1.5.1, sobre el fichero de 2k, con 141 prompts retenidos (primer token) y 1160 tokens a lo largo de las propias respuestas del original:

| Metrica | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Retenido: primer token original conservado (%) | 17,0 | 23,4 |
| Retenido: KL medio | 1,373 | 1,279 |
| A lo largo de respuestas: token original conservado (%) | 89,0 | 88,7 |
| A lo largo de respuestas: KL medio | 0,108 | 0,112 |

El autor aclara que se trata de un conjunto pequeno de mediciones de primera eleccion y distribucion, no de precision en tareas. Tambien indica que los ficheros no se han cronometrado en telefono; las cifras de velocidad (1,2 a 3,4 veces mas rapido al escribir con la ventana casi llena) provienen de un estudio previo sobre otros cuatro modelos, no de mediciones directas sobre estos ficheros.

## Requisitos de hardware
- Tamano de artefacto: 1,24 GB (2k y 4k), 1,25 GB (8k y 16k) y 1,27 GB (32k), mas la memoria de trabajo del runtime y de la KV cache en int8.
- Memoria de trabajo: la KV cache ocupa 1 byte por elemento frente a 4 en fp32, lo que reduce el pico de memoria respecto a la variante de 32 bits; el autor no publica una cifra concreta de VRAM o RAM total.
- GPU: no se requieren; el backend es XNNPACK sobre CPU. No hay datos de rendimiento con A100, H100 o RTX 4090 porque estos ficheros no estan pensados para acelerador dedicado.
- Encaje en hardware consumer: si, en moviles Android y equipos x86; los cinco ficheros caben en dispositivos con alrededor de 2 GB de memoria disponible para el modelo, aunque el autor no detalla requisitos minimos.
- Despliegue: runtime ExecuTorch 1.5.1 o superior con las op custom `llama::custom_quantized_sdpa` y kernels cuantizados; apps de ejemplo openweights y ExecuServe (nombre corto `-q8kv` en esta ultima). No se distribuyen formatos GGUF para llama.cpp, Ollama ni pesos para vLLM o TGI.
- Latencia y throughput: no medidos en telefono para estos ficheros. Como referencia indirecta del autor, en un estudio sobre otros cuatro modelos la cache de 8 bits escribio entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, y la lectura del prompt costo lo mismo o algo menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-q8kv-ExecuTorch (este) | 1,7 B (pesos 4 bits) | 2k a 32k segun fichero | `.pte`, ExecuTorch + XNNPACK | lfm1.0 | Release publico, 65 descargas, 1 like |
| experimentalmachines/LFM3-1.7B-Base-ExecuTorch | 1,7 B (pesos 4 bits) | no disponible en la informacion | `.pte`, ExecuTorch + XNNPACK | lfm1.0 | Mismos pesos, KV cache en 32 bits; el autor lo recomienda como opcion con mas fidelidad |
| LiquidAI/LFM3-1.7B-Base | 1,7 B | no disponible en la informacion | Pesos originales del modelo base | lfm1.0 | Modelo de referencia; la comparativa de calidad del autor se hace contra su version en fp32 |

No se dispone en la informacion proporcionada de otros modelos comparables de terceros para esta categoria (aplicaciones ExecuTorch con KV cache cuantizada en 8 bits). Las dos alternativas listadas son del propio autor o del modelo base.

## Limitaciones y advertencias
- Perdida de fidelidad en el primer token: en la medicion del autor, la cache de 8 bits conserva el primer token original en el 17,0 % de los prompts frente al 23,4 % de la cache de 32 bits, una diferencia de mas de 5 puntos que el propio autor califica como incumplimiento de sus limites de calidad. Recomienda explicitamente los ficheros de 32 bits cuando importe la fidelidad.
- Medicion limitada: las cifras de calidad provienen de 141 prompts y 1160 tokens, no de tareas completas ni de benchmarks estandar; solo el fichero de 2k fue verificado, y las ventanas mayores se validaron unicamente por la tabla de retencion del primer token.
- Sin mediciones en dispositivo: los ficheros no se han cronometrado en telefono; las ganancias de velocidad citadas proceden de un estudio sobre otros modelos.
- Ventana fijada por archivo: no se puede cambiar el contexto en tiempo de ejecucion; hay que elegir el `.pte` adecuado antes del despliegue y cada fichero fija su propio ancho de cache.
- Dependencia de version: requiere ExecuTorch 1.5.1 o superior con las operaciones custom y kernels cuantizados; versiones anteriores no funcionan. Solo se confirma ejecucion en 1.6.0 y 1.7.0 en x86 para cinco ficheros de cache de 8 bits de cinco familias.
- Modelo base sin ajuste por instrucciones: al derivar de una variante `Base`, no se documenta alineamiento conversacional ni soporte de tool calling; conviene no esperar comportamiento de asistente.
- Idiomas y sesgos: la informacion disponible no detalla idiomas soportados ni sesgos conocidos del modelo base.
- Licencia: hereda lfm1.0 del modelo base (`other`); las condiciones de uso comercial no se detallan en la informacion proporcionada y deben revisarse en el archivo LICENSE incluido.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al combinarse con la menor retencion del primer token, aumenta el riesgo de divergencia en tareas generativas cortas.

## Enlaces
- Hugging Face: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Release con KV cache de 32 bits: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-ExecuTorch
- Fichero 2k: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch/blob/main/xnnpack/LFM3-1.7B-Base-q8kv-8da4w-gptq-2k.pte
- Fichero 4k: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch/blob/main/xnnpack/LFM3-1.7B-Base-q8kv-8da4w-gptq-4k.pte
- Fichero 8k: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch/blob/main/xnnpack/LFM3-1.7B-Base-q8kv-8da4w-gptq-8k.pte
- Fichero 16k: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch/blob/main/xnnpack/LFM3-1.7B-Base-q8kv-8da4w-gptq-16k.pte
- Fichero 32k: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch/blob/main/xnnpack/LFM3-1.7B-Base-q8kv-8da4w-gptq-32k.pte
- Estudio del autor sobre KV cache: https://experimentalmachines.org/experiments/kv-cache-apps/
- App openweights: https://github.com/alpharomercoma/openweights
- Licencia (LICENSE): https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch/blob/main/LICENSE
