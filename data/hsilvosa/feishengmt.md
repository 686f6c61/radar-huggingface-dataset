# hsilvosa/feishengmt

## Resumen

feishengmt es un modelo de traducción automática especializado en la traducción de chino a inglés de novelas web de los géneros wuxia y xianxia, desarrollado por el usuario hsilvosa. Se trata de un fine-tuning del modelo tencent/Hy-MT2-1.8B, un transformer denso de 1.790 millones de parámetros con 32 capas, distribuido en formato bf16 bajo licencia Apache-2.0. La versión 2.0 incorpora el pipeline completo de traducción, incluyendo gestión de glosarios y validación de ventanas de texto.

El modelo resuelve un problema muy específico: la traducción de ficción china serializada, un dominio con terminología propia (términos de cultivación, honoríficos, nombres de sectas y objetos) que los traductores generalistas manejan deficientemente. La versión 2.0 mejora sustancialmente sobre la 1.2 en calidad de traducción, reducción de caracteres chinos residuales y adherencia multilingüe, y añade soporte para francés, portugués, español, indonesio, japonés y coreano además del par principal chino-inglés.

El modelo es relevante para equipos que necesitan traducir grandes volúmenes de capítulos de novelas web con consistencia terminológica y bajo coste computacional, ya que sus 1.8B parámetros permiten despliegue en hardware modesto e incluso en navegador mediante las variantes ONNX y GGUF publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense), 32 capas |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el pipeline trabaja con ventanas de hasta 400 caracteres) |
| Tipos de cuantizacion | bf16 (repo principal); GGUF IQ4_XS, Q4_K_S, Q4_K_M; ONNX q4f16 (WebGPU) |
| Idiomas soportados | zh, en, fr, pt, es, id, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp), ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas y 1.79B parámetros, derivado del checkpoint tencent/Hy-MT2-1.8B mediante fine-tuning supervisado y optimización con DPO (Direct Preference Optimization), según las etiquetas del repositorio. El autor indica que se trata de pesos fusionados (merged weights) y que es una versión modificada no respaldada por Tencent. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el dominio declarado son novelas web de wuxia, xianxia y ficción serializada china.

La innovación técnica principal no reside en la arquitectura sino en el pipeline de traducción que acompaña al modelo: empaquetado de párrafos completos en ventanas de hasta 400 caracteres, inyección de un glosario curado (Glossary v2, con 175 términos de cultivación, honoríficos, sectas y objetos, más 66 entradas multilingües) con coincidencia de spans no solapados, reglas para unidades temporales chinas y validación de paridad de párrafos y comillas con división automática de ventanas en caso de discrepancia. El autor también publica una variante podada y destilada de 1.2B (24 capas) que reduce parámetros un 34.2%.

## Capacidades

- Traducción chino-inglés de capítulos de novelas web de wuxia y xianxia con terminología de cultivación consistente.
- Traducción a francés, portugués, español, indonesio, japonés y coreano cuando se solicita en el prompt (100% de adherencia multilingüe según el autor).
- Gestión de terminología mediante glosario integrado (Glossary v2) y anulaciones dinámicas por novela mediante fichero TSV/JSON.
- Preservación de estructura: paridad de párrafos del 98-99% y comillas rizadas equilibradas, incluso con comillas chinas `「」` o caracteres tradicionales.
- Manejo de chino clásico y tradicional antiguo con mejora notable en COMET-QE sin referencia.
- Traducción por ventanas de hasta 400 caracteres, con validación y división automática en caso de desajuste estructural.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de traducción puro.

## Casos de uso

- Traducción de capítulos de novelas web chinas: el pipeline incluido empaqueta párrafos en ventanas de hasta 400 caracteres e inyecta el glosario de cultivación, lo que permite procesar capítulos completos manteniendo consistencia terminológica entre capítulos.
- Plataformas de publicación serializada: integración en pipelines batch que traducen capítulos diarios con anulaciones de glosario específicas por novela (`--glossary novel_terms.tsv`), garantizando que nombres de personajes y sectas se mantengan estables.
- Traducción de ficción clásica o tradicional: el modelo mejora un 5.22 puntos de COMET-QE en textos antiguos respecto a v1.2, lo que lo hace adecuado para obras con registro clásico.
- Localización multilingüe de catálogos: con soporte para fr, pt, es, id, ja y ko, permite generar versiones en seis idiomas adicionales desde el mismo texto fuente, traduciendo párrafo a párrafo.
- Despliegue en navegador o escritorio: las variantes ONNX q4f16 (932.8 MB) y GGUF IQ4_XS (970 MB) permiten ofrecer traducción local en una aplicación web o de escritorio sin servidor GPU.
- Herramientas de lectura para aficionados: la variante podada de 1.2B en GGUF (643-765 MB) permite traducción ultrarrápida en hardware de consumo, adecuada para lectores que quieren traducción bajo demanda.
- Investigación en traducción literaria: el pipeline de validación de paridad y el glosario curado sirven como base reproducible para experimentos de MT en dominios de baja资源 con terminología especializada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (bf16, decodificación greedy, `do_sample=False`, ventana completa como prompt único). COMET con `Unbabel/wmt22-comet-da`, COMET-QE sin referencia con `Unbabel/wmt20-comet-qe-da`.

| Suite | Metrica | feishengmt v2.0 | feishengmt v1.2 | Hy-MT3-7B | Index-Translate-2B |
|---|---|---|---|---|---|
| Unseen Novels (n=120) | COMET | 78.43 | inferior a v2.0 | inferior a v2.0 | inferior a v2.0 |
| External BWB Test (n=263) | COMET | 81.48 | inferior a v2.0 | inferior a v2.0 | inferior a v2.0 |
| In-Domain | COMET | 77.76 | inferior a v2.0 | inferior a v2.0 | inferior a v2.0 |
| OOD chino clásico | COMET-QE | -35.48 | -40.70 | -36.18 | -36.97 |
| Multilingüe (fr/pt/es/id/ja/ko) | QE | 19.85 (100% adherencia) | 18.35 (96.7%) | no disponible | no disponible |

El autor indica que v2.0 supera a feishengmt v1.2, Hy-MT3-1.8B, Qwen3.5-2B, Index-Translate-2B (1.88B) y Hy-MT3-7B (7.5B) en las tres suites inglesas, aunque solo publica los valores numéricos de v2.0 y de los competidores en la suite OOD. Los caracteres CJK residuales en 563 ventanas de evaluación bajan de 71 (v1.2) y 54 (Index-Translate-2B) a 2 en v2.0. La precisión terminológica de cultivación sin glosario es del 67.9% (frente a 62.9% en v1.2), del 99.3% con Glossary v2 y del 100.0% con anulaciones dinámicas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3.6 GB en bf16 para el checkpoint completo; unos 1.0-1.2 GB en GGUF IQ4_XS/Q4_K_M; unos 0.9 GB en ONNX q4f16.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para bf16 (RTX 3050, RTX 4060, T4); para cuantizaciones GGUF basta con GPU integrada o CPU.
- Cabe en GPU de consumo: sí, en todas las RTX y en muchas GTX; la variante ONNX está pensada para WebGPU en navegador.
- Opciones de despliegue: transformers (backend `hf_backend` del pipeline), llama.cpp para GGUF, transformers.js para ONNX/WebGPU, y CLI `python -m webnovel_mt.translate`.
- Latencia y throughput: no disponibles de forma numérica; el autor describe la variante 1.2B GGUF como "ultra-rápida" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COMET (Unseen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt v2.0 | 1.79B | no disponible | 78.43 | Apache-2.0 | HF (bf16, GGUF, ONNX) |
| Hy-MT3-1.8B | 1.8B | no disponible | inferior a v2.0 (sin cifra) | no disponible | HF |
| Index-Translate-2B | 1.88B | no disponible | inferior a v2.0 (sin cifra) | no disponible | HF |
| Hy-MT3-7B | 7.5B | no disponible | inferior a v2.0 (sin cifra) | no disponible | HF |
| Qwen3.5-2B | 2B | no disponible | inferior a v2.0 (sin cifra) | no disponible | HF |

La comparativa se limita a los datos publicados por el autor; no se dispone de cifras independientes de los competidores en las suites Unseen, BWB e In-Domain.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera del dominio de novelas web chinas (wuxia, xianxia, ficción serializada) no está documentado y probablemente sea inferior al de traductores generalistas.
- El pipeline de validación de ventanas está diseñado para convenciones del inglés; para los otros seis idiomas el autor recomienda traducir párrafo a párrafo o ventanas cortas.
- Riesgo de alucinación y de omisión en pasajes con estructuras de comillas complejas o texto muy fragmentado, aunque el autor reporta solo 2 caracteres CJK residuales en 563 ventanas.
- Sesgos de dominio: el glosario está curado para cultivación, honoríficos, sectas y objetos; otros dominios (ciencia ficción, romance contemporáneo) carecen de cobertura terminológica específica.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que es una versión modificada de tencent/Hy-MT2-1.8B no respaldada por Tencent; conviene revisar las condiciones del modelo base.
- El repositorio ocupa 18.2 GB, lo que incluye pesos, pipeline y artefactos auxiliares; la descarga completa no es necesaria si solo se usa una variante cuantizada.
- No soporta tool calling ni razonamiento multi-paso; no debe emplearse como modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Variante GGUF: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Variante ONNX: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Variante podada 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- Variante podada 1.2B GGUF: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- Variante podada 1.2B ONNX: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Blog del autor sobre el desarrollo: https://hsilvosa.com/projects/feishengmt/
- Paper referenciado en tags: arxiv:2605.22064 (no verificado en la información disponible)
