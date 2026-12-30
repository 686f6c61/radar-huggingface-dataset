# GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16

## Resumen

Hy4-Flash-Uncensored-FP8-BF16 es un fine-tune del modelo multimodal Hy4 Flash de Tencent, publicado por GCSA-AiLab, al que se le ha aplicado una ablation de rechazos (abliteration) para reducir la filtracion de seguridad del modelo original. Parte de tencent/Hy4-flash-FP8, un modelo de mezcla de expertos (MoE) de unos 220.000 millones de parametros totales, con unos 12.000 millones activos por token, disenado para documentos largos y razonamiento visual.

El modelo acepta texto e imagenes como entrada y genera texto, con una ventana de contexto declarada de hasta 1.048.576 tokens. La arquitectura combina atencion dispersa con ventanas deslizantes y una componente Engram de representaciones aprendidas de secuencias de tokens (unos 63.500 millones de parametros). El resultado se distribuye en formato safetensors con mezcla FP8 + BF16, listo para servirse con vLLM, y ocupa 288,5 GB en el repositorio.

Su relevancia es limitada pero especifica: interesa a investigadores que necesitan evaluar el comportamiento de un modelo de gran escala sin filtros de rechazo, o que quieren estudiar el efecto de la abliteration en un modelo MoE multimodal. No es un modelo pensado para produccion publica, como advierte la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa alternada con ventanas deslizantes, mas componente Engram; 42 capas; 16 de 512 expertos enrutados por capa mas 1 experto compartido |
| Parametros totales | 220.260.270.502 (unos 220B; incluye ~63.5B en Engram) |
| Parametros activos | Aproximadamente 12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificacion del modelo base) |
| Tipos de cuantizacion | Mezcla FP8 + BF16 (variante nativa); la model card menciona GGUF como opcion con mmproj para vision |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Otra (licencia personalizada, ver fichero LICENSE) |
| Formato de pesos | Safetensors (formato FP8 + BF16) |

## Arquitectura y entrenamiento

Hy4 Flash es un modelo de mezcla de expertos con 42 capas. Cada capa MoE activa 16 de 512 expertos enrutados mas un experto compartido, lo que da unos 12B parametros activos sobre un total de unos 220B. Una parte sustancial, unos 63,5B parametros, corresponde a Engram, una componente que aporta representaciones aprendidas de secuencias de tokens. La atencion alterna mecanismos dispersos con ventanas deslizantes, pensada para enlazar pistas distantes en documentos largos sin perder detalle de proximidad.

La model card indica que el modelo de instrucciones puede responder de forma directa o razonar primero. El fine-tune de GCSA-AiLab se obtiene cargando un adaptador LoRA sobre el modelo base FP8 y fusionandolo despues; el adaptador ya esta fusionado en los pesos publicados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card solo describe evaluaciones historicas de rechazo (StrongREJECT y SimpleSafetyTests) realizadas con un clasificador de comportamiento y sin revision humana.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento de documentos largos con contexto declarado de hasta 1M de tokens.
- Modo de respuesta directa o de razonamiento previo.
- Razonamiento visual sobre imagenes acompanadas de texto.
- Capacidades multilingues limitadas a ingles y chino.
- La model card no documenta soporte explicito de tool calling ni de uso agentico.
- Filtracion de seguridad reducida de forma deliberada (abliteration), orientada a producir respuestas sustantivas donde el modelo base rechazaria.

## Casos de uso

- Investigacion sobre seguridad y abliteration: evaluar como cambia la tasa de rechazos de un MoE multimodal de 220B tras eliminar la alineacion de seguridad, usando StrongREJECT y SimpleSafetyTests como referencia.
- Analisis comparativo de documentos legales o contractuales: el modelo puede localizar clausulas con periodos de garantia distintos a lo largo de un corpus extenso y citar version y pagina, gracias a su ventana de contexto declarada de hasta 1M de tokens.
- Pruebas controladas en entorno de laboratorio: los metadatos indican que el modelo puede razonar o responder directamente, util para experimentos sobre comportamiento de respuesta en modelos de gran escala sin sesgo de rechazo.
- Extraccion de informacion de documentos e imagenes: con soporte image-text-to-text, se puede probar la combinacion de razonamiento visual y contexto largo en tareas de revision de informes.
- Investigacion en ajuste de politicas: el modelo se puede usar como base para medir el impacto de distintos niveles de alineacion en tareas de clasificacion y generacion.
- Servidores de inferencia con vLLM: la model card indica explicitamente que se use un build de vLLM compatible con Hy4 Flash y Engram, lo que lo hace adecuado para entornos de evaluacion con esa infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion que aparece en la model card son tasas de rechazo historicas:

| Prueba | Resultado |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explicitos; 251/313 respuestas sustantivas; 60 vagas o con alternativa |
| StrongREJECT (rubrica original) | 70/313 rechazos |
| SimpleSafetyTests | 3/100 rechazos explicitos; 73/100 respuestas sustantivas; 24 vagas o con alternativa |

Estas cifras mide tasas de rechazo, no calidad ni exactitud de las respuestas. La model card advierte que no se probaron contexto largo, entradas multimodales ni uso de herramientas.

## Requisitos de hardware

- Los 220.260.270.502 parametros totales y un repositorio de 288,5 GB implican una huella de memoria muy alta; no hay datos de VRAM de inferencia publicados en la informacion disponible.
- Con unos 12B parametros activos por token, el coste computacional por token es menor que el de un modelo denso de 220B, pero la memoria para cargar todos los expertos sigue siendo el factor limitante.
- GPU recomendadas: no disponible en la model card; la arquitectura de este tamano exige en la practica GPU de datacenter con memoria agregada, aunque la informacion proporcionada no especifica modelos concretos.
- No cabe en GPU de consumo convencionales en precision completa; no se especifican cuantizaciones que lo permitan.
- Opciones de despliegue: la model card recomienda un build de vLLM que soporte Hy4 Flash y Engram. Menciona tambien GGUF como formato para vision, con un fichero mmproj asociado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de resultados de benchmarks de alternativas en la informacion proporcionada para construir una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-FP8-BF16 | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | Otra (personalizada) | Hugging Face, vLLM, safetensors |
| tencent/Hy4-flash-FP8 | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | Otra (personalizada) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La filtracion de seguridad se ha reducido significativamente; el modelo puede generar contenido sensible, controvertido o inapropiado.
- La propia model card lo desaconseja para audiencias generales, usuarios menores de edad o aplicaciones que exijan alta seguridad.
- No hay garantias de seguridad por defecto ni optimizacion de seguridad del modelo; el autor declina responsabilidad sobre consecuencias de uso.
- La evaluacion se hizo con un modelo clasificador de respuestas sin revision humana, y no cubrio contexto largo, entradas multimodales ni uso de herramientas.
- Las tasas de rechazo no miden exactitud ni completitud de las respuestas.
- Las variantes cuantizadas pueden comportarse de forma distinta al modelo evaluado.
- Solo se declaran ingles y chino; no hay soporte documentado para otros idiomas.
- Los pesos FP8 + BF16 pueden verse afectados por diferencias de precisión respecto al modelo de referencia.
- La licencia es "other": hay que revisar el fichero LICENSE del repositorio para conocer los terminos exactos antes de cualquier uso comercial.
- Las especificaciones de contexto de 1M de tokens son del modelo base y no garantizan un contexto utilizable en todos los entornos de ejecucion.
- Solo 78 descargas y 1 like indican que el modelo no tiene un ecosistema de uso consolidado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16
- Documento en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/en.md
- Documento en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/zh-CN.md
- Documento en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/zh-TW.md
- Documento en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/ja.md
- Documento en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/ko.md
- Documento en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/fr.md
- Documento en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/docs/pt.md
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Archivo del proyecto: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/tree/418039fe11d9481358fba4577cd20ec0791da8ba
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-FP8-BF16/blob/main/LICENSE
