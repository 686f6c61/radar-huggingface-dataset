# esdx10/Huihui-GLM-5.2-abliterated-GGUF

## Resumen

Huihui-GLM-5.2-abliterated-GGUF es una version "uncensored" (abliterated) del modelo zai-org/GLM-5.2, publicada por el usuario esdx10 en formato GGUF. El proceso de abliteracion elimina o reduce los mecanismos de rechazo del modelo original mediante la modificacion de los pesos, de modo que el modelo deja de negarse a responder ante determinadas peticiones. La ficha del autor indica que la ablacion se realiza directamente sobre los ficheros GGUF de unsloth/GLM-5.2-GGUF, convirtiendo algunos pesos cuantizados en Q5_K y Q6_K a Q8_0 (y en ciertos casos a MXFP4).

El modelo base, GLM-5.2, es un transformer de tipo MoE (mixture of experts) con arquitectura identificada por la etiqueta `glm_moe_dsa`, con aproximadamente 753.864.139.008 parametros totales segun los metadatos del Hub. El repositorio ocupa 468,6 GB, lo que refleja el gran numero de variantes de cuantizacion GGUF incluidas. La licencia declarada es MIT y los idiomas soportados son ingles y chino.

Es relevante ahora porque ofrece una alternativa local y cuantizada de un modelo MoE de gran escala, ejecutable mediante llama.cpp, con la particularidad de haber reducido los filtros de seguridad. Esto lo hace interesante para investigacion sobre alineacion y refusal, pero tambien plantea riesgos importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `glm_moe_dsa`) |
| Parametros totales | 753.864.139.008 (~753,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ1_M, UD-Q2_K_XL, UD-Q2_K_MXFP4, Q5_K, Q6_K, Q8_0, MXFP4 (segun model card) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien etiquetado como transformers) |

## Arquitectura y entrenamiento

El modelo base GLM-5.2 emplea una arquitectura de tipo mixture of experts (MoE) identificada en el Hub como `glm_moe_dsa`, con unos 753,9 mil millones de parametros totales. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion destacable de esta variante es el proceso de abliteracion: se modifican los pesos para eliminar la direccion de rechazo aprendida durante el ajuste, sin reentrenar el modelo. Segun la model card, la ablacion se aplica sobre los GGUF de unsloth/GLM-5.2-GGUF, convirtiendo pesos Q5_K y Q6_K a Q8_0, y algunos a MXFP4 (por ejemplo, UD-Q2_K_XL pasa a UD-Q2_K_MXFP4). Se indica que las primeras 12 capas y todos los modulos de expertos no fueron abliterados, por lo que el tamano final aumenta ligeramente (el UD-IQ1_M es solo 3 GB mayor que el original). El autor describe el metodo como una implementacion "cruda" y proof-of-concept basada en remove-refusals-with-transformers, sin usar TransformerLens.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo heredados del modelo base GLM-5.2 (no se detallan capacidades especificas en la informacion disponible).
- Comportamiento "uncensored": filtros de seguridad reducidos, con menor probabilidad de rechazo ante peticiones sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo permite estudiar como se comporta un LLM cuando se eliminan los mecanismos de rechazo, comparando sus respuestas con las del GLM-5.2 original en entornos controlados de laboratorio.
- Evaluacion de robustez de filtros de seguridad: util para probar sistemas de moderacion de contenido, generando respuestas que un modelo alineado rechazaria y comprobando si los clasificadores las detectan.
- Inferencia local con llama.cpp: al distribuirse en GGUF con multiples cuantizaciones (desde UD-IQ1_M hasta Q8_0), permite ejecutar un MoE de gran escala en hardware con VRAM limitada usando las variantes de menor bit depth.
- Experimentos de cuantizacion extrema: las variantes IQ1_M y Q2_K_MXFP4 sirven para medir la degradacion de calidad de un modelo de ~754 mil millones de parametros al comprimirlo agresivamente.
- Generacion de texto en ingles y chino en entornos de investigacion: el soporte bilingue en/zh cubre tareas de traduccion y generacion en esos dos idiomas.
- Pruebas de red teaming: el modelo puede emplearse en ejercicios autorizados de seguridad ofensiva para generar contenido adversario y evaluar defensas, siempre dentro de marcos legales y eticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. La variante UD-IQ1_M ocupa aproximadamente 3 GB mas que la original del mismo nivel (el tamano exacto por variante no esta disponible en la informacion proporcionada). Con ~754 mil millones de parametros, incluso en IQ1_M se requiere un volumen de memoria muy elevado; no se dispone de cifras exactas por variante.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo, se requiere hardware de clase servidor (multi-GPU) para la mayoria de cuantizaciones.
- Cabe en consumer GPU: no disponible; con ~754 mil millones de parametros, previsiblemente no cabe en una unica GPU de consumo en cuantizaciones de alta calidad, aunque las variantes de muy baja precision podrian requerir aun asi decenas de GB.
- Opciones de despliegue: llama.cpp (el autor indica usar `llama-gguf-split --merge` para fusionar los ficheros divididos), y compatibilidad con endpoints (tag `endpoints_compatible`). Otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-GLM-5.2-abliterated-GGUF | ~753,9 mil millones | no disponible | MIT | GGUF | Variante abliterated de GLM-5.2; en/zh |
| zai-org/GLM-5.2 (base) | ~753,9 mil millones | no disponible | no disponible | no disponible | Modelo original con filtros de seguridad intactos |
| unsloth/GLM-5.2-GGUF | ~753,9 mil millones | no disponible | no disponible | GGUF | Cuantizaciones GGUF del original, sin abliterar |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Filtros de seguridad reducidos: la model card advierte explicitamente del riesgo de generar contenido sensible, controvertido o inapropiado.
- No apto para todas las audiencias: los outputs pueden ser inapropiados para entornos publicos, usuarios menores o aplicaciones que requieran alta seguridad.
- Responsabilidad legal y etica: el usuario debe asegurarse de cumplir las leyes locales y los estandares eticos; el contenido generado puede conllevar riesgos legales.
- Uso recomendado solo para investigacion y entornos controlados: la model card desaconseja el uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Sin garantias de seguridad por defecto: el modelo no ha pasado una optimizacion de seguridad rigurosa; huihui.ai declara no ser responsable de las consecuencias de su uso.
- Riesgo de alucinacion: no se dispone de datos especificos en la informacion proporcionada, pero es un riesgo inherente a los LLM.
- Idiomas limitados a en y zh: no hay soporte declarado para castellano ni otros idiomas.
- La abliteracion es un proof-of-concept "crudo": puede degradar capacidades del modelo base de forma no medida.
- Repositorio muy grande (468,6 GB): requiere descarga y almacenamiento considerables; los ficheros estan divididos y deben fusionarse con `llama-gguf-split --merge`.
- Licencia MIT: permite uso comercial segun la licencia, pero la propia model card desaconseja el uso en produccion o aplicaciones comerciales publicas por motivos de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/esdx10/Huihui-GLM-5.2-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.2
- GGUF original de unsloth: https://huggingface.co/unsloth/GLM-5.2-GGUF
- Repositorio de abliteracion (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- X/Twitter de huihui.ai: https://x.com/support_huihui
- Ko-fi: https://ko-fi.com/huihuiai
