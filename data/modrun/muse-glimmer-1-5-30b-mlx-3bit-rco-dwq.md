# modrun/Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ

## Resumen
Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ es una cuantización de precisión mixta publicada por el usuario modrun sobre el modelo base meta-models/Muse-Glimmer-1.5-30B (licencia Apache 2.0). Emplea el formato nativo de MLX para Apple Silicon con niveles de 3, 4, 6 y 8 bits, asignados por tensor mediante un mapa de sensibilidad RCO y refinados con destilación del profesor (DWQ, teacher-distilled weight quantization) por divergencia KL frente al modelo BF16 original.

El artefacto ocupa 14,45 GB en disco y está pensado para Macs con chip Apple de 16 a 24 GB de memoria unificada. Su relevancia práctica radica en que el resultado supera en fidelidad a una cuantización uniforme de 4 bits (KL de validación 0,084 frente a 0,100) siendo 2,45 GB más pequeño, lo que permite ejecutar un modelo de 30 mil millones de parámetros en equipos de consumo con hardware Metal 4.

La información disponible no detalla la arquitectura interna, los datos de entrenamiento del modelo base ni sus capacidades declaradas (idiomas, tool calling, agentes). Esta ficha cubre exclusivamente lo documentado por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: meta-models/Muse-Glimmer-1.5-30B; cuantización en formato MLX affine, group_size=64) |
| Parametros totales | 30 000 millones (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta 3/4/6/8 bits (grupo de 64, affine), con escalas y sesgos ajustados por DWQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors, alineados a 16 bytes para mmap Zero-Copy en Metal (14,45 GB) |

## Arquitectura y entrenamiento
La cuantización parte directamente del modelo BF16 original (59 GB) sin doble cuantización. La asignación de bits se guía por el ranking de sensibilidad por tensor del mapa RCO de ISTA-DASLab (Apache 2.0), trasladado a anchos de bits MLX affine con 172 overrides por tensor en `config.json`:

- 8 bits (105 tensores): `model.embed_tokens` y las proyecciones `k_proj` y `v_proj` de las 52 capas.
- 6 bits (22 tensores): `lm_head` y las proyecciones de atención/MLP de mayor sensibilidad.
- 4 bits (45 tensores): proyecciones de sensibilidad media-alta.
- 3 bits (246 tensores): proyecciones restantes de baja sensibilidad.

Posteriormente se ejecuta DWQ (`mlx_lm.quant.dwq`) para optimizar escalas y sesgos (2,96 % de los parámetros; los tensores de 8 bits permanecen intactos) minimizando la divergencia KL frente al profesor BF16 de 59 GB, con 512 secuencias de entrenamiento y 32 de validación de `allenai/tulu-3-sft-mixture`, `seq_len=512` y `lr=5e-7`. El resultado reduce la KL de validación un 70,6 % (0,286 → 0,084) y la KL en código Swift no visto un 24,4 % (0,09029 → 0,06827).

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Aprovecha el ecosistema MLX en Apple Silicon mediante kernels Metal 4 q3/q4/q6/q8 del runtime modrun v0.3.0.
- Soporta decodificación especulativa con un modelo borrador externo (`Muse-Glimmer-1.5-30B-assistant-MLX-4bit`, block size 16) vía `--draft`.
- No hay información declarada sobre tool calling, uso de agentes, capacidad multilingüe, visión, audio ni modo de razonamiento.

## Casos de uso
- Inferencia local en Mac Apple Silicon: el tamaño de 14,45 GB con alineación de 16 bytes permite cargar el modelo por `mmap` en equipos con 16-24 GB de memoria unificada sin duplicar copias en RAM.
- Desarrollo y prototipado offline: ejecución sin nube para generar texto conversacional con MLX en un flujo `modrun run`, útil en entornos con requisitos de privacidad.
- Generación de JSON y respuestas estructuradas: combinando `--draft-block-size 16` con DFlash-2 se alcanzan 113,7 tok/s medidos en M5 Max; adecuado para servicios locales que devuelven estructuras estrictas.
- Tareas matemáticas de razonamiento con esfuerzo bajo: con `--effort low` y DFlash-2 se miden 50,3 tok/s, válido para evaluaciones interactivas en local.
- Evaluación comparativa de cuantizaciones: el artefacto sirve como referencia reproducible para medir KL frente a BF16 y señalización PPL en código no visto.
- Integración con pipelines de MLX-LM: al ser compatible con `mlx_lm`, puede usarse como checkpoint en scripts de generación por lotes o en pruebas de regresión de calidad frente a la versión 4-bit RTN.

## Benchmarks y rendimiento
Datos medidos por el autor en Apple M5 Max (128 GB):

| Checkpoint | Tamano | KL vs BF16 | PPL codigo no visto | Plain (M=1) | JSON (+DFlash-2) | Math (low, +DFlash-2) |
|---|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-1.5-30B-MLX-4bit (RTN) | 16,86 GB | 0,100 | 1,8716 | 28,7 tok/s | 127,9 tok/s | 60,2 tok/s |
| Muse-Glimmer-1.5-30B-MLX-4bit-DWQ | 15,67 GB | 0,055 | 1,8673 | 28,9 tok/s | 115,2 tok/s | 60,4 tok/s |
| 3bit-RCO-init (RTN previo a DWQ) | 14,45 GB | 0,286 | 2,0209 | — | 117,4 tok/s | 60,0 tok/s |
| Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ | 14,45 GB | 0,084 | 1,9771 | 32,2 tok/s | 113,7 tok/s | 50,3 tok/s |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM/memoria unificada estimada: 14,45 GB de pesos; se necesita margen adicional por KV cache y overhead. El autor la recomienda para Macs de 16-24 GB de RAM unificada.
- GPU: Apple Silicon con soporte Metal 4 (medidas en M5 Max de 128 GB). No aplica a A100, H100 ni RTX 4090 por ser un formato MLX exclusivo de Apple.
- Despliegue: runtime `modrun` v0.2.2+ (kernels Metal 4 en v0.3.0) y `mlx-lm`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput medidos en M5 Max: 32,2 tok/s en modo plano (M=1), 113,7 tok/s en JSON con DFlash-2 y 50,3 tok/s en matemáticas con esfuerzo bajo y DFlash-2.

## Comparativa con modelos similares

| Modelo | Tamano | Parametros | Contexto | KL vs BF16 | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ | 14,45 GB | 30B | no disponible | 0,084 | Apache 2.0 | Hugging Face (modrun) |
| Muse-Glimmer-1.5-30B-MLX-4bit (RTN) | 16,86 GB | 30B | no disponible | 0,100 | Apache 2.0 | Hugging Face (modrun) |
| Muse-Glimmer-1.5-30B-MLX-4bit-DWQ | 15,67 GB | 30B | no disponible | 0,055 | Apache 2.0 | Hugging Face (modrun) |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | no disponible | 30B | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF, no MLX) |

## Limitaciones y advertencias
- La calidad se degrada respecto al modelo base BF16 (KL 0,084 frente a 0), especialmente en código no visto (PPL 1,9771 frente a la referencia 4-bit RTN 1,8716).
- El formato es MLX y no funciona fuera de Apple Silicon; el despliegue requiere `modrun` o `mlx-lm`.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto real ni sobre alucinaciones del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener el aviso de copyright y la atribución al modelo base `meta-models/Muse-Glimmer-1.5-30B` y al mapa RCO de ISTA-DASLab.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de VRAM a partir del nombre del artefacto.
- Los datos de rendimiento proceden de una única máquina (M5 Max, 128 GB) y no hay mediciones independientes.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Runtime modrun (HF): https://huggingface.co/modrun/modrun
- Runtime modrun (GitHub): https://github.com/tweak-labs/modrun
- TweakLabs: https://tweaklabs.org
- Mapa RCO de sensibilidad (GGUF): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantización 4-bit DWQ de referencia: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-4bit-DWQ
