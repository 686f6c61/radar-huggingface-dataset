# hletrd/Arete-27B-Tensix-BFP4

## Resumen
Arete-27B-Tensix-BFP4 es una cuantización específica de NousResearch/Arete-27B para aceleradores Tenstorrent Tensix (Wormhole y Blackhole), empaquetando los pesos como tiles de Tensix con precisión de bloque (`bfloat4_b`/`bfloat8_b`). Arete-27B es, a su vez, un fine-tune supervisado de Qwen/Qwen3.8-27B. El objetivo es desplegar un modelo de 27B en hardware Tenstorrent manteniendo una degradación medible y controlada frente a BF16.

La relevancia de este artefacto es que permite ejecutar el modelo en NPU Tensix con dos niveles de precisión empaquetados: BFP4 (18,572 GB) con una KL media de 0,02909 y BFP8 (31,927 GB) con KL media de 0,00071, ambas medidas sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. Incluye benchmark de rendimiento en Blackhole (TT-QuietBox 2) en configuraciones de 1, 2 y 4 chips.

La ficha se enfoca en el artefacto de cuantización; los detalles de arquitectura se heredan del modelo base cuando la información disponible lo permite.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de NousResearch/Arete-27B, fine-tune de Qwen/Qwen3.8-27B); el empaquetado usa tiles Tensix con atención, DeltaNet y MLP en precisión de bloque |
| Parámetros totales | no disponible (el modelo base es de 27B según su denominación; no verificado en la información proporcionada) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (`bfloat4_b` en atención, DeltaNet y MLP; LM head en `bfloat8_b`; resto `bf16`) y BFP8 (`bfloat8_b` en atención, DeltaNet y MLP; resto `bf16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); conversión a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento
La información disponible no describe el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO para Arete-27B. Se sabe que Arete-27B es un fine-tune supervisado de Qwen/Qwen3.8-27B y que la carpeta cuantizada contiene capas identificadas como atención, DeltaNet y MLP, además de LM head, lo que sugiere una arquitectura híbrida con atención y capas DeltaNet; no se proporcionan más detalles arquitectónicos.

El proceso de cuantización emplea block-floating-point (`bfloat4_b`/`bfloat8_b`) con empaquetado específico para Tensix. La validación reportada indica una KL media de 0,02909 para BFP4 y 0,00071 para BFP8 frente a BF16, sobre 16.240 posiciones, y una coincidencia de decodificación greedy de 32/32 frente a transformers, con PCC por capa >= 0,999975 en todas las filas.

## Capacidades
- Generación de texto autoregresiva.
- Conversación con plantilla de chat (validado en evaluación con y sin plantilla).
- Razonamiento y generación de código: capacidades heredadas del modelo base, sin detalle específico en la información disponible.
- Soporte multilingüe: evaluación incluye Wikipedia en coreano además de WikiText-2, pero no se lista el conjunto de idiomas.
- Decodificación en modo traced para tensix-runner; el benchmark indica MTP desactivado en las mediciones reportadas.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información proporcionada.

## Casos de uso
- Inferencia en NPUs Tenstorrent Blackhole (TT-QuietBox 2): uso directo con `tensix-runner run` y kernels de tensix-kernels para modelos de 27B en 1, 2 o 4 chips.
- Despliegue con restricciones energéticas: la configuración BFP4 en 1 chip reporta 84,9 W y 3,877 J/token, lo que permite estimar coste energético por token en producción.
- Escalado con múltiples chips: el uso de 2 o 4 chips aumenta el throughput (de 21,09 a 49,41 tok/s en decodificación tg128 para BFP4) manteniendo un consumo contenido.
- Evaluación de precisión frente a BF16: los valores de KL y coincidencia greedy permiten decidir entre BFP4 (18,572 GB) y BFP8 (31,927 GB) según tolerancia a error.
- Investigación en formatos block-floating-point: conversión a BF16 con `tensix-bfp-gptq` para comparar salidas y estudiar efectos de cuantización.
- Integración en pipelines con transformers: aunque el artefacto está empaquetado para Tensix, la conversión a BF16 permite ejecutar en `transformers` y verificar comportamientos del modelo base.

## Benchmarks y rendimiento
Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W por placa, batch 1, decodificación traced, MTP desactivado):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Power (W) | Energy (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| `bfp4-packed/` | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| `bfp4-packed/` | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| `bfp8-packed/` | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| `bfp8-packed/` | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Calidad de cuantización frente a BF16:

| Carpeta | Tamaño empaquetado (GB) | KL media a BF16 (16.240 posiciones) |
|---|---:|---:|
| `bfp4-packed/` | 18,572 | 0,02909 |
| `bfp8-packed/` | 31,927 | 0,00071 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); los benchmarks se tomaron en Blackhole p300c con TT-QuietBox 2.
- Tamaño de artefacto: 18,572 GB (BFP4 empaquetado) y 31,927 GB (BFP8 empaquetado).
- Configuraciones reportadas: 1, 2 y 4 chips Blackhole p300c (límite de placa 180 W).
- VRAM estimada para GPU convencional: no disponible; el artefacto está empaquetado para Tensix. Tras desempaquetar a BF16, el tamaño sería compatible con GPU de gran memoria pero no se reportan mediciones.
- Compatibilidad con GPU consumer (RTX 4090): no disponible.
- Opciones de despliegue documentadas: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; conversión a BF16 con `tensix-bfp-gptq` para uso posterior con herramientas estándar.
- Latencia y throughput: ver tabla de benchmarks; por ejemplo, BFP4 en 1 chip logra 1.019 tok/s en prefill pp512 y 21,09 tok/s en decodificación tg128 con 84,9 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 | no disponible (base 27B) | no disponible | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | Hugging Face, tensix-runner |
| NousResearch/Arete-27B | 27B (por denominación) | no disponible | BF16 (modelo base) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (por denominación) | no disponible | BF16 | no disponible en esta ficha | Hugging Face |

No se dispone de comparación de rendimiento con otros modelos en la información proporcionada.

## Limitaciones y advertencias
- La cuantización BFP4 introduce una KL media de 0,02909 frente a BF16, mayor que la de BFP8 (0,00071); debe validarse la tarea concreta antes de producción.
- El artefacto está empaquetado para Tenstorrent Tensix; no es directamente ejecutable en GPUs convencionales sin desempaquetar a BF16.
- Los benchmarks se realizaron con batch 1, decodificación traced y MTP desactivado; el rendimiento con batch mayor u otras configuraciones no está reportado.
- Los resultados de rendimiento dependen de la versión de tensix-runner, tensix-kernels y TT-NN (0.83.0); cambios de versión pueden alterar cifras.
- No se informa del conjunto de idiomas soportados ni de sesgos conocidos.
- No se reportan benchmarks estándar de calidad (MMLU, HumanEval, GSM8K).
- Proyecto comunitario independiente no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Licencia Apache 2.0 coincidente con el modelo base; las modificaciones se documentan en `NOTICE`.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/arete-27b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Artefacto Xylolabs referenciado en la model card: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
