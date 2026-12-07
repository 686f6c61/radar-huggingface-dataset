# ingenix/Thalamus-Reasoning-9B

## Resumen

Thalamus-Reasoning-9B es un modelo de lenguaje de 9.190.797.824 parametros (aproximadamente 9,19 mil millones) desarrollado por ingenix, especializado en razonamiento sobre datos biologicos y multiomicos. Se construye como un fine-tuning del modelo base Qwen/Qwen3.5-9B y esta disenado para tareas de transcriptomica, expresion genica, datos de celula unica (single-cell) y RNA-seq, ademas de mantener capacidades conversacionales generales. Su nombre remite al talamo, estructura cerebral que actua como estacion de relevo de la informacion sensorial, lo que sugiere la funcion del modelo como intermediario entre datos omicos crudos y razonamiento de alto nivel.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y soporte para la libreria transformers (requiere codigo personalizado, etiqueta custom_code). El repositorio ocupa 19,0 GB y esta sujeto a acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Los idiomas declarados se limitan al ingles.

Su relevancia actual radica en la interseccion entre modelos de razonamiento de gran escala y la biologia computacional: propone un modelo unico capaz de manejar modalididades omicas (DepMap, transcriptomica, expresion genica) junto con conversacion y razonamiento textual, un perfil poco comun frente a los LLM generalistas. Aun asi, la informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.190.797.824 (9,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | transformers (custom_code) |
| Tamano del repositorio | 19,0 GB |
| Descargas / likes | 68 / 4 |
| Fecha de creacion | 2026-11-09 |
| Ultima actualizacion | 2026-11-24 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que es un fine-tuning de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9,19 mil millones de parametros. Las etiquetas del modelo (thalamus_reasoning, biology, transcriptomics, gene-expression, single-cell, rna-seq, multimodal, omics, depmap) indican que el entrenamiento se ha orientado a dominios biologicos y multiomicos, presumiblemente mediante ajuste supervisado sobre el modelo base.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El modelo requiere cargar codigo personalizado (custom_code) en transformers, lo que implica que su implementacion incluye componentes propios no estandar, probablemente relacionados con el procesamiento de entradas omicas. Tampoco se detalla el preprocesado ni la tokenizacion de las modalidades biologicas.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles, heredado del modelo base Qwen3.5-9B.
- Razonamiento sobre datos de transcriptomica y expresion genica.
- Procesamiento de datos de celula unica (single-cell) y RNA-seq segun las etiquetas del modelo.
- Capacidades multimodales orientadas a datos omicos (etiqueta "multimodal" y "omics").
- Trabajo con datos de DepMap (lineas celulares y dependencias geneticas).
- Modo conversacional multi-turno (etiqueta "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la etiqueta "Reasoning" en el nombre sugiere capacidades de razonamiento, pero sin detalle.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de expresion genica diferencial: el modelo puede recibir matrices de expresion y razonar sobre patrones de sobreexpresion o silenciamiento, apoyandose en su ajuste especifico sobre transcriptomica para interpretar resultados en lenguaje natural.
- Interpretacion de experimentos de RNA-seq: dado un conjunto de genes diferencialmente expresados, el modelo puede generar hipotesis biologicas y resumenes interpretables para investigadores, reduciendo el tiempo de analisis manual.
- Anotacion y exploracion de datos single-cell: con su entrenamiento en datos de celula unica, puede asistir en la caracterizacion de tipos celulares y estados transcriptionales a partir de perfiles de expresion.
- Consultas sobre dependencias geneticas con DepMap: el modelo puede razonar sobre lineas celulares y vulnerabilidades geneticas, util en descubrimiento de dianas terapeuticas.
- Asistente de investigacion conversacional en biologia: al ser conversacional y estar especializado en dominios omicos, sirve como asistente para formular preguntas, resumir literatura biologica y explicar conceptos a equipos multidisciplinares.
- Integracion en pipelines bioinformaticos: mediante transformers y su codigo personalizado, puede incorporarse como etapa de interpretacion o generacion de informes en flujos de analisis ya existentes, siempre en ingles.
- Generacion de informes tecnicos: a partir de resultados omicos estructurados, el modelo puede redactar borradores de secciones de resultados o metodologia en ingles para publicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18-19 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 10-11 GB; en 4 bits: alrededor de 5-6 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegue comodo en fp16; RTX 4090 (24 GB) puede alojar el modelo en fp16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 y en GPUs de 12-16 GB si se cuantiza; no se ofrecen pesos GGUF oficiales, por lo que la cuantizacion requeriria conversion manual.
- Opciones de despliegue: transformers (requerido, con custom_code); vLLM, llama.cpp, Ollama o TGI no estan confirmados como compatibles en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Thalamus-Reasoning-9B | 9,19 B | no disponible | Biologia, omica, razonamiento | Apache 2.0 | Gated |
| Qwen3.5-9B (base) | ~9 B | no disponible | Proposito general | no disponible | no disponible |
| Modelos generalistas de ~9 B | ~7-9 B | variable | Texto y codigo general | variable | variable |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y disponibilidad. Los modelos competidores especializados en biologia con tamano similar no estan identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo generalista, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: alto en dominios cientificos especializados, ya que no se aportan evaluaciones de fidelidad factual ni benchmarks que lo validen.
- Limitaciones de idioma: solo se declara ingles; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta especificada, lo que impide planificar tareas con entradas largas (por ejemplo, matrices genomicas extensas).
- Licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y sujeto a las condiciones de Hugging Face; conviene revisar los terminos adicionales del autor.
- Produccion: el uso de custom_code implica dependencia de implementaciones no estandar en transformers, lo que puede complicar el despliegue con servidores de inferencia habituales (vLLM, TGI).
- Validacion: al no haber benchmarks publicados, no se recomienda su uso en decisiones clinicas o biologicas sin validacion independiente.
- Fecha de creacion (2026-11-09) y bajo numero de descargas (68): ecosistema de usuarios muy reducido, con poca retroalimentacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ingenix/Thalamus-Reasoning-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (referencia arXiv indicada en las etiquetas): arxiv:2605.06728 (no se dispone de URL directa verificada)
