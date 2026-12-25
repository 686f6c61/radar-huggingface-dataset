# casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw

## Resumen

Qwen4-35B-A3B-Pumita-2.25bpw es una cuantizacion experimental del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) realizada por el desarrollador independiente casanovalonso. El objetivo es reducir el peso de las proyecciones de expertos enrutados a una media de 2,25 bits por peso (bpw), incluyendo metadatos, mediante una tecnica propia denominada H64 (codificacion circular uniforme sobre grupos de 64 pesos enrutados que ocupan 18 bytes cada uno con su escala). El paquete completo ocupa 25.322.475.195 bytes (unos 25,3 GB) e incluye una tabla de embeddings por capas de 10,73 GiB que se lee directamente desde SSD.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un formato de cuantizacion propietario (`.basalt`) orientado a ejecutar un MoE grande en GPU de consumo AMD (RX 9070 XT de 16 GiB con ROCm/HIP 7.2.1 y 32 GiB de RAM en Windows x64). No es compatible con Transformers, GGUF, vLLM ni llama.cpp: requiere el lector de Caldera con soporte H64 y una tabla de niveles fijada a 16 KiB. Las secciones no enrutadas provienen de una base Caldera STQ de 3,000 bpw (16 GB) y los pesos enrutados se cuantizaron desde el checkpoint BF16 oficial de Qwen con calibracion por activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa contexto 1024) |
| Tipos de cuantizacion | Pumita 2.25 bpw en pesos enrutados (H64, grupos de 64 pesos en 18 bytes); secciones no enrutadas en Caldera STQ 3.000 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Pumita/Caldera; no compatible con safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de Qwen, con 35B parametros totales y 3B activos por token, segun la nomenclatura del checkpoint base. La cuantizacion Pumita 2.25 bpw actua exclusivamente sobre las proyecciones de los expertos enrutados: cada grupo de 64 pesos se codifica en 18 bytes incluyendo su escala, lo que da una media redondeada de 2,25 bpw. Los 10.240 expertos se cubren con una codificacion circular uniforme H64 que consume 8,44 GiB. Las secciones no enrutadas (embeddings, atencion, capas densas) se heredan de una base Caldera STQ de 3,000 bpw de 16 GB.

Los pesos enrutados se cuantizaron desde el checkpoint Qwen BF16 oficial (commit c93e56b88723044caa5fb44d752795e41f7a0cc8) usando calibracion por activaciones con H64. El contenido y el formato son identicos al paquete anterior `Qwen4-35B-A3B-Trellis-H64.basalt`, por lo que los usuarios existentes pueden reutilizar ese fichero renombrandolo localmente. La model card no documenta datos de entrenamiento, RLHF, DPO ni innovaciones de inferencia como decodificacion especulativa o atencion lineal; toda la informacion disponible se refiere al proceso de cuantizacion.

## Capacidades

Las capacidades corresponden al modelo base Qwen4-35B-A3B, no documentadas de forma especifica en la model card de esta cuantizacion. A partir de la informacion disponible:

- Generacion de texto autoregresiva con arquitectura MoE de 35B totales y 3B activos por token.
- Razonamiento y conocimiento general evaluados parcialmente mediante MMLU zero-shot (369/456 aciertos en un subconjunto de desarrollo).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Ejecucion local en GPU AMD de consumo mediante el runtime Caldera con soporte H64.

## Casos de uso

- Inferencia local en GPU AMD de consumo: el paquete esta disenado para ejecutarse en una RX 9070 XT de 16 GiB con ROCm/HIP 7.2.1 y 32 GiB de RAM, leyendo la tabla de embeddings de 10,73 GiB directamente desde SSD. Es util para experimentar con un MoE de 35B en hardware que no admite el checkpoint BF16.
- Evaluacion de tecnicas de cuantizacion extrema: el paquete permite medir perplejidad, divergencia KL frente a BF16 y precision en MMLU para comparar H64 frente a STQ u otros esquemas de cuantizacion.
- Investigacion en formatos de pesos alternativos: sirve como caso practico de un formato `.basalt` con tabla de niveles fijada a 16 KiB y codificacion circular H64, reproducible mediante el repositorio Pumita.
- Reproduccion de resultados de desarrollo: los datos publicados (perplejidad 4,99997, KL 0,16817 nats en 8.128 posiciones, MMLU 369/456) permiten validar la instalacion y la integridad del paquete mediante el hash SHA-256 indicado.
- Chat local con API: el walkthrough de Pumita incluye una regresion de cinco peticiones y una API de chat local, adecuada para pruebas de integracion en entornos Windows x64 con GPU AMD.
- Comparativa de compromisos tamano-calidad: junto con la variante Pumita 2.75 bpw, permite estudiar la curva de degradacion al reducir de 2,75 a 2,25 bpw en los expertos enrutados.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad | 4,99997 | Entradas de desarrollo reutilizadas |
| Divergencia KL frente a BF16 | 0,16817 nats | 8.128 posiciones evaluadas |
| MMLU zero-shot | 369/456 | Subconjunto de desarrollo |

La model card advierte explicitamente de que estas entradas de desarrollo reutilizadas no establecen la precision en el benchmark completo ni la paridad con BF16. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la referencia es una RX 9070 XT de 16 GiB con 32 GiB de RAM del sistema y lectura directa desde SSD de la tabla de embeddings de 10,73 GiB.
- GPU recomendadas: AMD Radeon RX 9070 XT (16 GiB) con ROCm/HIP 7.2.1 en Windows x64, segun la configuracion de referencia del autor. No se documentan GPU NVIDIA.
- GPU de consumo: si, cabe en una RX 9070 XT de 16 GiB con las condiciones indicadas (un usuario, contexto 1024, lectura directa desde SSD).
- Opciones de despliegue: exclusivamente la build Pumita de Caldera con lector H64 y tabla de niveles fijada a 16 KiB. Transformers, GGUF, vLLM, llama.cpp, Ollama y TGI no pueden abrir el fichero `.basalt`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pumita-2.25bpw | 35B totales / 3B activos | No disponible | `.basalt` (H64) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-Pumita-2.75bpw | 35B totales / 3B activos | No disponible | `.basalt` | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Trellis-H64 (Caldera) | 35B totales / 3B activos | No disponible | `.basalt` | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | Safetensors (BF16) | Apache 2.0 | Hugging Face |

La variante Pumita 2.25 bpw reduce el tamano frente a la 2.75 bpw y es identica en contenido al paquete Trellis-H64 anterior. Frente al checkpoint BF16 oficial, sacrifica precision (KL 0,16817 nats) a cambio de un fichero de 25,3 GB ejecutable en una GPU de 16 GiB.

## Limitaciones y advertencias

- Formato propietario `.basalt`: no es compatible con Transformers, GGUF, vLLM, llama.cpp ni Ollama; solo funciona con la build Pumita de Caldera con lector H64 y tabla de niveles fijada a 16 KiB.
- Requiere verificar el hash SHA-256 del fichero (26538914d9144684534b92e4fcd90d4316690e596d0ac90277bbbb3e4eb734f3) antes de ejecutarlo.
- Riesgo de degradacion de calidad: la divergencia KL de 0,16817 nats frente a BF16 en 8.128 posiciones indica una perdida medible de fidelidad; los resultados MMLU se limitan a un subconjunto de desarrollo (369/456) y no garantizan paridad con BF16.
- Contexto de ejecucion muy limitado en la configuracion de referencia: un usuario y contexto 1024, con lectura directa desde SSD de la tabla de embeddings.
- Dependencia de Windows x64 y ROCm/HIP 7.2.1 en la configuracion documentada; no se documenta soporte para Linux ni para GPU NVIDIA.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el formato y el runtime propietarios condicionan la portabilidad en produccion.
- Paquete con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw
- Fichero de pesos: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw/resolve/main/Qwen4-35B-A3B-Pumita-2.25bpw.basalt
- Variante Pumita 2.75 bpw: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw
- Paquete Trellis-H64 anterior: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera/blob/main/Qwen4-35B-A3B-Trellis-H64.basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Repositorio Pumita: https://github.com/casanovaalonso/pumita
- Guia de instalacion y chat en Windows con AMD: https://github.com/casanovaalonso/pumita/blob/main/docs/qwen4-amd-windows.md
- Build Pumita de Caldera: https://github.com/casanovaalonso/caldera
- Mediciones de desarrollo y comparativa STQ: https://github.com/casanovaalonso/pumita/blob/main/experiments/trellis_hip/QWEN_D275.md#development-measurements
- Licencia: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw/blob/main/THIRD_PARTY_NOTICES.md
