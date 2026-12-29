# 1bit-MONSTER/minicpm-v-4-loom

## Resumen

MiniCPM-V-4 Loom es un paquete de despliegue para AMD Loom que empaqueta el checkpoint GGUF `ggml-model-Q6_K.gguf` del modelo multimodal OpenBMB/MiniCPM-V-4, publicado por el usuario 1bit-MONSTER. No es un modelo nuevo: es una integración reproducible del GGUF oficial de MiniCPM-V-4 en el formato `.loom` del ecosistema Loom de ROCm, orientada a ejecución en GPU AMD Ryzen AI Max+ 395 («Strix Halo», gfx1151).

El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) con 32.768 tokens de contexto por petición, concurrencia de 4 peticiones y un máximo de 4.096 tokens de salida. Su relevancia práctica está en la trazabilidad: el autor documenta la selección de cuantización mediante una ladder medida con `llama-perplexity --kl-divergence` frente a una referencia BF16 convertida, estableciendo que Q6_K (2,96 GB) es la cuantización más pequeña que supera el umbral del 95 % de coincidencia top-1 (95,37 ± 0,33 %) y publicando además cifras de rendimiento medidas en hardware.

El modelo base tiene 3.605.834.240 parámetros de peso (aproximadamente 3,6 B) y se distribuye bajo licencia Apache 2.0. La integración en Loom soporta actualmente solo texto: la entrada de imagen del modelo original no está habilitada en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base (MiniCPM-V-4); el paquete Loom expone solo la torre de texto en inferencia |
| Parametros totales | 3.605.834.240 (aproximadamente 3,6 B) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 32.768 tokens por petición (preset `chat`) |
| Tipos de cuantizacion | GGUF: Q6_K (incluido en este paquete, 2,96 GB), Q8_0 (3,83 GB), Q5_K_M (2,56 GB), Q4_K_M (2,19 GB), Q3_K_M (1,79 GB, cuantizado localmente sin imatrix) |
| Idiomas soportados | no disponible (la model card del paquete no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`ggml-model-Q6_K.gguf`) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: el archivo `parameter/ggml-model-Q6_K.gguf` es el GGUF Q6_K sin modificar de `OpenBMB/MiniCPM-V-4-gguf` (commit `60090eec`), con sha256 `fc78a557d5bcc3cb21f99667f97fe3e0381fc129d586d1532fffe1926ec53bd1`, idéntico al fichero publicado en origen. El autor no ejecutó cuantizador ni conversor sobre este fichero.

La validación de calidad se hizo contra una referencia BF16 generada localmente con `convert_hf_to_gguf.py` a partir de la torre de texto del checkpoint `openbmb/MiniCPM-V-4` (el codificador de visión queda fuera de la puntuación), con perplejidad 10,7436 ± 0,47034 y sha256 `f0a7b2dd…`. El instrumento fue `llama-perplexity --kl-divergence` sobre un fork de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de wikitext-2-raw (sha256 `173c87a5…`). No hay información sobre datos de entrenamiento, composición del dataset ni ajuste por RLHF o DPO del modelo original. El paquete tampoco incluye decodificación especulativa (no hay bloque de drafter en `llm_config.json`) ni modo de razonamiento (`thinking: never`).

## Capacidades

- Generación de texto conversacional multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 32.768 tokens por petición y hasta 4.096 tokens de salida.
- Concurrencia de hasta 4 peticiones simultáneas.
- Control de muestreo amplio: temperatura, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- Sin soporte de tool calling ni function calling: la plantilla de chat no incluye formato de herramientas y el gate de agente se omite.
- Sin capacidades de visión en este paquete: la entrada de imagen existe en el modelo upstream, pero Loom no la soporta.
- Sin modo de razonamiento o effort configurable (marcado como no aplicable, `thinking: never`).
- Capacidades multilingües: no disponibles en la documentación del paquete, aunque hereda las del modelo base MiniCPM-V-4.

## Casos de uso

- Servicio local de chat en estaciones de trabajo con Ryzen AI Max+ 395: el paquete se despliega con `loom-fetch` y `loom-serve` y expone `/v1/chat/completions` en el puerto 8080, sirviendo 4 peticiones concurrentes con 32.768 tokens de contexto sin depender de la nube.
- Prototipos de agentes conversacionales en local: permite probar conversaciones de varios turnos con historial largo (hasta 32k tokens) usando clientes ya compatibles con la API de OpenAI, sin necesidad de reescribir integraciones.
- Evaluación de cuantizaciones para integración en producción: la ladder medida (KLD y coincidencia top-1 de Q8_0 a Q3_K_M) sirve de guía para elegir el equilibrio entre huella de memoria (1,79-3,83 GB) y fidelidad de logits frente a BF16.
- Cablear una interfaz de chat para pruebas de regresión de prompts: con 53,20 tok/s de decodificación codiciosa y 2.693,3 tok/s de prefill sobre prompts de ~1,1k tokens (medido en Q6_K), es viable iterar sobre plantillas y prompts de sistema en local.
- Generación de texto offline en entornos sin GPU NVIDIA: el flujo está orientado a AMD (amdgpu, Strix Halo), cubriendo un nicho con menos alternativas de despliegue documentadas.
- Benchmarking reproducible de motores de inferencia: el paquete incluye instrumentos y hashes suficientes (sha256 del GGUF, del dataset y de la referencia BF16) para repetir las mediciones con `loom-benchmark perf.py --kind loom`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son de fidelidad de cuantización y de rendimiento del motor:

| Paquete | Tamano | KLD medio vs BF16 | Same top-1 |
|---|---|---|---|
| Referencia BF16 (convertida, no publicada) | — | 0,0000 | 100,00 % |
| `ggml-model-Q8_0.gguf` | 3,83 GB | 0,0013 | 98,09 ± 0,21 % |
| `ggml-model-Q6_K.gguf` (este paquete) | 2,96 GB | 0,0101 | 95,37 ± 0,33 % |
| `ggml-model-Q5_K_M.gguf` | 2,56 GB | 0,0175 | 93,26 ± 0,39 % (bajo el umbral) |
| `ggml-model-Q4_K_M.gguf` (tarjeta anterior) | 2,19 GB | 0,0481 | 89,85 ± 0,47 % (bajo el umbral) |
| `minicpm-v-4-local-Q3_K_M.gguf` (local, sin imatrix) | 1,79 GB | 0,1187 | 84,39 ± 0,57 % (bajo el umbral) |

Rendimiento medido del paquete Q6_K (2026-12-23, `loom-benchmark perf.py`, AMD Ryzen AI Max+ 395 gfx1151, modo codicioso sin drafter):

| Metrica | Valor |
|---|---|
| Decodificacion tok/s (300 tokens) | 53,20 |
| Decodificacion tok/s tras prompt de ~2k (256 tokens) | 49,22 |
| Prefill tok/s (~1,1k) | 2.693,3 |
| Prefill tok/s (~2,2k) | 2.606,2 |

Las mediciones se tomaron en una máquina compartida, por lo que el autor las presenta como suelo; en carga ligera (08:39Z) registró 62,91 / 56,11 / 3.175,4 / 3.028,0. No se ha medido una línea base de llama.cpp en la misma sesión para este paquete Q6_K.

## Requisitos de hardware

- Hardware validado: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), dispositivo `amdgpu://`, con `completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- VRAM estimada: el paquete Q6_K ocupa 2,96 GB en disco; el repo completo almacena además el Q8_0, sumando 3,0 GB de repo. No se indica un requisito exacto de VRAM inferencial.
- GPU recomendadas: no disponible más allá de la GPU integrada del Ryzen AI Max+ 395; no se publican datos para A100, H100 ni RTX 4090.
- Cabe en memoria unificada de gama consumer (Strix Halo), con presupuesto de memoria de 2,96 GB de pesos más overhead de contexto; no hay datos para GPUs consumer discretas.
- Opciones de despliegue: exclusivamente el stack Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`). No se ha medido llama.cpp en este paquete; vLLM, Ollama y TGI no están documentados para esta integración.
- Latencia y throughput: 53,20 tok/s de decodificación y hasta 2.693 tok/s de prefill en el hardware citado; 4 solicitudes concurrentes simultáneas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4 Loom (Q6_K, este paquete) | 3,6 B | 32.768 tokens por petición | Same top-1 95,37 % vs BF16; 53,20 tok/s decode, 2.693 tok/s prefill | Apache 2.0 | Hugging Face (paquete Loom) |
| MiniCPM-V-4 Q4_K_M (tarjeta anterior en Loom) | 3,6 B | no disponible | Same top-1 89,85 % vs BF16 (bajo el umbral); 2,19 GB | Apache 2.0 | tarjeta anterior, sha256 `b0ff610e…` |
| MiniCPM-V-4 Q8_0 (opción de la misma ladder) | 3,6 B | no disponible | Same top-1 98,09 % vs BF16; 3,83 GB | Apache 2.0 | fichero GGUF en la ladder del autor |
| OpenBMB/MiniCPM-V-4-gguf (upstream) | 3,6 B | no disponible | Sin métricas propias en la documentación del paquete | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sin multimodalidad en esta integración: aunque el modelo base MiniCPM-V-4 procesa imágenes, Loom no soporta entrada de imagen en el paquete; cualquier caso de uso con visión requiere otro despliegue.
- Sin tool calling ni function calling: la plantilla de chat no tiene formato de herramientas; no es apto para pipelines de agentes con invocación de funciones.
- Sin modo de razonamiento: `thinking: never`; no se puede activar esfuerzo de razonamiento.
- Sin decodificación especulativa: no hay bloque de drafter, lo que limita el techo de throughput a la decodificación codiciosa.
- Riesgo de alucinación y sesgos: no evaluados en la documentación; los resultados de benchmarks estándar no están publicados, por lo que no hay evidencia de calidad tarea por tarea.
- Idioma: no se declaran idiomas soportados; el comportamiento en castellano no está verificado.
- Licencia: Apache 2.0 en el paquete y en el modelo base, pero se recomienda verificar las condiciones del stack Loom (hrx-loom 0.3.0) para uso comercial.
- Hardware: solo validado en AMD Ryzen AI Max+ 395; las cifras de rendimiento son de una máquina compartida y se documentan como suelo, no como valor de referencia en carga aislada.
- Integridad: el gate `kernel_tests` figura como «sin evidencia» y el gate `golden` no se muestra completo en la información disponible; conviene revisar la correctitud numérica de los kernels antes de producción.
- Tamaño de muestra: 251 descargas y 0 likes; el paquete no tiene aún adopción significativa ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-v-4-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-V-4-gguf
- Checkpoint de referencia: https://huggingface.co/openbmb/MiniCPM-V-4
- Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
