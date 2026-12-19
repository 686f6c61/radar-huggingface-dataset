# 1bit-MONSTER/ornith-1.5-9b-loom

## Resumen

Ornith-1.5-9B Loom es un paquete de despliegue (formato `.loom` con programas y una tarjeta `model.json`) publicado por el usuario 1bit-MONSTER para servir el checkpoint GGUF `Ornith-1.5-9B-Q4_K_M.gguf` del repositorio `ornith-ai/Ornith-1.5-9B-GGUF`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un empaquetado reproducible orientado a la pila de ejecución Loom sobre hardware AMD, generado en un Ryzen AI Max+ 395 ("Strix Halo") mediante el flujo `loom-skills`.

El interés técnico del paquete está en dos frentes. Por un lado, expone un pipeline `image-text-to-text` con visión y decodificación especulativa mediante MTP (multi-token prediction), con etiquetas `think` opcionales en la plantilla de chat. Por otro, publica una metodología de validación de cuantizaciones poco habitual: mide la divergencia KL frente al GGUF BF16 de referencia y fija un umbral de calidad del 95 % de coincidencia en el token top-1, umbral que la cuantización Q4_K_M empaquetada no alcanza (91,8 %).

El modelo subyacente es un transformer de aproximadamente 9.000 millones de parámetros (el nombre lo indica; el dato exacto no está desglosado en la información disponible), con licencia MIT y pesos en formato GGUF. Su relevancia ahora es doble: demuestra una alternativa de inferencia en GPUs AMD con ventajas medidas frente a llama.cpp ROCm y, al mismo tiempo, advierte explícitamente de que el binario servido está por debajo del estándar de calidad declarado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas y atencion no disponible) |
| Parametros totales | ~9B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Inferida por los benchmarks del paquete: al menos 32k tokens (no confirmada en la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en `.loom` con `model.json`) |

Datos adicionales del paquete: pipeline `image-text-to-text`, 118 descargas y 0 likes en el momento de la consulta, creado el 2026-12-02 y actualizado el 2026-12-16.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí se detalla es la arquitectura del paquete de inferencia: un preset de Loom con decodificación especulativa basada en MTP con profundidad 3, soporte de visión y una plantilla de chat con etiquetas `think` que pueden desactivarse mediante `chat_template_kwargs` (`enable_thinking: false`).

La innovación técnica destacable es la propia capa de empaquetado y su instrumentación de calidad. El autor mide cada cuantización contra el GGUF BF16 de referencia (`Ornith-1.5-9B-BF16.gguf`, 18,41 GB, PPL 10,3369 ± 0,45344) usando `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit `345dbad3c`), en CPU con `-ngl 0 -t 4`, sobre 16 ventanas de 512 tokens de wikitext-2-raw. El umbral declarado es del 95 % de coincidencia top-1.

| Fichero | Tamano | KLD medio vs BF16 | Top-1 coincidente |
|---|---|---|---|
| BF16 (referencia) | 18,41 GB | 0,0000 | 99,97 % (contra sus propios logits) |
| Q8_0 | 9,79 GB | 0,0041 | 98,06 ± 0,22 % (cumple) |
| Q6_K | 7,56 GB | 0,0193 | 94,88 ± 0,34 % (no cumple) |
| Q5_K_M | 6,64 GB | 0,0220 | 93,85 ± 0,38 % (no cumple) |
| Q4_K_M (empaquetado) | 5,78 GB | 0,0424 | 91,79 ± 0,43 % (no cumple) |
| Q3_K_M (sin imatrix) | 4,73 GB | 0,2226 | 79,53 ± 0,63 % (no cumple) |

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con `/v1/chat/completions`.
- Modo de razonamiento opcional controlado por la etiqueta de plantilla `enable_thinking`, desactivable por petición.
- Procesamiento de imagen y texto (`image-text-to-text`), con soporte de visión declarado en las etiquetas.
- Decodificación especulativa con MTP a profundidad 3 en el preset de Loom.
- Servicio concurrente: el paquete reporta mediciones con 4 streams simultáneos.
- Capacidades multilingües: no disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.

## Casos de uso

- Servicio local de chat con visión en estaciones de trabajo AMD: el paquete se sirve con `loom-serve` sobre `amdgpu://` y acepta peticiones de imagen y texto, lo que permite montar un asistente multimodal en local sin depender de GPUs NVIDIA.
- Procesamiento de documentos largos con prefill rápido: con 1.488 tok/s de prefill en documentos de 1k y 1.357 tok/s en documentos de 32k, el paquete es adecuado para resumir o extraer información de documentos extensos en un único paso de contexto.
- Atención al cliente automatizada: la ventana de al menos 32k tokens y la API compatible con OpenAI permiten gestionar conversaciones multi-turno con historial largo y varios usuarios concurrentes (4 streams agregados a 147 tok/s).
- Asistente con razonamiento conmutable: el parámetro `enable_thinking` permite activar el modo de razonamiento solo en consultas complejas, reduciendo coste de decodificación en consultas triviales.
- Evaluación de cuantizaciones en pipelines de MLOps: la metodología KLD/top-1 publicada sirve como plantilla para auditar cuantizaciones propias antes de desplegarlas, fijando un umbral objetivo (95 %) y un instrumento concreto (`llama-perplexity --kl-divergence`).
- Despliegue en entornos con memoria unificada: el paquete está generado para Strix Halo (Ryzen AI Max+ 395) y su preset con `--pool_backing=fixed` reserva el pool de memoria por adelantado, útil en máquinas con memoria compartida CPU/GPU.
- Prototipado de decodificación especulativa: el preset MTP profundidad 3 permite medir la ganancia de aceptación de tokens frente a llama.cpp sin drafting, como base para experimentos de aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de inferencia, medidos en un Ryzen AI Max+ 395 comparando Loom contra llama.cpp ROCm con el mismo GGUF y las mismas peticiones:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 47,2 | 60,0 | +27 % | 43,9 | 137 % |
| Decode tok/s, contexto 2k | 41,8 | 50,7 | +21 % | 43,3 | 117 % |
| Decode tok/s, contexto 32k | 38,6 | 45,5 | +18 % | 36,5 | 125 % |
| Prefill tok/s, documento 1k | 963,2 | 1.488,5 | +55 % | 3.043,6 | 49 % |
| Prefill tok/s, documento 2k | 947,2 | 1.494,2 | +58 % | 3.029,8 | 49 % |
| Prefill tok/s, documento 8k | 914,6 | 1.577,3 | +72 % | 2.949,6 | 53 % |
| Prefill tok/s, documento 16k | 811,1 | 1.450,5 | +79 % | 2.849,0 | 51 % |
| Prefill tok/s, documento 32k | 757,3 | 1.357,9 | +79 % | 2.667,1 | 51 % |
| 4 streams, decode agregado tok/s | 116,9 | 147,0 | +26 % | 174,5 | 84 % |

Caveats metodológicos declarados por el autor: los valores son medianas de una sola sesión; Loom se cronometra desde el cliente y llama.cpp desde su servidor; no hubo barrido de ajustes en ninguno de los dos motores; y en las filas de un stream Loom usa MTP profundidad 3 mientras llama.cpp ROCm no usa drafting, por lo que no es una comparación simétrica de motores. El porcentaje de tokens aceptados en decodificación especulativa figura como no disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia según el fichero GGUF: 5,78 GB (Q4_K_M, el empaquetado), 6,64 GB (Q5_K_M), 7,56 GB (Q6_K), 9,79 GB (Q8_0, el que cumple el umbral de calidad) y 18,41 GB (BF16).
- Entorno de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada y dispositivo `amdgpu://`.
- GPU recomendadas: no se documentan modelos concretos; el paquete está generado y medido exclusivamente para AMD Strix Halo. El soporte en A100, H100 o RTX 4090 no está documentado.
- Cabe en GPU de consumo: el Q4_K_M (5,78 GB) y el Q8_0 (9,79 GB) caben en GPUs de consumo con 8-12 GB de VRAM en teoría, pero la información disponible no confirma compatibilidad con CUDA ni con llama.cpp estándar para este paquete `.loom`.
- Opciones de despliegue: `loom-serve` (pila Loom, `pipx install "hrx-loom[hf]==0.3.0"`); llama.cpp ROCm se usa como referencia comparativa con el mismo GGUF; vLLM, Ollama o TGI no están documentados.
- Notas de arranque: con el límite por defecto de memlock (8 MiB) hay que lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o elevar `ulimit -l`. El parámetro `completion_spin_ns=4294967295` activa espera activa de completions en GPU (consume CPU mientras hay trabajo en vuelo).
- Latencia y throughput: 60 tok/s de decode con prompt corto, 45,5 tok/s a 32k de contexto, 1.488 tok/s de prefill a 1k y 1.357 tok/s a 32k, con 4 streams agregando 147 tok/s.

## Comparativa con modelos similares

No hay en la información disponible datos de modelos comparables de la misma categoría (9B multimodal) ni benchmarks de calidad que permitan situar a Ornith-1.5-9B frente a alternativas. La única comparación documentada es entre cuantizaciones del propio modelo:

| Alternativa | Tamano | Top-1 vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-9B Q8_0 (mismo repo) | 9,79 GB | 98,06 % | MIT | Disponible en `ornith-ai/Ornith-1.5-9B-GGUF` |
| Ornith-1.5-9B Q6_K | 7,56 GB | 94,88 % | MIT | Disponible |
| Ornith-1.5-9B Q4_K_M (este paquete) | 5,78 GB | 91,79 % | MIT | Disponible (empaquetado Loom) |
| Ornith-1.5-9B BF16 | 18,41 GB | 99,97 % (autorreferencia) | MIT | Disponible |

En cuanto a motores de inferencia, la comparativa relevante es Loom frente a llama.cpp ROCm, con las ganancias de throughput recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- El propio autor declara que este paquete está por debajo de su estándar de calidad: la cuantización Q4_K_M empaquetada obtiene 91,8 % de coincidencia top-1 frente al umbral del 95 %. Para uso con calidad, la model card recomienda `Ornith-1.5-9B-Q8_0.gguf` (98,1 %) o el GGUF a precisión completa. Hay una reconstrucción sobre Q8_0 en cola (issue #3723) y la tarjeta cambiará cuando se publique.
- La etiqueta `gate-waived` indica que el paquete se publicó con una excepción explícita al control de calidad; conviene no tratarlo como una versión validada.
- Riesgo de alucinación: no hay datos de benchmarks de calidad ni evaluaciones de fidelidad que permitan acotarlo; en un modelo de ~9B cuantizado a 4 bits el riesgo es relevante en tareas factuales.
- Idiomas soportados: no disponibles; no se puede asumir un rendimiento multilingüe homogéneo.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligación habitual de conservar el aviso de copyright y la licencia. Al ser un paquete derivado, conviene verificar también la licencia del repositorio base `ornith-ai/Ornith-1.5-9B-GGUF`.
- Dependencia de plataforma: el paquete `.loom` está atado a la pila Loom (`hrx-loom==0.3.0`) y a AMD `amdgpu://`; no hay evidencia de que funcione en CUDA, Apple Silicon u otros backends.
- Requisitos de sistema: el límite de memlock por defecto (8 MiB) impide el arranque normal y exige `systemd-run` o elevar `ulimit -l`.
- Las mediciones de rendimiento son medianas de una sola sesión y con elecciones de drafting distintas en cada motor (MTP profundidad 3 en Loom, sin drafting en llama.cpp), por lo que las ganancias porcentuales no son directamente atribuibles solo al motor.
- El historial de calidad de la cuantización Q3_K_M (79,5 % de coincidencia top-1) desaconseja bajar de Q4_K_M en este modelo.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/ornith-1.5-9b-loom
- Repositorio del modelo base (GGUF): https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Pila Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Issue de reconstrucción sobre Q8_0: referencia #3723 (citada en la model card, sin URL directa disponible)
