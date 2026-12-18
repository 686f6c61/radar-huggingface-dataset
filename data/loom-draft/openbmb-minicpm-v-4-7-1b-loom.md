# loom-draft/openbmb-MiniCPM-V-4.7-1B-loom

## Resumen

`loom-draft/openbmb-MiniCPM-V-4.7-1B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `openbmb/MiniCPM-V-4.7-1B-gguf`, concretamente el fichero `MiniCPM-V-4_7-1B-Q4_K_M.gguf`. No es, por tanto, un modelo nuevo ni un fine-tune: es una reempaquetado que traduce el GGUF original a un formato ejecutable por el runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientado especificamente a aceleradores Strix Halo.

El modelo subyacente es MiniCPM-V 4.7 en su variante de 1B de parametros, un modelo multimodal (texto e imagen) de la familia MiniCPM-V de OpenBMB. En este paquete, sin embargo, la entrada de imagen no esta soportada por el runtime Loom, por lo que el uso practico se reduce a generacion de texto e interacciones tipo chat a traves de una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 1B cuantizado en Q4_K_M sobre hardware AMD Strix Halo con un rendimiento medido superior al de llama.cpp ROCm en las pruebas publicadas por el autor (hasta +15 % en decode y +49 % en prefill), lo que resulta relevante para quienes despliegan inferencia local en APUs AMD. El paquete se publica como borrador de runtime y requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-V 4.7, transformer multimodal; detalles de arquitectura no incluidos en la informacion) |
| Parametros totales | 1B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; contexto del modelo base no disponible) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base MiniCPM-V 4.7-1B: no se detallan numero de capas, tipo de atencion, mecanismo de vision ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico que se puede afirmar es que el modelo subyacente es multimodal (el paquete indica que "el modelo upstream tiene soporte de imagen") y que el checkpoint utilizado es un GGUF cuantizado en Q4_K_M.

El elemento diferencial de este repositorio no es el modelo sino el empaquetado: `loom-port` genera programas `.loom` y una tarjeta `model.json` que el runtime `loom-serve` (de ROCm/hrx-system) ejecuta sobre GPUs AMD. El paquete se genero con el commit `c78994a957` de `loom-port`, construido contra `4804a0259e` de ROCm/hrx-system, e incluye backports de runtime. La version publicada `hrx-loom 0.3.0` y Lemonade todavia no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde ese commit.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, segun el preset incluido.
- Concurrencia de 1 peticion simultanea.
- Limite de salida de 4.096 tokens (`max_tokens` del preset).
- Tool calling / function calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Decodificacion especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.

## Casos de uso

- Inferencia local de texto en APUs AMD Strix Halo: el paquete esta optimizado para `loom-serve` sobre ROCm y ofrece, segun las mediciones del autor, mayor throughput que llama.cpp ROCm con el mismo GGUF (269,4 tok/s de decode en prompt corto y 12.017,5 tok/s de prefill con documento de 1k). Es adecuado para prototipos de IA local en ese hardware concreto.
- Chat conversacional ligero con contexto largo: con 40.960 tokens de ventana por peticion y 4.096 tokens de salida, puede gestionar conversaciones extensas o resumir documentos largos en un unico turno, siempre que no se requiera concurrencia (solo 1 peticion simultanea).
- Procesamiento de documentos en lote (prefill intensivo): los datos de prefill (hasta 12.126,1 tok/s con 2k tokens y 5.668,4 tok/s con 32k) lo hacen util para indexar o resumir documentos en pipelines offline donde el cuello de botella es el procesamiento del prompt.
- Sustitucion de llama.cpp en entornos ROCm: para equipos que ya usan llama.cpp ROCm y quieren evaluar Loom como backend alternativo con la misma API OpenAI, sin cambiar el GGUF de origen.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/openbmb-MiniCPM-V-4.7-1B-loom`, aunque el propio autor advierte que la version 0.3.0 de hrx-loom y Lemonade aun no pueden servir estos programas; sirve como caso de prueba para el ecosistema Loom en desarrollo.
- Evaluacion de runtimes de inferencia en AMD: el repositorio incluye metodologia de benchmark detallada (mediana de 6 sesiones, comparacion contra llama.cpp ROCm b1411, mismos prompts y runner), lo que lo convierte en un banco de pruebas reproducible para comparar motores de inferencia en Strix Halo.

## Benchmarks y rendimiento

Datos publicados por el autor (AMD DevLab Dispatch Strix Halo, limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF; mediana de 6 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 269,4 | +14 % |
| Decode tok/s, contexto 2k | 252,1 | +15 % |
| Decode tok/s, contexto 32k | 168,0 | +8 % |
| Prefill tok/s, documento 1k | 12.017,5 | +49 % |
| Prefill tok/s, documento 2k | 12.126,1 | +41 % |
| Prefill tok/s, documento 8k | 10.616,8 | +34 % |
| Prefill tok/s, documento 16k | 8.311,8 | +25 % |
| Prefill tok/s, documento 32k | 5.668,4 | +5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las pruebas de correctitud del runtime (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es un 1B en Q4_K_M (el tamano del repo en Hugging Face figura como 0,0 GB, lo que no permite estimar el peso real).
- GPU recomendadas: AMD Strix Halo (los benchmarks se midieron en runners AMD DevLab Dispatch Strix Halo, modelo de dispositivo X2-LA03-S04-D05). No hay datos para GPU NVIDIA ni para otras AMD.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 1B en Q4_K_M, pero no se proporcionan medidas de VRAM ni pruebas en GPUs consumer concretas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de `loom-port`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto (llama.cpp se usa solo como referencia de comparacion con el GGUF original).
- Latencia y throughput estimados: decode de 269,4 tok/s (prompt corto) a 168,0 tok/s (contexto 32k); prefill de 12.126,1 tok/s (2k) a 5.668,4 tok/s (32k), en Strix Halo a 85 W con espera activa (`completion_spin_ns=4294967295`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openbmb-MiniCPM-V-4.7-1B-loom (este) | 1B (Q4_K_M) | 40.960 tokens (preset Loom) | 269,4 tok/s decode, 12.017,5 tok/s prefill en Strix Halo | MIT | Paquete Loom en HF; requiere runtime borrador |
| openbmb/MiniCPM-V-4.7-1B-gguf (modelo base) | 1B (Q4_K_M) | no disponible | no disponible | MIT | GGUF en HF; ejecutable con llama.cpp y otros motores GGUF |
| llama.cpp ROCm b1411 (motor de referencia) | mismo GGUF | 65.536 en la configuracion de prueba | Inferior a Loom en todas las filas medidas (hasta -15 % en decode, -49 % en prefill) | no aplica (software) | Publico, estable |

No se dispone de datos de otros modelos comparables de 1B multimodal en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port c78994a957` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correctitud: las pruebas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia"; no hay verificacion publicada de que la salida coincida con la de llama.cpp o con la matematica exacta del modelo.
- Sin soporte de imagen: aunque el modelo upstream es multimodal, Loom no soporta entrada de imagen, por lo que se pierde una de las capacidades principales de MiniCPM-V.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con multiples usuarios concurrentes.
- Tool calling, razonamiento y muestreo no determinados: no hay informacion sobre su funcionamiento en este runtime.
- Hardware restringido: solo hay mediciones en AMD Strix Halo; no hay datos de rendimiento en NVIDIA u otras GPUs.
- Riesgo de alucinacion y sesgos: no disponible (no hay evaluaciones de calidad, sesgo o seguridad del modelo base en la informacion).
- Idiomas: no disponible; no se especifica que idiomas soporta.
- Licencia MIT: permite uso comercial, pero al ser un paquete derivado del GGUF de OpenBMB conviene verificar las condiciones del modelo base.
- El tamano del repo figura como 0,0 GB, lo que sugiere que los pesos no estan incluidos en el repositorio o que la medicion es incompleta; habria que confirmar el contenido real del paquete antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/openbmb-MiniCPM-V-4.7-1B-loom
- Modelo base (GGUF): https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-gguf
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch 50218583090): https://github.com/loom-fun/loom-port/actions/runs/50218583090
