# 1bit-MONSTER/qwen3-vl-4b-instruct-loom

## Resumen

`1bit-MONSTER/qwen3-vl-4b-instruct-loom` es un paquete de despliegue en formato Loom (`.loom` más un `model.json`) construido sobre el checkpoint GGUF Q8_0 de Qwen3-VL-4B-Instruct, un modelo multimodal de 4.000 millones de parámetros desarrollado por Alibaba Qwen. No se trata de un modelo entrenado desde cero ni de un fine-tune: el autor empaqueta el GGUF sin modificar y lo acompaña de artefactos de compilación y configuración para el runtime Loom sobre GPUs AMD (concretamente Strix Halo, Ryzen AI Max+ 395 con Radeon 8060S).

El interés del paquete es de ingeniería de despliegue, no de modelado: el autor justifica la elección de la cuantización Q8_0 con una medición de divergencia KL frente al F16 de referencia. Q8_0 obtiene un 98,38 ± 0,20 % de coincidencia en el top-1 y una KLD media de 0,0018 sobre wikitext-2-raw, mientras que Q4_K_M cae al 91,20 ± 0,44 % y queda por debajo del umbral del 95 % que se ha fijado como criterio de selección. El paquete incluye además cifras comparativas de rendimiento frente a llama.cpp ROCm en la misma máquina.

La relevancia práctica es acotada pero clara: permite ejecutar un modelo visión-lenguaje de 4B con cuantización casi sin pérdida sobre un APU AMD de consumo, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`), y documenta de forma reproducible el coste en calidad de cada nivel de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); arquitectura interna de Qwen3-VL no detallada en la información disponible |
| Parametros totales | 4B (según el nombre del checkpoint base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada; los benchmarks de rendimiento del paquete evalúan contextos de hasta 32k tokens |
| Tipos de cuantizacion | Q8_0 (paquete principal, 4,28 GB); el autor mide además Q4_K_M (2,50 GB), Q3_K_M (2,07 GB) y F16 de referencia (8,05 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3VL-4B-Instruct-Q8_0.gguf) empaquetado en formato Loom (.loom + model.json) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un modelo de la familia Qwen3-VL de Alibaba Qwen con capacidad de entrada imagen-texto a texto. La información disponible no detalla la arquitectura interna (número de capas, configuración del encoder visual, mecanismos de atención ni si emplea atención lineal u otras variantes), ni los datos de entrenamiento, número de tokens, composición del dataset o si hubo RLHF/DPO. Todo ello se considera "no disponible" en esta ficha.

Lo que sí documenta el paquete es el proceso de empaquetado: se parte del GGUF `Qwen3VL-4B-Instruct-Q8_0.gguf` publicado en `Qwen/Qwen3-VL-4B-Instruct-GGUF` (revisión `1cd86afb`) y se generan programas `.loom` y una tarjeta `model.json` mediante el flujo `loom-skills` sobre una máquina AMD Ryzen AI Max+ 395. La validación de calidad se hizo con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw, usando el F16 como referencia de logits (perplejidad 12,7328 ± 0,61283). No se aplicó imatrix a la cuantización Q3_K_M generada localmente, lo que explica su degradación (KLD 0,1609, 83,09 % de coincidencia top-1).

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Comprensión de imágenes y respuesta en lenguaje natural sobre ellas, heredada de Qwen3-VL-4B-Instruct.
- Razonamiento y generación de código: capacidades propias de la familia Qwen3-VL, aunque no se documentan evaluaciones específicas en la información disponible.
- Servido mediante API compatible con OpenAI: el ejemplo de la tarjeta usa `POST /v1/chat/completions` con el campo `messages` en formato estándar, lo que facilita la integración con clientes existentes.
- Concurrencia: el paquete reporta mediciones con 4 streams paralelos (276,7 tok/s agregados en Loom frente a 203,5 tok/s en llama.cpp).
- Soporte de tool calling, agentes, modo thinking y capacidades multilingües: no disponible en la información proporcionada para este paquete.

## Casos de uso

- **Asistente visual local en estación de trabajo AMD**: el paquete está pensado para ejecutarse en un Ryzen AI Max+ 395 con Radeon 8060S mediante `loom-serve`, de modo que un desarrollador puede levantar un endpoint compatible con OpenAI en su propia máquina y enviar imágenes junto con texto sin depender de la nube.
- **Procesamiento de documentos con contexto largo**: las mediciones de prefill cubren documentos de hasta 32k tokens (1084,3 tok/s en Loom frente a 614,8 tok/s en llama.cpp), lo que lo hace adecuado para resumir o extraer información de documentos extensos acompañados de figuras.
- **Prototipado de aplicaciones multimodal con clientes OpenAI**: al exponer `/v1/chat/completions`, se puede apuntar cualquier SDK de OpenAI al endpoint local (`http://127.0.0.1:8080`) y validar flujos de visión antes de migrar a un modelo mayor o a un servicio gestionado.
- **Servicio multiusuario ligero**: con 4 streams concurrentes y 276,7 tok/s agregados medidos, es viable para un equipo pequeño que comparta una única máquina con GPU integrada, por ejemplo para clasificación de imágenes o extracción de campos en lotes.
- **Evaluación de cuantizaciones en producción**: el paquete sirve como referencia reproducible para decidir entre Q8_0 y Q4_K_M, ya que documenta KLD y coincidencia top-1 frente al F16; útil para equipos que necesitan justificar el compromiso entre 4,28 GB y 2,50 GB de pesos.
- **Integración en pipelines de CI/CD con verificación de calidad**: el criterio del 95 % de coincidencia top-1 y el instrumento (`llama-perplexity --kl-divergence`) son directamente reutilizables como test de regresión al recuantizar o actualizar el checkpoint base.
- **Despliegue en entornos sin root y con memlock limitado**: la tarjeta documenta el arranque con `systemd-run --user` y `SystemCallFilter=~io_uring_setup` para hosts con 8 MiB de memlock, lo que facilita su uso en máquinas corporativas con restricciones.

## Benchmarks y rendimiento

Calidad de cuantización (KLD media frente a F16 y coincidencia top-1, wikitext-2-raw, 16 ventanas × 512 tokens, CPU):

| Fichero | Tamano | KLD media vs F16 | Coincidencia top-1 |
|---|---|---|---|
| Qwen3VL-4B-Instruct-F16.gguf (referencia) | 8,05 GB | 0,0000 | 100,00 % |
| Qwen3VL-4B-Instruct-Q8_0.gguf (este paquete) | 4,28 GB | 0,0018 | 98,38 ± 0,20 % |
| Qwen3VL-4B-Instruct-Q4_K_M.gguf | 2,50 GB | 0,0546 | 91,20 ± 0,44 % |
| Qwen3VL-4B-Instruct-F16-local-Q3_K_M.gguf | 2,07 GB | 0,1609 | 83,09 ± 0,59 % |

Rendimiento frente a llama.cpp ROCm (medido sobre el paquete Q4_K_M anterior, no re-medido en Q8_0; AMD Ryzen AI Max+ 395 con Radeon 8060S, carga de máquina 4,23–6,77 en 32 núcleos):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 73,2 | 78,5 | +7 % | 91,5 | 86 % |
| Decode tok/s, contexto 2k | 50,0 | 67,0 | +34 % | 81,8 | 82 % |
| Decode tok/s, contexto 32k | 28,4 | 29,5 | +4 % | 31,6 | 93 % |
| Prefill tok/s, documento 1k | 1686,6 | 3060,0 | +81 % | 5792,5 | 53 % |
| Prefill tok/s, documento 2k | 1373,1 | 3030,4 | +121 % | 5575,0 | 54 % |
| Prefill tok/s, documento 8k | 1202,4 | 2159,2 | +80 % | 4550,2 | 47 % |
| Prefill tok/s, documento 16k | 823,4 | 1702,3 | +107 % | 3654,5 | 47 % |
| Prefill tok/s, documento 32k | 614,8 | 1084,3 | +76 % | 2622,2 | 41 % |
| 4 streams, decode agregado tok/s | 203,5 | 276,7 | +36 % | 347,2 | 80 % |
| Decodificación especulativa | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 4,28 GB de pesos en Q8_0, más overhead de contexto KV y del runtime; la máquina de referencia es un APU con memoria unificada (Ryzen AI Max+ 395), no una GPU discreta con VRAM dedicada.
- **GPU recomendadas**: el paquete está generado y validado para AMD Strix Halo (Radeon 8060S, Ryzen AI Max+ 395). No hay datos de funcionamiento en A100, H100 ni RTX 4090 en la información disponible.
- **Cabe en GPU de consumo**: sí, en el sentido de que el objetivo declarado es un APU AMD de gama alta para portátiles y mini-PC; no se documenta compatibilidad con GPUs NVIDIA de consumo.
- **Opciones de despliegue**: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`; el mismo GGUF puede servirse con llama.cpp ROCm, que es la referencia contra la que se compara. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: decode de 78,5 tok/s con prompt corto y 29,5 tok/s a 32k de contexto; prefill de 3060 tok/s en documentos de 1k y 1084,3 tok/s en 32k; 276,7 tok/s agregados con 4 streams (cifras de Loom sobre el paquete Q4_K_M).
- **Ajustes de arranque relevantes**: `--pool_backing=fixed` para reservar el pool de memoria por adelantado, `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU, y `systemd-run --user` con `SystemCallFilter=~io_uring_setup` en hosts con memlock de 8 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-VL-4B-Instruct, Q8_0, Loom) | 4B | No disponible (evaluado hasta 32k) | 98,38 % top-1 vs F16; 78,5 tok/s decode corto en Strix Halo | Apache 2.0 | Hugging Face, 152 descargas |
| Qwen/Qwen3-VL-4B-Instruct-GGUF (Q4_K_M) | 4B | No disponible | 91,20 % top-1 vs F16; 73,2 tok/s decode corto en llama.cpp | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen3-VL-4B-Instruct-GGUF (F16) | 4B | No disponible | Referencia de logits, PPL 12,7328 | Apache 2.0 | Hugging Face (oficial) |
| Qwen3-VL-4B-Instruct-Q3_K_M local (sin imatrix) | 4B | No disponible | 83,09 % top-1 vs F16 | Apache 2.0 | Generado localmente |

No se dispone de datos en la información proporcionada para comparar con alternativas de otros fabricantes (Llama, Gemma, Phi, etc.) en la misma categoría de visión-lenguaje de 4B.

## Limitaciones y advertencias

- **Paquete específico de plataforma**: los artefactos `.loom` están generados para AMD Strix Halo y el runtime Loom; fuera de ese entorno solo es aprovechable el GGUF subyacente.
- **Rendimiento no re-medido en Q8_0**: todas las cifras de velocidad comparadas con llama.cpp corresponden al paquete Q4_K_M anterior. El Q8_0 pesa un 71 % más (4,28 GB frente a 2,50 GB), por lo que es esperable un throughput menor no cuantificado.
- **Mediciones sobre máquina cargada**: la carga media era de 4,23 al inicio y 6,77 al final sobre 32 núcleos; el propio autor indica que las cifras son un suelo, no una medición en máquina silenciosa. Además, son la mediana de una única sesión.
- **Argumentos de llama.cpp no registrados**: no se documenta la build de llama.cpp ROCm ni sus argumentos de servidor, lo que limita la reproducibilidad exacta de la comparativa.
- **Cuantizaciones por debajo del umbral**: Q4_K_M (91,20 %) y Q3_K_M (83,09 %) no alcanzan el 95 % de coincidencia top-1 fijado por el autor; usar cuantizaciones más agresivas implica una degradación medible en la distribución de salida.
- **Sin decodificación especulativa**: el GGUF no incluye cabeza MTP y no hay drafter para este modelo exacto, por lo que la decodificación especulativa queda descartada.
- **Riesgo de alucinación y sesgos**: no se documenta ningún análisis de sesgos, evaluación de seguridad ni tasas de alucinación en la información disponible; al ser un modelo de 4B, cabe esperar las limitaciones habituales de esa escala.
- **Idiomas no especificados**: la tarjeta no declara cobertura lingüística; no se puede asumir soporte de castellano sin verificación propia.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen3-VL-4B-Instruct en su repositorio oficial antes de desplegar en producción.
- **Madurez del ecosistema**: 152 descargas y 0 likes; el runtime Loom y el fork de llama.cpp empleados son proyectos con trazabilidad limitada, y la tarjeta exige versiones concretas (`hrx-loom==0.3.0`).

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/qwen3-vl-4b-instruct-loom
- Modelo base (GGUF oficial): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
