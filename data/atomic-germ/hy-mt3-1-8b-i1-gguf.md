# Atomic-Germ/Hy-MT3-1.8B-i1-GGUF

## Resumen

Hy-MT3-1.8B-i1-GGUF es una version cuantizada en formato GGUF del modelo de traduccion automatica Hy-MT3-1.8B, desarrollado originalmente por Tencent. La cuantizacion la ha realizado el usuario Atomic-Germ (con la infraestructura de mradermacher) y esta pensada para su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo base es un transformer de 1.791.080.448 parametros (aproximadamente 1,8 mil millones) especializado en traduccion automatica multilingue, con soporte para mas de 90 idiomas que incluyen tanto lenguas de altos recursos (ingles, chino, espanol, frances, aleman) como lenguas de bajos recursos (khmere, birmano, maltes, gaelico, etc.). La licencia es Apache 2.0, lo que facilita su uso comercial.

La relevancia de esta ficha radica en que ofrece una version cuantizada con tecnicas de imatrix (importance matrix) que permite ejecutar un modelo de traduccion de calidad en hardware de consumo, con pesos que van desde 0,6 GB (IQ1_S) hasta 1,6 GB (Q6_K), lo que lo hace viable en GPUs de gama media y en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no disponible el detalle exacto de capas y atencion) |
| Parametros totales | 1.791.080.448 (aproximadamente 1,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Mas de 90 idiomas: zh, it, km, en, de, my, fr, vi, fa, pt, ms, gu, es, id, ur, ja, tl, te, tr, hi, mr, ru, he, ar, pl, bn, ko, cs, ta, th, nl, uk, bo, mn, yue, kk, ug, el, cy, si, ro, ca, pa, hu, gl, sd, bg, eu, as, sr, af, or, hr, lb, kn, sk, mt, ml, sl, eo, sa, sq, yi, lo, mk, hy, jv, be, ka, su, lt, az, ceb, lv, uz, war, et, ky, sw, fi, tk, am, sv, tg, so, da, tt, mg, nb, ba, ht, nn, ku, is, ckb, ga, ps, gd, ne |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B es un transformer especializado en traduccion automatica desarrollado por Tencent. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion especificos (como atencion lineal o decodificacion especulativa) ni sobre el dataset de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO).

La version cuantizada emplea cuantizacion con imatrix (importance matrix), una tecnica que calcula la importancia de cada peso durante la calibracion para asignar mas bits a los pesos mas criticos. Esto permite obtener cuantizaciones de baja precision (como IQ2 o IQ3) con una perdida de calidad menor que las cuantizaciones estaticas tradicionales. El repositorio incluye tambien el fichero imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Traduccion automatica multilingue entre mas de 90 idiomas, incluyendo pares con lenguas de bajos recursos.
- Generacion de texto conversacional (etiqueta `conversational` en los metadatos).
- Soporte de pipeline `translation` en transformers.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir manuales, guias y articulos entre los mas de 90 idiomas soportados, con la ventaja de que las cuantizaciones Q4_K_M (1,2 GB) ofrecen un equilibrio razonable entre calidad y recursos, permitiendo ejecutarlo en un portatil con GPU integrada o CPU.
- Localizacion de contenido web y aplicaciones: al ser un modelo de 1,8B con licencia Apache 2.0, se puede integrar en pipelines de localizacion automatizada sin restricciones comerciales, traduciendo cadenas de interfaz y contenido dinamico en tiempo real.
- Atencion al cliente en idiomas minoritarios: el soporte de lenguas como khmere, birmano, maltes, gaelico o neerlandes permite atender consultas de usuarios en idiomas que los modelos generalistas suelen cubrir peor, usando la cuantizacion Q5_K_M (1,4 GB) para mayor fidelidad.
- Traduccion en dispositivos edge: las cuantizaciones IQ3_M (1,0 GB) o Q4_K_S (1,2 GB) caben en dispositivos con 2-4 GB de RAM, lo que permite desplegar traduccion offline en moviles, Raspberry Pi o sistemas embebidos.
- Procesamiento de corpus multilingues para investigacion: el modelo puede usarse para generar traducciones de referencia en estudios de linguistica comparada o para aumentar datasets de entrenamiento en lenguas de bajos recursos, dado su amplio espectro idiomatico.
- Traduccion de conversaciones en tiempo real: con la cuantizacion Q4_0 (1,2 GB) o Q4_K_M (1,2 GB), el modelo puede ejecutarse en llama.cpp con baja latencia, adecuado para subtitulado o chat traducido en aplicaciones de mensajeria.
- Integracion en pipelines de CI/CD para documentacion: al ser compatible con transformers y GGUF, se puede automatizar la traduccion de READMEs y changelogs en repositorios multilingues, verificando la consistencia terminologica entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (IQ1_S) y 1,6 GB (Q6_K) solo para los pesos; hay que anadir el overhead de contexto y el runtime de llama.cpp (tipicamente 0,5-1 GB adicionales).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, como GTX 1650, RTX 3050, RTX 4060, o GPUs integradas modernas (Apple Silicon, Intel Arc). Para maximo rendimiento, una RTX 4090 o A100 no aportan ventaja significativa dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, y tambien en CPU con 2-4 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), llama-cpp-python, y cualquier runtime compatible con GGUF. No se menciona soporte directo en vLLM o TGI para esta version cuantizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-i1-GGUF | 1,8B | No disponible | Mas de 90 | Apache 2.0 | GGUF |
| Hy-MT3-1.8B (base) | 1,8B | No disponible | Mas de 90 | Apache 2.0 | Safetensors (transformers) |
| Hy-MT3-1.8B-GGUF (estatico, mradermacher) | 1,8B | No disponible | Mas de 90 | Apache 2.0 | GGUF |
| NLLB-200 (Meta) | 600M-54B | No disponible | 200 | CC-BY-NC (no comercial) | Safetensors |

La comparativa con NLLB-200 se incluye por ser el referente en traduccion multilingue, pero su licencia no comercial limita su uso en produccion. La version i1-GGUF de Atomic-Germ se diferencia de la version estatica de mradermacher por el uso de imatrix, que mejora la calidad en cuantizaciones bajas.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos especificos; al ser un modelo entrenado por Tencent, puede reflejar sesgos culturales o linguisticos del dataset de entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones incorrectas o inventar contenido, especialmente en lenguas de bajos recursos o con cuantizaciones muy agresivas (IQ1, IQ2).
- Limitaciones de contexto o idioma: no se ha especificado la longitud de contexto; el soporte de mas de 90 idiomas no garantiza calidad uniforme, y las lenguas con menos datos de entrenamiento (gaelico, maltes, khmere) pueden tener peor rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero se debe mantener el aviso de licencia y la atribucion.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 estan marcadas por el autor como "for the desperate" o "very low quality"; para produccion se recomienda Q4_K_M o superior. El modelo esta pensado para traduccion, no para generacion generalista, por lo que no debe usarse como asistente conversacional general.
- El repositorio tiene un tamano de 22,0 GB debido a la inclusion de todas las variantes de cuantizacion; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atomic-Germ/Hy-MT3-1.8B-i1-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Hy-MT3-1.8B-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Hy-MT3-1.8B-i1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
