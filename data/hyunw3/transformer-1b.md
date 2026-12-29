# hyunw3/transformer-1b

## Resumen

`hyunw3/transformer-1b` es un modelo base (sin ajuste de instrucciones) de tipo Transformer decoder-only al estilo Llama, desarrollado por el usuario hyunw3 como parte del trío de modelos comparados del artículo "BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models". El modelo emplea el tokenizador BPE de Llama 3 (128.256 tokens), tiene 1.809.946.624 parámetros totales (unos 1,3B no de embeddings) y una ventana de contexto de 4.096 tokens.

Su relevancia es metodológica: sirve como línea base de subpalabras dentro de un experimento controlado en el que tres arquitecturas distintas (Transformer, AUNet y BPEByte) se entrenan desde cero con los mismos datos (DCLM-Baseline) y el mismo presupuesto de bytes (unos 283B). Esto permite aislar el efecto de la arquitectura frente al de los datos, algo poco habitual en la literatura de modelos byte-level jerárquicos.

El checkpoint está publicado en formato safetensors en fp32 (7,2 GB de repositorio), bajo licencia MIT para pesos y código, con la salvedad de que el tokenizador hereda la Llama 3 Community License. Está orientado a investigación y evaluación con LM Evaluation Harness, no a uso en producción sin ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only al estilo Llama (RoPE, theta 10.000) |
| Parametros totales | 1.809.946.624 (aprox. 1,3B no de embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en |
| Licencia | MIT (pesos y codigo); Llama 3 Community License para el tokenizador |
| Formato de pesos | safetensors (fp32) |

Dimensiones adicionales del modelo: `dim` 2.048, 25 capas, 16 cabezas de atención, tokenizador BPE de Llama 3 con 128.256 tokens (implementación tiktoken). Ratio de compresión medido en el artículo: 4.67 bytes por parche (B/patch).

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only estándar con atención causal, codificación posicional rotatoria (RoPE con theta 10.000) y normalización al estilo Llama. Sigue la receta "Dim = 2048 (1B model)" de AU-Net, lo que garantiza que sus dimensiones coincidan con las de los otros dos modelos del trío (AUNet y BPEByte) y que las comparaciones sean limpias.

El entrenamiento se realizó desde cero sobre el dataset `mlfoundations/dclm-baseline-1.0` (CC-BY-4.0), con un presupuesto objetivo de unos 283B bytes, alcanzado en 60.000 pasos y aproximadamente 62,9B tokens (4,548 bytes/token, es decir, unos 286B bytes). No se menciona en la información disponible el uso de RLHF, DPO ni ningún tipo de ajuste por preferencias: es explícitamente un modelo base. El código de carga y evaluación deriva de Meta Lingua (licencia BSD 3-Clause), lo que asegura que el cargador y el parser de parches coinciden con los del artículo. Para transformadores estándar, el campo `regex_pool` devuelto por el cargador es `None`.

## Capacidades

- Generación de texto en inglés en modo completado (modelo base, sin formato de chat ni alineamiento).
- Evaluación de perplejidad y log-verosimilitud mediante LM Evaluation Harness (interfaz `loglikelihood` y `generate_until`).
- Razonamiento de sentido común y comprensión lectora a escala 1B: evaluado en HellaSwag, ARC-E, ARC-C, PIQA y WinoGrande.
- Recuperación en contexto largo dentro de los 4.096 tokens (S-NIAH 97,8 % medido en el artículo).
- Robustez frente a perturbaciones de frontera de prompt, ruido de caracteres, erratas y eliminación de espacios, con las métricas reportadas en la tabla de resultados.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible (no es un modelo ajustado para instrucciones).
- Multilingüismo: no disponible más allá del inglés; la model card declara únicamente `en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- **Línea base en experimentos de tokenización byte-level**: el caso de uso principal es reproducir la tabla principal del artículo BPEByte, comparando este Transformer con AUNet y BPEByte bajo el mismo presupuesto de datos; su valor es servir de control de subpalabras.
- **Investigación sobre robustez a perturbaciones**: los protocolos de ruido de caracteres, erratas y eliminación de espacios descritos en la model card permiten medir la degradación de exactitud de un Transformer BPE frente a arquitecturas con parches jerárquicos.
- **Evaluación reproducible con LM Evaluation Harness**: el repositorio incluye un `build_eval_lm` que expone las interfaces `loglikelihood` y `generate_until`, lo que permite integrar el modelo en pipelines de evaluación existentes sin escribir adaptadores propios.
- **Estudios de escalado con datos controlados**: al estar entrenado con 283B bytes de DCLM-Baseline y 4,548 bytes/token, sirve para calibrar relaciones entre tokens, bytes y calidad downstream (BPB 0,886; media downstream 0-shot 59,9).
- **Punto de partida para ajuste fino en inglés**: al ser un modelo base de 1,8B parámetros con licencia MIT en los pesos, puede someterse a ajuste supervisado en tareas concretas de dominio (clasificación, resumen) partiendo de un checkpoint ligero.
- **Benchmark de eficiencia de decodificación**: el artículo reporta 11,6 ms/KiB de prefill y 1,71 ms/byte de decodificación en una RTX A5000 en bf16, datos útiles para comparar decodificadores incrementales y reglas de frontera de parche entre arquitecturas.
- **Validación de fidelidad de checkpoint**: la model card indica que se verificó que las log-verosimilitudes del repositorio coinciden bit a bit con el checkpoint original en 40 pasajes de LAMBADA, lo que permite usarlo como referencia de portabilidad de código Lingua.

## Benchmarks y rendimiento

Resultados de la tabla principal del artículo BPEByte. Las tres primeras filas comparten datos y presupuesto de bytes; BLT y H-Net son referencias externas entrenadas con presupuestos mayores (aprox. 1T bytes y 460B bytes respectivamente) y no son directamente comparables.

| Modelo | Bytes de entrenamiento | B/patch | PBP ΔAcc ↓ | Noise ΔAcc ↓ | Typo ΔAcc ↓ | Despace ΔAcc ↓ | Robustez media ↓ | BPB ↓ | Downstream 0-shot ↑ | Downstream 5-shot ↑ | S-NIAH (%) ↑ | Prefill (ms/KiB) ↓ | Decode (ms/byte) ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transformer (este modelo) | 283B | 4,67 | 6,81 | 20,7 | 18,8 | 17,4 | 15,9 | 0,886 | 59,9 | 61,8 | 97,8 | 11,6 | 1,71 |
| AUNet | 283B | 4,90 | 0,18 | 16,2 | 16,8 | 23,3 | 14,1 | 0,936 | 60,1 | 63,0 | 84,8 | 10,2 | 1,84 |
| BPEByte | 283B | 4,64 | 0,14 | 16,2 | 16,6 | 16,7 | 12,4 | 0,908 | 60,3 | 62,7 | 98,5 | 10,9 | 1,90 |
| BLT (θ=1,34)† | ~1T | 3,66 | 0,00 | 17,4 | 16,9 | 8,5 | 10,7 | 0,840 | 63,3 | 66,6 | 97,7 | 32,2 | 3,72 |
| BLT (θ=1,61)† | ~1T | 4,65 | 0,00 | 16,9 | 15,9 | 8,1 | 10,2 | 0,849 | 62,8 | 66,0 | 96,8 | 28,7 | 3,35 |
| H-Net‡ | 460B | 4,41 | 0,00 | 16,6 | 17,0 | 16,4 | 12,5 | 1,042 | 59,1 | 62,5 | 93,9 | 13,7 | 1,98 |

Notas de protocolo: las columnas de robustez son cambios absolutos de exactitud (puntos) promediados sobre HellaSwag, ARC-E (primeros 2.000 ítems), ARC-C y PIQA. BPB se mide sobre 320 ventanas reservadas de DCLM-Baseline. Downstream es la exactitud media sobre HellaSwag, ARC-E, ARC-C, PIQA y WinoGrande. S-NIAH es la media de S-NIAH-1/2/3. Las latencias se midieron en una RTX A5000 en bf16, con decodificación a batch 1 y FlashAttention en todos los modelos; los decodificadores optimizados no forman parte del repositorio. No hay resultados individuales de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en fp32 (7,2 GB de repositorio), la carga requiere en torno a 7-8 GB de VRAM; en bf16 el peso cae a unos 3,6 GB y la huella completa (pesos, caché KV y activaciones) se sitúa alrededor de 4-6 GB, según la longitud de contexto.
- **GPU recomendadas**: el artículo usa una RTX A5000 (24 GB) en bf16 con FlashAttention. Por tamaño, el modelo cabe con holgura en A100 40/80 GB, H100, L40S y RTX 6000 Ada.
- **GPU de consumo**: con 1,8B parámetros cabe en RTX 4090 (16-24 GB de consumo según cuantización), RTX 4080, RTX 3090 (24 GB) y en tarjetas de 12 GB si se cuantiza a 8 bits o se ejecuta en bf16 con contexto reducido. No se han publicado pesos GGUF ni cuantizaciones oficiales.
- **Opciones de despliegue**: el repositorio incluye `code/` con `load_model.py` y es compatible con LM Evaluation Harness 0.4.12 sobre torch 2.7.0+cu128. No hay instrucciones oficiales para vLLM, llama.cpp, Ollama o TGI, y la model card advierte de que requiere GPU CUDA.
- **Latencia y throughput**: 11,6 ms/KiB de prefill y 1,71 ms/byte de decodificación a batch 1 en RTX A5000 en bf16, sin cuantización y con un decodificador optimizado que no se distribuye en el repositorio.

## Comparativa con modelos similares

Comparación dentro del trío controlado del artículo y frente a referencias externas de la misma familia (modelos byte-level jerárquicos). Los parámetros de los modelos externos no están disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Presupuesto de entrenamiento | BPB (↓) | Downstream 0-shot (↑) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Transformer (este modelo) | 1.809.946.624 | 4.096 tokens | 283B bytes | 0,886 | 59,9 | MIT (tokenizador Llama 3) | Hugging Face, safetensors fp32 |
| AUNet | no disponible | no disponible | 283B bytes | 0,936 | 60,1 | no disponible | colección hyunw3/bpebyte |
| BPEByte | no disponible | no disponible | 283B bytes | 0,908 | 60,3 | no disponible | colección hyunw3/bpebyte |
| BLT | no disponible | no disponible | ~1T bytes | 0,840 | 63,3 | no disponible | pesos y código liberados |
| H-Net | no disponible | no disponible | 460B bytes | 1,042 | 59,1 | no disponible | pesos y código liberados |

Frente a los dos modelos emparejados en datos, este Transformer obtiene el mejor BPB (0,886) y el peor rendimiento en las métricas de robustez (media 15,9 puntos de degradación frente a 14,1 de AUNet y 12,4 de BPEByte), con un prefill ligeramente más lento (11,6 ms/KiB) pero la decodificación más rápida (1,71 ms/byte). Frente a BLT y H-Net la comparación no es justa por presupuesto de entrenamiento; a igualdad de bytes por parche, BLT (θ=1,61, 4,65 B/patch) sigue rindiendo mejor en downstream (62,8 frente a 59,9) pero es entre 2,7 y 3 veces más lento en decodificación.

## Limitaciones y advertencias

- **Modelo base sin alineamiento**: no sigue instrucciones ni mantiene formato de chat; cualquier uso conversacional requerirá ajuste posterior o plantillas propias. Los resultados de tool calling y razonamiento agéntico no están disponibles por esta razón.
- **Solo inglés**: la model card declara únicamente `en` y los datos de entrenamiento (DCLM-Baseline) son predominantemente anglófonos; no hay evidencia de capacidades multilingües.
- **Ventana corta**: 4.096 tokens limita tareas de contexto largo; el S-NIAH de 97,8 % se midió dentro de las longitudes soportadas por todos los modelos, no más allá.
- **Licencia dual con restricciones en el tokenizador**: los pesos y el código propio son MIT, pero `tokenizer.model` deriva de Llama 3 y está sujeto a la Llama 3 Community License y a su Acceptable Use Policy, lo que introduce obligaciones adicionales para uso comercial del modelo empaquetado.
- **Código derivado con licencia BSD 3-Clause**: la parte procedente de Meta Lingua (`LICENSE_LINGUA`) exige conservar avisos de copyright; conviene revisarlo antes de redistribuir.
- **Dependencias de entorno estrictas**: requiere GPU CUDA, Python 3.12, torch 2.7.0+cu128 y lm_eval 0.4.12; no hay soporte documentado para CPU ni para cuantizaciones oficiales.
- **Riesgo de alucinación**: propio de un modelo base de 1,8B entrenado con 62,9B tokens; no se han publicado evaluaciones de factualidad ni de seguridad.
- **Sesgos**: no se han publicado análisis de sesgos en la información disponible; los datos DCLM-Baseline y el tokenizador Llama 3 introducen los sesgos conocidos de sus respectivas fuentes.
- **Métricas de robustez preliminares**: las columnas de robustez y S-NIAH se evalúan sobre subconjuntos (primeros 2.000 ítems en HellaSwag y ARC-E) y las latencias con un decodificador optimizado no publicado, por lo que no son reproducibles directamente con el código del repositorio.
- **Comparaciones directas engañosas**: BLT y H-Net están entrenados con presupuestos mayores; no deben citarse como evidencia de superioridad arquitectónica sin corregir por datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyunw3/transformer-1b
- Colección del trío BPEByte: https://huggingface.co/collections/hyunw3/bpebyte
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Paper "BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models": no disponible en la información proporcionada
- Repositorio Meta Lingua: https://github.com/facebookresearch/lingua
- Licencia Llama 3 y política de uso aceptable: incluidas en el repositorio del modelo (`LICENSE_LLAMA3`, `USE_POLICY_LLAMA3.md`)
