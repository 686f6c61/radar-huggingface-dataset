# kontitu/rhetorical-moves-modernbert-large

## Resumen

`kontitu/rhetorical-moves-modernbert-large` (nombre interno: ModernBertForRhetoricalMoves-v1) es un clasificador de oraciones para analisis del discurso cientifico construido sobre el backbone `answerdotai/ModernBERT-large`. Desarrollado por el usuario kontitu, etiqueta cada oracion en el contexto de su seccion con un rol retorico primario (9 clases mutuamente excluyentes, con `other` en el indice 8) mas un indicador calibrado de prediccion selectiva (`accepted`), y anade 8 marcas discursivas binarias independientes: `hedged`, `cites_source`, `quantified`, `evaluative`, `comparative_or_contrastive`, `causal_or_explanatory`, `signposting_or_metadiscourse` y `states_own_conclusion`.

La arquitectura emplea una cabeza de 9 salidas con `HybridSpanPool` (`[mean_pool; attn_pool; sep_pool]`) sobre ModernBERT-large (401 millones de parametros), con entrada de tipo encoder y ventana de contexto propia de ModernBERT. El modelo resulta relevante porque demuestra un flujo de trabajo de anotacion cientifica completamente reproducible con datos 100 % de licencia abierta y sin anotacion humana experta: las etiquetas se generaron por consenso de dos LLM locales y se valido con benchmarks humanos externos (MuLMS-AZ, CSAbstruct, Pei & Jurgens 2021).

La salida es estrictamente descriptiva y no directiva: describe funcion retorica y estructura del discurso, sin juzgar la prosa ni emitir directrices de edicion. La licencia es mixta (`gemma-terms-and-apache-2.0`) porque uno de los modelos que genero las etiquetas pertenece a la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT-large con cabeza de clasificacion de 9 salidas y pooling hibrido `HybridSpanPool` (`[mean_pool; attn_pool; sep_pool]`) |
| Parametros totales | 401.097.746 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de ModernBERT-large; el autor menciona "section-context") |
| Tipos de cuantizacion | No disponible (existen artefactos ONNX y safetensors en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mixta: `gemma-terms-and-apache-2.0` (Apache-2.0 para codigo y backbone; Gemma Terms of Use por las etiquetas) |
| Formato de pesos | safetensors y ONNX |
| Pipeline | text-classification |
| Modelo base | answerdotai/ModernBERT-large |
| Tamano del repositorio | 3,2 GB |
| Requiere codigo personalizado | Si (`custom_code` / `auto_map`) |

## Arquitectura y entrenamiento

ModernBertForRhetoricalMoves-v1 parte de `answerdotai/ModernBERT-large` (encoder con atencion alterna local/global y RoPE) y anade una cabeza multitarea de 9 salidas. El pooling combina media, atencion y el token separador (`sep_pool`) sobre el tramo de contexto de la seccion, de modo que cada oracion se clasifica con informacion agregada de su seccion. La cabeza principal produce un rol primario entre 9 clases y un flag `accepted` de prediccion selectiva calibrada con temperatura; la segunda cabeza produce 8 marcas binarias con su propio umbral y temperatura por marca.

En cuanto a datos, no hay anotacion humana de referencia (`expert_count = 0`): todas las etiquetas de entrenamiento y evaluacion se generaron por consenso de dos LLM locales. El entrenamiento uso 80 documentos publicos de licencia abierta (arXiv con CC BY 4.0 / CC BY-SA 4.0 y Project Gutenberg en dominio publico) y la evaluacion se hizo sobre 40 documentos completamente disjuntos (3.360 oraciones). Se detalla calibracion por temperatura (`T_role = 0.8872`) y umbrales selectivos: `tau = 0.8871` para `strict_5pct` y `tau = 0.6903` para `balanced_10pct`. Las marcas `epistemic_certainty` y `states_a_limitation` no se entrenaron en la version 1. No se especifica el numero de tokens de entrenamiento ni si hubo etapas de ajuste adicionales mas alla del fine-tuning supervisado sobre etiquetas de consenso.

## Capacidades

- Clasificacion de rol retorico primario por oracion en 9 clases excluyentes (`other` en indice 8).
- Prediccion selectiva calibrada: flag `accepted` con umbral configurable para controlar error frente a cobertura.
- Deteccion de 8 marcas discursivas binarias independientes: `hedged`, `cites_source`, `quantified`, `evaluative`, `comparative_or_contrastive`, `causal_or_explanatory`, `signposting_or_metadiscourse`, `states_own_conclusion`.
- Contexto de seccion: el pooling incorpora informacion del bloque/seccion completa, no solo la oracion.
- Salida no directiva: no juzga la prosa ni sugiere ediciones; solo describe funcion retorica.
- Clasificacion en ingles unicamente.
- Exportacion ONNX para inferencia ligera.
- No dispone de generacion de texto, razonamiento libre, tool calling, capacidades de agente, vision ni audio: es un encoder de clasificacion.

## Casos de uso

- Analisis de articulos cientificos arXiv: procesar el PDF convertido a texto, segmentar en secciones y oraciones y etiquetar cada oracion con rol y marcas, obteniendo un mapa estructural del argumento del paper util para revision sistematica.
- Asistentes de lectura academica con superposicion visual: replicar el demo del autor, donde los roles y marcas se muestran en los margenes de un PDF para que el lector identifique de un vistazo donde se cita una fuente, donde hay cuantificacion o donde se presenta la conclusion propia.
- Anotacion asistida para corpus de discurso cientifico: usar el flag `accepted` como filtro por confianza para preetiquetar los documentos de baja confianza que requieran revision humana, reduciendo coste frente a anotacion desde cero.
- Control de calidad editorial en revistas y repositorios: detectar secciones con ausencia sistematica de `cites_source` o `quantified` en afirmaciones que deberian respaldarse, como senal de alarma documental, no como directriz automatica.
- Enriquecimiento de buscadores academicos: usar las 8 marcas binarias como facetas filtrables (por ejemplo, filtrar oraciones cuantificadas o con cita de fuente) para construir indices semiestructurados de literatura.
- Analisis de literatura historica o libros de dominio publico: el modelo se evaluo tambien en Project Gutenberg (kappa de rol 0,7027 en este dominio), por lo que es util para caracterizar patrones discursivos en corpus no cientificos con advertencias sobre el menor rendimiento.
- Investigacion en linguistica de corpus: medir distribuciones de marcas discursivas entre anos, areas o secciones de revista (introduccion, metodologia, resultados) mediante inferencia por lotes en ONNX.

## Benchmarks y rendimiento

Evaluacion en split OOD publico disjunto de 40 documentos (intervalos de confianza por bootstrap de 2.000 remuestreos agrupados por documento):

| Metrica | Valor | IC 95 % |
|---|---|---|
| Role Cohen's kappa | 0,7946 | [0,7680; 0,8205] |
| Role Macro-F1 | 0,8087 | [0,7826; 0,8340] |
| ECE | 0,0183 | [0,0136; 0,0377] |
| NLL | 0,5152 | no disponible |
| Brier | 0,2563 | no disponible |
| Error selectivo `strict_5pct` | 0,0408 | [0,0273; 0,0560] |
| Cobertura `strict_5pct` | 0,5690 | [0,5344; 0,6004] |
| Error selectivo `balanced_10pct` | 0,0893 | [0,0716; 0,1078] |
| Cobertura `balanced_10pct` | 0,7753 | [0,7486; 0,8025] |

Desglose por dominio:

| Dominio | Docs | Kappa rol | Macro-F1 rol | Error `strict_5pct` | Cobertura `strict_5pct` |
|---|---|---|---|---|---|
| arXiv | 30 | 0,8151 | 0,8034 | 0,0360 | 0,6092 |
| Project Gutenberg | 10 | 0,7027 | 0,7336 | 0,0645 | 0,4280 |

Marcas binarias (8 marcas entrenadas en v1):

| Marca | Kappa | F1 | Temperatura | Umbral |
|---|---|---|---|---|
| `hedged` | 0,7954 | 0,8067 | 0,7827 | 0,4500 |
| `cites_source` | 0,9078 | 0,9193 | 0,7089 | 0,4250 |
| `quantified` | 0,8050 | 0,8214 | 0,8596 | 0,4000 |
| `evaluative` | 0,6996 | 0,7370 | 0,9074 | 0,5500 |
| `comparative_or_contrastive` | 0,7585 | 0,7789 | 0,7417 | 0,4250 |
| `causal_or_explanatory` | 0,7270 | 0,7777 | 0,9644 | 0,5000 |
| `signposting_or_metadiscourse` | 0,8362 | 0,8597 | 0,8133 | 0,4250 |
| `states_own_conclusion` | 0,8310 | 0,8818 | 0,9547 | 0,4750 |

Evaluacion zero-shot sobre benchmarks humanos externos redistribuibles:

| Benchmark (licencia) | Tarea / objetivo | N (docs / oraciones) | Metricas clave |
|---|---|---|---|
| MuLMS-AZ (CC BY-SA 4.0) | 5 roles mapeados (colapsado / estricto) | 50 / 7.582 | Acc 0,6684; kappa 0,5578 (estricto Acc 0,5711, kappa 0,4609); seleccion `strict_5pct` Acc 0,7569 con 59,5 % cobertura |
| CSAbstruct test (Apache-2.0) | 5 roles mapeados | 226 / 1.349 | Acc 0,6479; Macro-F1 0,6206; kappa 0,5107 (estricto Acc 0,5360, Macro-F1 0,5892); seleccion `strict_5pct` Acc 0,7074 con 55,2 % cobertura |
| Pei & Jurgens 2021 (MIT) | `quantified` (`Number != NotPresent`) | no disponible / 1.760 | AUROC 0,9633; AUPRC 0,9222; F1 0,8413; kappa 0,7926 |
| Pei & Jurgens 2021 (MIT) | `hedged` (`certainty <= 4.0`) | no disponible | datos truncados en la informacion disponible |

## Requisitos de hardware

- Parametros: 401 millones, lo que implica 1,6 GB en fp32 y aproximadamente 0,8 GB en fp16/bf16 solo para pesos.
- VRAM estimada para inferencia: 1,5-2,5 GB en fp16 con lotes pequenos y ventana moderada; 0,6-1,2 GB si se ejecuta en ONNX en int8 (la cuantizacion disponible no esta documentada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para bf16; A100/H100 solo aportan throughput, no son necesarias por capacidad. Una RTX 4090 procesa lotes grandes con holgura.
- Consumer GPU: cabe con holgura en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y GPU de portatil con 6 GB o mas. En CPU es viable por lotes: 401 M de parametros es un tamano de encoder clasico.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repo tiene `custom_code`), `optimum` para ejecucion ONNX y servidores de inferencia compatibles con ONNX Runtime; no hay confirmacion de soporte en vLLM, llama.cpp ni Ollama, que no estan pensados para encoders de clasificacion con cabeza personalizada.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser encoder no autorregresivo, la latencia por oracion es de milisegundos en GPU y de decenas a cientos de milisegundos en CPU, pero son estimaciones sin cifras publicadas por el autor.

## Comparativa con modelos similares

No se han publicado comparativas directas frente a otros clasificadores de roles retorico en la informacion disponible. Referencias cercanas por tarea o backbone:

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| kontitu/rhetorical-moves-modernbert-large | Clasificador de roles y marcas discursivas | 401 M | no disponible | Kappa rol 0,7946 en su split OOD | gemma-terms-and-apache-2.0 |
| answerdotai/ModernBERT-large | Encoder base | ~395 M (no disponible en la informacion) | no disponible | no disponible (backbone sin cabeza) | Apache-2.0 |
| Clasificadores de roles tipo CSAbstruct / MuLMS-AZ | Tarea equivalente en benchmarks humanos | no disponible | no disponible | usados como benchmark de evaluacion, no como modelo | Apache-2.0 / CC BY-SA 4.0 (datasets) |

## Limitaciones y advertencias

- No existe verdad humana de referencia (`expert_count = 0`): todas las etiquetas proceden de consenso entre dos LLM locales, por lo que las metricas miden acuerdo con esa referencia, no con anotacion experta.
- En benchmarks humanos externos el rendimiento cae notablemente (kappa 0,5578 en MuLMS-AZ; 0,5107 en CSAbstruct), lo que limita su uso sin revision humana en escenarios de alta exigencia.
- Dominio: entrenado con 80 documentos y evaluado con 40; el dominio Project Gutenberg rinde peor (kappa 0,7027, cobertura 0,4280) que arXiv, por lo que la extrapolacion a generos no cientificos es fragil.
- Idioma: solo ingles (`en`); no hay garantia para otros idiomas.
- Licencia restringida parcialmente: aunque el codigo y el backbone son Apache-2.0, la redistribucion esta sujeta tambien a los Gemma Terms of Use y su politica de usos prohibidos porque `gemma-26b` contribuyo a las etiquetas. Conviene revisar `NOTICE` antes de uso comercial.
- Requiere `trust_remote_code` (`custom_code`): ejecutar codigo remoto del repositorio supone riesgo de seguridad en entornos de produccion.
- Salida estrictamente descriptiva: no es apta para sistemas que requieran juicios de calidad o directrices de edicion.
- Las marcas `epistemic_certainty` y `states_a_limitation` no estan entrenadas en v1.
- Riesgo de alucinacion no aplica como en modelos generativos, pero si de falsos positivos y negativos sistematicos en las 8 marcas binarias, especialmente en `evaluative` (kappa 0,6996) y `causal_or_explanatory` (kappa 0,7270).
- Adopcion muy baja (54 descargas, 1 like en el momento de la ficha), sin ecosistema comunitario ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kontitu/rhetorical-moves-modernbert-large
- Demo interactiva: https://demos.tuomovendelin.fi/embed-write/
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Aviso de licencia: https://huggingface.co/kontitu/rhetorical-moves-modernbert-large/blob/main/NOTICE
- Terminos de Gemma: https://huggingface.co/kontitu/rhetorical-moves-modernbert-large/blob/main/GEMMA_TERMS_OF_USE.md
- Benchmarks referenciados: MuLMS-AZ (CC BY-SA 4.0), CSAbstruct test (Apache-2.0), Pei & Jurgens 2021 (MIT); enlaces directos no disponibles en la informacion proporcionada.
