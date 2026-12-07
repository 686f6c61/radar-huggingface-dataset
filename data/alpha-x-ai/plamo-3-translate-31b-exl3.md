# alpha-x-ai/plamo-3-translate-31b-EXL3

## Resumen

PLaMo-3-Translate-31B-EXL3 es una cuantizacion comunitaria no oficial del modelo de traduccion pfnet/plamo-3-translate-31b, desarrollado por Preferred Networks (PFN). El modelo base es un transformer de 31B parametros especializado en traduccion multilingue, y esta version lo empaqueta en formato EXL3 (ExLlamaV3) con precision mixta guiada por sensibilidad, ofreciendo desde 3.0 hasta 8.0 bpw en incrementos de 0.5 bpw. La relevancia de esta ficha radica en que permite ejecutar un modelo de traduccion de 31B en GPUs de consumo con perdida de fidelidad controlada respecto a BF16.

La cuantizacion emplea una busqueda exacta del problema de mochila multiple (MCKP) sobre sensibilidades Fisher KL para asignar anchos de bit por tensor en las 256 modulos lineales del modelo, manteniendo embeddings y RMSNorm en BF16. El resultado son variantes que superan en fidelidad a las cuantizaciones oficiales FP8, W4A16 y NVFP4 a tamanos iguales o menores. Es relevante ahora porque permite desplegar traduccion de alta calidad en 54 idiomas en hardware de gama alta de consumo, con opciones desde 11.9 GiB hasta 30.1 GiB.

El modelo cubre 54 idiomas, entre ellos espanol, catalan, euskera y gallego, con soporte de glosarios, registro formal e informal y desambiguacion por contexto. Esta ficha documenta exclusivamente la version cuantizada EXL3; los datos del modelo base se infieren de la model card del derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base PLaMo-3-Translate-31B); cuantizacion EXL3 con precision mixta por tensor |
| Parametros totales | 31B (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5 bpw (MCKP mixto) y 8.0 bpw (uniforme); embeddings y RMSNorm en BF16 |
| Idiomas soportados | 54 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 31B parametros disenado por Preferred Networks para traduccion automatica multilingue. La version EXL3 no reentrena el modelo: cuantiza los pesos originales con ExLlamaV3 v1.7.0 usando codebook `mul1`, LDLQ por capas con propagacion de error y `allow_tf32=False`. El calibrador emplea 131.072 tokens (64 x 2.048) de datos de traduccion en formato PFML3 derivados de `google/wmt24pp`, disjuntos del conjunto de test.

La innovacion principal es la asignacion de anchos de bit por tensor: para cada tasa de bits entre 3.0 y 7.5 bpw se resuelve un problema de mochila multiple exacto (MCKP) sobre sensibilidades Fisher KL con mascara de tokens de salida y alpha=4, optimizando los 256 modulos lineales (64 capas x qkv_proj, o_proj, gate_up_proj, down_proj). Los embeddings atados (embed_tokens/lm_head) y todos los parametros RMSNorm permanecen en BF16 sin cuantizar (`head_bits = 16`). No se documenta en la informacion disponible el proceso de entrenamiento original (numero de tokens, RLHF/DPO) del modelo base.

## Capacidades

- Traduccion multilingue en 54 idiomas, incluyendo pares con espanol, catalan, euskera y gallego.
- Soporte de glosarios terminos controlados (8/8 casos superados en todas las variantes evaluadas).
- Control de registro: estilo formal y informal (plain/polite register).
- Desambiguacion por contexto (4/4 casos superados).
- Historial de traduccion para coherencia en documentos largos (4/4 casos superados).
- Formato de prompt PFML3 para tareas de traduccion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de documentacion tecnica: con 5.0 bpw o superior el modelo mantiene fidelidad sub-1% en NLL y soporta glosarios, lo que permite fijar terminologia consistente en manuales y guias de API.
- Localizacion de productos en 54 idiomas: la ventana de idiomas cubre mercados de Europa del Este, Asia Oriental y Sudeste Asiatico, con control de registro formal para textos comerciales.
- Traduccion de articulos periodisticos y contenido editorial: el soporte de historial de traduccion (4/4 casos) mantiene coherencia terminologica en documentos de varios parrafos.
- Atencion al cliente multilingue: el modelo traduce mensajes entrantes y respuestas manteniendo el registro (formal/informal) segun el canal, aunque no se documenta soporte de tool calling.
- Subtitulado y transcripcion: la variante 4.5 bpw (17.4 GiB) cabe en GPUs de 24 GB y permite procesar flujos de texto con latencia adecuada para post-edicion.
- Investigacion en traduccion automatica: las variantes 6.0 bpw o superiores son practicamente sin perdida (ΔNLL <= +0.20%), utiles como referencia cuantizada en experimentos de evaluacion.
- Despliegue en estaciones de trabajo con una sola GPU de 16 GB: la variante 3.0 bpw (11.9 GiB) permite ejecutar el modelo con margen para cache KV, a costa de mayor degradacion (ΔNLL +23.04%).

## Benchmarks y rendimiento

Datos de la model card del derivado (evaluacion En→Ja y Ja→En):

| Variante | Tamano | En→Ja chrF++ | Ja→En chrF++ (BLEU) | ΔNLL vs BF16 | Top-1% |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 59.15 GiB | 33.12 | 52.93 (26.35) | 0.00% | 100.00% |
| FP8 (oficial) | 30.09 GiB | 33.58 | 52.71 (26.07) | +7.31% | 98.50% |
| W4A16 (oficial) | 16.01 GiB | 33.14 | 52.84 (26.11) | +19.54% | 97.03% |
| NVFP4 (oficial) | 17.38 GiB | 33.06 | 52.71 (26.07) | +49.51% | 94.70% |
| 8.0 bpw | 30.10 GiB | 33.11 | 52.90 (26.32) | -0.01% | 99.82% |
| 7.5 bpw | 28.29 GiB | 33.09 | 52.83 (26.23) | +0.05% | 99.82% |
| 7.0 bpw | 26.47 GiB | 33.12 | 52.84 (26.24) | +0.06% | 99.80% |
| 6.5 bpw | 24.65 GiB | 33.05 | 52.93 (26.37) | -0.12% | 99.76% |
| 6.0 bpw | 22.84 GiB | 33.26 | 52.94 (26.23) | +0.20% | 99.69% |
| 5.5 bpw | 21.02 GiB | 33.20 | 52.91 (26.31) | +1.01% | 99.50% |
| 5.0 bpw | 19.21 GiB | 33.23 | 52.85 (26.19) | +0.71% | 99.43% |
| 4.5 bpw | 17.39 GiB | 33.10 | 52.70 (25.88) | +2.24% | 99.08% |
| 4.0 bpw | 15.57 GiB | 33.30 | 52.72 (26.03) | +5.32% | 98.76% |
| 3.5 bpw | 13.76 GiB | 32.93 | 52.77 (26.22) | +11.69% | 97.91% |
| 3.0 bpw | 11.94 GiB | 33.17 | 52.57 (25.74) | +23.04% | 96.60% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 11.9 GiB (3.0 bpw) hasta 30.1 GiB (8.0 bpw); anadir espacio para cache KV segun longitud de contexto.
- GPU de 24 GB (RTX 4090, A10G, L4 con margen): variantes recomendadas 4.5 bpw (17.4 GiB) o 5.0 bpw (19.2 GiB).
- GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB): variante 3.0 bpw (11.9 GiB) con margen ajustado.
- GPU de 48-80 GB (A6000, A100, H100): variantes 6.0-8.0 bpw para fidelidad practicamente sin perdida.
- Despliegue: exclusivamente mediante ExLlamaV3 (libreria `exllamav3`); no compatible con llama.cpp, Ollama, vLLM ni TGI segun el formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: cada cuantizacion reside en su propia rama (revision); descargar solo la rama necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLaMo-3-Translate-31B-EXL3 (4.5 bpw) | 31B | no disponible | 17.39 GiB | PLaMo Community License | Hugging Face (comunidad) |
| PLaMo-3-Translate-31B FP8 oficial | 31B | no disponible | 30.09 GiB | PLaMo Community License | Hugging Face (PFN) |
| PLaMo-3-Translate-31B W4A16 oficial | 31B | no disponible | 16.01 GiB | PLaMo Community License | Hugging Face (PFN) |
| PLaMo-3-Translate-31B NVFP4 oficial | 31B | no disponible | 17.38 GiB | PLaMo Community License | Hugging Face (PFN) |

Frente a las cuantizaciones oficiales, la variante 4.5 bpw iguala el tamano de NVFP4 con ΔNLL 22 veces menor (+2.24% frente a +49.51%) y 8.7 veces menor que W4A16 (+19.54%). No se dispone de comparacion con modelos de traduccion de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no esta afiliado, respaldado ni soportado por Preferred Networks.
- La licencia PLaMo Community License puede imponer restricciones al uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- Degradacion medible a bajas tasas de bits: 3.0 bpw presenta ΔNLL +23.04% y Top-1 96.60%, lo que puede afectar a traducciones de dominios especializados.
- Todas las variantes EXL3 fallan un caso limite de estilo llano (`form_plain_2`) en la evaluacion de caracteristicas (23/24), aunque superan el 100% en glosario, contexto e historial.
- Riesgo de alucinacion y sesgos no documentados en la informacion disponible; se recomienda evaluacion en el dominio objetivo.
- Compatibilidad limitada al ecosistema ExLlamaV3; no se puede desplegar con otros runners sin conversion adicional.
- La model card del derivado no documenta el proceso de entrenamiento, datos de preentrenamiento ni limitaciones del modelo base.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/alpha-x-ai/plamo-3-translate-31b-EXL3
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-31b
- Licencia PLaMo Community (EN): https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japones: README_ja.md (en el repositorio)
- Dataset de calibracion: https://huggingface.co/datasets/google/wmt24pp
