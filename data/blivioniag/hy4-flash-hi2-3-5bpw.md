# BlivionIaG/Hy4-flash-HI2-3.5bpw

## Resumen

Hy4-flash-HI2-3.5bpw es una cuantizacion post-entrenamiento (PTQ) de 3,5 bits del modelo multimodal tencent/Hy4-flash, un transformer MoE con capacidad de procesamiento de imagen y texto. La produce el usuario BlivionIaG mediante su herramienta `hi2` v4.1, combinando PTQ con destilacion consciente de cuantizacion (QAD) por capas, y esta empaquetada para servirse en GPUs AMD RDNA2 (gfx1030) a traves del fork `vllm-rdna`.

El checkpoint reduce el modelo original de 410,27 GiB en BF16 a 136,83 GiB (3,00x mas pequeno), manteniendo los 88.224.655.386 parametros reales del modelo base. La mezcla de pesos cuantizados es 51,11 % INT3 y 48,89 % INT4 sobre los expertos MoE, con embeddings Engram en INT8 por fila y pesos densos en float16.

Es relevante porque permite ejecutar un MoE multimodal de gran tamano en hardware AMD consumer (RDNA2) donde normalmente no cabria, a costa de una perdida de fidelidad numerica medida pero acotada (NMSE en el orden de 1e-5 en los embeddings Engram verificados). La licencia heredada es la Tencent Hy License, que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia hy_v4_flash / Hunyuan) con atencion MLA y expertos compartidos |
| Parametros totales | 88.224.655.386 |
| Parametros activos | 16 expertos enrutados por token de 512 por capa (41 capas MoE); total de parametros activos no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT3/INT4 mixto en expertos (3,5354 bpw medidos), INT8 por fila en embeddings Engram, float16 en pesos densos |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License) |
| Formato de pesos | safetensors (25 shards, 146.923.182.774 bytes) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de mezcla de expertos (MoE) multimodal con 41 capas MoE, 512 expertos enrutados por capa y 16 activos por token, ademas de expertos compartidos, atencion MLA y un codificador de vision. Esta version cuantizada conserva la estructura completa: 62.976 tensores logicos de expertos agrupados en 82 grupos apilados, 1.886 tensores no cuantizados (MLP denso, MLA, expertos compartidos, routers, vision y normalizaciones) en float16.

El proceso de cuantizacion usa PTQ con transformada 1D FWHT-128 (semilla de columna 0x12345678), codebooks `gauss_lm`, escalas por columna y por experto, redondeo GPTQ con `act_order` y dos pasadas de refinamiento. La calibracion empleo 32.768 tokens, y 26.025 expertos con pocos aciertos recurrieron a PTQ solo de pesos. Sobre 41 capas MoE se aplico destilacion QAD con STE por capas (40 pasos por capa, batch 4, validacion 8), aceptandose 39 de 41 capas; las capas 5 y 6 conservaron solo PTQ. El proceso completo de QAD duro 2,74 horas.

## Capacidades

- Generacion de texto conversacional y razonamiento en formato multimodal imagen-texto a texto.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Mezcla de expertos con enrutamiento disperso (16 de 512 expertos por token), lo que reduce el coste de computo por token frente a un modelo denso del mismo tamano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en hardware AMD RDNA2: el checkpoint esta pensado para servirse con `vllm-rdna` en GPUs gfx1030, permitiendo ejecutar un MoE de 88.000 millones de parametros en tarjetas donde el BF16 original (410 GiB) no cabria.
- Despliegue con presupuesto de VRAM reducido: al ocupar 136,83 GiB en lugar de 410,27 GiB, permite distribuir el modelo en configuraciones multi-GPU de menor capacidad o en nodos con memoria limitada.
- Prototipado de asistentes conversacionales con entrada de imagen: el pipeline image-text-to-text permite construir demos de descripcion de imagenes, respuesta a preguntas visuales o asistencia multimodal.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que comparan PTQ frente a QAD por capas, ya que el repo incluye informe por capa (`hi2v4_report.json`) y verificacion estructural y numerica.
- Investigacion sobre serving en ROCm/RDNA: sirve como banco de pruebas para medir rendimiento de vLLM en GPUs AMD consumer con un modelo MoE grande cuantizado.
- Pruebas de fidelidad numerica: los datos de NMSE y coseno por capa de los embeddings Engram permiten validar pipelines de reconstruccion INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son de verificacion de la cuantizacion:

| Verificacion | Resultado |
|---|---|
| Estructural (`validate_checkpoint`) | `ok: true`, 62.976/62.976 tensores de expertos verificados (cobertura 1,0) |
| Numerica muestreada (`verify_checkpoint`) | `ok`, 8 tensores, peor perdida de energia no ponderada 0,06747 |
| Engram capa 1 | NMSE 3,953e-5, coseno minimo 0,999899 |
| Engram capa 11 | NMSE 3,940e-5, coseno minimo 0,999895 |
| Engram capa 21 | NMSE 3,934e-5, coseno minimo 0,999890 |
| Engram capa 31 | NMSE 3,931e-5, coseno minimo 0,999901 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 136,83 GiB en disco; en memoria requiere al menos esa cantidad mas el overhead de activaciones y KV cache, por lo que se necesita un entorno multi-GPU o GPU con memoria unificada amplia.
- GPU objetivo declarada: AMD RDNA2 (gfx1030), es decir, Radeon RX 6000 series, mediante `opengfx1030/vllm-rdna`.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo especifica el objetivo AMD RDNA2.
- Cabe en consumer GPU: si, en el sentido de que esta disenado para RDNA2 consumer, pero requiere agregar memoria de varias tarjetas o usar memoria unificada dado el tamano de 136,83 GiB.
- Opciones de despliegue: vLLM (fork `vllm-rdna` para gfx1030); otras opciones como llama.cpp, Ollama o TGI no estan indicadas en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-HI2-3.5bpw (este) | 88,22 B (MoE) | no disponible | INT3/INT4 mixto, 3,5354 bpw | tencent-hy-license | Hugging Face |
| tencent/Hy4-flash (base) | 88,22 B (MoE) | no disponible | BF16 (410,27 GiB) | tencent-hy-license | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La cuantizacion introduce perdida numerica: 26.025 expertos de baja activacion usaron PTQ solo de pesos, y las capas 5 y 6 no recibieron QAD, por lo que su fidelidad es menor que la del resto.
- El checkpoint esta empaquetado y verificado para AMD RDNA2 (gfx1030) con un fork especifico de vLLM; no hay garantia de funcionamiento en otras plataformas sin adaptacion.
- La licencia Tencent Hy License condiciona el uso comercial; es necesario revisar `LICENSE` antes de desplegar en produccion.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, pero inherente a los modelos generativos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo con precision.
- Repositorio con 35 descargas y 0 likes: ecosistema de validacion muy limitado, sin evidencia de uso en produccion por terceros.
- El autor no publica benchmarks de calidad del modelo cuantizado frente al original; solo verificaciones estructurales y numericas de tensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlivionIaG/Hy4-flash-HI2-3.5bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantizador hi2: https://github.com/BlivionIaG/hi2
- Fork de serving vLLM para RDNA: https://github.com/opengfx1030/vllm-rdna
