# mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x (i1-GGUF) es una recuantización en formato GGUF, generada por mradermacher mediante quants ponderados con imatrix, del modelo base DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x. Se trata de un modelo de unos 27.854.794.240 parámetros (etiquetado como 30B) afinado con Unsloth, con estilo denso y también etiquetado como Mixture of Experts, orientado a generación conversacional, razonamiento, escritura creativa, rol y agentes, y con la censura eliminada mediante técnicas de abliteración.

El modelo destaca por incorporar un sistema de "modos" declarado por el autor: 54 modos de instrucción, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, además de constructos especializados (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs, y constructos específicos como Brainstorm, Brainstorm Business, Universal Teacher, Agent y Coder). Soporta etiquetas think para razonamiento explícito y está pensado para cubrir múltiples casos de uso con un único checkpoint.

Su relevancia radica en que ofrece una versión cuantizada y desplegable localmente (hasta 6,6 GB en IQ1_S y 12,9 GB en IQ3_M) de un modelo de ~28B con capacidades de razonamiento, herramientas y agentes, bajo licencia Apache 2.0, con más de 11.800 descargas registradas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetado también como Mixture of Experts en la model card) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, IQ6_K, Q6_K, entre otras listadas en la model card |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 ponderadas con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un finetune de unos 27,9B parámetros realizado con Unsloth sobre una arquitectura de tipo transformer. La model card lo etiqueta simultáneamente como "dense", "Mixture of Experts" y "MOE", y también como "abliterated" y "uncensored", lo que indica que se han aplicado técnicas de eliminación de dirección de rechazo. La cuantización i1-GGUF de mradermacher se ha generado con ficheros imatrix y cuantización ponderada de tensores, con tensores cuantizados y conversión de tipo hf.

La model card menciona un sistema de 216 modos de operación repartidos en cuatro bloques de 54 (instrucción, razonamiento bajo, razonamiento alto y razonamiento Xhigh), además de 15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs y constructos especializados de dominio. También incluye etiquetas think para activar razonamiento explícito. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los métodos de alineación (RLHF, DPO, etc.) en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de largo formato.
- Razonamiento explícito mediante etiquetas think, con modos diferenciados de razonamiento bajo, alto y Xhigh.
- 54 modos de instrucción y 216 modos totales de operación declarados por el autor.
- Escritura creativa: ficción, narrativa, guiones, todos los géneros y estilos.
- Roleplaying y conversación inmersiva.
- Programación (constructo Coder AI y modo coder).
- Soporte de tool calling y function calling (tags `tools`, `agents`, `harness`).
- Capacidades de agente y razonamiento multi-paso (Agent AI Construct).
- Constructos especializados: Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder.
- Capacidades multimodales (el repositorio indica que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático; no obstante, los mmproj no se incluyen en la cuantización i1-GGUF).
- Idioma principal: inglés (`en`).

## Casos de uso

- Asistente conversacional sin filtros para investigación: el modelo puede mantener conversaciones multi-turno sin las restricciones de rechazo habituales, indicado para estudios de seguridad y análisis de comportamiento de modelos abliterados.
- Escritura creativa y narrativa larga: sus modos de instrucción y constructos de escritura permiten generar ficción, guiones y relatos de varios géneros con un solo checkpoint.
- Roleplaying y desarrollo de personajes: la combinación de modo instructivo y etiquetas think permite mantener personajes consistentes en sesiones largas, útil para prototipado de juegos de texto y herramientas de ocio.
- Generación de código en pipelines locales: el constructo Coder y el soporte de tool calling permiten integrar el modelo en flujos de asistencia de código, revisión de parches o generación de tests dentro de entornos aislados.
- Agentes autónomos y automatización: el soporte de agents/harness y de razonamiento multi-paso posibilita construir agentes locales que planifiquen y ejecuten tareas con herramientas externas.
- Despliegue en local con presupuesto reducido: las cuantizaciones IQ2_XS (8,8 GB), IQ3_S (12,6 GB) y IQ4_XS permiten ejecutar un modelo de ~28B en GPU de consumo (por ejemplo, 16-24 GB de VRAM) con llama.cpp/Ollama.
- Enseñanza y tutoría: el constructo Universal Teacher y los modos de razonamiento Xhigh permiten generar explicaciones detalladas paso a paso para entornos educativos.
- Brainstorming y ideación empresarial: el constructo Brainstorm Business permite generar propuestas de negocio y lluvia de ideas en un entorno local sin dependencia de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache):
  - i1-IQ1_S (6,6 GB): ~7-8 GB de VRAM.
  - i1-IQ2_XS (8,8 GB): ~10 GB de VRAM.
  - i1-Q3_K_S / IQ3_S (12,6 GB): ~14 GB de VRAM.
  - i1-IQ3_M (12,9 GB): ~14-15 GB de VRAM.
  - i1-Q4_K_S / Q4_K_M (tamaños no listados en la model card): estimado ~17-20 GB de VRAM.
  - i1-Q6_K / IQ6_K: estimado ~22-26 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX 4090 24 GB, RTX 3090 24 GB, RTX 4080 16 GB (solo con cuantizaciones IQ2/IQ3).
- Cabe en GPU de consumo: sí, con cuantizaciones IQ2_XS o IQ3_S/IQ3_M en tarjetas de 16-24 GB; las cuantizaciones Q4+ requieren 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; también vLLM y TGI si se dispone del formato safetensors del modelo base y hardware suficiente.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio completo: 303,4 GB (todas las cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x (i1-GGUF) | ~27,9B | no disponible | apache-2.0 | GGUF (i1, imatrix) | Finetune de Unsloth, abliterado, 216 modos, constructos múltiples |
| DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x | ~27,9B | no disponible | apache-2.0 | safetensors (bfloat16) | Modelo base del que deriva esta cuantización |
| mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF | ~27,9B | no disponible | apache-2.0 | GGUF estático | Variante con cuantizaciones estáticas (sin i1) |
| Modelos similares de 30B abliterados | no disponible | no disponible | no disponible | no disponible | No se dispone de datos específicos de comparativa en la información proporcionada |

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": puede generar contenido sin filtros de seguridad, lo que constituye un riesgo si se despliega sin moderación adicional. No es apto para producción orientada a usuarios finales sin capas de control.
- Riesgo de alucinación: como todo modelo generativo, puede inventar hechos; no se dispone de datos de benchmarks que cuantifiquen su fiabilidad.
- Limitaciones de idioma: el modelo solo declara soporte de inglés (`en`); su rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible; el despliegue con cuantizaciones bajas (IQ1, IQ2) reduce la calidad general y puede afectar a la coherencia en contextos largos.
- Las cuantizaciones IQ2_XXS, IQ2_XS e IQ1_* se describen como de "baja calidad" o "para desesperados" en la model card; no se recomiendan para tareas que requieran precisión.
- Licencia Apache 2.0: permite uso comercial, pero la etiqueta "abliterated/uncensored" y el origen del finetune requieren revisar los términos del modelo base y del dataset de entrenamiento antes de producción.
- Los ficheros mmproj (proyección multimodal) no están incluidos en la cuantización i1-GGUF; si se quiere visión, debe consultarse el repositorio estático.
- El repositorio completo ocupa 303,4 GB; conviene descargar solo la cuantización deseada.
- No hay resultados de benchmarks que permitan validar las afirmaciones de 216 modos ni de los constructos especializados; dichas capacidades dependen de la model card del autor y no han sido verificadas de forma independiente.

## Enlaces

- Página principal del modelo en Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Repositorio del modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- Página de vista general de mradermacher: https://hf.tst.eu/model
- Ejemplo de README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
