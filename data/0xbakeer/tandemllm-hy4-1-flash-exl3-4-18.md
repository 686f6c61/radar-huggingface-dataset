# 0xBakeer/TandemLLM-Hy4.1-flash-EXL3-4.18

## Resumen

TandemLLM-Hy4.1-flash-EXL3-4.18 es una cuantización EXL3 de 4,18 bits por peso del modelo Hy4.1-flash de Tencent, publicada por el usuario 0xBakeer. Se distribuye como un paquete autónomo de 124,78 GB que incluye el tronco LatentMoE de 220B parámetros totales con 11,3B activos por token, cuatro tablas SSD Engram de 64B parámetros cada una, una torre de visión SigLIP2 de 27 capas y un drafter DFly2.1 de 5 capas embebido (`block_size=8`, 7 tokens propuestos por ronda, corrección de logits de rango 128). El objetivo es hacer viable en una única GPU de 96 GB o en un NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) un modelo que en BF16 ocupa 440,53 GB.

La relevancia de esta ficha radica en que documenta el proceso de cuantización con verificación exhaustiva: auditoría estructural de 1.968 tensores sin problemas, cobertura de routers sobre 20.992 expertos sin expertos con cero impactos, y medidas de divergencia KL frente al BF16 de referencia. Es un caso de estudio útil para quien necesite evaluar cuantizaciones de modelos MoE de gran escala y su fidelidad respecto al checkpoint original.

Requiere un parche específico sobre `exllamav3` 1.6.7 para cargar el paquete, y el autor recomienda TandemEngine o TandemApp para el despliegue. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE (transformer con mezcla de expertos enrutada) con tablas SSD Engram, torre de visión SigLIP2 y drafter DFly2.1 embebido |
| Parametros totales | 41.850.877.629 según metadatos del Hub (trío de pesos); el pack describe 220B en el tronco LatentMoE más cuatro tablas Engram de 64B cada una |
| Parametros activos | 11,3B por token (tronco LatentMoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,18 bits por peso en capas decodificadoras cuantizadas; expertos MoE enrutados a 4 bits, `down_proj` a 5 bits en 6 capas, proyecciones de entrada de atención a 6 bits, `o_proj`/`q_b_proj`/`kv_b_proj`/MLP denso de capa 0/`lm_head` a 8 bits, drafter DFly2.1 y torre SigLIP2 a 6 bits, tablas Engram a 5 bits; embeddings, normas, sinks y parámetros de hiperconexión en BF16/FP32; pesos de router en FP16 |
| Idiomas soportados | no disponible (el corpus de calibración incluye conversaciones multilingües) |
| Licencia | tencent-hy-license |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es `tencent/Hy4.1-flash` (revisión `0db36964`), un LatentMoE con 41 capas MoE enrutadas de un total de 42 capas de tronco, un MLP denso en la capa 0, expertos compartidos y un índice comprimido (`compressed_indexer.query_projection`). El pack añade cuatro tablas SSD Engram de 64B parámetros cada una (`K=5`, `mul1`, `target="stored"`), una torre de visión SigLIP2 de 27 capas, atención con sinks y parámetros de hiperconexión. El drafter DFly2.1 de 5 capas va embebido con `fuse012` y corrección de logits de rango 128. El checkpoint BF16 original ocupa 440,53 GB y contiene 62.976 proyecciones de expertos MoE y 785 marcadores escalares `mul1`.

La cuantización se realizó con `exllamav3` 1.6.7 y un parche propio del autor. La calibración cubrió las 42 capas del tronco sobre 360 filas de hasta 2.048 tokens (661.488 tokens activos, 387.534 tokens de asistente, longitud media 1.837,5) repartidas entre conversaciones multilingües de un y varios turnos, prosa cruda y con plantilla, trazas de razonamiento, código, llamadas a herramientas nativas multi-turno y filas de control aleatorias, con `-mae 0.25 -mar 750000`. Las filas de calibración pasaron comprobaciones de disjunción con n-gramas de 16 tokens (paso 1) y shingles de 64 caracteres frente a los seis conjuntos de evaluación reservados. No se describe el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional con soporte de plantillas de turno (token de fin de turno `120025` verificado como top-1 con probabilidad 1,0000 en turnos terminados).
- Razonamiento y trazas de razonamiento, presentes en el corpus de calibración.
- Generación de código (se cita salida limpia de Python en la prueba de humo).
- Capacidad de visión mediante la torre SigLIP2 de 27 capas incluida en el pack.
- Llamadas a herramientas (tool calling) multi-turno nativas.
- Decodificación especulativa mediante el drafter DFly2.1 embebido (7 tokens propuestos por ronda, `block_size=8`).
- Capacidad multilingüe (idiomas exactos no disponibles).
- Memoria externa mediante tablas Engram SSD.
- No se describe modo de pensamiento con etiquetas think ni soporte de audio.

## Casos de uso

- Despliegue en una sola GPU de 96 GB: la generación de humo cargó los 51 módulos del tronco residentes con 76,4 GiB asignados, por lo que es adecuado para estaciones de trabajo con una A100/H100 de 80-96 GB sin necesidad de sharding.
- Inferencia en NVIDIA DGX Spark (GB10, 128 GB de memoria unificada): el pack de 124,78 GB cabe en memoria unificada y el autor proporciona perfiles de despliegue en TandemEngine (`ops/use-profile.sh hy41-4.18`).
- Servicio de chat multi-turno con herramientas: el modelo base incluye llamadas a herramientas nativas y el corpus de calibración cubre conversaciones multi-turno, de modo que el ajuste EXL3 preserva el formato de tool calling.
- Aplicaciones con visión y texto simultáneos: al incluir la torre SigLIP2 en el mismo pack no hace falta descargar el modelo visual por separado, lo que simplifica la integración en pipelines RAG con documentos escaneados.
- Aumento de vocabulario y conocimiento de dominio mediante tablas Engram: las cuatro tablas SSD de 64B parámetros actúan como memoria recuperable, útil para sistemas de preguntas y respuestas sobre corpus extensos.
- Generación de código asistida con decodificación especulativa: el drafter DFly2.1 de 5 capas propone 7 tokens por ronda, reduciendo el coste por token en cargas de código repetitivo o autocompletado.
- Investigación en cuantización MoE: la ficha de calidad del pack (divergencia KL, cobertura de routers, auditoría estructural) sirve como referencia metodológica para comparar técnicas de cuantización en modelos de mezcla de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de calidad disponibles comparan el pack EXL3 con el BF16 de referencia:

| Protocolo de evaluacion | Tokens evaluados | KL media | KL mediana | Acuerdo top-1 con BF16 | Top-1 en picos (NLL BF16 <= 1) | PPL EXL3 (PPL BF16) |
|---|---:|---:|---:|---:|---:|---:|
| Turnos de asistente reservados (5 dominios, motor FP32) | 110.320 | 0,00971 | 0,00046 | 97,17 % | 98,86 % | 3,119 (3,112) |
| WikiText-2 con plantilla (`80 x 512`, turno de asistente, FP32) | 20.400 | 0,02474 | 0,00622 | 93,97 % | 97,66 % | 6,461 (6,414) |
| WikiText-2 crudo KLD-100 (`basalt-kld`, entre motores)* | 25.500 | 0,15791 | 0,01760 | 88,35 % | 95,92 % | 33,349 (31,740) |

\* Frente al volcado BF16 de referencia de `llama.cpp` (base PPL verificada 31,740, `add_bos=False`, error estándar 0,00421 en KL media y 0,201 % en top-1). En texto crudo sin plantilla, `exllamav3` BF16 frente a `llama.cpp` BF16 sobre los cuatro primeros fragmentos (1.020 posiciones) mide 0,07229 de KL media.

Cobertura de routers: 20.992 expertos registrados en las 41 capas MoE, ninguno con cero impactos y ninguno con caída al Hessian compartido; 46 de 20.992 (0,22 %) por debajo de 1.536 impactos, con mínimo de 388 impactos y ESS mínimo de 377,0.

## Requisitos de hardware

- Tamaño total del pack: 124,78 GB en 24 archivos (83,75 GB de shards EXL3, 40,92 GB de tablas Engram, 0,11 GB de índice y tokenizador).
- VRAM para inferencia completa del tronco: 76,4 GiB asignados al cargar los 51 módulos del tronco en una GPU de 96 GB, según la prueba de humo del autor.
- Despliegue de referencia: un NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada, usando TandemEngine o TandemApp.
- No cabe en GPU de consumo: el pack supera ampliamente los 24 GB de una RTX 4090 o los 48 GB de una RTX A6000; se requiere una GPU de 96 GB o un sistema con memoria unificada de al menos 128 GB.
- Opciones de despliegue: `exllamav3` 1.6.7 con el parche `convert/exllamav3-1.6.7-hy4.1-flash.patch`, TandemEngine y TandemApp. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM-Hy4.1-flash-EXL3-4.18 | 41,85B (metadatos); 220B tronco / 11,3B activos | no disponible | EXL3 4,18 bpw | tencent-hy-license | Hugging Face, 0 descargas |
| tencent/Hy4.1-flash (BF16 original) | 220B / 11,3B activos | no disponible | BF16 (440,53 GB) | tencent-hy-license | Hugging Face |
| Otras cuantizaciones de Hy4.1-flash | no disponible | no disponible | no disponible | tencent-hy-license | no disponible |

No se dispone de datos de modelos comparables de la misma categoría (MoE de 200B+ con visión y memoria Engram) en la información suministrada; la única alternativa documentada es el checkpoint BF16 original, con el que se han medido los valores de KL y acuerdo top-1 de la sección anterior.

## Limitaciones y advertencias

- Licencia `tencent-hy-license`: es una licencia propia con condiciones que deben revisarse antes de cualquier uso comercial; la información disponible no detalla sus restricciones.
- Dependencia de un parche: `exllamav3` 1.6.7 estándar no carga el pack; sin el parche del autor no hay inferencia posible, lo que añade riesgo de mantenimiento frente a actualizaciones de la librería.
- Degradación en texto crudo sin plantilla: la divergencia KL frente a `llama.cpp` BF16 sube a 0,15791 con PPL 33,349 frente a 31,740, y el acuerdo top-1 baja al 88,35 %, claramente peor que en turnos con plantilla.
- Fecha de creación y actualización: 31 de diciembre de 2026; 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado el pack.
- Los metadatos del Hub indican 41,85B parámetros, en contradicción aparente con los 220B del tronco LatentMoE descritos en la model card; conviene verificar el recuento real antes de dimensionar infraestructura.
- Idiomas soportados no documentados: no es posible garantizar calidad multilingüe fuera de los idiomas presentes en el corpus de calibración.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual, seguridad ni sesgos del modelo base ni de la cuantización.
- La fecha del parche y la versión de `exllamav3` son fijas; mezclar el pack con otras versiones puede producir errores de carga silenciosos o degradación no medida.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-Hy4.1-flash-EXL3-4.18
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- TandemEngine: https://github.com/TandemLLM/TandemEngine
- TandemApp: https://github.com/TandemLLM/TandemApp
- Dataset de referencia KLD: https://huggingface.co/datasets/jabbatheduck/basalt-kld
