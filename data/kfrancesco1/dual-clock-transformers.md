# kfrancesco1/dual-clock-transformers

## Resumen
Dual-Clock Transformers (checkpoint publicado: Dual-Clock-D4H-30M) es una familia de modelos de investigacion de 30 millones de parametros desarrollada por Kai Cianflone (usuario kfrancesco1 en Hugging Face) que estudia la generalizacion en longitud y la representacion causal del acarreo en aritmetica. Propone desacoplar dos relojes posicionales: un reloj linguistico con digitos congelados y un reloj numerico por operando, en lugar de aplicar RoPE de forma uniforme a toda la secuencia. El checkpoint publicado corresponde a la variante D4H con Log-SSMax.

El modelo es un decoder estilo Llama de 8 capas con 29,91 M de parametros, d_model=512, H=8 y d_ff=1408, entrenado desde cero sobre 600 M de tokens mezclados (85 % FineWeb-Edu y 15 % aritmetica de 4 a 7 digitos en orden LSD). La relevancia actual es interpretativa y metodologica: con el mismo presupuesto de parametros y un +0,04 % sobre Full-RoPE, la variante Dual-Clock D4H duplica la controlabilidad causal del acarreo (83,3 %–84,2 % frente a 39,4 %–40,8 % con DAS) y transfiere zero-shot un subespacio de acarreo de 8 dimensiones de la capa 4 desde sumas de 6 digitos a sumas de 9 a 16 digitos.

No es un modelo de proposito general ni orientado a produccion: su alcance es la investigacion mecanicista y la evaluacion controlada de sesgos posicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama con Dual-Clock positional encoding (reloj linguistico con digitos congelados + reloj numerico por operando) y Log-SSMax |
| Parametros totales | 29,91 M (8 capas, d_model=512, H=8, d_ff=1408) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado y evaluado hasta 16 digitos en aritmetica; longitud de contexto no declarada) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en FP32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pt (FP32, 136,4 MB por checkpoint) |

## Arquitectura y entrenamiento
El modelo es un decoder autoregresivo estilo Llama de 8 capas y ~30 M de parametros. La innovacion central es el mecanismo Dual-Clock, que separa el sesgo posicional aplicado a tokens linguisticos (digitos congelados) del aplicado a operandos numericos, en lugar de un RoPE uniforme. La variante publicada, Dual-Clock D4H, incorpora ademas Log-SSMax, una modificacion del softmax en la atencion. El tokenizador es un BPE personalizado con V = 8.192 que fuerza tokenizacion de un solo digito.

Se entrena desde cero sobre 600 M de tokens con una mezcla de 85 % FineWeb-Edu y 15 % aritmetica de 4 a 7 digitos en orden least-significant-digit. No se menciona RLHF, DPO ni ajuste por instrucciones. Se publican tres semillas seleccionadas a proposito (s4201, s4208, s4209) de una cohorte de 10 semillas para cubrir distintas geometrias de lectura en la capa 4 (fusionada), capa 3 (temprana) y capa 5 (escalonada).

## Capacidades
- Generacion autoregresiva de texto y sumas aritmeticas de varios digitos en orden LSD.
- Razonamiento aritmetico: ~99,9 % en sumas dentro de distribucion (4–7 digitos) y generalizacion en longitud fuera de distribucion (8, 9, 12 y 16 digitos, en evaluacion de coincidencia exacta y con decodificacion TF-Dig).
- Representacion causal del acarreo interpretable: subespacio de acarreo de 8 dimensiones en la capa 4, detectado mediante DAS y transferible zero-shot a distancias mayores.
- Capacidades multilingues: limitado a ingles.
- No dispone de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think no aplicables).

## Casos de uso
- Investigacion en interpretabilidad mecanicista: analisis de DAS (distributed alignment search) y del subespacio de acarreo en la capa 4 para estudiar como el modelo separa informacion posicional linguistica y numerica.
- Estudio de generalizacion en longitud: comparativa controlada de extrapolacion de sumas de 6 digitos a 8–16 digitos frente a un baseline Full-RoPE con el mismo presupuesto de parametros.
- Metodologia para evaluar positional encodings: banco de pruebas reproducible (`2×2` factorial Full-RoPE/Dual-Clock × Log-SSMax) para validar nuevas variantes de RoPE o de softmax.
- Docencia y experimentos reproducibles: checkpoints pequenos (~136 MB) entrenables y desplegables en CPU para mostrar efectos de arquitectura con presupuesto reducido.
- Analisis comparativo de representaciones: uso de las bases DAS congeladas (rangos 1, 2, 4, 8) para intervenir sobre estados ocultos y medir cambios de prediccion en tareas de suma.
- Reproduccion de resultados academicos: replicacion de la cohorte de 10 semillas y de las metricas de perplejidad en FineWeb-Edu y WikiText-2.

## Benchmarks y rendimiento

| Configuracion (30M) | FW PPL | 4–7d ID | 8d AR | 9d AR | Mejor DAS 6d | Cascada 9d `m=2` | DAS+ClnKV |
|---|---:|---:|---:|---:|---:|---:|---:|
| Full-RoPE − Log-SSMax | 23,52 | 99,93 % | 2,1 % | 0,2 % | 39,4 % | 20,5 % (55,4 %) | 0/1.326 |
| Full-RoPE + Log-SSMax | 22,93 | 99,99 % | 2,3 % | 0,1 % | 40,8 % | 29,0 % (54,1 %) | 0/1.296 |
| Dual-Clock D4H − Log-SSMax | 23,34 | 99,96 % | 75,2 % | 52,6 % | 84,2 % | 64,3 % (97,1 %) | 0/1.929 |
| Dual-Clock D4H + Log-SSMax (publicado) | 23,12 | 99,93 % | 91,3 % | 78,9 % | 83,3 % | 81,5 % (99,3 %) | 0/2.039 |

Replicacion sin sesgo de 10 semillas (Dual-Clock D4H, s4201..s4210):

| n = 10 semillas | 8d AR | 9d AR | 12d AR (TF-Dig) | 16d AR (TF-Dig) | DAS L4 r=8 9d (Copy/Rand) | FW / WT2 PPL |
|---|---:|---:|---:|---:|---:|---:|
| Media (± SD) | 88,6 % (±11,2) | 74,0 % (±18,0) | 16,7 % (32,3 %) | 4,1 % (16,1 %) | 81,6 % (0,1 % / 0,2 %) | 23,19 / 33,22 |
| Mediana | 92,5 % | 80,4 % | 13,3 % (34,0 %) | 0,5 % (14,0 %) | 84,8 % (0,0 % / 0,0 %) | 23,19 / 33,14 |

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en FP32 para inferencia; el checkpoint pesa 136,4 MB y el modelo tiene 29,91 M de parametros.
- GPU recomendadas: cualquier GPU moderna o incluso CPU; no necesita A100 ni H100. El demo de intervencion se ejecuta en unos 3 segundos en CPU o GPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, etc., incluso en precision completa.
- Opciones de despliegue: PyTorch nativo con el repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Requiere el tokenizador BPE personalizado incluido.
- Latencia y throughput: no disponibles de forma sistematica; el script de ejemplo declara una ejecucion de ~3 s en CPU/GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dual-Clock-D4H-30M | 29,91 M | no disponible | 8d AR 91,3 %; 9d AR 78,9 %; DAS 6d 83,3 % | Apache-2.0 | Hugging Face, 3 checkpoints |
| Full-RoPE 30M (baseline del autor) | ~29,90 M | no disponible | 8d AR 2,3 %; 9d AR 0,1 %; DAS 6d 40,8 % | Apache-2.0 (mismo repo) | Bases DAS publicadas; checkpoint no publicado |
| Otros modelos de 30M M compatible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Preprint de investigacion independiente, no revisado por pares ni reproducido de forma independiente.
- Envoltorios de prompt totalmente no vistos: 0,0 % de acierto, incluso con plantillas procedurales o sufijo [CALC].
- Muro duro a 24–100 digitos: el acierto exacto incondicional se colapsa a 0,0 % por fallos de parada en digitos finales y aliasing de Fourier en Z_24.
- Alcance estrecho: 30 M de parametros, tokenizacion BPE forzada a un digito, orden LSD, solo sumas y solo idioma ingles.
- No apto para produccion ni para uso general.
- Riesgo de alucinacion en entradas fuera de distribucion (p. ej., prompts naturales no vistos); baja perplejidad en ingles no implica competencia linguistica amplia.
- Las bases DAS se entrenan en 6 digitos; la transferencia condicional a 9 digitos no equivale a coincidencia exacta end-to-end.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no esta pensado para ello por su alcance experimental.

## Enlaces
- Hugging Face: https://huggingface.co/kfrancesco1/dual-clock-transformers
- Preprint (DOI): https://doi.org/10.5281/zenodo.25470761
- Repositorio de codigo y preprint de 26 paginas: https://github.com/kaicianflone/dual-clock-transformers
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
