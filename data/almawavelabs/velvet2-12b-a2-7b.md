# AlmawaveLabs/Velvet2-12B-A2.7B

## Resumen

Velvet2-12B-A2.7B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por AlmawaveLabs, con 12.631.677.148 parámetros totales en los pesos y 2.700 millones de parámetros activos por token (según indica el sufijo A2.7B del nombre). Está diseñado para generación de texto con ajuste por instrucciones, razonamiento, function calling y conversación multilingüe, y se publica bajo licencia Apache 2.0 en Hugging Face con acceso restringido (gated).

El modelo destaca por su cobertura lingüística: 25 idiomas europeos, incluyendo español, italiano, inglés, portugués, francés, alemán, neerlandés, polaco, danés, griego, búlgaro, sueco, checo, croata, estonio, irlandés, letón, lituano, maltés, rumano, eslovaco, esloveno, húngaro, finés y catalán. El repositorio ocupa 25,3 GB en formato safetensors y requiere código personalizado (`custom_code`), lo que implica que la arquitectura `velvet_moe` no está integrada de serie en `transformers` y necesita `trust_remote_code=True`.

Su relevancia actual radica en la combinación de una arquitectura MoE eficiente (2.7B activos sobre 12.6B totales), un contexto y capacidades orientadas a agentes y function calling, y un enfoque explícito en lenguas europeas de recursos medios y bajos, un nicho donde la mayoría de modelos abiertos tienen cobertura desigual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo `velvet_moe` con código personalizado |
| Parametros totales | 12.631.677.148 |
| Parametros activos | 2.700 millones (según nomenclatura A2.7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | 25: it, en, pt, es, fr, de, pl, nl, da, el, bg, sv, cs, hr, et, ga, lv, lt, mt, ro, sk, sl, hu, fi, ca |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 25,3 GB) |

## Arquitectura y entrenamiento

Velvet2-12B-A2.7B emplea una arquitectura Mixture-of-Experts identificada en los metadatos como `velvet_moe`, implementada mediante código personalizado (`custom_code`) que debe cargarse con `trust_remote_code=True`. Con 12.631.677.148 parámetros totales y aproximadamente 2.700 millones activos por token, el modelo sigue el patrón habitual de MoE disperso: solo una fracción de los expertos se activa en cada paso de inferencia, lo que reduce el coste computacional respecto a un modelo denso del mismo tamaño total.

Los metadatos indican ajuste por instrucciones (`instruction-tuned`) y una orientación explícita a razonamiento, function calling y conversación. El dataset asociado en las etiquetas es `AlmawaveLabs/TriQA`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del corpus, la existencia de fases de RLHF/DPO, el número de expertos, el mecanismo de enrutamiento ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se especifica la longitud de contexto soportada.

## Capacidades

- Generación de texto en 25 idiomas europeos, con especial atención a lenguas de recursos medios y bajos (ga, mt, et, lv, lt, hr, sl, sk, etc.).
- Razonamiento y ajuste por instrucciones, según las etiquetas del repositorio (`reasoning`, `instruction-tuned`).
- Function calling y tool calling, etiquetado explícitamente en la model card.
- Conversación multi-turno (`conversational`).
- Capacidades multilingües amplias, incluyendo catalán además de las principales lenguas europeas.
- No se indica soporte de visión, audio, modo de pensamiento explícito ni otras capacidades multimodales en la información disponible.

## Casos de uso

- Atención al cliente multilingüe en Europa: el modelo cubre 25 idiomas, lo que permite desplegar un único endpoint para consultas en español, italiano, polaco o griego sin modelos separados por idioma, manteniendo conversaciones multi-turno con function calling para consultar pedidos o tickets.
- Agentes con acceso a herramientas: su soporte de function calling lo hace adecuado para agentes que consultan APIs (calendario, CRM, bases de datos) y encadenan varias llamadas en un flujo multi-paso.
- Procesamiento de documentación administrativa europea: resumen y extracción de información en lenguas como búlgaro, croata, eslovaco o húngaro, donde los modelos abiertos habituales tienen cobertura limitada.
- Asistentes de código y automatización de tareas técnicas: generación de fragmentos de código y scripting en inglés o en el idioma del usuario, integrable en pipelines internos mediante function calling.
- Traducción y localización asistida entre pares de lenguas europeas de recursos medios (por ejemplo, finés-croata o letón-griego), aprovechando la cobertura lingüística del modelo.
- Clasificación y enrutamiento de consultas en centros de soporte: uso del modelo como capa de comprensión para categorizar y derivar solicitudes entrantes en distintos idiomas antes de pasarlas a sistemas especializados.
- Generación de contenido conversacional para productos dirigidos al mercado europeo, con un único modelo que cubre múltiples locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, con 12.631.677.148 parámetros totales, en FP16/BF16 los pesos ocupan aproximadamente 25,3 GB, por lo que se necesitarían del orden de 28-32 GB de VRAM incluyendo caché KV y overhead; en cuantización de 8 bits, alrededor de 13-14 GB; en 4 bits, alrededor de 7-8 GB. Estas cifras son estimaciones basadas en el tamaño de los pesos, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño de pesos, encajaría en A100 40/80 GB, H100, L40S o A6000 en precisión completa; en consumer GPU, una RTX 4090 (24 GB) sería insuficiente en FP16 y requeriría cuantización.
- Cabe en consumer GPU: previsiblemente sí con cuantización de 8 o 4 bits en GPUs de 16-24 GB, aunque no hay confirmación oficial ni cuantizaciones publicadas.
- Opciones de despliegue: al usar código personalizado (`velvet_moe`), la carga requiere `transformers` con `trust_remote_code=True`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velvet2-12B-A2.7B | 12,63B | 2,7B | no disponible | Apache 2.0 | Hugging Face (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la ficha para establecer una comparativa cuantitativa con modelos de la misma categoría (MoE de ~12B totales / ~2-3B activos). Como referencia cualitativa, los MoE abiertos de tamaño similar suelen publicarse con cuantizaciones GGUF y soporte en llama.cpp, algo que no se confirma para este modelo.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de despliegues.
- Código personalizado: la arquitectura `velvet_moe` requiere `trust_remote_code=True`, lo que implica ejecutar código no auditado por `transformers` y puede limitar la compatibilidad con motores de inferencia optimizados.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar experimentalmente el límite real.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K u otras pruebas, por lo que la evaluación debe hacerse de forma interna antes de producción.
- Riesgo de alucinación: como todo modelo generativo ajustado por instrucciones, puede producir contenido plausible pero incorrecto, especialmente en lenguas de recursos bajos donde los datos de entrenamiento son presumiblemente escasos.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones adicionales del acceso gated en Hugging Face.
- Cobertura lingüística desigual: aunque se listan 25 idiomas, el rendimiento por idioma no está documentado y probablemente varíe de forma significativa entre lenguas mayoritarias y minoritarias.
- Sin cuantizaciones oficiales: no se confirman versiones GGUF, AWQ o GPTQ, lo que puede dificultar el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/AlmawaveLabs/Velvet2-12B-A2.7B
- Dataset asociado (etiqueta): AlmawaveLabs/TriQA (referenciado en los metadatos del repositorio)
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
