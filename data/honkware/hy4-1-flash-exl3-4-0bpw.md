# Honkware/Hy4.1-flash-exl3-4.0bpw

## Resumen
Hy4.1-flash-exl3-4.0bpw es una cuantización EXL3 (ExLlamaV3) a 4,0 bits por peso del modelo Tencent Hy4.1-flash, realizada por Honkware mediante la herramienta pack-llama con asignación de bits sensible a la sensibilidad y pulido posterior a la cuantización. El modelo base es un MoE de 155B de parámetros más 63,5B correspondientes a una tabla Engram, acompañado de un codificador visual ViT y un drafter MTP DFly2-LC para decodificación especulativa. El repositorio ocupa 116,0 GB en disco y requiere unos 74,6 GiB de VRAM, excluyendo la tabla Engram residente en CPU.

La ficha es relevante para desarrolladores que quieran ejecutar un modelo multimodal de gran tamaño (pipeline image-text-to-text) en GPUs de gama alta con cuantización agresiva pero cercana a la pérdida cero: el propio autor reporta una perplejidad de 7,84 frente a 7,85 en BF16 sobre wiki2, es decir, un -0,19 % de variación. Incluye además un drafter MTP embebido de 506 MB que mantiene el 98,4 % de la tasa de aceptación del drafter BF16 en modo greedy.

El modelo está pensado para inferencia local o en servidor con exllamav3 >= 1.7.6, con soporte de visión, etiquetas think y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Hy4.1-flash) con ViT para visión y drafter MTP DFly2-LC |
| Parametros totales | 155B (MoE) + 63,5B (tabla Engram); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (4,14 bpw efectivos, formato H6); variantes 2,0, 3,0 y 3,5 bpw en la misma colección |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base, tencent/Hy4.1-flash) |
| Formato de pesos | safetensors (EXL3), con mtp.safetensors embebido de 506 MB |

## Arquitectura y entrenamiento
El modelo base tencent/Hy4.1-flash es un transformer de mezcla de expertos (MoE) de 155B de parámetros, al que se añade una tabla Engram de 63,5B residente en CPU (K=4), un codificador visual ViT y un drafter MTP DFly2-LC para decodificación especulativa. Esta ficha corresponde exclusivamente a la cuantización EXL3 del modelo base: no se ha reentrenado, solo se han cuantizado los pesos con asignación de bits sensible a la sensibilidad y un pulido posterior.

El drafter MTP embebido (506 MB, 4,00 bpw mixto) se optimizó con activaciones calibradas, asignación sensible a la sensibilidad y pulido ridge .svh. Según el autor, alcanza el 98,4 % de aceptación greedy y el 100,7 % a temperatura 0,6 respecto al drafter BF16 de referencia, con 1,96 y 2,02 tokens aceptados por borrador respectivamente. El soporte de dimensionado dinámico de borrador (-dds, confidence_head_with_lc) está verificado.

## Capacidades
- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text, codificador ViT).
- Razonamiento con etiquetas think.
- Decodificación especulativa mediante drafter MTP embebido (DFly2-LC).
- Cuantización EXL3 optimizada para exllamav3, con soporte de carga completa de texto y visión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso
- Asistente multimodal en local: el modelo puede procesar imágenes y texto en un mismo turno gracias al ViT integrado, útil para análisis de capturas, documentos escaneados o diagramas en entornos con requisitos de privacidad.
- Despliegue en estación de trabajo con GPU de gama alta: con 74,6 GiB de VRAM estimados, encaja en configuraciones como H100 80 GB o A100 80 GB, permitiendo inferencia local de un MoE de 155B sin depender de la nube.
- Traducción y generación creativa con decodificación especulativa: el drafter MTP acelera la generación en categorías como traducción (2,05 tokens aceptados por borrador a t=0,6) y creatividad (1,22–1,32), reduciendo la latencia percibida.
- Razonamiento asistido con etiquetas think: adecuado para tareas que requieren cadenas de razonamiento explícitas antes de la respuesta final.
- Evaluación comparativa de cuantizaciones: la colección incluye variantes de 2,0, 3,0, 3,5 y 4,0 bpw con métricas KL y PPL publicadas, lo que facilita elegir el equilibrio entre huella y calidad para un presupuesto de VRAM concreto.
- Investigación sobre decodificación especulativa: el drafter MTP embebido y las métricas de aceptación por categoría permiten reproducir experimentos con eval/spec_decode.py en exllamav3.

## Benchmarks y rendimiento
El autor publica métricas de cuantización (KL y perplejidad frente a BF16) medidas con qbench sobre wiki2 (32x2048, PPL de referencia 7,85) y sobre una traza self-gen (PPL de referencia 1,72):

| Build | Huella | VRAM | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|---|---|
| 2,0 bpw (H5) | 61,4 GB | 38,5 GiB | 0,2872 | 8,99 (+14,53 %) | 0,1545 | 1,99 (+15,62 %) |
| 3,0 bpw (H6) | 88,6 GB | 56,4 GiB | 0,1066 | 8,35 (+6,38 %) | 0,0440 | 1,79 (+4,05 %) |
| 3,5 bpw (H6) | 106,3 GB | 65,6 GiB | 0,0587 | 8,04 (+2,38 %) | 0,0231 | 1,75 (+2,05 %) |
| 4,0 bpw (H6) | 116,0 GB | 74,6 GiB | 0,0399 | 7,84 (-0,19 %) | 0,0140 | 1,70 (-1,19 %) |

Rendimiento del drafter MTP embebido (tokens aceptados por borrador, % respecto a BF16):

| Categoría | Greedy acc/draft (% BF16) | t=0,6 acc/draft (% BF16) |
|---|---|---|
| Agentic, code | 5,06 (101,3 %) | 4,27 (91,8 %) |
| Agentic, curl | 3,52 (94,7 %) | 3,40 (88,1 %) |
| Coding | 1,87 (95,5 %) | 1,73 (92,9 %) |
| Creative | 1,27 (101,6 %) | 1,22 (93,1 %) |
| Creative (reasoning) | 1,23 (97,4 %) | 1,32 (110,0 %) |
| Translation | 1,68 (108,6 %) | 2,05 (103,6 %) |
| Translation (reasoning) | 1,49 (92,1 %) | 2,12 (129,5 %) |
| Trivial repetition | 1,88 (94,9 %) | 1,59 (80,2 %) |
| Overall | 1,96 (98,4 %) | 2,02 (100,7 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 74,6 GiB para el modelo completo en EXL3 a 4,0 bpw, más ~0,5 GiB adicionales si se activa el MTP. La tabla Engram (K=4) reside en CPU y no se incluye en esa cifra.
- GPU recomendadas: H100 80 GB o A100 80 GB para cargar el modelo íntegramente en VRAM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB; las variantes de 2,0 bpw (38,5 GiB) y 3,0 bpw (56,4 GiB) siguen estando por encima de las GPUs de consumo habituales.
- Despliegue: exllamav3 >= 1.7.6 (librería nativa del formato EXL3); el autor menciona TabbyAPI como loader. Con exllamav3 1.7.5 es necesario fijar "dfly_num_hidden_layers": 0 en config.json para cargar texto y visión sin MTP.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta ganancias relativas del drafter MTP (1,96–2,02 tokens aceptados por borrador) que reducen el número de pasos de verificación.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. La comparación más directa disponible es con las otras cuantizaciones de la misma colección (2,0, 3,0 y 3,5 bpw), cuyas métricas figuran en la tabla de benchmarks.

## Limitaciones y advertencias
- Licencia "other" heredada del modelo base tencent/Hy4.1-flash: es necesario revisar los términos originales antes de cualquier uso comercial.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- La cuantización a 4,0 bpw introduce una degradación mínima pero no nula (KL 0,0399 en wiki2); en variantes inferiores la pérdida crece de forma apreciable (hasta +14,53 % de PPL a 2,0 bpw).
- Requiere exllamav3 >= 1.7.6 para el drafter MTP; en versiones anteriores hay que desactivarlo.
- La tabla Engram reside en CPU, por lo que el rendimiento depende también de la memoria del sistema y del ancho de banda CPU-GPU.
- No hay información disponible sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El modelo está marcado con inference: false en la model card, lo que indica que no se ofrece una API de inferencia gestionada en Hugging Face.
- El repositorio tiene solo 123 descargas y 2 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Colección de variantes EXL3: https://huggingface.co/collections/Honkware/hy41-flash-exl3-6b2d1b14c9173d0a8bf9cc8d
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Variante 2,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-2.0bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.5bpw
