# cooler8/gpt-oss-120b-yejintuning15

## Resumen

`cooler8/gpt-oss-120b-yejintuning15` es un ajuste fino (fine-tune) orientado a razonamiento e instrucciones en coreano del modelo abierto `openai/gpt-oss-120b` de OpenAI, distribuido bajo licencia Apache 2.0. El autor, el usuario de Hugging Face `cooler8`, publica el modelo el 25 de diciembre de 2026 con pesos en formato safetensors cuantizados en MXFP4 (8 bits), un repositorio de 65,3 GB y soporte declarado para coreano e ingles.

El problema que aborda es la mejora del seguimiento de instrucciones y del razonamiento verificable en coreano respecto al modelo base, sin sacrificar el rendimiento en ingles ni el formato de conversacion nativo de la arquitectura `gpt-oss`. Para ello combina una fase de destilacion supervisada sobre trazas de razonamiento coreanas con aprendizaje por refuerzo con recompensas verificables (RLVR) en dos variantes (CISPO-GSPO y CISPO amortiguado), mas un "soup" ortogonal de adaptadores y un repacking de expertos en una sola pasada.

La relevancia actual reside en que demuestra que es posible reforzar de forma medible el comportamiento en un idioma de recursos medios (coreano) mediante RLVR sobre un MoE abierto de gran tamano, manteniendo los routers congelados y sin doble cuantizacion. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la ficha, pensado para equipos que necesiten razonamiento en coreano con decodificacion en formato Harmony y despliegue en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 36 capas y 128 expertos; routers congelados durante el ajuste |
| Parametros totales | 116,8 mil millones (116,8B) segun la model card; tamano de pesos no verificado por Hugging Face |
| Parametros activos | 5,1 mil millones (5,1B) |
| Longitud de contexto | No disponible explicitamente; el ejemplo de uso de vLLM configura `max_model_len=16384` |
| Tipos de cuantizacion | MXFP4 (8 bits) nativa, 15 shards nativos; el repositorio contiene pesos cuantizados |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MXFP4, ~60,77 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b`, un transformer Mixture-of-Experts de 36 capas y 128 expertos con 116,8B de parametros totales y 5,1B activos, cuantizado de forma nativa en MXFP4. Sobre esa base se construye una fundacion de fase 1 denominada `M7` (adaptadores de rango 32, alpha 64, con routers estrictamente congelados mediante `R3`), entrenada con 29.819 trazas verificadas de razonamiento e instrucciones en coreano procedentes de multiples profesores, con un 15,7% de balance verificable `IFEval-Ko` y contenido de linguistica coreana, STEM y conocimiento general. Segun la model card, esas trazas se destilo unicamente de profesores con licencias permisivas (Apache 2.0 o MIT).

Sobre `M7` se aplican dos adaptadores nativos de RLVR de fase 2. El primero, `G78-R`, usa CISPO-GSPO a nivel de secuencia con particion de tokens (`fork_top_p=0.25`) y un bloqueo de retencion de KL de referencia RECAP cuadratico en cuatro cubetas, entrenado sobre mas de 8.200 grupos verificables en varios dominios, incluidos 698 grupos duros de `IFEval-Ko` con multiples restricciones; solo `M7 + G78-R` alcanzo un `format_compliance` de 0,9943 en KoBALT. El segundo, `G79`, emplea CISPO con amortiguacion asimetrica del gradiente negativo (`neg_weight=0.35`) y el mismo bloqueo RECAP sobre mas de 6.000 grupos verificables.

Finalmente se realiza un "soup" ortogonal (Gram-Schmidt simetrico) que combina `M7` (peso 1,00), el soup verificado `V13` (CISPO, GSPO, RECAP-POPO, Fork-80/20, OPSD-C y SDPO) y los adaptadores `G78-R` (0,25) y `G79` (0,35), manteniendo `router_scale=0.00` y repackando los 4.608 expertos MXFP4 en una sola pasada desde el `openai/gpt-oss-120b` sin modificar, con el objetivo de evitar el error de doble cuantizacion. Se declara una descontaminacion de 0 coincidencias de n-gramas (13-gramas) sobre 1.170.030 comprobaciones en 14 benchmarks de evaluacion en coreano e ingles, y el valor `reasoning_effort="medium"` queda fijado en `chat_template.jinja` y `tokenizer_config.json`.

## Capacidades

- Generacion de texto conversacional y razonamiento en coreano e ingles con decodificacion en formato Harmony (canal final).
- Razonamiento de multiples pasos con esfuerzo configurable; el valor recomendado y fijado es `reasoning_effort="medium"`.
- Seguimiento estricto de instrucciones multi-restriccion en coreano (`IFEval-Ko`), con una tasa de cumplimiento de formato declarada de 0,9943 en configuraciones parciales y 0,9829 en KoBALT-700.
- Conocimiento y razonamiento en coreano: evaluado en KMMLU-Pro, CLIcK, Ko-MuSR y Com2-Ko.
- Capacidades linguisticas coreanas especificas: sintaxis, semantica, pragmatica, morfologia y fonetica/fonologia (subconjuntos de KoBALT-700).
- Capacidad STEM y de matematicas de nivel alto, evaluada en Hard-STEM-500 y Ko-MuSR.
- Hereda del modelo base la arquitectura MoE de `gpt-oss`, pero la model card no detalla de forma explicita capacidades de tool calling, function calling o uso como agente en este ajuste concreto.
- Modelo de solo texto (pipeline `text-generation`); no se declaran capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada en coreano: el modelo puede gestionar conversaciones multi-turno en coreano con instrucciones de formato estrictas, gracias a su entrenamiento en `IFEval-Ko` y a su cumplimiento de formato Harmony (0,9829 en KoBALT-700), lo que reduce respuestas malformadas en integraciones con API.
- Generacion de documentacion tecnica y soporte en coreano para equipos de desarrollo: al combinar conocimiento STEM (0,7740 en Hard-STEM-500) y razonamiento en ingles, puede redactar explicaciones tecnicas bilingues en un solo modelo.
- Procesamiento de consultas Regulatorias o legales en coreano: su rendimiento en pragmatica y morfologia (0,2963 y 0,2619 en KoBALT-700) permite tareas de extraccion y clasificacion de textos administrativos coreanos, siempre con revision humana.
- Evaluacion y anotacion asistida de datasets coreanos: con `temperature=0.0` y `max_tokens=8192`, el modelo es reproducible y adecuado para generar anotaciones preliminares o trazas de razonamiento para curar conjuntos de entrenamiento de modelos mas pequenos.
- Razonamiento matematico y cientifico en coreano: puede resolver problemas de nivel alto en coreano y comparar resultados con etiquetas, util en entornos educativos y de tutoria automatizada.
- Investigacion en RLVR y destilacion: los metodos documentados (CISPO-GSPO, RECAP, soup ortogonal con routers congelados) sirven como referencia reproducible para experimentos con MoE cuantizados en MXFP4.
- Servicio multi-dominio con contexto largo en despliegues internos: el ejemplo de vLLM configura 16.384 tokens de contexto, suficiente para tareas de resumen de documentos y analisis multi-restriccion.

## Benchmarks y rendimiento

La model card publica una evaluacion interna de 8 ejes (`eval8`, 8.209 elementos, `effort="medium"`, `max_tokens=8192`, `temperature=0.0`) comparando con el modelo base y con la version anterior `yejintuning14`. No hay datos de benchmarks publicos independientes (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | `openai/gpt-oss-120b` | `yejintuning14` | `yejintuning15` | Delta vs base |
|---|---:|---:|---:|---:|
| K-AI 7-Axis Strict (`kai7_strict`) | 0,5857 | 0,6102 | 0,6142 | +0,0285 |
| K-AI 7-Axis Mean4 | 0,5899 | 0,6128 | 0,6168 | +0,0269 |
| K-AI 5-Axis | 0,5605 | 0,5735 | 0,5774 | +0,0169 |
| Defense-3 Sum (KP+CL+CO) | 2,0505 | 2,0744 | 2,1041 | +0,0536 |
| KMMLU-Pro (2.822) | 0,6042 | 0,6095 | 0,6212 | +0,0170 |
| CLIcK (1.995) | 0,7323 | 0,7429 | 0,7529 | +0,0206 |
| Ko-MuSR (750) | 0,6920 | 0,7333 | 0,7227 | +0,0307 |
| Com2-Ko (500) | 0,7140 | 0,7220 | 0,7300 | +0,0160 |
| KoBALT-700 strict (700) | 0,4557 | 0,4786 | 0,5114 | +0,0557 |
| SNU Ko-IFEval prompt strict (342) | 0,8596 | 0,9269 | 0,9064 | +0,0468 |
| SNU Ko-IFEval mean4 | 0,8894 | 0,9450 | 0,9241 | +0,0347 |
| HLE(Ko) proxy | 0,0420 | 0,0585 | 0,0550 | +0,0130 |
| Hard-STEM-500 | 0,7220 | 0,7880 | 0,7740 | +0,0520 |
| Multi-Marker-600 | 0,6967 | 0,6833 | 0,7067 | +0,0100 |

Desglose de KoBALT-700 (358/700 = 0,5114, `format_compliance=0,9829`): por dificultad, L1 0,8516 (182), L2 0,6000 (220), L3 0,2383 (298); por categoria, sintaxis 0,6100 (300), semantica 0,6000 (215), pragmatica 0,2963 (81), morfologia 0,2619 (42), fonetica/fonologia 0,1774 (62). Escalado con `max_tokens` sobre cuatro benchmarks (KP/CL/MU/CO): con 2.048, media 0,6761; con 4.096, 0,6991; con 8.192, 0,7067.

## Requisitos de hardware

- El repositorio ocupa 65,3 GB y los pesos declarados son ~60,77 GiB en MXFP4 (8 bits). La VRAM minima de inferencia se aproxima a ese tamano mas el overhead de cache KV, por lo que no cabe en GPU de consumo con 24 GB (por ejemplo, RTX 4090) sin cuantizacion adicional o descarga a CPU.
- Se requiere al menos una configuraccion de 80 GB (A100 80GB, H100 80GB o equivalente) para cargar los pesos cuantizados, o mas de una GPU en tension paralela; el ejemplo de vLLM usa `gpu_memory_utilization=0.90`, lo que indica un despliegue de un solo nodo grande o multi-GPU.
- El unico backend documentado en la model card es vLLM, con `model="cooler8/gpt-oss-120b-yejintuning15"`, `max_model_len=16384` y `gpu_memory_utilization=0.90`. No se documentan opciones con llama.cpp, Ollama o TGI, lo que limita su uso en entornos de consumo o CPU.
- Al ser un MoE con 5,1B de parametros activos, el coste computacional por token es bajo relativo al tamano total, aunque el cuello de botella principal es la memoria para almacenar los 116,8B en MXFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento K-AI strict | Licencia | Idiomas |
|---|---|---|---|---|---|
| `cooler8/gpt-oss-120b-yejintuning15` | 116,8B totales / 5,1B activos (MoE) | No disponible (ejemplo con 16.384) | 0,6142 (eval8 interno) | Apache 2.0 | ko, en |
| `openai/gpt-oss-120b` | 116,8B totales / 5,1B activos (MoE) | No disponible | 0,5857 (eval8 interno) | Apache 2.0 | en, ko |
| `cooler8/gpt-oss-120b-yejintuning14` | 116,8B totales / 5,1B activos (MoE) | No disponible | 0,6102 (eval8 interno) | Apache 2.0 | ko, en |

No se proporcionan datos de modelos alternativos de otros autores en la informacion disponible; las unicas comparaciones publicadas son frente al modelo base y a la version anterior del mismo autor.

## Limitaciones y advertencias

- Moderado rendimiento en las franjas dificiles de coreano: KoBALT-700 L3 cae a 0,2383 y las categorias de pragmatica (0,2963), morfologia (0,2619) y fonetica/fonologia (0,1774) son significativamente bajas, por lo que no es fiable en tareas que dependan de esos ejes.
- El rendimiento en conocimiento avanzado en coreano es bajo: HLE(Ko) proxy queda en 0,0550, lo que indica capacidad limitada ante preguntas de alta exigencia.
- Retrocesos frente a `yejintuning14` en varios benchmarks (SNU Ko-IFEval strict -0,0205, Ko-MuSR -0,0106, Hard-STEM-500 -0,0140, HLE(Ko) proxy -0,0035), lo que sugiere que la mejora global no es uniforme y puede degradar tareas especificas.
- Todos los resultados son evaluaciones internas del autor (`eval8` y derivados) no publicadas de forma verificable ni replicable; no hay comparacion con benchmarks estandar como MMLU o HumanEval.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado y actualizado el mismo dia, por lo que no existe validacion de la comunidad ni historial de produccion.
- La longitud de contexto no esta declarada explicitamente: el ejemplo de vLLM usa 16.384 tokens, pero la model card no confirma el maximo real del contexto entrenado.
- `reasoning_effort="medium"` esta fijado en la plantilla de chat y en la configuracion del tokenizador; forzar otros valores puede producir un comportamiento no validado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de `openai/gpt-oss-120b` (tambien Apache 2.0); conviene revisar las condiciones de atribucion del modelo base.
- El cuantizado MXFP4 nativo y el repacking en una sola pasada implican que las herramientas de cuantizacion adicional (por ejemplo, GGUF) pueden introducir errores o degradaciones no documentadas.
- El alcance de parametros esta marcado como no verificado por Hugging Face; el tamano de pesos de 65,3 GB es el del repositorio, no una medicion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning15
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
