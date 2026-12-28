# asf0/Qwen3.8-27B-Strix-Overlays

## Resumen

Qwen3.8-27B-Strix-Overlays es una cuantizacion especifica para AMD Strix Halo (objetivo `gfx1151`, biblioteca `libstrix`) del modelo base Qwen/Qwen3.8-27B, publicada por el usuario asf0 el 28 de diciembre de 2026. No es un modelo nuevo: es un overlay de precision reducida diseñado para ejecutar el modelo dense de 27.000 millones de parametros en un APU Strix Halo con memoria unificada, sin necesidad de una GPU dedicada de gran VRAM.

La propuesta tecnica destaca por una mezcla ponderada sin pesos de 4 bits: un 80 % de capas en W5A16 con grupos de 32 y un 20 % en W8A16 con grupos de 32, combinadas con rotacion Hadamard-128 y 160 pasos de KL-QAD sobre las normas. El resultado ocupa 17,3 GiB en disco (18,6 GB de repositorio) y, segun el autor, reduce el BOS-KLD un 33 % frente a su variante Strix-Mix-H128 (0,00686 frente a 0,01015), igualando la precision de FP8 con aproximadamente la mitad de huella de memoria.

Su relevancia actual es acotada pero muy concreta: demuestra que un modelo de 27B puede correr en un entorno consumer high-end con NPU XDNA2 y kernels especificos (`LUT16`/`W5`) a velocidades de prefill de 759-926 tok/s, algo inalcanzable con las cuantizaciones habituales de vLLM en ese hardware. El precio es una dependencia fuerte de `libstrix` y del pipeline `image-text-to-text` heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dense (overlay cuantizado del modelo base Qwen3.8-27B; la ficha no detalla la arquitectura interna del base) |
| Parametros totales | 27 B (heredados del modelo base) |
| Parametros activos | No aplica (modelo dense, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el script de evaluación usa profundidad 2048 y 8k en prefill) |
| Tipos de cuantizacion | Overlay mixto: 80 % W5A16-g32 + 20 % W8A16-g32, con rotacion Hadamard-128 y 160 pasos de KL-QAD; 0 % de pesos en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`qwen38-27b-strix-w5-h128.safetensors`), overlay `strix_overlay_v1` aplicado sobre el modelo base |
| Pipeline declarado | image-text-to-text |
| Tamaño en disco | 17,3 GiB (18,6 GB de repositorio) |
| Hardware objetivo | AMD Strix Halo (`gfx1151`), ROCm, NPU XDNA2 |
| Biblioteca / motor | `libstrix` (`strix-vllm`), etiqueta `vllm` |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es un overlay de cuantizacion post-entrenamiento sobre Qwen/Qwen3.8-27B. El mecanismo `strix_overlay_v1` aplica un safetensors de correcciones (`qwen38-27b-strix-w5-h128.safetensors`) sobre los pesos del modelo base mediante la variable de entorno `STRIX_QWEN35_OVERLAY`, de modo que los pesos originales se mantienen y solo se sustituye la representacion cuantizada en tiempo de carga.

La cuantizacion combina tres tecnicas. Primero, una asignacion mixta por capas: el 80 % de los pesos se guardan en W5A16 con granularidad de grupo 32, y el 20 % restante en W8A16, tambien con grupo 32, evitando por completo los pesos de 4 bits. Segundo, una rotacion Hadamard-128 aplicada antes de cuantizar, que dispersa los valores atipicos y reduce el error de redondeo en las matrices de proyeccion. Tercero, 160 pasos de KL-QAD (quantization-aware distillation con divergencia KL) que ajustan las normas para minimizar la divergencia respecto al modelo en BF16. Segun el autor, esta combinacion reduce el BOS-KLD un 33 % respecto a su variante previa Strix-Mix-H128 (0,00686 frente a 0,01015) y coincide con FP8 en GSM8K emparejado.

No se han publicado detalles del dataset de entrenamiento del modelo base en la informacion disponible, ni datos sobre RLHF o DPO. El propio overlay no introduce datos de entrenamiento adicionales mas alla del proceso de calibracion/distilacion cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en el modelo dense de 27B base.
- Generacion de codigo y resolucion de problemas matematicos (evaluado en GSM8K emparejado con 237/250 aciertos).
- Soporte declarado `image-text-to-text` en el pipeline, heredado del modelo base; el overlay no altera la modalidad.
- Modo "thinking" mencionado en la evaluacion de GSM8K (se evalua con thinking desactivado, lo que implica que el modelo base soporta activarlo).
- Carga como overlay sobre los pesos ascendentes, sin reentrenamiento.
- Ejecucion acelerada con prefill en la NPU XDNA2 (`DENSE_MLP`) y decodificacion especulativa DFlash2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado en AMD Strix Halo: desarrollar y evaluar el modelo en un APU sin GPU dedicada, aprovechando la memoria unificada del chip para cargar 17,3 GiB de pesos y ejecutar inferencia local con ROCm.
- Servicio local de codigo asistido: usar la ventana de contexto del modelo base para autocompletar y explicar codigo en un entorno de desarrollo personal o de pequeno equipo, con un motor vLLM personalizado (`strix-vllm`) sobre el APU.
- Evaluacion de tecnicas de cuantizacion: reproducir el experimento de BOS-KLD, mantenimiento de precision frente a FP8 y comparativa con W4A16 universal usando los scripts y metricas publicados.
- Inferencia multimodal de baja latencia: aplicar el pipeline `image-text-to-text` heredado para tareas de describir y consultar imagenes en local sobre Strix Halo, sin enviar datos a la nube.
- Serving de GSM8K-like en produccion interna: el modelo mantiene el 94,8 % de aciertos del FP8 en GSM8K emparejado, lo que permite usarlo como verificador de razonamiento matematico en pipelines internos.
- Experimentacion con decodificacion especulativa: probar la configuracion DFlash2 (`s=7`, `n=1` y `n=4`) para reproducir 37,9 / 104,1 tok/s con `53,53 GiB` de KV cache, como referencia para otros modelos cuantizados.
- Benchmarking de NPU XDNA2: usar el caso DENSE_MLP de 8k con 926 tok/s y 85,2 % de ocupacion NPU para caracterizar rendimiento en prefill, muy util para quienes desarrollan kernels o recetas en `libstrix`.

## Benchmarks y rendimiento

Evaluacion proporcionada por el autor, sobre AMD Strix Halo (`gfx1151`, `strix-vllm`), con WikiText-2 held-out a `depth=2048` y GSM8K emparejado (`n=250`, thinking off):

| Metrica | Valor |
|---|---|
| BOS-KLD @ 2k (`STRIX_NPU=1`, vs BF16) | 0,00686 (`p95 = 0,0231`, 97,02 % top-1, PPL 3,802 → 3,808, +0,15 %) |
| GSM8K emparejado (n=250, vs FP8 237/250) | 237/250 (94,8 %), +4/-4, McNemar p = 1,0000 (empate exacto con FP8) |
| Prefill NPU XDNA2 (DENSE_MLP) | 759 tok/s (2k, +26,2 %) / 926 tok/s (8k, +37,2 %, 85,2 % NPU ocupada) |
| DFlash2 Spec Speed (s=7, n=1 / n=4) | 37,9 / 104,1 tok/s (4,66 tok/step; 26,94 GiB pesos+borrador, 53,53 GiB KV) |
| Reduccion de BOS-KLD vs Strix-Mix-H128 | -33 % (0,00686 frente a 0,01015) |

No hay datos de MMLU, HumanEval, GPQA ni otros benchmarks generales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 17,3 GiB solo de pesos; la configuracion de decodificacion especulativa reportada suma `26,94 GiB` entre pesos y borrador, mas `53,53 GiB` de KV cache, para un total de aproximadamente `80,5 GiB` en la configuracion DFlash2 descrita.
- GPU/APU objetivo: AMD Strix Halo con `gfx1151` y NPU XDNA2; es un requisito explicito, no opcional, segun la model card.
- Cabe en consumer GPU: no en una RTX 4090 de 24 GB con la configuracion DFlash2; sin decodificacion especulativa los 17,3 GiB podrian caber en GPUs de 24 GB, pero los kernels `LUT16`/`W5` y la carga `strix_overlay_v1` requieren `libstrix`, orientado a `strix-vllm` en ROCm. Para NVIDIA/AMD de gama alta upstream el autor recomienda recurrir a la coleccion GSQ-RCO Universal W4A16 (vLLM).
- Opciones de despliegue: `strix-vllm` (imagen Docker de `asf0/libstrix`), usando la receta `qwen3.8-27b-strix-w5-df2.yaml` con `docker compose -f docker/recipes/qwen3.8-27b-strix-w5-df2.yaml up -d`. No se documenta compatibilidad con Ollama, TGI ni llama.cpp en la informacion disponible.
- Latencia y throughput: prefill reportado de 759 tok/s a 2k y 926 tok/s a 8k; decodificacion de 37,9 tok/s con `n=1` y 104,1 tok/s con `n=4` (s=7) en DFlash2.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Strix-Overlays (esta ficha) | 27 B dense | 80 % W5A16-g32 + 20 % W8A16-g32, H128, KL-QAD | No disponible | GSM8K 237/250 (94,8 %), BOS-KLD 0,00686 | Apache 2.0 | Hugging Face, requiere `libstrix` |
| Qwen/Qwen3.8-27B | 27 B dense | BF16 de referencia | No disponible | Referencia para BOS-KLD (PPL 3,802) | No disponible en la ficha | Hugging Face |
| Strix-Mix-H128 (variante previa del autor) | 27 B dense | Mezcla defensiva, Hadamard 128 | No disponible | BOS-KLD 0,01015 (peor +33 % que esta) | No disponible en la ficha | No disponible |
| GSQ-RCO Universal W4A16 (vLLM) | 27 B dense | 4 bits universal | No disponible | No disponible en la ficha | No disponible | Hugging Face (coleccion del autor) |

No se dispone de datos de rendimiento de los modelos comparables fuera de lo reportado en la propia model card.

## Limitaciones y advertencias

- Dependencia fuerte de `asf0/libstrix` (`strix-vllm`) y de la NPU XDNA2; no es un checkpoint utilizable con vLLM upstream ni en GPUs NVIDIA/AMD convencionales.
- Hardware objetivo muy restringido: AMD Strix Halo (`gfx1151`). En cualquier otra plataforma el modelo no se puede cargar o se degrada drasticamente.
- No hay datos de evaluacion en benchmarks generales (MMLU, HumanEval, GPQA); solo BOS-KLD y GSM8K emparejado.
- Idiomas: no se especifican; el autor no publica la lista de idiomas soportados.
- Riesgo de alucinacion y sesgos: al ser una cuantizacion de Qwen3.8-27B, hereda los sesgos y riesgos del modelo base, no documentados aqui.
- Restricciones de licencia: Apache 2.0, sin clausula de uso comercial restrictiva, pero el modelo base puede tener sus propias condiciones de uso (no verificadas en esta ficha).
- El termino "Qwen3.8-27B" no corresponde a un modelo Qwen ampliamente conocido en la documentacion publica de 2025; conviene validar la existencia y origen exacto del modelo base antes de produccion.
- La configuracion DFlash2 reportada requiere 80,5 GiB entre pesos, borrador y KV cache, cantidad alta para un unico Strix Halo de 128 GB si se usa junto con otros procesos.
- No hay comprobacion independiente de los numeros: todos los valores provienen de la model card del autor.
- La etiqueta `endpoints_compatible` del repositorio no garantiza despliegue sin el stack `libstrix`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asf0/Qwen3.8-27B-Strix-Overlays
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- `libstrix` (GitHub): https://github.com/asf0/libstrix
- Receta Docker de despliegue: https://github.com/asf0/libstrix/blob/main/docker/recipes/qwen3.8-27b-strix-w5-df2.yaml
- Coleccion GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
