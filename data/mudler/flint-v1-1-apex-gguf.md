# mudler/Flint-v1.1-APEX-GGUF

## Resumen

Flint-v1.1-APEX-GGUF es el paquete de cuantizaciones GGUF del modelo Flint 1.1 de Recursive (publicado originalmente como RecursiveSI/flint-v1.1), generado por el equipo de LocalAI liderado por mudler dentro del proyecto APEX. Se trata de un modelo Mixture-of-Experts orientado a agentes de programación, con 39,78 mil millones de parámetros totales y aproximadamente 2,5 mil millones activos por token, lo que permite ejecutar un modelo de casi 40B en hardware de gama alta para consumo con un coste de cómputo por token propio de un modelo mucho menor.

El valor diferencial de esta publicación no es el modelo en sí, sino el método de cuantización APEX (Adaptive Precision for EXpert Models), que asigna precisión por rol de tensor y posición de capa: los expertos enrutados de las capas intermedias se comprimen agresivamente, mientras que las capas primera y última, el experto compartido y las proyecciones de atención mantienen mayor precisión. El resultado son ocho ficheros GGUF entre 12,42 GB y 28,60 GB, todos con una ventana de contexto de 262.144 tokens.

Es relevante ahora porque permite desplegar un MoE de 39,8B con contexto de 256K en un único equipo con 24-48 GB de VRAM o memoria unificada, usando llama.cpp (b11803 o posterior) o LocalAI 5.1.1+, sin depender de infraestructura de servidor. La contrapartida explícita: el autor declara que son cuantizaciones no evaluadas, sin mediciones de perplejidad ni benchmarks publicados sobre los ficheros cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas densas iniciales y atención de ventana deslizante |
| Parametros totales | 39.785.287.456 (39,78 B) |
| Parametros activos | ~2,5 B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q5_K, Q4_K, Q3_K, IQ2_S, IQ2, IQ2_XXS (con y sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); BF16 GGUF como origen |
| Capas | 49 (las 2 primeras densas; el resto MoE) |
| Expertos | 256 expertos enrutados, 6 activos por token, más 1 experto compartido |
| Modelo base | RecursiveSI/flint-v1.1 |
| Creador de las cuantizaciones | mudler / LocalAI (proyecto APEX) |
| Versión mínima de llama.cpp | b11803 |
| Versión mínima de LocalAI | 5.1.1 |

Ficheros publicados en el repositorio:

| Fichero | Tamano | Descripcion |
|---|---|---|
| Flint-v1.1-APEX-Quality.gguf | 24,99 GB | Expertos de capas intermedias en IQ4_XS |
| Flint-v1.1-APEX-I-Quality.gguf | 24,99 GB | Igual que Quality, con imatrix |
| Flint-v1.1-APEX-Balanced.gguf | 28,60 GB | Expertos de capas intermedias en Q5_K; el tier más grande |
| Flint-v1.1-APEX-I-Balanced.gguf | 28,60 GB | Igual que Balanced, con imatrix |
| Flint-v1.1-APEX-Compact.gguf | 18,47 GB | Expertos en Q4_K y Q3_K |
| Flint-v1.1-APEX-I-Compact.gguf | 18,47 GB | Igual que Compact, con imatrix |
| Flint-v1.1-APEX-I-Mini.gguf | 14,84 GB | Expertos en Q3_K e IQ2_S; solo con imatrix |
| Flint-v1.1-APEX-I-Nano.gguf | 12,42 GB | Expertos en IQ2 hasta IQ2_XXS; el más pequeño, solo con imatrix |

Nota: el sufijo `I-` indica cuantización guiada por imatrix con la matriz APEX v2. Balanced es mayor que Quality por diseño, pero los nombres de tier no implican una jerarquía de calidad medida, ya que no se realizó ninguna medición.

## Arquitectura y entrenamiento

Flint 1.1 es un transformer de tipo Mixture-of-Experts con 49 capas: las dos primeras son densas y el resto combina 256 expertos enrutados (6 activos por token) más un experto compartido, sobre un total de 39,78 mil millones de parámetros y unos 2,5 mil millones activos por token. La atención utiliza ventana deslizante en la mayoría de capas, con una capa de atención completa a intervalos regulares, esquema que reduce el coste de atención a 262.144 tokens de contexto manteniendo acceso global periódico.

Sobre el entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) la información disponible no incluye datos: la model card de este repositorio de cuantizaciones remite a la del modelo original. Sí se indica que el modelo razona antes de responder, por lo que conviene asignarle un límite de tokens generados generoso y aplicar las recomendaciones de muestreo del autor original.

La innovación técnica propia de esta publicación es el método APEX, que cuantiza un MoE por rol de tensor y posición de capa. Los expertos enrutados concentran la mayor parte del peso pero solo se activan unos pocos por token, por lo que toleran menor precisión; APEX mantiene alta la precisión en primeras y últimas capas, en el experto compartido y en la atención, y comprime con más agresividad las capas intermedias. Los ficheros `I-` añaden guiado por imatrix.

## Capacidades

- Generación de texto conversacional y razonamiento previo a la respuesta (razonamiento con etiquetas think en la plantilla), por lo que necesita límites de generación amplios.
- Programación y tareas de agente de codificación, ámbito declarado del modelo original.
- Contexto extenso de 262.144 tokens, adecuado para repositorios completos y conversaciones muy largas.
- Inferencia eficiente: con ~2,5 B parámetros activos por token, el coste por token es el de un modelo pequeño pese al tamaño total de 39,78 B.
- Compatible con endpoints estilo OpenAI a través de llama-server y LocalAI (`endpoints_compatible` en los tags del repositorio).
- Soporte de plantilla Jinja en llama.cpp (`--jinja`), necesaria para el formato de conversación del modelo.
- Capacidades de visión, audio y tool calling: no confirmadas en la información disponible.

## Casos de uso

- Agente de codificación en local: ejecutar un flujo tipo asistente de repositorio (leer ficheros, proponer parches, iterar) con el fichero Balanced en una máquina con 32-48 GB de VRAM o memoria unificada, aprovechando el contexto de 262K para incluir varios módulos en la ventana.
- Despliegue en estaciones de trabajo con memoria unificada: un equipo tipo DGX Spark (122 GB de memoria unificada, citado por el autor) permite cargar sin problemas el tier Balanced e incluso mantener el contexto largo, algo imposible con muchas alternativas densas de 40B en BF16.
- Servidor de código autohospedado con LocalAI: arrancar el modelo con `local-ai run huggingface://mudler/Flint-v1.1-APEX-GGUF/Flint-v1.1-APEX-Balanced.gguf` y exponerlo como endpoint compatible con la API de OpenAI para integrarlo en editores, plugin de IDE o pipelines internos, sin enviar código a terceros.
- Asistente de revisión de código en CI: usar llama-server con `--jinja` como servicio interno al que el pipeline envíe diffs y ficheros de contexto para resúmenes de cambios y detección de incoherencias, con el tier Compact o Mini si el presupuesto de VRAM del runner es reducido.
- Exploración de bases de código extensas: aprovechar la ventana de 262K para volcar ficheros completos o documentación de API y hacer preguntas sobre dependencias cruzadas, en lugar de fragmentar en recuperación de información.
- Investigación sobre cuantización de MoE: los ocho ficheros (con y sin imatrix, y tiers desde Q5_K hasta IQ2_XXS) permiten comparar experimentalmente el efecto de la precisión en expertos enrutados frente a capas de atención, algo útil para quien investiga despliegue de MoE en hardware limitado.
- Evaluación en hardware modesto: el tier Nano (12,42 GB) cabe en GPUs de 16 GB y permite validar prompts y flujos de agente antes de mover la carga a un tier mayor con hardware más potente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor de las cuantizaciones lo declara explícitamente: se trata de una vista previa no evaluada, sin mediciones de perplejidad, KL ni benchmarks sobre los ficheros GGUF. La model card remite al repositorio del modelo original (RecursiveSI/flint-v1.1) para los resultados de los autores, que no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia según fichero: Nano 12,42 GB, Mini 14,84 GB, Compact 18,47 GB, Quality 24,99 GB, Balanced 28,60 GB; a eso hay que sumar la caché KV, que con 262K tokens de contexto y 49 capas puede ser considerable y dependerá de cuantización de KV y del número de capas con ventana deslizante.
- GPU profesionales recomendadas: A100 80 GB, H100 80 GB o H200 para contexto muy largo con Balanced o ficheros superiores; en 40 GB (A100 40 GB, A6000) encajan Quality y Compact con margen para caché KV moderada.
- Consumer GPU: los tiers Nano (12,4 GB) y Mini (14,8 GB) caben en RTX 4090/4080 (16-24 GB) o RTX 3090 (24 GB); Compact (18,5 GB) y Quality (25 GB) caben en 24 GB solo con contexto corto y offload parcial; Balanced (28,6 GB) excede la VRAM de cualquier GPU de consumo y requiere offload a RAM o dos GPUs.
- Memoria unificada: el autor menciona una NVIDIA DGX Spark con 122 GB de memoria unificada como plataforma suficiente para cargar este modelo con holgura.
- Despliegue: llama.cpp b11803 o posterior (`llama-cli`, `llama-server` con `--jinja` y `-ngl 99`) y LocalAI 5.1.1 o posterior. vLLM, TGI y Ollama no aparecen confirmados en la información disponible; el formato GGUF y la velocidad de activación (~2,5 B por token) apuntan a llama.cpp como ruta directa.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No se han publicado datos de rendimiento en la información disponible, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible | Rendimiento publicado |
|---|---|---|---|---|---|
| Flint-v1.1-APEX-GGUF (mudler) | 39,78 B / ~2,5 B | 262.144 | Apache 2.0 | GGUF cuantizado (8 tiers) | No disponible |
| RecursiveSI/flint-v1.1 (origen) | 39,78 B / ~2,5 B | 262.144 | Apache 2.0 | Pesos del modelo original (BF16 GGUF en ggml-org) | Remitido a la card original; no incluido aquí |
| ggml-org/Flint-v1.1-GGUF | 39,78 B / ~2,5 B | 262.144 | Apache 2.0 | GGUF BF16 (origen de estas cuantizaciones) | No disponible |

No se dispone de alternativas de otros autores en la información proporcionada para establecer una comparativa cruzada de rendimiento.

## Limitaciones y advertencias

- Cuantizaciones sin evaluar: el autor afirma que no se han hecho mediciones de perplejidad, divergencia KL ni benchmarks; no hay garantía de calidad frente al modelo original.
- Los nombres de tier (Quality, Balanced, Compact, Mini, Nano) no implican una jerarquía de calidad medida; de hecho Balanced es mayor que Quality por diseño.
- Los tiers Mini y Nano usan cuantizaciones IQ2/IQ2_XXS en expertos, con degradación esperada en tareas sensibles a la precisión; no hay mediciones que la cuantifiquen.
- Funcionamiento esperado: el modelo razona antes de responder (etiquetas think); con límites de tokens bajos puede devolver razonamiento truncado o respuestas incompletas.
- Idiomas soportados no disponibles: no consta qué cobertura multilingüe tiene, más allá del inglés presumible por el ámbito de código; conviene validar antes de usar en producción en castellano.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fiabilidad para esta variante cuantizada.
- Sesgos: no hay información sobre evaluación de sesgos en la documentación proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo original por si añade condiciones adicionales no reflejadas aquí.
- Contexto: 262.144 tokens es la ventana declarada del modelo original; el coste real de memoria de la caché KV con esa longitud no está documentado en esta publicación.
- Dependencia de versiones: llama.cpp b11803+ o LocalAI 5.1.1+ son requisito; versiones anteriores no soportan esta arquitectura.
- Tamaño del repositorio: 270,7 GB en total por la acumulación de ocho ficheros de entre 12 y 29 GB; hay que prever espacio en disco y ancho de banda de descarga.
- Publicación de tipo comunitario: las cuantizaciones las realiza un particular (mudler) con apoyo de donaciones, no el laboratorio autor del modelo.

## Enlaces

- Repositorio Hugging Face de las cuantizaciones: https://huggingface.co/mudler/Flint-v1.1-APEX-GGUF
- Modelo original: https://huggingface.co/RecursiveSI/flint-v1.1
- GGUF BF16 de referencia (ggml-org): https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX Quant: https://github.com/localai-org/apex-quant
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee del autor: https://www.buymeacoffee.com/mudler
- GitHub Sponsors del autor: https://github.com/sponsors/mudler
