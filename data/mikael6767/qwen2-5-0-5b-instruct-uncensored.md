# Mikael6767/Qwen2.5-0.5B-Instruct-uncensored

## Resumen
Mikael6767/Qwen2.5-0.5B-Instruct-uncensored es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct de Alibaba Cloud, publicado en el Hub de Hugging Face por el usuario Mikael6767. Segun el nombre y las etiquetas del repositorio, se trata de una variante "uncensored" del instructivo de 0,5 mil millones de parametros, orientada a eliminar o reducir los filtros de rechazo tipicos del modelo original.

El modelo hereda la arquitectura Qwen2 (transformer denso con atencion de consulta agrupada y RoPE) y el tokenizador de la familia Qwen2.5, con 630.167.424 parametros totales segun los metadatos del Hub. El repositorio ocupa 1,3 GB, coherente con pesos en safetensors en precision de 16 bits o 32 bits.

La relevancia de esta ficha es limitada: la model card es la plantilla autogenerada por Hugging Face sin completar, no hay informacion sobre el procedimiento de ajuste, los datos utilizados ni evaluaciones, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Se documenta por transparencia, pero cualquier uso en produccion deberia tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), heredada de Qwen2.5-0.5B-Instruct |
| Parametros totales | 630.167.424 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada para este ajuste (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible; el repo contiene safetensors (1,3 GB). Compatible con cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | No disponibles en la ficha del ajuste (el modelo base declara soporte multilingue: chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe) |
| Licencia | No disponible (no declarada en el repositorio) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un fine-tune de Qwen2.5-0.5B-Instruct, un transformer denso de la familia Qwen2 con 630 millones de parametros. La arquitectura Qwen2 emplea atencion de consulta agrupada (GQA), embeddings rotatorios (RoPE), normalizacion RMSNorm y activaciones SwiGLU en el bloque MLP. El modelo base fue entrenado por Alibaba Cloud con un corpus de mas de 18 billones de tokens segun la documentacion publica de Qwen2.5, seguido de un pipeline de post-entrenamiento con supervision y optimizacion por preferencias.

En cuanto al ajuste especifico de Mikael6767, no hay informacion disponible: la model card no documenta el dataset, el metodo (SFT, DPO, ORPO u otro), la tasa de aprendizaje ni el numero de pasos. El sufijo "uncensored" sugiere un ajuste destinado a suprimir comportamientos de rechazo, pero no se aporta evidencia tecnica de como se logro ni de que datos se emplearon. Tampoco se indica si el ajuste preserva las capacidades del modelo base o si introduce regresiones.

## Capacidades
- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de un solo turno o multi-turno, limitado por el tamano de 0,5B.
- Generacion de codigo sencillo y tareas de matematicas elementales, con el techo de rendimiento propio de un modelo de 630 millones de parametros.
- Soporte de plantillas de chat de Qwen2.5 mediante el tokenizador y el chat template del modelo original (no verificado en este ajuste).
- Capacidad multilingue heredada del base (no verificada en este ajuste).
- Comportamiento "uncensored" declarado en el nombre del repositorio: se espera una menor tasa de rechazos ante peticiones sensibles, pero no hay evaluacion que lo cuantifique.
- No hay evidencia de soporte de tool calling, modo thinking, vision ni audio en este ajuste.

## Casos de uso
- Prototipado rapido en local: el modelo cabe en CPU y en cualquier GPU consumer, por lo que sirve para probar pipelines de generacion de texto en entornos de desarrollo sin infraestructura dedicada.
- Investigacion sobre alineacion y censura: util como objeto de estudio para comparar tasas de rechazo frente al Qwen2.5-0.5B-Instruct original en experimentos controlados.
- Generacion de texto creativo sin filtros: escenarios de escritura de ficcion o guiones donde se quiera explorar respuestas menos restrictivas, asumiendo los riesgos de contenido inapropiado.
- Clasificacion y etiquetado ligero: tareas de extraccion de entidades o categorizacion de textos cortos en entornos con recursos muy limitados.
- Educacion y demostraciones: ejemplo didactico de fine-tuning y de las diferencias entre un modelo alineado y una variante "uncensored".
- Chatbots de bajo coste en dispositivos edge: despliegue en Raspberry Pi o mini-PC para asistentes simples con latencia aceptable.
- Evaluacion de riesgos: banco de pruebas para medir la probabilidad de generar contenido danino antes de decidir si un ajuste de este tipo es aceptable en un producto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos del Hub incluyen evaluaciones de MMLU, HumanEval, GSM8K ni de seguridad. El modelo base Qwen2.5-0.5B-Instruct tiene resultados publicos en la documentacion de Alibaba, pero no son atribuibles a este ajuste.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp16, aproximadamente 1,3 GB de pesos mas overhead de activaciones y KV cache (del orden de 1,5-2 GB en contexto corto); en int8, alrededor de 0,7 GB; en int4 (GGUF Q4_K_M), alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090). Tambien funciona en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU y en dispositivos edge como Raspberry Pi 4/5 con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), llama.cpp y Ollama mediante conversion a GGUF, y vLLM con soporte de Qwen2.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una generacion fluida en GPU consumer y decenas de tokens por segundo en CPU moderna con cuantizacion int4, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mikael6767/Qwen2.5-0.5B-Instruct-uncensored | 630 M | No disponible (base: 32.768) | No disponible | Hub, 0 descargas | Fine-tune sin documentar |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49 B (630 M con embeddings) | 32.768 | Apache 2.0 (segun documentacion del modelo base) | Hub oficial | Modelo base alineado, con evaluaciones publicas |
| SmolLM2-360M-Instruct | 360 M | 8.192 | Apache 2.0 | Hub de HuggingFace | Alternativa ligera de HuggingFace con soporte de tool calling |
| Llama-3.2-1B-Instruct | 1,2 B | 131.072 | Llama 3.2 Community License | Hub de Meta | Mayor tamano y contexto, con restricciones de licencia |

## Limitaciones y advertencias
- Sesgos conocidos: no hay evaluacion de sesgos en este ajuste; se heredan los del modelo base y se anaden los posibles sesgos introducidos por un ajuste sin documentar.
- Riesgo de alucinacion: alto, como corresponde a un modelo de 0,5B; esperar respuestas inventadas en preguntas factuales y en tareas de razonamiento complejo.
- Limitaciones de contexto e idioma: el contexto efectivo del ajuste no esta declarado; el rendimiento multilingue no esta verificado y probablemente sea inferior al del base.
- Licencia: no disponible. La ausencia de licencia declarada impide asumir derechos de uso comercial y supone un riesgo legal relevante para cualquier despliegue en produccion.
- El ajuste "uncensored" implica una menor tasa de rechazo ante peticiones sensibles, con el consiguiente riesgo de generar contenido inapropiado, danino o ilegal; requiere moderacion adicional en cualquier uso publico.
- Repositorio sin traccion (0 descargas, 0 likes) y model card sin completar: no hay garantia de calidad, mantenimiento ni soporte del autor.
- Al ser un fine-tune del Qwen2.5-0.5B-Instruct, podria estar sujeto a los terminos de la licencia del modelo base; conviene verificar la licencia original antes de reutilizarlo.
- No hay informacion sobre el formato de chat template aplicado tras el ajuste; las plantillas del base podrian no funcionar correctamente si el fine-tune las modifico.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Mikael6767/Qwen2.5-0.5B-Instruct-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Coleccion Qwen2.5: https://huggingface.co/collections/Qwen/qwen25-66e81a666513e518adb90d9e
- Paper de Qwen2: https://arxiv.org/abs/2407.10671
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Repositorio de Qwen2 en GitHub: https://github.com/QwenLM/Qwen2.5
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Articulo de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
