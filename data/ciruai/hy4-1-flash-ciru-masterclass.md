# ciruai/Hy4.1-Flash-Ciru-MASTERCLASS

## Resumen

Hy4.1 Flash · Ciru MASTERCLASS es una cuantización agresiva del modelo multimodal tencent/Hy4.1-flash (aproximadamente 220.000 millones de parámetros, arquitectura MoE) realizada por el usuario ciruai para ejecutarlo en una única máquina AMD Strix Halo (gfx1151) con 128 GB de memoria unificada. El modelo ocupa 54,99 GiB de pesos en memoria y 126 GB en disco, de los cuales 66 GB corresponden a la tabla de memoria léxica Engram del modelo original, que permanece en SSD y se lee bajo demanda.

La build emplea cuantización mixta denominada cvq-v4: 2,78 bits por peso de experto y 6,25 bits en el resto de capas, con decodificación especulativa mediante el drafter DFly2.1 de Tencent. Soporta entrada de texto e imagen (pipeline image-text-to-text), tool calling, contexto de 256K tokens y expone una API compatible con OpenAI. Su relevancia radica en que permite servir localmente un MoE de 220B con visión y contexto largo en hardware de consumo profesional, a costa de alejarse más del original que la build hermana CROWN (KL 0,625 frente a 0,344).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con componente de visión; familia Hy4.1 Flash |
| Parámetros totales | aproximadamente 220.000 millones |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K tokens (compartidos entre todas las peticiones concurrentes) |
| Tipos de cuantización | cvq-v4: 2,78 bits por peso de experto, 6,25 bits por peso en el resto de capas |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors, con motor propio en C++/Python (engine/) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un transformer MoE de aproximadamente 220B parámetros con capacidad multimodal texto-imagen. Incluye una tabla de memoria léxica denominada Engram que ocupa 66 GB del repositorio y se mantiene en SSD, leyéndose según necesidad, y un módulo de visión de 0,87 GiB que se carga con la primera imagen. La cuantización de esta build se aplica de forma diferenciada: los pesos de experto se comprimen a 2,78 bits y el resto de capas a 6,25 bits; los detalles del esquema cvq-v4 (kalibración, formatos de bloque) no se publican en la información disponible.

La decodificación especulativa emplea el drafter DFly2.1 de Tencent, que predice y el modelo completo verifica cada predicción. Según el autor, cada verificación coincidió exactamente con la salida sin drafter. Los datos de entrenamiento del modelo original (tokens, composición, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento y escritura de código, matemáticas y prosa.
- Modo de razonamiento configurable: activado por defecto; se desactiva con `"reasoning_effort": "no_think"`.
- Entrada de texto e imagen (pipeline image-text-to-text); el módulo de visión se carga al recibir la primera imagen.
- Contexto largo de hasta 256K tokens, con recuperación verificada de un hecho plantado a 4K, 32K y 256K.
- Tool calling y API compatible con OpenAI (`/v1/chat/completions`) y estilo Anthropic (`/v1/messages`).
- Batching de hasta ocho peticiones concurrentes como un solo batch.
- Reutilización de contexto entre turnos de una misma conversación: un chat de 17,7K tokens respondió en 0,4 s frente a 24 s de lectura completa.
- Copia de texto sin cambios al editar texto existente (optimización del motor; excluida de las cifras de velocidad publicadas).
- Capacidades multilingües: sin datos disponibles.

## Casos de uso

- Asistente de código local: el modelo alcanzó 152/164 en HumanEval (sin razonamiento, un intento) y sirve una API compatible con OpenAI, por lo que puede integrarse en editores y pipelines de CI/CD on-premise en una estación Strix Halo de 128 GB.
- Análisis de documentos extensos con imágenes: los 256K tokens de contexto y la entrada multimodal permiten procesar informes con tablas o figuras, con lectura de 4K a 721 tokens/s.
- Atención al cliente multi-turno: la reutilización de contexto entre turnos reduce la latencia al 0,4 s en un chat de 17,7K tokens, condiciones adecuadas para conversaciones largas en servicio local.
- Despliegue de agentes con tool calling: hasta ocho peticiones concurrentes en un mismo batch y soporte de function calling permiten escenarios de razonamiento en varios pasos sin salir de la máquina.
- Asistente de imagen-texto privado: todos los datos y las 54,99 GiB de pesos residen en una única máquina, sin conexión externa, adecuado para entornos con restricciones de confidencialidad.
- Prototipado de investigación sobre cuantización y decodificación especulativa: el repositorio incluye el motor completo (C++, ROCm/HIP), lo que permite evaluar el impacto de 2,78 bits en expertos sobre la fidelidad al modelo original.
- Extracción de información de prompts largos: con 744 tokens/s leyendo un prompt de 32K y 721 tokens/s en 128K, es viable el preprocesado de corpus medianos con el hecho plantado recuperable hasta 256K.

## Benchmarks y rendimiento

Calidad (KL frente a las predicciones del original en 130.944 tokens; menor es mejor):

| Build | Pesos en memoria | KL | Mismo token top |
|---|---|---|---|
| Original frente a sí mismo | — | 0,193 | 92,0% |
| Honkware EXL3, 4,10 bits | 75,3 GiB | 0,313 | 88,4% |
| CROWN | 74,75 GiB | 0,344 | 87,4% |
| HaloTQ, 4,0 bits | 75,3 GiB | 0,345 | 87,9% |
| Tencent INT4 | 81,2 GiB | 0,398 | 86,2% |
| MASTERCLASS | 54,99 GiB | 0,625 | 81,7% |

Calidad en respuestas del asistente (35.384 tokens de un segundo conjunto de pruebas):

| Build | KL | Mismo token top |
|---|---|---|
| Original frente a sí mismo | 0,0014 | 99,1% |
| Honkware EXL3, 4,10 bits | 0,0070 | 97,6% |
| CROWN | 0,0078 | 97,3% |
| MASTERCLASS | 0,0286 | 95,1% |

Velocidad en un Ryzen AI MAX+ 395 con 128 GB a 120 W:

| Escenario | CROWN | MASTERCLASS |
|---|---|---|
| Matemáticas, un usuario (tokens/s) | 46,2 | 51,6 |
| Código, un usuario | 33,1 | 36,3 |
| Chat, un usuario | 32,0 | 39,8 |
| Prosa, un usuario | 29,8 | 34,4 |
| Sin drafter, media | 20,8 | 24,4 |
| 4 usuarios, total | 51,3 | 59,3 |
| 8 usuarios, total | 60,4 | 72,6 |
| Lectura de prompt 4K | 779 | 783 |
| Lectura de prompt 32K | 736 | 744 |
| Lectura de prompt 128K | 711 | 721 |

HumanEval (sin razonamiento, un intento): 152/164 en MASTERCLASS y en CROWN.

## Requisitos de hardware

- Máquina AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada, Linux x86-64 y 126 GB libres en SSD NVMe rápido.
- Límite de memoria GPU de al menos 71 GiB; el autor arranca con `ttm.pages_limit=31457280 amdgpu.gttsize=122880` para habilitar 120 GiB (Linux suele permitir la mitad de la RAM por defecto).
- ROCm con `hipcc`, probado con ROCm 10.2.0 para gfx1151 (TheRock), más g++ con C++20 y Python 3.12 o superior.
- Uso de memoria: 54,99 GiB de pesos y aproximadamente 64 GiB totales con contexto de 256K; el módulo de visión añade 0,87 GiB. La tabla Engram (66 GB) permanece en SSD.
- No cabe en GPUs de consumo discretas (RTX 4090 y similares); el motor está escrito para ROCm/HIP sobre gfx1151 y no se documentan opciones para vLLM, llama.cpp, TGI ni Ollama.
- Arranque: compilación en menos de un minuto, carga en unos 34 segundos; latencia de respuesta en chat de 17,7K tokens de 0,4 s por reutilización de contexto.

## Comparativa con modelos similares

| Build | Pesos en memoria | Bits por experto | KL | Descarga | Licencia |
|---|---|---|---|---|---|
| Honkware EXL3 4,10 bits | 75,3 GiB | no disponible | 0,313 | no disponible | no disponible |
| CROWN (ciruai) | 74,75 GiB | 3,92 | 0,344 | 147 GB | tencent-hy-license |
| HaloTQ 4,0 bits | 75,3 GiB | no disponible | 0,345 | no disponible | no disponible |
| Tencent INT4 | 81,2 GiB | no disponible | 0,398 | no disponible | tencent-hy-license |
| MASTERCLASS (ciruai) | 54,99 GiB | 2,78 | 0,625 | 126 GB | tencent-hy-license |

MASTERCLASS prioriza velocidad y memoria libre (aproximadamente 15% más rápido y unos 20 GiB más libres que CROWN) a cambio de mayor deriva respecto al original. Honkware EXL3 y HaloTQ mantienen mayor fidelidad pero requieren unos 20 GiB adicionales de memoria.

## Limitaciones y advertencias

- Deriva significativa: KL de 0,625 frente al original en texto leído y 0,0286 en respuestas (frente a 0,0078 de CROWN); la tasa de acierto del token top baja al 81,7%, con mayor riesgo de alucinación que en builds más fieles.
- Licencia tencent-hy-license: revisar condiciones de uso comercial antes de producción; es de tipo "other".
- Motor muy específico: solo soporta AMD gfx1151 con ROCm 10.2.0; no hay ruta documentada para CUDA ni para frameworks estándar.
- Sin autenticación en el servidor: si se usa `--host 0.0.0.0`, debe hacerse solo en redes de confianza.
- `stop` strings ignorados; el endpoint `/v1/messages` funciona pero devuelve la respuesta completa sin streaming.
- Idiomas soportados no documentados; el catálogo de la model card no los lista.
- Con ocho peticiones concurrentes el drafter no genera predicciones, lo que reduce la aceleración.
- La reutilización de contexto solo aplica a turnos de la misma conversación; un chat nuevo que comparta el inicio se relee completo.
- Las velocidades notificadas no incluyen la optimización de copia al editar texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Hy4.1-Flash-Ciru-MASTERCLASS
- Benchmarks detallados: https://rcs.ciru.ai/research/hy4-1-flash
- Build CROWN: https://huggingface.co/ciruai/Hy4.1-Flash-Ciru-CROWN
- Código del motor: https://huggingface.co/ciruai/Hy4.1-Flash-Ciru-MASTERCLASS/tree/main/engine
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Build Honkware EXL3: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
- Build HaloTQ: https://huggingface.co/Tsuru93/Hy4.1-flash-HaloTQ-v4
- Build INT4 de Tencent: https://huggingface.co/tencent/Hy4.1-flash-INT4
- ROCm para gfx1151 (TheRock): https://stable.repo.amd.com/rocm/core/tarball/therock-dist-linux-gfx1151-10.2.0.tar.gz
