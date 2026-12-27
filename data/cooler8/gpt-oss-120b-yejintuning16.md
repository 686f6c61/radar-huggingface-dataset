# cooler8/gpt-oss-120b-yejintuning16

## Resumen

`cooler8/gpt-oss-120b-yejintuning16` es un ajuste fino en coreano de `openai/gpt-oss-120b`, un modelo de mezcla de expertos (MoE) de 116,8 B de parametros totales y 5,1 B activos, con 36 capas, 128 expertos por capa y pesos nativos MXFP4. Lo publica el usuario cooler8 y esta orientado a razonamiento e instrucciones en coreano, manteniendo el ingles como idioma secundario. El modelo se distribuye bajo Apache-2.0 y ocupa 65,3 GB de repositorio.

Su relevancia radica en el metodo de ajuste: combina una fase de destilacion (Stage-1, `M7`, con 29.819 trazas verificadas en coreano de profesores Apache-2.0/MIT) con tres pilares de RLVR verificable (Stage-2) con routers MoE congelados (`router_scale = 0.00`). El nuevo pilar `G85` introduce SAPO (Soft Adaptive Policy Optimization), un requisito de confianza asimetrico sigmoide por token, sobre 8.671 grupos verificables. El autor reporta una mejora de +0,0289 en su suite interna `kai7_strict` frente al modelo base.

La ficha se basa exclusivamente en la informacion de la model card y los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer: 36 capas, 128 expertos, pesos nativos MXFP4 |
| Parametros totales | 116,8 B (segun model card del autor) |
| Parametros activos | 5,1 B (segun model card del autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 nativo (15 shards nativos, ~60,77 GiB); etiqueta 8-bit |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 65,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b`, una arquitectura MoE de 36 capas con 128 expertos y pesos nativos MXFP4. El ajuste se realiza en dos etapas con los routers MoE estrictamente congelados (`router_scale = 0.00`):

- **Stage-1**: adaptador `M7` (`r=32`, `alpha=64`, routers congelados `R3`) entrenado sobre 29.819 trazas verificadas de razonamiento e instrucciones en coreano, destiladas exclusivamente de profesores permisivos Apache-2.0 / MIT, con un 15,7 % de trazabilidad verificable `IFEval-Ko` y contenidos de linguistica coreana, STEM y conocimiento general.
- **Stage-2 (tres pilares ortogonales de RLVR verificable)**: `G78-R` (CISPO-GSPO con enmascarado de tokens de bifurcacion de alta entropia del top-25 %, peso 0,25, mas de 8.200 grupos), `G79` (CISPO amortiguado tipo POPO con `neg_weight=0.35`, peso 0,35, mas de 6.000 grupos) y `G85`-SAPO (gate de confianza sigmoide asimetrico por token `f(r) = sigmoid(tau*(r-1))*(4/tau)` con `tau_pos=1.2`, `tau_neg=2.2`, peso 0,20, sobre 8.671 grupos verificables). El pilar `G85` se combina con un bloqueo de retencion KL de referencia cuadratico en 6 cubos (`KoBALT`, `IFEval`, `CLIcK`, `KMMLU-Pro`, `Ko-MuSR`, `Com2/STEM`, 300 anclas cada uno).

La combinacion final es un soup ortogonal (`V13` + `G78-R` + `G79` + `G85-SAPO`) repackado en MXFP4 en una sola pasada desde `openai/gpt-oss-120b` para evitar deriva por doble cuantizacion. El autor reporta 0/1.170.030 coincidencias de contaminacion 13-grama en 14 benchmarks coreanos e ingleses, 0 fugas de caracteres chinos en las trazas coreanas y `reasoning_effort = "medium"` fijado en la plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con modo de razonamiento de esfuerzo configurable (fijado a `medium`).
- Seguimiento de instrucciones verificable en coreano (`IFEval-Ko`), con cumplimiento de formato reportado de 0,9843 en KoBALT-700.
- Razonamiento matematico de multiples pasos (`Ko-MuSR`), conocimiento tecnico y cientifico (`KMMLU-Pro`, `Hard-STEM-500`) y logica de sentido comun (`Com2-Ko`).
- Capacidad linguistica coreana en sintaxis, semantica, morfologia, pragmatismo y fonetica, segun el desglose de KoBALT-700.
- Formato de salida Harmony (canal final) y etiquetas de razonamiento tipo think.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y planificacion multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistentes en coreano con seguimiento estricto de instrucciones**: la mejora de `SNU Ko-IFEval` strict a 0,8977 y el cumplimiento de formato de 0,9843 lo hacen adecuado para tareas donde el formato exacto de la respuesta es critico.
- **Generacion de razonamiento estructurado en formato Harmony**: la tasa `final_rate` de 0,9843 a 1,0000 segun el benchmark indica una salida fiable en el canal final, util para pipelines que parsean la respuesta.
- **Analisis linguistico y didactica del coreano**: el desglose por categorias (sintaxis, semantica, morfologia, fonetica) permite usar el modelo como apoyo en correccion y explicacion gramatical, aunque las capacidades en morfologia (0,2619) y fonetica (0,2258) son limitadas.
- **Resolucion de problemas matematicos y restricciones (`Ko-MuSR`)**: con 0,7333 en Ko-MuSR y 0,8120 en asignacion de equipos, sirve para tareas de planificacion con restricciones en contexto educativo o de ocio.
- **Apoyo STEM en coreano**: 0,7920 en `Hard-STEM-500` sugiere utilidad en preguntas tecnicas ycientificas de cierta dificultad en espacio de trabajo con presupuesto de calculo moderado (5,1 B activos).
- **Tareas con doble idioma coreano-ingles**: combinaciones de preguntas en coreano con respuestas o fuentes en ingles.
- **Evaluacion comparativa de modelos coreanos**: el desglose detallado de benchmarks internos permite usarlo como linea base en experimentos de RLVR sobre MoE.

## Benchmarks y rendimiento

Los resultados provienen de la suite interna del autor (`eval8`, 8.209 items, `effort="medium"`, `max_tokens=8192`, `temperature=0.0`). No son resultados publicos independientes.

| Benchmark | `openai/gpt-oss-120b` | `yejintuning15` | `yejintuning16` | Delta vs base |
|---|---:|---:|---:|---:|
| K-AI 7-Axis Strict (`kai7_strict`) | 0,5857 | 0,6142 | 0,6146 | +0,0289 |
| K-AI 7-Axis Mean4 (`kai7_mean4`) | 0,5899 | 0,6168 | 0,6173 | +0,0274 |
| K-AI 5-Axis (`kai5`) | 0,5605 | 0,5774 | 0,5795 | +0,0190 |
| KMMLU-Pro (2.822) | 0,6042 | 0,6212 | 0,6194 | +0,0152 |
| CLIcK (1.995) | 0,7323 | 0,7529 | 0,7469 | +0,0146 |
| Ko-MuSR (750) | 0,6920 | 0,7227 | 0,7333 | +0,0413 |
| Com2-Ko (500) | 0,7140 | 0,7300 | 0,7380 | +0,0240 |
| KoBALT-700 strict (700) | 0,4557 | 0,5114 | 0,5071 | +0,0514 |
| SNU Ko-IFEval prompt strict (342) | 0,8596 | 0,9064 | 0,8977 | +0,0381 |
| HLE(Ko) proxy | 0,0420 | 0,0550 | 0,0595 | +0,0175 |
| Hard-STEM-500 (500) | 0,7220 | 0,7740 | 0,7920 | +0,0700 |
| Multi-Marker-600 (600) | 0,6967 | 0,7067 | 0,6833 | -0,0134 |

Desglose de KoBALT-700 (355/700, compliance 0,9843): L1 0,8571, L2 0,6182, L3 0,2114; sintaxis 0,5667, semantica 0,6000, pragmatica 0,3827 (+0,0864 vs v15), morfologia 0,2619, fonetica 0,2258. Ko-MuSR por subtarea: asesinatos 0,6600, colocacion de objetos 0,7280, asignacion de equipos 0,8120.

## Requisitos de hardware

- **VRAM estimada**: no disponible. La model card indica que el modelo base usa ~60,77 GiB en 15 shards MXFP4 y el repo pesa 65,3 GB; la VRAM exacta de inferencia no se especifica.
- **GPU recomendadas**: no disponible en la informacion proporcionada. Por el tamano de pesos (~61-65 GB), no cabe en GPU de consumo de 24 GB.
- **Opciones de despliegue**: no disponible. El formato safetensors MXFP4 requeriria kernels compatibles; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. Se conoce un promedio de 1.969,3 tokens en KoBALT (con 11 truncamientos de 700) y hasta un 0,58 % de truncamiento en IFEval-Ko, pero no la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cooler8/gpt-oss-120b-yejintuning16` | 116,8 B totales / 5,1 B activos | No disponible | `kai7_strict` 0,6146 | Apache-2.0 | Hugging Face |
| `openai/gpt-oss-120b` | 116,8 B / 5,1 B | No disponible | `kai7_strict` 0,5857 | Apache-2.0 | Hugging Face |
| `yejintuning15` | 116,8 B / 5,1 B | No disponible | `kai7_strict` 0,6142 | Apache-2.0 | Hugging Face |
| `yejintuning14` | 116,8 B / 5,1 B | No disponible | `kai7_strict` 0,6102 | Apache-2.0 | No disponible |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, ajustes coreanos de misma escala) en la informacion proporcionada.

## Limitaciones y advertencias

- **Resultados autoinformados**: todas las metricas provienen de la suite interna del autor (`eval8`), sin evaluacion independiente. Las diferencias con `yejintuning15` son pequenas (0,0004 en `kai7_strict`) y caen dentro de una variabilidad no cuantificada.
- **Regresiones en algunos benchmarks**: `KMMLU-Pro` (-0,0018), `CLIcK` (-0,0060), `KoBALT-700` (-0,0043), `SNU Ko-IFEval` (-0,0087) y `Multi-Marker-600` (-0,0234, tambien por debajo del modelo base) empeoran respecto a versiones previas o al base.
- **Debilidad en percepcion y gramatica fina del coreano**: morfologia 0,2619, fonetica/fonologia 0,2258 y nivel L3 de dificultad 0,2114 en KoBALT-700.
- **Idiomas**: solo coreano e ingles declarados. El rendimiento en otros idiomas (incluido espanol) no es evaluado y podria degradarse.
- **Contexto y modo de razonamiento**: la longitud de contexto no se especifica; `reasoning_effort` esta fijado a `medium` en la plantilla, lo que limita el control del presupuesto de razonamiento.
- **Riesgo de alucinacion**: no cuantificado. El `HLE(Ko)` proxy de 0,0595 indica una capacidad limitada en preguntas de alta dificultad.
- **Licencia**: Apache-2.0 permite uso comercial, pero los datos de destilacion provienen de profesores con licencias permisivas y la decontaminacion solo se verifico en 13-gramas sobre 14 benchmarks; no garantiza ausencia de sesgos.
- **Reproducibilidad**: la infraestructura de RLVR, datos y scripts no estan publicados en la informacion disponible; las semillas y configuraciones exactas tampoco.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning16
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Paper, blog, repositorio o demo del ajuste: no disponibles en la informacion proporcionada.
