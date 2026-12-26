# hsilvosa/feishengmt

## Resumen

feishengmt (v2.6) es un modelo de traducción automática especializado en capítulos de novelas web chinas de los géneros wuxia y xianxia, desarrollado por el autor independiente hsilvosa (usuario hsilvosa en Hugging Face). Se trata de un fine-tune del modelo tencent/Hy-MT2-1.8B, una arquitectura densa tipo transformer de 1,79 millares de millones de parámetros y 32 capas, con licencia Apache 2.0. El modelo traduce principalmente hacia inglés y cubre 12 idiomas de destino (español, francés, portugués, indonesio, japonés, coreano, alemán, ruso, tailandés, árabe y vietnamita), además de los idiomas de origen chino e inglés.

El problema que resuelve es muy concreto: la traducción de literatura web china de gran volumen y con terminología específica del género (términos de cultivo, honoríficos, unidades temporales culturales y nombres propios que deben mantenerse coherentes entre párrafos y capítulos). Para ello incorpora dos mecanismos a nivel de capítulo: contexto de párrafo anterior (`prev_context`) para mantener la consistencia de nombres y pronombres entre ventanas de decodificación, y un glosario v3 con 210 términos de género localizados en los 12 idiomas, además de reglas culturales de unidades de tiempo y anulaciones por novela.

Es relevante ahora por su enfoque en despliegue en hardware de consumo: la familia incluye builds GGUF cuantizados (970 MB a 1,13 GB) para llama.cpp, builds ONNX `q4f16` para ejecución en navegador con WebGPU/transformers.js (932,83 MB, ~94 tok/s en Chrome sobre RTX 3060) y un modelo hermano más pequeño de 1,2B con 24 capas. El paquete `pipeline/` incluido gestiona el troceo en ventanas de hasta 400 caracteres chinos y la validación de cada ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`), 32 capas, bf16 |
| Parametros totales | 1.791.080.448 (≈1,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; las ventanas del pipeline trabajan con hasta 400 caracteres chinos de origen y 360 caracteres de contexto previo. El build ONNX indica RoPE de 8k |
| Tipos de cuantizacion | bf16 (checkpoint principal); GGUF IQ4_XS, Q4_K_S, Q4_K_M con imatrix de 12 idiomas; ONNX q4f16 (WebGPU) |
| Idiomas soportados | chino (origen), inglés (origen y destino), español, francés, portugués, indonesio, japonés, coreano, alemán, ruso, tailandés, árabe, vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp), ONNX q4f16 |
| Modelo base | tencent/Hy-MT2-1.8B |
| Tarea (pipeline) | translation |
| Tamano del repo | 25,4 GB |

## Arquitectura y entrenamiento

feishengmt v2.6 es un fine-tune del checkpoint tencent/Hy-MT2-1.8B sobre la arquitectura `hunyuan_v1_dense`: un transformer denso de 32 capas y 1,79 millares de millones de parámetros en bf16. El autor indica que los pesos son modificados y que el modelo no está respaldado por Tencent. La model card etiqueta el proceso de entrenamiento con `dpo` (Direct Preference Optimization) y `model-soup` (fusión de checkpoints), aunque no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni la configuración de hiperparámetros.

Los elementos técnicos más destacados son los mecanismos de decodificación y post-procesado que acompañan al modelo en el paquete `pipeline/` incluido: decodificación por ventanas de párrafo de hasta 400 caracteres chinos, paso opcional de los últimos 1 o 2 párrafos traducidos como `prev_context` (limitado a 360 caracteres) cuando se activa `use_context=True`, inyección de entradas coincidentes del Glosario v3 y anulaciones por novela, y una verificación de cada ventana que comprueba recuento de párrafos, paridad de comillas, chino residual, repeticiones léxicas y fuga de contexto. En los benchmarks, la evaluación se realizó con decodificación greedy (`do_sample=False`) y un filtro de exclusión de shingles de 20 caracteres chinos para evitar solapamiento entre ejemplos sintéticos de entrenamiento y las suites.

## Capacidades

- Traducción de chino a inglés y a 11 idiomas adicionales (español, francés, portugués, indonesio, japonés, coreano, alemán, ruso, tailandés, árabe y vietnamita).
- Traducción especializada en literatura web de género wuxia y xianxia, con terminología de cultivo, honoríficos y unidades culturales de tiempo.
- Mantenimiento de coherencia de entidades a nivel de capítulo mediante `prev_context` (contexto de párrafos previos traducidos).
- Glosario v3 con 210 términos localizados en los 12 idiomas y anulaciones por novela cargadas desde JSON.
- Decodificación por ventanas con validación automática de salida (recuento de párrafos, comillas, chino residual, repeticiones, fuga de contexto).
- Interfaz de línea de comandos (`python -m webnovel_mt.translate`) con selección de idioma, contexto y preset de glosario.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión ni audio.
- Etiquetas think: la model card no menciona etiquetas de razonamiento.

## Casos de uso

- Traducción de capítulos de novelas web wuxia y xianxia a inglés: el paquete `pipeline/` trocea el capítulo en ventanas de hasta 400 caracteres chinos y usa `prev_context` para mantener nombres y pronombres coherentes, algo crítico en sagas extensas. Es el caso de uso principal declarado.
- Localización de novelas web a 11 idiomas adicionales: usando el código de idioma correspondiente (`es`, `fr`, `pt`, `id`, `ja`, `ko`, `de`, `ru`, `th`, `ar`, `vi`), el mismo pipeline y el glosario v3 generan traducciones con terminología de género ya localizada.
- Traducción en navegador sin servidor: el build ONNX `q4f16` de 932,83 MB se ejecuta con transformers.js y WebGPU (94 tok/s en Chrome sobre RTX 3060), adecuado para aplicaciones web donde no se quiere enviar el texto a un servidor.
- Ejecución en portátil o equipo de escritorio de gama baja: los builds GGUF `IQ4_XS`, `Q4_K_S` y `Q4_K_M` (970 MB a 1,13 GB) con imatrix de 12 idiomas permiten traducir capítulos desde CLI con llama.cpp en hardware de consumo.
- Glosarios por novela en proyectos editoriales: la función `glossary.load_extra_glossary("novel_terms.json")` permite fijar nombres propios y términos específicos de una obra concreta, con 100,0% en la prueba de anulaciones dinámicas de TermEval v2.
- Control de calidad de traducciones en lote: la validación por ventana detecta chino residual (0 caracteres restantes en TermEval v2), repeticiones léxicas, fuga de contexto (0,0% en Suite 7) y desajustes de párrafos o comillas, lo que facilita marcar fragmentos problemáticos en un pipeline editorial.
- Elección entre 1,8B y 1,2B: el hermano `feishengmt-v2-1.2B` (24 capas, 34,2% menos parámetros, GGUF de 643 a 765 MB) sirve para escenarios donde prima la velocidad sobre la calidad puntual, con puntuaciones muy próximas en el harness del autor (COMET propio 77,52 frente a 77,82).

## Benchmarks y rendimiento

Resultados publicados en la model card (v2.6 y v2.5, bf16, decodificación greedy, `do_sample=False`, mismo harness de 8 suites):

| Sistema | Parametros | Holdout / BWB / Own COMET ↑ | Classical QE ↑ | Runaway % (H/B/O) ↓ | Suite 7 `prev_ctx` ECS ↓ / leak ↓ / paras ↑ | Suite 8 Probe v3 (all / role / tier / v3) ↑ |
|---|---:|---|---:|---|---|---|
| feishengmt v2.6 (1.8B) | 1,79B | 78,33 / 81,49 / 77,82 | -34,81 | 0,0 / 0,38 / 0,0 | 1,075 / 0,0% / 95,12% | 74,33% (78,1 / 85,0 / 93,2%) |
| feishengmt v2.6 (1.2B) | 1,18B | 78,13 / 80,94 / 77,52 | -38,78 | 0,0 / 0,38 / 0,0 | 1,104 / 0,0% / 96,34% | 74,87% (78,1 / 80,0 / 94,9%) |
| feishengmt v2.5 (1.8B) | 1,79B | 78,52 / 81,60 / 77,80 | -34,09 | 0,0 / 0,38 / 0,0 | 1,154 / 13,41% / 86,59% | 71,12% (71,9 / 75,0 / 91,5%) |
| feishengmt v2.5 (1.2B) | 1,18B | 77,50 / 81,04 / 77,55 | -37,92 | 0,0 / 0,38 / 0,0 | 1,106 / 14,63% / 86,59% | 68,45% (71,9 / 55,0 / 89,8%) |

Resultados adicionales en TermEval v2 (265 segmentos) para v2.6 (1.8B):

| Criterio | Resultado |
|---|---|
| Terminos de cultivo | 98,6% |
| Honorificos | 96,3% (100,0% en coincidencia amplia) |
| Unidades culturales de tiempo | 83,3% |
| Trampas de falsos positivos | 100,0% limpio (frente a 95,8% en v2.5) |
| Anulaciones dinamicas por novela | 100,0% |
| Caracteres chinos residuales | 0 |

Con `prev_context` y glosario por novela en Suite 7, el Entity Consistency Score baja a 1,034 (100,0% de acierto de entidades, 0,0% de fuga de contexto). La model card menciona una evaluación multilingüe (`Multilang Eval v2`, 1.100 ventanas no vistas), pero el texto disponible se corta antes de mostrar cifras.

## Requisitos de hardware

- VRAM para inferencia en bf16: el checkpoint principal ocupa 3,58 GB de pesos; se requiere margen para la caché KV, por lo que se estiman en torno a 5-6 GB de VRAM según la longitud de las ventanas (el pipeline limita a 400 caracteres por ventana).
- GGUF en llama.cpp: entre 970 MB y 1,13 GB de pesos (IQ4_XS, Q4_K_S, Q4_K_M), apto para equipos con 2-4 GB de memoria disponible.
- ONNX q4f16 para WebGPU: 932,83 MB, diseñado para ejecución en navegador; el autor reporta 94 tok/s en Chrome sobre una RTX 3060.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en bf16, y en tarjetas de gama baja o incluso sin GPU dedicada con los cuantizados GGUF.
- GPU recomendadas: no hay una lista oficial; los datos del autor mencionan la RTX 3060 para el build WebGPU. No se han publicado cifras de latencia o throughput en A100, H100 o RTX 4090.
- Opciones de despliegue: Transformers (backend `hf_backend` del pipeline, requiere torch y transformers>=5.6), llama.cpp (GGUF), transformers.js con WebGPU (ONNX). No se menciona soporte de vLLM, Ollama ni TGI.
- Modelo hermano 1,2B: bf16 de 2,36 GB, GGUF de 643 a 765 MB y ONNX de 614,61 MB (42,8% más pequeño que el ONNX de v1.2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt v2.6 | 1,79B | no disponible (RoPE 8k en ONNX; ventanas de 400 caracteres) | Traduccion zh→12 idiomas de novelas web wuxia/xianxia | Apache 2.0 | HF: bf16, GGUF, ONNX; demo WebGPU en feishengmt.com |
| feishengmt v2-1.2B | 1,18B | no disponible | Mismo enfoque, 24 capas, 34,2% menos parametros | Apache 2.0 | HF: bf16, GGUF, ONNX |
| tencent/Hy-MT2-1.8B | 1,8B (segun el nombre y el base model) | no disponible | Traduccion multilingue general (base del fine-tune) | Apache 2.0 | HF |

No se dispone en la informacion proporcionada de una comparacion directa contra otros modelos de traduccion de terceros (por ejemplo, modelos generalistas multilingues); las unicas comparaciones publicadas son internas entre versiones de la propia familia feishengmt (v2.6 frente a v2.5 y 1.8B frente a 1.2B).

## Limitaciones y advertencias

- Dominio restringido: el modelo está afinado para novelas web de wuxia y xianxia; no hay evidencia de su rendimiento en otros dominios (técnico, jurídico, prensa) ni en traducción fuera de esa dirección (chino como origen).
- El inglés es el idioma objetivo prioritario; los 11 idiomas restantes son secundarios y la model card no muestra cifras completas de la evaluación multilingüe en el texto disponible.
- Sesgos: no se documentan análisis de sesgo; al tratarse de un fine-tune sobre datos literarios chinos de género, puede heredar sesgos presentes en el corpus base y de entrenamiento.
- Riesgo de alucinación: el autor implementa comprobaciones de chino residual, repeticiones léxicas y fuga de contexto, lo que indica que estos fallos se observan y se mitigan en post-procesado; en usos fuera del pipeline esas comprobaciones no se aplican automáticamente.
- El checkpoint no está respaldado por Tencent; la relación con el modelo base es de fine-tune, con pesos modificados.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia, pero conviene verificar el plano de los datos de entrenamiento del modelo base, que la ficha no detalla.
- Requiere `torch` y `transformers>=5.6` para el backend de Hugging Face; sin el paquete `pipeline/` se pierde el troceo en ventanas, la inyección de glosario y la validación de salida, y hay que construir el formato de prompt a mano.
- El texto de la model card disponible está truncado en la sección de evaluación multilingüe; algunos datos pueden faltar respecto al documento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Build GGUF: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Build ONNX: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo hermano 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- GGUF 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- ONNX 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Notas de desarrollo del autor: https://hsilvosa.com/projects/feishengmt/
- Demo WebGPU: https://feishengmt.com/
