# loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom

## Resumen

`loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom` es un paquete de ejecución para AMD Loom generado a partir del checkpoint GGUF `yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA` (cuantización Q4_K_M, en dos ficheros). No es un modelo nuevo: es un port empaquetado con `loom-port` que produce programas `.loom` y una tarjeta `model.json` para servir el modelo con `loom-serve` o Lemonade sobre GPUs AMD (gfx1151, Strix Halo).

El modelo subyacente pertenece a la familia Qwen4-35B-A3B, con 35.000 millones de parámetros totales y 3.000 millones activos por token (arquitectura MoE), y el sufijo `Enpitsu-JA` indica un ajuste orientado a japonés. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición y 4.096 tokens máximos de salida.

Su relevancia es acotada: se trata de un runtime en estado de borrador (`Draft runtime`), con las mediciones de rendimiento y las puertas de corrección aún sin volver a medir en Strix Halo, y con 0 descargas y 0 likes en el momento de la consulta. Es útil para quien quiera experimentar con la pila Loom/ROCm sobre hardware AMD antes de que exista una release estable de `hrx-loom` compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica MoE; 35B totales y 3B activos) |
| Parametros totales | 35.000 millones (según nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (según nomenclatura del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible (el sufijo JA sugiere japonés; el resto no se detalla) |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. Por la nomenclatura `Qwen4-35B-A3B` se deduce una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, pero no se documentan el número de expertos, el número de capas, la dimensión oculta, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla el ajuste `Enpitsu-JA` más allá del nombre.

Lo que sí documenta la tarjeta es la capa de ejecución: el paquete se generó con `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`), sin LLM en el bucle de generación, y produce kernels compilados para AMD gfx1151. La decodificación especulativa figura como «no aplicable» en este paquete. La entrada de imagen no está soportada por Loom, aunque el modelo upstream sí la admite.

## Capacidades

- Generación de texto y chat multi-turno a través de una API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición, con un máximo de 4.096 tokens de salida.
- Tool calling: estado «no determinado» en la tarjeta; no hay evidencia registrada.
- Razonamiento y modo thinking: estado «no determinado»; el esfuerzo de razonamiento tampoco está determinado.
- Muestreo (temperatura, top_k, semilla): estado «no determinado».
- Capacidad multilingüe: no disponible; el sufijo `JA` apunta a soporte de japonés, pero no se documenta el resto de idiomas.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene).
- Entrada y salida de audio: no aplicable.
- Decodificación especulativa: no aplicable en este paquete.

## Casos de uso

- Experimentación con la pila Loom sobre AMD Strix Halo: el paquete permite levantar un servidor compatible con OpenAI en gfx1151 con `loom-serve` o Lemonade, útil para evaluar el estado del runtime ROCm antes de una release estable.
- Sustitución de llama.cpp en un entorno AMD: la tarjeta define puertas de corrección (`golden`, `compare`, `kl`, `agent`, `sampling`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que permite auditar la fidelidad numérica del port.
- Integración en clientes que hablan la API de OpenAI: cualquier cliente que apunte a `http://127.0.0.1:8080/v1/chat/completions` puede enviar peticiones de chat sin cambios, siempre que no requiera concurrencia superior a 1.
- Documentos largos de hasta 40.960 tokens: el límite de contexto por petición permite resumir o consultar documentos extensos (las pruebas de corrección citadas usan documentos de 1k a 32k tokens).
- Evaluación de cuantización Q4_K_M en un MoE de 35B: el paquete sirve el GGUF Q4_K_M sin modificar, por lo que sirve para medir el equilibrio calidad/memoria de esa cuantización en hardware AMD.
- Prototipado de agentes con tool calling: aunque el estado es «no determinado», la tarjeta incluye puertas `agent` y `agent_think_off` para validar bucles multi-turno de llamadas a herramientas frente a llama.cpp; útil como banco de pruebas, no como despliegue en producción.
- Generación de código y razonamiento en japonés: el ajuste `Enpitsu-JA` sugiere uso en tareas en japonés, pero sin benchmarks publicados no hay evidencia que respalde afirmaciones de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) «aún no se han vuelto a medir», y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como «not yet re-measured», es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 35.000 millones de parámetros en Q4_K_M (aproximadamente 4,5 bits por peso) el peso rondaría los 20 GB, más overhead de contexto y pool; es una estimación derivada de la cuantización, no un dato de la tarjeta.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), con el backend `amdgpu://`.
- Cabe en GPU de consumo: no confirmado; el único hardware mencionado es un SoC AMD con memoria unificada, no una GPU discreta.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom`) y `loom-fetch` para descargar el paquete. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Aviso de runtime: las releases publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecución citados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han vuelto a medir.

## Comparativa con modelos similares

No hay datos de benchmarks ni de rendimiento que permitan una comparativa cuantitativa. A continuación se comparan únicamente atributos estructurales verificables.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom` | 35B totales / 3B activos | 40.960 tokens por petición | MIT | `.loom` + `weights.loom`, runtime Loom (AMD) | Borrador, 0 descargas |
| `yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA` | 35B totales / 3B activos | no disponible | MIT (heredada) | GGUF Q4_K_M | Modelo base del paquete |
| Checkpoint GGUF servido con llama.cpp | 35B totales / 3B activos | no disponible | MIT | GGUF Q4_K_M | Referencia usada por las puertas de corrección |

La diferencia relevante no está en el modelo, que es el mismo GGUF, sino en el runtime: llama.cpp es la referencia de corrección y Loom es el port en evaluación.

## Limitaciones y advertencias

- Estado de borrador: el paquete lo declara explícitamente como `Draft runtime`; las releases publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía y hay que compilar `loom-serve` desde un commit concreto.
- Sin evidencia de corrección: ninguna de las doce puertas de corrección tiene medición registrada; no hay prueba de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: los resultados frente a llama.cpp en Strix Halo no se han vuelto a medir.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas de producción con tráfico paralelo.
- Límite de salida de 4.096 tokens por petición, insuficiente para tareas de generación larga.
- Tool calling, razonamiento, modo thinking y muestreo figuran como «no determinado»: no se pueden asumir en producción.
- Sin soporte de imagen en Loom, pese a que el modelo upstream sí la admite.
- Idiomas no documentados; el ajuste `JA` sugiere foco en japonés, pero no hay lista oficial de idiomas.
- Sesgos y riesgo de alucinación: no documentados en la información disponible.
- Licencia MIT declarada en la tarjeta, heredada del modelo base; conviene verificar los términos del checkpoint original antes de uso comercial.
- El paquete está atado a una revisión concreta de `hrx-system` y a un commit de `loom-port`, lo que implica riesgo de rotura con actualizaciones de la pila.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/yasono-enpitsu-Qwen4-35B-A3B-Enpitsu-JA-loom
- Modelo base: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
