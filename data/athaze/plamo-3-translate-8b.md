# athaze/plamo-3-translate-8b

## Resumen

PLaMo 3 Translate 8B es un modelo de lenguaje especializado en traducción desarrollado por Preferred Networks (PFN), construido sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón. El modelo ha sido entrenado adicionalmente con decenas de miles de millones de tokens de datos centrados en traducción para ofrecer una calidad de traducción de primer nivel.

Con 8.531.750.912 parámetros (aproximadamente 8,5 mil millones) en precisión BF16, el modelo cubre traducción entre 53 idiomas, incluyendo japonés, inglés, español, chino, coreano, árabe y una amplia lista de lenguas europeas, asiáticas y de menor recursos. Una de sus características distintivas es la capacidad de incorporar contexto circundante y glosarios en el proceso de traducción, así como de seleccionar entre estilo llano y estilo cortés para la salida en japonés.

Es relevante ahora porque amplía el ecosistema PLaMo 3 Translate, disponible en cuatro tamaños (0.8B, 2B, 8B y 31B) y en múltiples formatos de cuantización (FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit), lo que facilita su despliegue en entornos que van desde hardware de consumo hasta servidores de alto rendimiento. La disponibilidad de pesos para este tamaño de 8B en la cuenta athaze/plamo-3-translate-8b replica la distribución oficial de PFN bajo la licencia comunitaria PLaMo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, modelo específico de PLaMo 3 (custom_code) especializado en traducción |
| Parametros totales | 8.531.750.912 (aproximadamente 8,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento (entrada + salida combinadas) |
| Tipos de cuantizacion | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License (licencia comunitaria) |
| Formato de pesos | Safetensors (repositorio principal); GGUF y MLX-4bit en repositorios separados |

## Arquitectura y entrenamiento

PLaMo 3 Translate 8B se construye sobre PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT. Sobre esa base se realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos específicamente orientados a traducción. La arquitectura es un transformer de 8,5 mil millones de parámetros con configuración de precisión BF16 (el tamaño del repositorio es de 17,1 GB, coherente con pesos en BF16 de aproximadamente 8,53B de parámetros). El contexto máximo de entrenamiento es de 32.768 tokens combinando entrada y salida, lo que permite traducir pasajes extensos de una sola vez siempre que la suma de entrada y salida permanezca por debajo de ese límite.

Una innovación destacable es la capacidad de incorporar contexto circundante y glosarios durante la traducción, lo que mejora la coherencia terminológica en textos especializados. Además, para la salida en japonés el modelo permite elegir entre estilo llano y estilo cortés. El modelo está dedicado exclusivamente a traducción: no ha sido ajustado con instrucciones para diálogo conversacional ni para tareas de seguimiento de instrucciones, de modo que cualquier instrucción incluida en la entrada se trata como texto a traducir. No se detalla en la información disponible si se emplearon técnicas de RLHF o DPO, ni el número exacto de tokens de entrenamiento.

## Capacidades

- Traducción multilingüe entre 53 idiomas, incluyendo japonés, inglés, español, chino (simplificado y tradicional), coreano, alemán, francés, árabe, ruso, tailandés, vietnamita e indonesio, entre otros.
- Traducción bidireccional (por ejemplo, japonés-inglés y entre japonés o inglés y otros 14 idiomas evaluados).
- Incorporación de contexto circundante para desambiguación y coherencia del discurso.
- Soporte de glosarios para terminología especializada y consistencia terminológica.
- Selección de estilo de salida en japonés: estilo llano y estilo cortés.
- Traducción de pasajes largos en una sola pasada (hasta 32.768 tokens de entrada y salida combinadas).
- Capacidad de procesar entradas que contienen instrucciones tratándolas como texto a traducir (sin ejecutar dichas instrucciones).
- No está diseñado para diálogo conversacional ni para seguimiento de instrucciones.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Localización de documentación técnica: el modelo puede traducir manuales y guías extensos de forma coherente gracias a su ventana de 32.768 tokens y al soporte de glosarios, que asegura la consistencia de términos técnicos entre secciones.
- Traducción de contratos y textos legales: la inclusión de glosarios permite fijar la equivalencia exacta de terminología jurídica, reduciendo variaciones terminológicas en documentos extensos.
- Internacionalización de productos y software: las cadenas de interfaz y los textos de ayuda pueden traducirse entre los 53 idiomas soportados, con la opción de estilo cortés en japonés para interfaces de usuario dirigidas a clientes.
- Atención al cliente multilingüe basada en traducción de conversaciones: aunque no es un modelo conversacional, puede traducir mensajes de clientes en distintos idiomas hacia la lengua interna del equipo de soporte, aprovechando la capacidad de contexto para mantener coherencia en hilos largos.
- Traducción de artículos periodísticos y contenidos editoriales: la capacidad de traducir pasajes largos de una sola pasada reduce la fragmentación y mejora la coherencia estilística en la salida.
- Procesamiento de documentación científica y académica entre japonés e inglés: el modelo ha sido evaluado específicamente en este par de idiomas y en FLORES+ para varios idiomas, lo que lo hace adecuado para la traducción de resúmenes y artículos.
- Traducción de contenidos de comercio electrónico: descripciones de producto, fichas y reseñas pueden traducirse a múltiples idiomas utilizando glosarios para mantener consistentes los nombres de producto y la terminología de la marca.
- Pretraducción en canalizaciones de localización profesional: como primer paso en el flujo de trabajo de traductores humanos, con el modelo generando borradores de alta calidad que luego se revisan.

## Benchmarks y rendimiento

La información disponible menciona evaluaciones realizadas por PFN con las métricas PFTB, SaaS y WMT24++ COMET-22 para japonés-inglés, y FLORES+ chrF++ en ambas direcciones entre japonés o inglés y 14 idiomas adicionales (árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso). Sin embargo, los valores numéricos concretos de esos benchmarks no aparecen en la información proporcionada, y las figuras comparativas mencionadas (frente a TranslateGemma y HY-MT2) no incluyen cifras en el texto disponible.

No se han publicado valores numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,1 GB de pesos, por lo que se recomienda al menos 20-24 GB de VRAM para inferencia con margen para caché KV.
- VRAM estimada en cuantización FP8: aproximadamente 8,5-9 GB de pesos; viable en GPUs con 12-16 GB.
- VRAM estimada en cuantización W4A16 o W4AFP8: aproximadamente 4,5-5 GB de pesos; viable en GPUs de consumo con 8-12 GB.
- VRAM estimada en NVFP4: aproximadamente 4,5 GB de pesos, optimizado para GPUs Blackwell de NVIDIA.
- GPU recomendadas para BF16: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o RTX 4090 (24 GB, ajustado).
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen limitado; en cuantizaciones W4A16, W4AFP8 o NVFP4 cabe en GPUs de 8-12 GB como RTX 4070, RTX 3080 o similares.
- Opciones de despliegue: transformers (librería principal, con custom_code), llama.cpp y Ollama para GGUF, MLX para Apple Silicon (variante MLX-4bit), vLLM y TGI para servidores de producción, aunque estas últimas no se mencionan explícitamente en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos disponibles | Notas |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B | 8,53B | 32.768 tokens (entrada+salida) | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit | Traducción especializada, 53 idiomas, glosario y contexto |
| PLaMo 3 Translate 2B | ~2B (tamaño no confirmado) | 32.768 tokens | PLaMo Community License | Mismos formatos que 8B | Según la model card, supera a los LLMs especializados en traducción comparados en todas las métricas |
| PLaMo 3 Translate 31B | ~31B (tamaño no confirmado) | 32.768 tokens | PLaMo Community License | Mismos formatos que 8B | Versión mayor del mismo modelo |
| TranslateGemma | no disponible en la información | no disponible | no disponible | no disponible | Mencionado como comparador en las figuras de PFN |
| HY-MT2 | no disponible en la información | no disponible | no disponible | no disponible | Mencionado como comparador en las figuras de PFN |

La model card indica que PLaMo 3 Translate supera a los LLMs especializados en traducción comparados (TranslateGemma y HY-MT2) en todas las métricas evaluadas, incluso en el tamaño 2B, aunque no se detallan los valores numéricos.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción y no ha sido ajustado con instrucciones para diálogo conversacional ni para otras tareas de seguimiento de instrucciones; cualquier instrucción en la entrada se trata como texto a traducir.
- Riesgo de alucinación: como modelo generativo de lenguaje, puede producir contenido no fiel al texto fuente, especialmente en idiomas con menos recursos o en pasajes ambiguos.
- Limitación de longitud: el límite de 32.768 tokens aplica a la suma de entrada y salida, por lo que los textos largos deben dividirse para que la combinación de ambos permanezca dentro de ese límite.
- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; como modelo multilingüe entrenado con datos web, es previsible que herede sesgos de sus datos de entrenamiento.
- Restricciones de licencia: la PLaMo Community License permite uso personal, académico y no comercial sin registro previo; el uso comercial está sujeto a condiciones específicas descritas en la licencia enlazada.
- El repositorio athaze/plamo-3-translate-8b es una réplica no oficial bajo una cuenta de usuario; para uso en producción conviene verificar la integridad frente al repositorio oficial pfnet/plamo-3-translate-8b.
- Las variantes cuantizadas pueden presentar pérdidas de precisión frente a BF16; la model card incluye tablas comparativas de precisión por formato que deben consultarse para elegir la cuantización adecuada.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento, por lo que no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/athaze/plamo-3-translate-8b
- Repositorio oficial PFN 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante BF16 oficial 8B: https://huggingface.co/pfnet/plamo-3-translate-8b (incluida en la lista de tamaños)
- Variante FP8 8B: https://huggingface.co/pfnet/plamo-3-translate-8b-FP8
- Variante W4A16 8B: https://huggingface.co/pfnet/plamo-3-translate-8b-W4A16
- Variante W4AFP8 8B: https://huggingface.co/pfnet/plamo-3-translate-8b-W4AFP8
- Variante NVFP4 8B: https://huggingface.co/pfnet/plamo-3-translate-8b-NVFP4
- Variante GGUF 8B: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF
- Variante MLX-4bit 8B: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia comunitaria PLaMo: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés mencionado: README_ja.md (en el repositorio)
