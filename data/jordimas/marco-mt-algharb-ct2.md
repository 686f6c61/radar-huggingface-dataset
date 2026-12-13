# jordimas/Marco-MT-Algharb-ct2

## Resumen

Marco-MT-Algharb-ct2 es la conversión a CTranslate2 del modelo de traducción automática ATH-MaaS/Marco-MT-Algharb, desarrollado originalmente por ATH-MaaS y convertido por el usuario jordimas. Se trata de un modelo especializado en traducción multilingüe construido sobre una base de la familia Qwen3, según indican las etiquetas del repositorio. Su propósito es ofrecer traducción entre inglés y un conjunto de doce idiomas (entre ellos chino, japonés, coreano, árabe, ruso, ucraniano, checo, alemán, estonio, serbio y bhojpuri) con un formato de prompt conversacional.

La relevancia de esta variante concreta reside en su empaquetado para CTranslate2, un runtime de inferencia optimizado para CPU y GPU que permite desplegar el modelo con mayor eficiencia que un pipeline estándar de transformers. La conversión se ha mantenido en bfloat16, es decir, la precisión original sin cuantización, aunque el autor documenta la posibilidad de usar int8 o int8_float16 para reducir el consumo de memoria a costa de cierta pérdida de precisión.

El repositorio ocupa 29,5 GB, lo que da una idea del tamaño de los pesos en bfloat16. Requiere CTranslate2 en versión 4.9.2 o superior y se distribuye bajo licencia Apache 2.0. No se han publicado detalles sobre el número exacto de parámetros ni la longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3, según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (precisión original), int8, int8_float16 |
| Idiomas soportados | en, zh, ja, ko, ar, et, sr, ru, uk, cs, bho, de |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (ct2); modelo base en formato transformers |
| Tamano del repositorio | 29,5 GB |
| Version minima de runtime | CTranslate2 >= 4.9.2 |
| Modelo base | ATH-MaaS/Marco-MT-Algharb |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base ATH-MaaS/Marco-MT-Algharb está construido sobre una arquitectura de la familia Qwen3, tal como reflejan las etiquetas del repositorio. Se trata, por tanto, de un transformer decoder-only adaptado a tareas de traducción mediante un formato de prompt conversacional con roles de usuario y un prefijo del tipo "Human: Please translate the following text into [idioma]". No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a CTranslate2 se realizó con la herramienta ct2-transformers-converter usando cuantización bfloat16, manteniendo la precisión original. El autor documenta que la conversión se hizo con CTranslate2 4.9.2 (commit 270f605) y transformers 5.25.1. CTranslate2 aplica optimizaciones de inferencia como la fusión de operaciones y la gestión eficiente de memoria, orientadas a reducir latencia y consumo en despliegues de producción.

## Capacidades

- Traducción automática multilingüe entre inglés y doce idiomas: chino, japonés, coreano, árabe, estonio, serbio, ruso, ucraniano, checo, bhojpuri y alemán.
- Traducción bidireccional presumiblemente (el ejemplo de la model card muestra inglés a ucraniano), aunque la model card remite al modelo original para consultar las direcciones exactas soportadas.
- Formato de prompt conversacional mediante plantilla de chat, lo que facilita la integración con tokenizers de transformers.
- Inferencia optimizada para CPU y GPU mediante CTranslate2, con soporte de cuantización int8 e int8_float16.
- Generación por lotes (generate_batch) para procesar múltiples segmentos en paralelo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre inglés y los idiomas soportados, aprovechando el runtime CTranslate2 para procesar grandes volúmenes por lotes en servidores sin GPU dedicada.
- Localización de productos de software: integración en pipelines de CI/CD para traducir cadenas de interfaz y archivos de recursos de forma automatizada, con cuantización int8 para reducir costes de infraestructura.
- Atención al cliente multilingüe: traducción en tiempo real de mensajes de soporte entre inglés y ruso, árabe o chino, usando el modo de generación por lotes para gestionar varias conversaciones simultáneas.
- Subtitulado y traducción de contenido audiovisual: procesamiento por segmentos de subtítulos con latencia baja gracias a las optimizaciones de CTranslate2 en CPU.
- Traducción de documentación legal o administrativa entre inglés y ucraniano, checo o serbio, con la posibilidad de verificar la calidad mediante métricas BLEU y chrF documentadas por el autor.
- Investigación en traducción automática: uso como línea base o componente en experimentos académicos, dado que la licencia Apache 2.0 permite modificar y redistribuir el modelo.
- Procesamiento de corpus multilingües a gran escala: despliegue en clústeres de CPU con cuantización int8 para traducir millones de segmentos con un coste energético contenido.

## Benchmarks y rendimiento

El autor documenta una única métrica de evaluación en la model card: traducción de inglés a ucraniano sobre FLORES-200 devtest (primeras 400 frases, decodificación greedy), con BLEU 29,86 y chrF 58,89.

| Benchmark | Idioma | Metrica | Resultado |
|---|---|---|---|
| FLORES-200 devtest (400 frases, greedy) | en → uk | BLEU | 29,86 |
| FLORES-200 devtest (400 frases, greedy) | en → uk | chrF | 58,89 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 29,5 GB en bfloat16, por lo que la inferencia en esta precisión requiere aproximadamente 30 GB de memoria (GPU o RAM). Con cuantización int8 el consumo se reduce aproximadamente a la mitad, en torno a 15 GB, y con int8_float16 a un valor intermedio.
- GPU recomendadas: para bfloat16, una A100 de 40 GB o 80 GB, o una H100; para int8, una RTX 4090 de 24 GB o una A6000 de 48 GB podrían ser suficientes.
- GPU de consumo: es posible ejecutar la variante int8 en GPUs consumer con 16-24 GB de VRAM, como la RTX 4080 o la RTX 4090, aunque no se documentan pruebas concretas.
- Despliegue en CPU: CTranslate2 está optimizado para CPU, por lo que el modelo puede ejecutarse sin GPU usando cuantización int8, a costa de mayor latencia.
- Opciones de despliegue: CTranslate2 (runtime nativo), con soporte de device="auto" y compute_type="auto"; no se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Marco-MT-Algharb-ct2 | no disponible | no disponible | 12 | Apache 2.0 | CTranslate2 |
| ATH-MaaS/Marco-MT-Algharb | no disponible | no disponible | 12 | Apache 2.0 | transformers |
| NLLB-200 (Meta) | hasta 54,5B (variante 600M, 1,3B, 3,3B, 54,5B) | 512 tokens | 200 | CC-BY-NC 4.0 | transformers, CTranslate2 |
| M2M-100 (Meta) | 418M y 1,2B | 1024 tokens | 100 | MIT | transformers |

La comparativa con NLLB-200 y M2M-100 se ofrece como referencia de categoría, pero no se dispone de datos de rendimiento comparables entre Marco-MT-Algharb y estos modelos en la información proporcionada. La principal ventaja de Marco-MT-Algharb-ct2 frente a NLLB-200 es su licencia Apache 2.0, que permite uso comercial sin restricciones, frente a la licencia CC-BY-NC de NLLB-200.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo; al estar basado en Qwen3, podría heredar sesgos presentes en los datos de entrenamiento de esa familia.
- Riesgo de alucinación en traducciones: como todo modelo generativo, puede producir contenido no presente en el texto original, especialmente en segmentos ambiguos o con idiomas de bajos recursos como el bhojpuri.
- Cobertura limitada a doce idiomas; no se documentan direcciones de traducción exactas más allá del ejemplo inglés-ucraniano.
- El rendimiento en idiomas de bajos recursos (estonio, serbio, bhojpuri) no está evaluado en la información disponible.
- La cuantización int8 e int8_float16 reduce la precisión respecto a bfloat16, según advierte el propio autor.
- Requiere CTranslate2 >= 4.9.2; versiones anteriores no son compatibles.
- El repositorio es una conversión de terceros (jordimas), no el modelo oficial de ATH-MaaS, por lo que la responsabilidad sobre posibles diferencias de comportamiento recae en el conversor.
- El tamaño de 29,5 GB en bfloat16 limita el despliegue en entornos con poca memoria si no se aplica cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jordimas/Marco-MT-Algharb-ct2
- Modelo base: https://huggingface.co/ATH-MaaS/Marco-MT-Algharb
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
- Repositorio alternativo citado en la model card: https://huggingface.co/CTranslate2HQ/Marco-MT-Algharb-ct2
