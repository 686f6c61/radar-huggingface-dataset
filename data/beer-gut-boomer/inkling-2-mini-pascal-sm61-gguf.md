# Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF

## Resumen
Inkling-2-Mini-Pascal-sm61-GGUF es un paquete de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Beer-Gut-Boomer bajo la categoría "Pascal Factory". Su propósito no es entrenar un modelo nuevo, sino adaptar el modelo base a arquitecturas NVIDIA de la generación Pascal (compute capability `sm_61`, como GP102 y GP104) mediante formatos lineales compatibles con `dp4a` y sin dependencias de BF16/F16.

El repositorio suma unos 26.070 millones de parámetros de pesos en metadatos del Hub y ocupa 127,2 GB en total, con múltiples variantes: `Q4_0` (14,52 GiB), `Q4_1` (14,99 GiB), `Q8_0` (25,91 GiB), un `P6000-Optimum` (19,62 GiB) y dos versiones `PF` de tier 3 con calibración FP64 I-Matrix y adaptadores DoRA. Incluye además un sidecar `DSpark` de 0,38 GiB para decodificación especulativa o MTP.

La relevancia actual radica en su nicho muy concreto: permitir ejecutar un modelo MoE de gran tamaño en hardware Pascal (GTX 1080 Ti, P40, Quadro P6000) que normalmente queda fuera de los pipelines de cuantización modernos basados en BF16. El modelo base es de tipo MoE, pero la longitud de contexto oficial que menciona la model card es de 16.384 tokens de razonamiento y 16.384 de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo base `thinkingmachines/Inkling-2-Mini`; cuantizado para `sm_61` |
| Parametros totales | 26.070.385.152 (~26,07B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens de contexto oficial; 16.384 tokens de presupuesto de razonamiento (etiquetas think) |
| Tipos de cuantizacion | Q4_0, Q4_1, Q8_0, P6000-Optimum; sidecar DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3), con normas/routers/SSM en F32 y sin BF16/F16/IQ*/Q3_K/Q5_K/F64 |

## Arquitectura y entrenamiento
El modelo es una cuantización del MoE `thinkingmachines/Inkling-2-Mini`. Beer-Gut-Boomer aplica lo que denomina "Pascal Requant": una conversión lineal a formatos puros `sm_61` (`Q4_K`, `Q4_1`, `Q6_K`, `Q8_0`, con normas, routers y SSM en F32), eliminando formatos no soportados nativamente por Pascal como BF16, F16, IQ* o kernels K-quant de mayor orden. La model card no describe datos de entrenamiento ni número de tokens del modelo original.

La construcción sigue una jerarquía de niveles: tier 1 (solo requantización Pascal), tier 2 (I-Matrix en FP64 más requantización), tier 3 (I-Matrix FP64 + ajuste con DoRA/QDoRA/LoRA/QLoRA fusionado en FP64 + requantización) y tier 4 (REAP y DoRA post-REAP con `KL-DoRA`, no aplicado en este repositorio). Las variantes `inkling-2-mini-PF-Q4_1` y `inkling-2-mini-PF-Q8_0` corresponden a tier 3 con 250 pasos, rango 16, alpha 32 y fusión CUDA en FP64. El sidecar `DSpark` funciona como borrador especulativo o NextN MTP. Se recomienda driver NVIDIA 580 LTS o `nvdriver` y CUDA 12.6–12.9 para el motor `sFNX` + `DSpark`.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento por loopeado con presupuesto de 16.384 tokens y etiquetas think.
- Decodificacion especulativa mediante sidecar `DSpark` (borrador block-diffusion / MTP).
- Ejecucion en GPUs Pascal con `dp4a` y P2P mediante `nvdriver`.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Inferencia autoalojada en GTX 1080 Ti o P40: ejecutar las variantes Q4_0 (14,52 GiB) o Q4_1 (14,99 GiB) con el motor `sFNX` para servicios de chat con contexto de 16.384 tokens.
- Servidores con Quadro P6000: la variante `P6000-Optimum` (19,62 GiB) está dimensionada para 24 GB de VRAM con un equilibrio entre calidad y velocidad.
- Despliegue multi-GPU con P2P: dos GTX 1080 Ti con `nvdriver` reportan 106,28 tok/s frente a 91,68 tok/s con driver de fábrica (hasta un 15,9% más de throughput).
- Investigacion sobre cuantizacion en hardware antiguo: comparar Q4_0, Q4_1 y Q8_0 del mismo MoE para medir el impacto de la cuantizacion en tareas de razonamiento.
- Ajuste fino reproducible: usar las variantes tier 3 (FP64 I-Matrix + DoRA fusionado) como referencia de calidad frente a tier 1.
- Aceleracion de inferencia con borrador especulativo: acoplar el sidecar `DSpark` Q8_0 (0,38 GiB) al modelo principal para reducir la latencia de generación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: Q4_0 requiere ~14,5 GiB; Q4_1 ~15,0 GiB; P6000-Optimum ~19,6 GiB; Q8_0 ~25,9 GiB; el sidecar DSpark suma ~0,38 GiB.
- GPUs objetivo: GP102 (GTX 1080 Ti, P40, Quadro P6000) y GP104; con Q4 caben en una GTX 1080 Ti de 11 GB solo si se reparte, por lo que para una singleton se necesita P6000 (24 GB) o Q8 en dos tarjetas.
- Despliegue: motor `sFNX` + `DSpark` con GGUF v3; requiere driver NVIDIA 580 LTS o `nvdriver` (Linux y Windows) y CUDA 12.6–12.9 (<13.0).
- Latencia y throughput: en 2× GTX 1080 Ti con `nvdriver` se reportan 106,28 tok/s frente a 91,68 tok/s con driver de fábrica.

## Comparativa con modelos similares
No disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Plataforma exclusiva: solo GPUs NVIDIA Pascal (`sm_61`); los tipos de cuantizacion no son estándar y pueden no funcionar en otros backends (vLLM, TGI) o generaciones (Ampere, Ada, Hopper).
- En GPUs GeForce GTX/Titan en multi-GPU, el driver de fábrica desactiva P2P y reduce el rendimiento entre un 13,7% y un 15,9%; es obligatorio usar `nvdriver` (Linux o Windows).
- Requiere drivers 580 LTS o `nvdriver` y CUDA 12.6–12.9; versiones superiores a 13.0 no están soportadas según la model card.
- El repositorio es una cuantizacion, no el modelo oficial: la precisión puede degradarse respecto al base según la variante (tier 1 frente a tier 3).
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Idiomas y soporte de tool calling/agentes no documentados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`.
- El repositorio ocupa 127,2 GB; planificar el almacenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor, instalador y GUI: https://github.com/Hypo30285/Inkling-2-Mini-Pascal-sFNX
- Proyecto hermano (Qwen4-35B-A3B en Pascal GP102): https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- `nvdriver` (Linux): https://github.com/nvdriver/nvdriver
- `nvdriver` (Windows): https://github.com/nvdriver/nvdriver-windows
- Guia visual `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Colleccion tier: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Suite completa `sm_61`: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
