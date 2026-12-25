# HollowRose/qwen4-35b-a3b-reasoning-core-3b

## Resumen

Qwen4-35B-A3B Reasoning Core (identificador U17D_1, 2,96B) es una reproduccion comunitaria del modelo base Qwen/Qwen4-35B-A3B en la que se ha aplicado una poda agresiva sin entrenamiento (zero-training) para aislar un "nucleo de razonamiento" de 2,96B de parametros. El trabajo lo publica el usuario de Hugging Face HollowRose como re-ejecucion independiente del pipeline abierto de ParkingSoman/Cale_Experimentation, no como el checkpoint oficial del autor original del metodo. El reto que aborda es reducir el coste de inferencia de un MoE de 35B manteniendo la estructura de razonamiento, algo relevante para desarrolladores que quieren experimentar con modelos reducidos en hardware de gama alta consumer.

El resultado es un checkpoint BF16 puro de 36 capas con 2.9616B de parametros, cargado mediante un layout propietario denominado RCM y un loader propio del repositorio, no compatible con transformers.AutoModel. La model card advierte explicitamente de que las puntuaciones internas del pipeline estan por debajo de las reportadas por el autor del metodo para brazos comparables (por ejemplo, AR 0,384 frente a 0,662 de U16_1) y recomienda tratar el modelo como experimental y no verificado para calidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE podado (zero-training, sin entrenamiento posterior); 36 capas, layout RCM propietario |
| Parametros totales | 2.9616B (vocab 134,6M + backbone 1251,0M + core 1576,0M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16 puro; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (heredada del modelo base); codigo del pipeline MIT |
| Formato de pesos | safetensors BF16 (`u17d_1_36l_onpol_hc_milestone1_sub3b_bf16.safetensors`) con manifiestos JSON asociados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y se somete a un proceso de poda selectiva sin entrenamiento adicional (zero-training) mediante el pipeline `labs/unified_smooth_lab/exp_u17d_onpol_hc_sub3b_and_24l_untouched_attn_sub1p8b_bf16.py` del repositorio ParkingSoman/Cale_Experimentation. Se preservan 36 capas y el vocabulario completo de 134,6M de parametros, mientras que el backbone queda en 1251,0M y el denominado "core" en 1576,0M, sumando 2.9616B en BF16. El layout de pesos es un formato RCM personalizado que requiere el loader standalone incluido en `labs/local_mac_lab/`; no se puede cargar con `transformers.AutoModel`.

El entorno de ejecucion documentado es una H100 NVL de 94 GB con torch 2.11 cu128 y `flash-linear-attention` 0.6.2, sin `causal-conv1d` instalado (se uso el fallback de PyTorch de referencia). Se desactivó PLE (PLE off), no hubo entrenamiento ni cuantizacion. Respecto a la configuracion de referencia del autor del metodo, la model card documenta dos desviaciones: la asercion de determinismo Gate-0 (paridad de token entre decodificacion por lotes y secuencia unica) fallo en este stack y se relajo a un warning, aunque los logits de paso 0 coincidieron exactamente (diferencia 0.0); ademas, se anadieron modulos archivados al `PYTHONPATH` porque el layout del repositorio los movio a `archive/qwen4_early`. La arquitectura interna original del MoE base (numero de expertos, capacidades activas, atencion y esquema de ruteo) no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: el modelo conserva un "nucleo de razonamiento" derivado del MoE base, aunque las evaluaciones internas muestran una degradacion notable frente al modelo original sin PLE (Core 0,418 frente a 0,826).
- Codigo y matematicas: no disponible; no se publican evaluaciones especificas de generacion de codigo ni de resolucion de problemas matematicos.
- Tool calling / function calling: no disponible; no se documenta soporte en la model card.
- Agentes y razonamiento multi-paso: no disponible; no hay evidencia documentada de soporte para agentes.
- Capacidades multilingues: no disponibles; no se listan idiomas soportados.
- Capacidades especiales: el modelo se describe como "reasoning core" con estructura de 36 capas y layout RCM; no se documentan modos de pensamiento, vision, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre poda de MoE sin entrenamiento: el checkpoint sirve como reproduccion verificable del pipeline U17D_1 para comparar metricas internas del pipeline (Core, Irred, WL, OB, AR, EOS) con las reportadas por el autor original y estudiar el efecto de la poda en un MoE de 35B reducido a 2,96B.
- Experimentacion en hardware de gama alta consumer: al pesar 5,9 GB en el repositorio y 2.9616B parametros en BF16, permite probar inferencia de un modelo derivado de Qwen4-35B-A3B en GPUs como una RTX 4090 (24 GB) o incluso en memoria unificada de Apple Silicon, donde un MoE de 35B completo no cabria en BF16.
- Pruebas de la tuberia de carga RCM: el loader standalone de `labs/local_mac_lab/` permite integrar el formato RCM en herramientas propias de conversion y realizar comprobaciones de determinismo entre decodificacion por lotes y secuencia unica (la asercion Gate-0 mencionada en la model card).
- Comparacion de metricas del pipeline: los manifiestos JSON exportados (`*.manifest.json`) y el log completo (`u17d.log`) permiten auditar la ejecucion y contrastar resultados entre brazos experimentales.
- Validacion de arbitraje entre evaluacion interna y calidad conversacional: el modelo sirve para estudiar por que un checkpoint con puntuacion alta en OB (0,968) puede tener una puntuacion baja en Core (0,418) y no estar listo para chat.
- Reproduccion en entornos con flash-linear-attention: permite medir el impacto del fallback de PyTorch frente a la extension de cuDNN/causal-conv1d en un modelo MoE podado de 36 capas.

## Benchmarks y rendimiento

Evaluaciones internas del pipeline (proporcionadas en la model card):

| Metrica | Raw Qwen4-35B-A3B (PLE off) | Core 2,962B (U17D_1) |
|---|---|---|
| Core | 0,826 | 0,418 |
| Irred | 0,783 | 0,730 |
| WL | 0,757 | 0,471 |
| OB | 0,852 | 0,968 |
| AR | no disponible | 0,384 |
| EOS | 0,740 | 0,750 |

El autor del metodo reporta para brazos comparables (por ejemplo, U16_1 con AR 0,662), cifras superiores a las obtenidas en esta re-ejecucion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cerca de 5,9 GB en BF16 (2.9616B parametros), sin contar el overhead de activaciones del MoE base ni el vocabulario de 134,6M de parametros.
- GPU recomendadas: H100 NVL (94 GB) fue el hardware de la ejecucion de referencia; el modelo cabe sobradamente en GPUs de 24 GB como la RTX 4090 o la RTX 3090.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16, siempre que el loader RCM no introduzca copias adicionales y se disponga de memoria suficiente para los activos del MoE.
- Opciones de despliegue: el checkpoint usa un layout RCM y requiere el loader standalone del repositorio (`labs/local_mac_lab/`); no es compatible directamente con `transformers.AutoModel`, por lo que vLLM, TGI, llama.cpp u Ollama no estan documentados como soportados. En el repositorio aparece `labs/local_mac_lab/`, sugiriendo un enfoque de carga local orientado a Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Reasoning Core (U17D_1) | 2.9616B | no disponible | Core 0,418; OB 0,968; AR 0,384 | Apache-2.0 | Hugging Face, publico |
| Qwen4-35B-A3B (base) | no disponible | no disponible | Core 0,826; Irred 0,783; WL 0,757; OB 0,852; EOS 0,740 | no disponible en la ficha | Hugging Face |
| U16_1 (autor del pipeline) | no disponible | no disponible | AR 0,662 | no disponible | no disponible |
| U17D_1 arm 2 | no disponible | no disponible | no disponible (pesos no subidos) | Apache-2.0 | solo manifiesto |

Las cifras de la columna de rendimiento son las puntuaciones internas del pipeline, no comparables con benchmarks estandar como MMLU o HumanEval.

## Limitaciones y advertencias

- Checkpoint experimental: la model card lo califica explicitamente de "experimental and unverified for chat quality", con cifras de Core, Irred y WL muy por debajo del modelo base.
- Desviaciones respecto al pipeline del autor: la asercion de determinismo Gate-0 se relajo a warning y se modifico el `PYTHONPATH`, lo que limita la reproducibilidad exacta.
- No apto para produccion sin validacion adicional: no se documentan evaluaciones de calidad conversacional, alucinacion ni sesgos.
- Compatibilidad limitada: requiere un loader propio del repositorio; no funciona con `transformers.AutoModel` ni con herramientas estandar de inferencia.
- Informacion incompleta: no hay datos sobre idiomas soportados, longitud de contexto, parametros activos, cuantizacion ni capacidades de tool calling o agentes.
- Licencia: Apache-2.0 heredada del modelo base; el codigo del pipeline es MIT. Se permite uso comercial segun la licencia, pero la calidad del checkpoint no esta garantizada.
- Tamano del repo: 5,9 GB, una cifra superior al peso esperado de 2.9616B en BF16 si se tiene en cuenta el vocabulario de 134,6M y los manifiestos y logs incluidos; conviene verificar la composicion antes de descargar.
- Autoria: es una reproduccion comunitaria de HollowRose, no el checkpoint oficial del autor del metodo (shonu / @shonuudle).

## Enlaces

- Hugging Face: https://huggingface.co/HollowRose/qwen4-35b-a3b-reasoning-core-3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pipeline de poda: https://github.com/ParkingSoman/Cale_Experimentation
- Articulo tecnico: https://xerj.org/science/reasoning-core-qwen-moe-pruning
- Hilo del autor: https://x.com/shonuudle/status/2135200646123209096
