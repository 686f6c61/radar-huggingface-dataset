# kasui-ai/Liberty-Mini

## Resumen
Liberty Mini es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Kasui AI, derivado del modelo base `thinkingmachines/Inkling-2-Mini` y sometido a un post-entrenamiento propietario sobre `Hikari`, un modelo ajustado de origen estadounidense basado en Meta `Muse Glimmer 1.5`. Con 26.400 millones de parámetros totales y 3.400 millones activos, cubre la modalidad image-text-to-text con visión nativa dentro del motor.

El modelo se distribuye como un único artefacto de 19,6 GB que combina cuantización NVFP4, MXFP8 y decodificación especulativa DFlash-2, lo que le permite ejecutarse en una única GPU de consumo con 32 GB de VRAM (RTX 5090) con una ventana de contexto de 131.000 tokens. Kasui AI reporta 423 tok/s medidos en RTX PRO 6000 con concurrencia 1.

Su relevancia actual radica en la combinación de contexto largo, visión nativa y velocidad de inferencia en un formato que cabe en hardware de consumo, con una licencia que permite uso comercial gratuito por debajo de 1 millón de dólares de ingresos anuales y 100 empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, "looped MoE", con visión nativa en motor y decodificación especulativa DFlash-2 |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | NVFP4 + MXFP8 (artefacto empaquetado `Liberty-Mini-NVFP4-MX8-DFlash2.basalt`, 19,6 GB) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Kasui AI Model License — Class A v1.0 (`kasui-class-a`, categoría `other`); avisos upstream Apache 2.0 preservados |
| Formato de pesos | Artefacto `.basalt` empaquetado (NVFP4 + MXFP8 + DFlash-2); librería `transformers`; el repositorio ocupa 19,6 GB |

## Arquitectura y entrenamiento
Liberty Mini parte del modelo `thinkingmachines/Inkling-2-Mini`, definido como un MoE "looped" de 26,4B parámetros totales y 3,4B activos, publicado bajo licencia Apache 2.0. Sobre esa base se aplica un post-entrenamiento propietario realizado por Kasui AI usando `Hikari`, descrito como un modelo ajustado de origen estadounidense basado en Meta `Muse Glimmer 1.5`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases RLHF/DPO.

La innovación técnica más destacada es el empaquetado cuantizado NVFP4 + MXFP8 combinado con DFlash-2, un mecanismo de borrado/decodificación especulativa integrado en el artefacto que acelera la generación además de la cuantización. El modelo también incorpora visión nativa dentro del motor (pipeline `image-text-to-text`), sin depender de un adaptador de visión externo. La configuración recomendada por el autor es `reasoning_effort="low"`, que según sus mediciones produce tanto el TTFT más rápido como la mayor precisión en el barrido de esfuerzo de razonamiento.

## Capacidades
- Generación de texto y razonamiento multimodal en contexto largo (131K tokens).
- Visión nativa en motor para entradas de imagen y texto (`image-text-to-text`), incluyendo lectura de figuras y documentos en imagen.
- Tareas de código en escenarios tipo `frontier_code` y `terminal_bench_science` (resultados reportados en benchmarks).
- Tareas de razonamiento científico y `hle_diamond` según los benchmarks publicados por el autor.
- Ajuste de esfuerzo de razonamiento configurable (`reasoning_effort`: `low`, `medium`, `high`, `xhigh`).
- Etiquetas think empleadas en el modo de razonamiento (indicadas por la model card al describir los modos de esfuerzo).
- Compatibilidad con *endpoints* según el tag `endpoints_compatible`.
- Soporte explícito de tool calling, function calling o agentes: no disponible en la información proporcionada (no se detalla en la model card).

## Casos de uso
- **Análisis de documentos largos (hasta 131K tokens) en local:** el modelo está entrenado/optimizado para briefings de contexto extendido, con 60% en `aa_briefcase` (131K tokens) frente al 30% del modelo base, lo que lo hace adecuado para resumir informes extensos, contratos o expedientes en un único contexto.
- **Servicio personal o de equipo pequeño (c=1..4):** el autor recomienda este rango de concurrencia; en una RTX 5090 con 32 GB cabe con 19,6 GB de pesos y margen para KV cache, útil para asistentes privados o entornos de desarrollo local.
- **Inferencia con visión en documentos escaneados:** el pipeline `image-text-to-text` con visión nativa permite extraer información de PNG/JPG (por ejemplo en `gdp_pdf`, donde el autor reporta 100% con visión real frente a 0% en el modelo base text-only).
- **Asistencia de código en pipelines CI/CD locales:** con 100% reportado en `frontier_code` en modo `low`, puede usarse como revisor o generador de parches en flujos de integración continua privados, aunque sin soporte confirmado de tool calling en la información disponible.
- **Investigación en razonamiento científico y benchmarks tipo HLE:** útil como modelo de estudio con 50% en `hle_diamond` en modo `low` y 80% en `terminal_bench_science`, para experimentos reproducibles en un solo equipo.
- **Despliegue en estaciones de trabajo con memoria unificada (36-64 GB):** el autor indica compatibilidad con equipos de memoria unificada, permitiendo cargar el artefacto cuantizado junto con contexto amplio.
- **Sirvido de bajo coste para prototipos privados:** la licencia Class A permite uso comercial por debajo de 1M ARR y 100 empleados, lo que encaja en startups o grupos de investigación que no pueden pagar APIs de frontera.

## Benchmarks y rendimiento

Los datos provienen de `Open Analysis v1.3` (AA v5.1.1, `ArtificialAnalysis/Stirrup==0.2.2`), con `n=10` por pilar y error binomial estimado de ±12-16 pp, según el autor. El valor `AA` final es provisional (`[P]`).

| Pilar | Peso | Liberty Mini (`low`) | Inkling-2-Mini stock (`xhigh`) | Δ |
|---|---:|---:|---:|---:|
| `aa_briefcase` (131K ctx) | 10% | 60,0% | 30,0% | +30,0 pp |
| `gdp_pdf` (visión real) | 5% | 100,0% | 0,0% (text-only) | N/A |
| `terminal_bench_4_1` | 10% | 0,0% | 0,0% | 0,0 pp |
| `frontier_code` | 15% | 100,0% | 70,0% | +30,0 pp |
| `terminal_bench_science` | 15% | 80,0% | 70,0% | +10,0 pp |
| `autobench` | 10% | 90,0% | 90,0% | 0,0 pp |
| `frontier_physics` | 10% | 10,0% | 10,0% | 0,0 pp |
| `omniscience` (idx / NH) | 10% | -1,1 (88,9% NH) | -67,8 (22,2% NH) | +66,7 idx |
| `hle_diamond` | 15% | 50,0% | 20,0% | +30,0 pp |
| **Composite estricto 9 pilares** | 100% | **60,45%** | **38,61%** | **+21,84 pp** |
| **Composite justo 8 pilares (sin gdp_pdf)** | 95% | **58,36%** | **40,64%** | **+17,72 pp** |
| AA v5.1.1 `[P]` estimado | — | ~32,4 AA | 19,01 AA (n=626) | ~+13 AA |

Barrido de esfuerzo de razonamiento (`low` → `xhigh`):

| Esfuerzo | Suite 8 (sin briefcase) | `fc` | `hle` | `omni_idx` (NH) | `auto` | Tokens salida | Tiempo |
|---|---:|---:|---:|---:|---:|---:|---:|
| `low` (recomendado) | 66,05% | 100% | 50% | -1,1 (88,9%) | 90% | 258,8K | 168,9 s |
| `medium` | 58,47% | 90% | 30% | -17,5 (62,5%) | 90% | 294,3K | 208,1 s |
| `high` | 58,77% | 80% | 30% | -12,2 (77,8%) | 90% | 420,9K | 286,9 s |
| `xhigh` | 57,59% | 80% | 20% | -23,3 (66,7%) | 100% | 489,2K | 322,3 s |

Velocidad reportada por el autor: 423 tok/s en RTX PRO 6000 con secuencia/concurrencia 1 (285 conv, 507 struct), con proyección de ~450-550+ tok/s en RTX 5090 GDDR7 (1.792 GB/s).

## Requisitos de hardware
- **VRAM mínima:** 19,6 GB de pesos; el autor indica que caben cómodamente en GPU de 32 GB o más (RTX 5090); en GPU de 24 GB solo quedan ~3-4 GB de margen para KV cache.
- **GPU recomendadas:** RTX 5090, RTX PRO 6000; también estaciones de trabajo con memoria unificada de 36-64 GB.
- **GPU de consumo:** sí cabe en RTX 5090 (32 GB); uso en 24 GB possible pero con margen de KV muy ajustado.
- **Concurrencia:** óptimo en c=1..4 (uso personal/local); en c ≥ 32, las lecturas de expertos del MoE looped saturan el ancho de memoria más rápido que en modelos densos.
- **Despliegue:** artefacto `.basalt` con `transformers`; el autor no confirma soporte de vLLM, llama.cpp, Ollama ni TGI, por lo que esas opciones deben considerarse no disponibles.
- **Latencia/throughput:** 423 tok/s medidos en RTX PRO 6000 (c=1); ~450-550+ tok/s proyectados en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liberty Mini (Kasui AI) | 26,4B totales / 3,4B activos (MoE) | 131K | image-text-to-text, visión nativa | Kasui Class A v1.0 | Repositorio Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B / 3,4B activos (MoE) | No disponible | No disponible | Apache 2.0 | Modelo base en Hugging Face |
| Meta Muse Glimmer 1.5 (fuente de Hikari) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa sólo es posible contra el modelo base (Inkling-2-Mini) en la tabla de benchmarks anterior: Liberty Mini supera al base en composite estricto (+21,84 pp) y añade visión nativa inexistente en el modelo base según la model card.

## Limitaciones y advertencias
- **Concurrencia alta:** rendimiento pobre a partir de c ≥ 32 por saturación del ancho de memoria en el MoE looped; el diseño apunta a c=1..4.
- **Tareas `terminal_bench_4_1` sin resolver:** 0% dentro de los límites de 40 turnos y 64K tokens de salida; advertencia relevante para despliegues de agentes con tareas multi-contenedor.
- **Margen de VRAM:** en GPU de 24 GB solo ~3-4 GB para KV cache, lo que reduce el contexto real utilizable.
- **Física avanzada:** 10% en `frontier_physics`, insuficiente para producción en ese dominio.
- **Licencia Class A v1.0:** uso comercial gratis solo por debajo de 1M ARR y 100 empleados; la destilación está permitida con tope y se excluyen laboratorios de frontera competidores; prohibido revender/hostear en agregadores de API sin licencia.
- **Benchmarks con muestra pequeña:** `n=10` por pilar genera sendas ±12-16 pp, y el valor `AA` es provisional sin evaluación completa `n=626`.
- **Idiomas no declarados:** la model card no lista idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- **Riesgo de alucinación:** no informado explícitamente en la model card, pero esperable en un modelo de 3,4B activos con razonamiento en modo reducido; no hay auditoría pública de sesgos.
- **Repositorio en estado inicial:** 0 descargas y 0 likes en Hugging Face; no hay comunidad que haya validado los resultados reportados.
- **Prohibición de hosteo en agregadores:** si el plan de despliegue implica servir el modelo a terceros como API, es necesario licenciarlo con Kasui AI.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kasui-ai/Liberty-Mini
- Licencia: https://huggingface.co/kasui-ai/Liberty-Mini/blob/main/LICENSE
- Informe técnico (referenciado en model card): `LIBERTY_MINI_TECHNICAL_REPORT.md` en el repositorio
- Modelo base (referenciado): `thinkingmachines/Inkling-2-Mini` en Hugging Face
- Contacto del autor: dev@kasui.ai · @kasuilabs (según model card)
