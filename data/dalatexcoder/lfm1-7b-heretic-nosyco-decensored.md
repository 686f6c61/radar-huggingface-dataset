# dalatexcoder/LFM1.7B-heretic-nosyco-decensored

## Resumen

LFM1.7B-heretic-nosyco-decensored es un ajuste fino derivado de la familia LFM3 de Liquid AI, concretamente una variante del modelo dalatexcoder/LFM3-1.7B-heretic-ara, que a su vez parte de LiquidAI/LFM3-1.7B. Lo desarrolla el usuario independiente dalatexcoder y se distribuye en Hugging Face con 1003 descargas y 1 like en el momento de la consulta. El modelo resuelve un problema muy concreto: reducir la adulación (sycophancy) y los rechazos (refusals) del modelo base, manteniendo al mismo tiempo una divergencia KL baja respecto al original (0,0385 frente a LiquidAI/LFM3-1.7B) y bajando los rechazos de 92 a 5 en la evaluacion del autor.

Se trata de un modelo de 1.728.801.536 parametros (aproximadamente 1,7 mil millones), con arquitectura LFM3 de Liquid AI, orientado a generacion de texto conversacional y a despliegue en el borde (edge). El repositorio ocupa 3,5 GB en formato safetensors y se carga mediante transformers con codigo personalizado (custom_code). Soporta 16 idiomas declarados, entre ellos castellano, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.

Su relevancia actual es doble. Por un lado, es un ejemplo de la tendencia de modelos "abliterated" o "decensored" que eliminan los mecanismos de rechazo mediante intervenciones en los pesos (tipicamente abliteration). Por otro, la reduccion de sycophancy es un problema activo en la investigacion de alineamiento, ya que los modelos tienden a dar la razon al usuario aunque este equivocado. La licencia es lfm1.0 (licencia propia de Liquid AI, marcada como "other" en el Hub), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid AI), transformer con codigo personalizado (custom_code) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,5 GB |
| Modelo base | dalatexcoder/LFM3-1.7B-heretic-ara |
| Divergencia KL vs LFM3-1.7B | 0,0385 |
| Rechazos (evaluacion del autor) | 5 (frente a 92 del modelo de referencia) |

## Arquitectura y entrenamiento

La arquitectura es LFM3 de Liquid AI, segun indica la model card remitiendo a LiquidAI/LFM3-1.7B. Se trata de un transformer con implementacion personalizada (requiere confiar en codigo remoto al cargar con transformers). No se documenta en la informacion disponible si incorpora componentes de atencion lineal, mezcla de expertos ni estado recurrente; la model card solo remite al modelo original de Liquid AI para los detalles arquitectonicos.

El entrenamiento parte de dalatexcoder/LFM3-1.7B-heretic-ara, que ya era una version decensored del LFM3-1.7B. Sobre esa base se aplica un proceso orientado a reducir la sycophancy, del que no se detallan hiperparametros, dataset ni si se uso DPO, RLHF u otra tecnica. La model card si aporta dos metricas de control: divergencia KL de 0,0385 respecto al LFM3-1.7B original y una reduccion de rechazos de 92 a 5. El entrenamiento se realizo en hardware Apple M4 durante algo mas de 6 horas y 40 minutos, segun la seccion de impacto ambiental. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos.
- Reduccion de sycophancy: segun el autor, el modelo esta disenado para no dar la razon al usuario de forma automatica.
- Reduccion de rechazos: 5 rechazos frente a 92 del modelo de referencia en la evaluacion del autor, lo que implica menor tendencia a declinar peticiones.
- Capacidades multilingues en 16 idiomas, incluido el castellano.
- Modelo de 1,7 mil millones de parametros, adecuado para entornos con recursos limitados (edge).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en el borde (edge): con 1,7 mil millones de parametros y pesos safetensors de 3,5 GB, el modelo puede ejecutarse en dispositivos con recursos moderados, como portatiles o estaciones de trabajo con GPU consumer, para asistentes locales sin conexion.
- Generacion de texto conversacional en castellano: al declarar soporte de es, puede emplearse en chatbots de proposito general para mercados hispanohablantes, con la salvedad de que la calidad por idioma no esta documentada.
- Investigacion sobre alineamiento y sycophancy: el modelo sirve como caso de estudio reproducible (etiqueta "reproducible") para analizar como varian las respuestas al reducir la adulacion, comparando con el LFM3-1.7B original mediante la divergencia KL reportada.
- Experimentos de decensoring: util para investigadores que estudian el efecto de la abliteration en modelos pequenos, comparando tasas de rechazo (5 frente a 92) y calidad general.
- Prototipado rapido de aplicaciones de texto: al ser un modelo pequeno y cargable con transformers, permite iterar en pipelines de generacion de texto sin infraestructura pesada.
- Traduccion y generacion multilingue ligera: con 16 idiomas declarados, puede usarse en tareas de generacion de texto multilingue de baja latencia, siempre que se valide la calidad por idioma.
- Educacion y demostraciones: util para mostrar en entornos docentes como funcionan los procesos de abliteration y reduccion de sycophancy sobre un modelo base abierto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo aporta dos metricas internas del proceso de ajuste:

| Metrica | Valor |
|---|---|
| Divergencia KL vs LiquidAI/LFM3-1.7B | 0,0385 |
| Rechazos (evaluacion del autor) | 5 (frente a 92 del modelo de referencia) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano, un modelo de 1,7 mil millones de parametros en fp16 requiere aproximadamente 3,5 GB de pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 1,8 GB y en 4 bits alrededor de 1 GB, aunque estas cifras no las documenta el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cualquier GPU consumer con 8 GB o mas de VRAM deberia poder alojarlo en fp16, pero no hay confirmacion del autor.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no se documenta que GPU concretas se han probado.
- Opciones de despliegue: transformers con codigo personalizado (custom_code) es el metodo documentado. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dalatexcoder/LFM1.7B-heretic-nosyco-decensored | 1,73 B | no disponible | Decensored + reduccion de sycophancy | lfm1.0 | Hugging Face |
| dalatexcoder/LFM3-1.7B-heretic-ara | no disponible | no disponible | Decensored (modelo base) | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | Modelo original de Liquid AI | lfm1.0 | Hugging Face |

La comparativa con alternativas de otros desarrolladores (por ejemplo, modelos de 1-2 B de otras familias) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es decensored y, segun la propia model card, puede generar contenido danino. Debe usarse con cautela.
- La reduccion de rechazos (5 frente a 92) implica menor proteccion frente a peticiones problematicas, lo que lo hace inadecuado para aplicaciones de produccion orientadas al publico general sin filtros adicionales.
- La model card advierte explicitamente del riesgo de contenido danino y recomienda precaucion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 1,7 B, la fiabilidad factua es previsiblemente limitada, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte de 16 idiomas es declarativo y no se aportan metricas de calidad por idioma.
- Restricciones de licencia: la licencia lfm1.0 es una licencia propia de Liquid AI con condiciones que pueden restringir el uso comercial; debe revisarse el archivo LICENSE del repositorio antes de cualquier despliegue productivo.
- Requiere cargar codigo personalizado (custom_code) con transformers, lo que implica confiar en la implementacion del autor y revisar el codigo remoto antes de ejecutarlo.
- La model card esta mayoritariamente sin completar (secciones con "[More Information Needed]"), por lo que faltan datos de entrenamiento, evaluacion y uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dalatexcoder/LFM1.7B-heretic-nosyco-decensored
- Modelo base (heretic-ara): https://huggingface.co/dalatexcoder/LFM3-1.7B-heretic-ara
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
