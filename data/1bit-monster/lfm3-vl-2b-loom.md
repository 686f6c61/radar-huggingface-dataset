# 1bit-MONSTER/lfm3-vl-2b-loom

## Resumen

LFM3-VL-2B-Loom es un paquete de despliegue para Loom (el runtime de AMD ROCm/hrx-system) del checkpoint multimodal LiquidAI/LFM3-VL-2B-GGUF en su cuantización Q8_0. Lo publica el usuario 1bit-MONSTER y no es un reentrenamiento ni un fine-tune de pesos: el GGUF subyacente se mantiene sin modificar y lo que se aporta son programas `.loom` y una tarjeta `model.json` para servirlo con `loom-serve` sobre hardware AMD (en concreto, un Ryzen AI Max+ 395 "Strix Halo", gfx1151).

El interés práctico está en que el autor documenta una metodología reproducible de selección de cuantización: frente al BF16 de referencia, Q8_0 conserva un 96,91 % de coincidencia en el top-1 del siguiente token (KLD medio 0,0035) y es la cuantización más pequeña que supera el umbral del 95 % fijado, mientras que Q4_K_M baja al 77,57 %. Sobre ese Q8_0 (1,85 GB) se publican además cifras de rendimiento medidas con `loom-benchmark`, con 110,8 tok/s de decodificación y hasta 7,2k tok/s de prefill en un prompt de ~2k tokens.

El modelo base es un modelo de lenguaje con capacidad de visión de 2B parámetros de LiquidAI, servido aquí con plantilla de chat y modo de razonamiento opcional (etiquetas think, desactivables con `enable_thinking: false`). Su relevancia es acotada pero clara: permite ejecutar inferencia local multimodal de un modelo de 2B en una APU de AMD con memoria unificada, sin GPU dedicada, y comparar directamente el rendimiento de Loom frente a llama.cpp ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM3-VL-2B; sin detalle de arquitectura en la información proporcionada) |
| Parametros totales | 2B (según el identificador LFM3-VL-2B; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; el paquete incluye mediciones con contextos de 2k, 8k, 16k y 32k tokens |
| Tipos de cuantizacion | Q8_0 (paquete principal, 1,85 GB); el autor referencia además BF16 (3,47 GB), Q5_K_M (1,26 GB), QAD-Q4_0 (1,05 GB) y Q4_K_M (1,10 GB) en la escalera de medición |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (Q8_0, sha256 `e138e541…`) empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, preprocesador de visión ni composición del dataset de entrenamiento) en la documentación proporcionada. Lo que sí se documenta es el proceso de cuantización: se parte del archivo `LFM3-VL-2B-BF16.gguf` de LiquidAI (commit `1add221a`, sha256 `a7a514bd201faba4d329ec6d252253272904652576f0557ee84a106544d90298`) y se evalúa cada cuantización con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw.

Los resultados de esa escalera de medición son: BF16 de referencia con perplejidad 105,8187 ± 6,42289 y 100 % de coincidencia top-1; Q8_0 con KLD medio 0,0035 y 96,91 ± 0,27 % de coincidencia top-1; Q5_K_M con KLD 0,0474 y 87,35 ± 0,52 %; QAD-Q4_0 con KLD 0,1450 y 79,24 ± 0,64 %; y Q4_K_M con KLD 0,1520 y 77,57 ± 0,65 %. La regla de selección aplicada es escoger la cuantización más pequeña que supere el 95 % de coincidencia top-1.

El paquete `.loom` se genera con el flujo `loom-skills` en un AMD Ryzen AI Max+ 395 y se sirve con `hrx-loom 0.3.0` en modo `chat`. No se menciona en la información disponible ningún proceso de RLHF, DPO ni ajuste posterior por parte del autor del paquete.

## Capacidades

- Generación de texto conversacional, con plantilla de chat y endpoint compatible con la API de `/v1/chat/completions` de OpenAI.
- Capacidad de visión (VL), heredada del modelo base LFM3-VL-2B; el paquete no documenta el formato de entrada de imagen ni los tipos de resolución admitidos.
- Modo de razonamiento opcional (etiquetas think), desactivable por petición mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Inferencia con contexto largo: el paquete incluye mediciones de rendimiento con prompts de hasta 32k tokens.
- Servicio multiusuario: se han medido 4 flujos paralelos con decodificación agregada.
- Sin evidencia documentada de tool calling, function calling, uso de agentes, capacidades de audio ni códigos de lenguaje específicos.

## Casos de uso

- Servicio local de chat multimodal en una APU AMD: con `loom-serve` y `--device=amdgpu://` se levanta un endpoint compatible con OpenAI en 127.0.0.1:8080 y se atienden peticiones de texto (y, por el modelo base, de visión) sin GPU dedicada ni servidor en la nube.
- Prototipado de agentes en escritorio con Strix Halo: la decodificación de 110,8 tok/s en Q8_0 y los 7,2k tok/s de prefill a ~2k tokens permiten ciclos de interacción con contexto medio suficientes para pruebas de razonamiento en varios pasos, aunque el paquete no documenta tool calling nativo.
- Evaluación comparativa de runtimes de inferencia: el paquete incluye una metodología explícita (mismo GGUF, misma máquina, mismas peticiones) para medir Loom frente a llama.cpp ROCm, útil en equipos que comparan backends sobre el mismo hardware.
- Procesamiento de documentos de hasta 32k tokens: el prefill medido en Q8_0 es de 7092,9 tok/s a ~1k y 7209,1 tok/s a ~2k; en la versión Q4_K_M anterior se midieron 5,9k tok/s a 8k y 4,8k tok/s a 32k, lo que sirve para resumir o extraer información de textos largos en local.
- Atención a varios usuarios simultáneos de bajo volumen: con 4 flujos en paralelo se midieron 588,0 tok/s agregados en Q4_K_M (358,9 tok/s en llama.cpp), cifra a tener en cuenta para pequeñas oficinas o demostraciones internas.
- Validación de cuantizaciones antes de producción: la escalera KLD/top-1 del autor permite decidir entre Q8_0 (1,85 GB, 96,91 %) y Q5_K_M (1,26 GB, 87,35 %) según margen de calidad disponible en memoria unificada.
- Reproducción de entornos de cuantización con fines de investigación: el detalle de hashes, ventanas y comando (`llama-perplexity --kl-divergence`) hace viable replicar el estudio de degradación por cuantización sobre otros modelos GGUF.

## Benchmarks y rendimiento

Calidad de cuantización (instrumento: `llama-perplexity --kl-divergence` de un fork de llama.cpp, CPU, 16 ventanas × 512 tokens de wikitext-2-raw; medición del 2026-12-16):

| Archivo | Tamaño | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| LFM3-VL-2B-BF16.gguf (referencia) | 3,47 GB | 0,0000 | 100,00 % |
| LFM3-VL-2B-Q8_0.gguf (este paquete) | 1,85 GB | 0,0035 | 96,91 ± 0,27 % |
| LFM3-VL-2B-Q5_K_M.gguf | 1,26 GB | 0,0474 | 87,35 ± 0,52 % |
| LFM3-VL-2B-QAD-Q4_0.gguf | 1,05 GB | 0,1450 | 79,24 ± 0,64 % |
| LFM3-VL-2B-Q4_K_M.gguf | 1,10 GB | 0,1520 | 77,57 ± 0,65 % |

Perplejidad del BF16 de referencia: 105,8187 ± 6,42289.

Rendimiento del paquete Q8_0 (loom-benchmark `perf.py`, AMD Ryzen AI Max+ 395 / Radeon 8060S, decodificación greedy sin drafter, mediana del prefill de 5 repeticiones, 2026-12-18):

| Métrica | Q8_0 (este paquete) |
|---|---|
| Decodificación tok/s (300 tokens) | 110,80 |
| Decodificación tok/s tras prompt de ~2k (256 tokens) | 108,01 |
| Prefill tok/s (~1k) | 7092,9 |
| Prefill tok/s (~2k) | 7209,1 |

Comparativa Loom vs llama.cpp ROCm (medida sobre el paquete Q4_K_M anterior, no re-medida sobre Q8_0; misma máquina, mismas peticiones, configuración por defecto):

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decodificación tok/s, prompt corto | 143,6 | 168,5 | +17 % | 208,9 | 81 % |
| Decodificación tok/s, 2k de contexto | 121,4 | 166,1 | +37 % | 203,8 | 82 % |
| Decodificación tok/s, 32k de contexto | 101,0 | 129,1 | +28 % | 153,3 | 84 % |
| Prefill tok/s, documento de 1k | 4930,5 | 6501,4 | +32 % | 14757,5 | 44 % |
| Prefill tok/s, documento de 2k | 5102,4 | 6550,0 | +28 % | 14636,3 | 45 % |
| Prefill tok/s, documento de 8k | 4635,2 | 5943,4 | +28 % | 13949,0 | 43 % |
| Prefill tok/s, documento de 16k | 3950,3 | 5476,3 | +39 % | 13127,1 | 42 % |
| Prefill tok/s, documento de 32k | 3521,0 | 4781,7 | +36 % | 11743,2 | 41 % |
| 4 flujos, decodificación agregada tok/s | 358,9 | 588,0 | +64 % | 820,1 | 72 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado en la información disponible resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El paquete está orientado a Loom sobre AMD ROCm/hrx-system; las mediciones se hicieron en un Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), APU con memoria unificada.
- Tamaño del GGUF Q8_0: 1,85 GB en disco. Para servicio con memoria fija (`--pool_backing=fixed`), hay que reservar el pool completo al arrancar; el tamaño exacto del pool no está documentado.
- No se documenta un requisito mínimo de VRAM; en una APU con memoria unificada, la restricción es la memoria del sistema asignada a la GPU.
- En GPU dedicada no se han publicado mediciones; en tarjetas de 8 GB o más (RTX 3060/4060 en adelante, RTX 4090, A100, H100) el archivo de 1,85 GB cabe holgadamente, aunque no hay datos de rendimiento.
- Despliegue: `hrx-loom 0.3.0` (instalación con `pipx install "hrx-loom[hf]==0.3.0"`), carga con `loom-fetch huggingface:1bit-MONSTER/lfm3-vl-2b-loom:chat --output=LFM3-VL-2B` y servicio con `loom-serve --model=LFM3-VL-2B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Alternativa documentada por comparación: llama.cpp con backend ROCm o Vulkan, cargando el mismo GGUF.
- Latencia y throughput: 110,8 tok/s de decodificación y 7,2k tok/s de prefill en Q8_0 sobre Strix Halo (tabla anterior). La variante `completion_spin_ns=4294967295` activa espera activa en CPU mientras hay trabajo en GPU; con ella se midieron las cifras.

## Comparativa con modelos similares

| Modelo / paquete | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/lfm3-vl-2b-loom (Q8_0, Loom) | 2B | hasta 32k medidos en pruebas | 110,8 tok/s decodificación; 7,2k tok/s prefill (Q8_0); 168,5 tok/s decodificación en Q4_K_M | LFM 1.0 | GGUF empaquetado `.loom` |
| 1bit-MONSTER/lfm3-vl-2b-loom (Q4_K_M anterior) | 2B | hasta 32k medidos en pruebas | 168,5 tok/s decodificación (Loom) vs 143,6 (llama.cpp); calidad 77,57 % top-1 | LFM 1.0 | GGUF empaquetado `.loom` |
| LiquidAI/LFM3-VL-2B-GGUF (BF16) | 2B | no disponible | PPL 105,8187; referencia de calidad | LFM 1.0 | GGUF en Hugging Face |
| llama.cpp ROCm sirviendo el mismo GGUF | 2B | hasta 32k medidos en pruebas | 143,6 tok/s decodificación corta; 3521 tok/s prefill a 32k (Q4_K_M) | LFM 1.0 (modelo) / MIT (runtime, según el proyecto) | Código abierto |

No se dispone de comparación con otros modelos de 2B multimodales (por ejemplo de la familia Qwen2-VL o Gemma) en la información proporcionada; no disponible.

## Limitaciones y advertencias

- La cuantización Q8_0 no es libre de pérdida: 96,91 % de coincidencia top-1 y KLD 0,0035 frente al BF16. Las cuantizaciones más pequeñas documentadas (Q5_K_M, QAD-Q4_0, Q4_K_M) bajan del umbral del 95 % y pueden degradar tareas sensibles.
- La comparativa de rendimiento Loom vs llama.cpp se midió sobre el paquete Q4_K_M anterior, no sobre el Q8_0 actual; además es resultado de una sola sesión (mediana de 1 en el caso de 4 flujos) y con los argumentos del servidor llama.cpp ROCm no registrados, por lo que la reproducibilidad exacta de esa tabla está limitada.
- La ventana de contexto máxima no está declarada; solo se han medido prompts de hasta 32k tokens.
- La licencia LFM 1.0 es "other" y no se detallan en la información disponible sus restricciones para uso comercial; conviene revisar el texto de la licencia antes de desplegar en producción.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinación del modelo base en la información proporcionada.
- El paquete depende de `hrx-loom 0.3.0` y de una GPU AMD compatible con amdgpu; en el registro de ejemplo no se especifica un `--device` para GPU NVIDIA.
- `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU, lo que afecta al consumo y a la disponibilidad de CPU si se comparte la máquina con otros procesos.
- No hay evidencia de soporte de tool calling, agentes o function calling, por lo que no debe asumirse su uso en pipelines que dependan de esas funciones.
- El paquete tiene 175 descargas y 0 likes en el momento de la consulta; no es un artefacto con validación amplia de la comunidad.

## Enlaces

- [Hugging Face: 1bit-MONSTER/lfm3-vl-2b-loom](https://huggingface.co/1bit-MONSTER/lfm3-vl-2b-loom)
- [Modelo base: LiquidAI/LFM3-VL-2B-GGUF](https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF)
- [Loom (ROCm/hrx-system) en GitHub](https://github.com/ROCm/hrx-system)
- [loom-skills en GitHub](https://github.com/loom-fun/loom-skills)
- [Web del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
