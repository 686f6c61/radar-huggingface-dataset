# bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp-GGUF

## Resumen

AI21-Jamba2-3B-heretic-ru-rp-GGUF es una cuantizacion en formato GGUF del modelo bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp, un ajuste fino orientado a roleplay en ruso derivado del modelo base AI21-Jamba2-3B de AI21 Labs. El proceso documentado por el autor combina una modificacion de pesos mediante ablacion (de ahi el apelativo "heretic"), un ajuste fino con QLoRA sobre 250 dialogos y la fusion posterior del adaptador con los pesos. El repositorio publica unicamente la version cuantizada Q4_K_M, con un tamano de 1,8 GB.

El modelo parte de la arquitectura Jamba de AI21, un diseno hibrido Transformer-Mamba con mezcla de expertos (MoE) que en su version 3B maneja 3.029.337.472 parametros totales. La licencia declarada es Apache 2.0 y el unico idioma soportado segun los metadatos es el ruso. El uso previsto es la generacion de conversaciones de roleplay multirrondo mediante llama.cpp; el autor recomienda arrancar con una ventana de contexto de 4096 tokens.

Su relevancia practica es limitada pero concreta: ofrece una via de despliegue ligera (1,8 GB en disco) para dialogos en ruso con una arquitectura poco comun en el ecosistema GGUF, aunque el propio autor advierte de que la calidad de los dialogos en ruso no se ha evaluado de forma independiente y de que pueden aparecer repeticiones y formulaciones poco naturales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jamba (hibrida Transformer-Mamba con MoE), segun el modelo base AI21-Jamba2-3B |
| Parametros totales | 3.029.337.472 |
| Parametros activos | no disponible |
| Longitud de contexto | El autor recomienda iniciar con 4096 tokens; la longitud maxima del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp b13866 pasando por FP16 intermedio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Jamba de AI21 Labs: un modelo hibrido que combina bloques de atencion con capas de espacio de estados (Mamba) y una mezcla de expertos, lo que reduce el coste computacional en contextos largos frente a un Transformer denso equivalente. Los metadatos del Hub confirman 3.029.337.472 parametros totales, aunque no se publica el numero de parametros activos por token ni la configuracion concreta de expertos del checkpoint base.

Sobre ese checkpoint, el autor aplica primero una ablacion de pesos (eliminacion selectiva de componentes de rechazo, de donde procede el sufijo "heretic") y despues un ajuste fino QLoRA con el dataset Arketov/hieunguyenminh_roleplay-deduped-ShareGPT_ru, segun la model card sobre 250 dialogos. El adaptador resultante se fusiona con los pesos y el conjunto se convierte a GGUF con llama.cpp b13866 usando una etapa intermedia en FP16. No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ruso, orientada a dialogos de roleplay multirrondo.
- Mantenimiento de contexto conversacional; el autor sugiere arrancar con 4096 tokens.
- Ejecucion local en llama.cpp, con compatibilidad declarada con la arquitectura Jamba.
- Formato de chat conversacional (etiqueta `conversational` en el Hub), apto para interfaces de chat.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento o etiquetas think: no documentado.
- Multilingue: no; los metadatos declaran exclusivamente el idioma ruso.

## Casos de uso

- Prototipado de chatbots de roleplay en ruso: el modelo esta ajustado sobre dialogos ShareGPT en ruso y se ejecuta en llama.cpp con `-cnv`, lo que permite levantar un chat interactivo en local con un archivo de 1,8 GB.
- Experimentacion con arquitecturas hibridas en entornos domesticos: al ser un checkpoint Jamba cuantizado a Q4_K_M, permite probar el comportamiento de una arquitectura Transformer-Mamba con MoE sin necesidad de GPU de gama alta.
- Generacion de personajes y ficcion interactiva en ruso: el ajuste sobre un dataset de roleplay deduplicado apunta a mantener personajes consistentes en conversaciones guionizadas.
- Investigacion sobre tecnicas de ablacion de pesos: el sufijo "heretic" y el metodo descrito (ablacion mas QLoRA) lo convierten en un caso de estudio reproducible para analizar el efecto de eliminar comportamientos de rechazo en modelos pequenos.
- Evaluacion comparativa de cuantizaciones Q4_K_M en arquitecturas hibridas: el repositorio permite medir latencia y perplejidad de la cuantizacion frente al checkpoint original en FP16 de 3B.
- Base para ajustes posteriores en ruso: al estar bajo Apache 2.0, puede servir como punto de partida para nuevos LoRA sobre dialogos especializados, siempre que se disponga de un motor con soporte para Jamba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad de los dialogos en ruso no se evaluo de forma independiente y que pueden producirse repeticiones y formulaciones poco naturales.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,5-3 GB para el archivo Q4_K_M de 1,8 GB, mas el espacio de la cache KV para 4096 tokens de contexto.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 2070 y superiores); tambien puede ejecutarse en CPU mediante llama.cpp.
- GPU recomendadas para mayor velocidad: RTX 4070/4080/4090, A10, L4 o A100/H100 si se necesita servir varias instancias.
- Opciones de despliegue: llama.cpp (motor indicado por el autor, compilacion b13866 o posterior con soporte Jamba), asi como cualquier runtime GGUF compatible con la arquitectura Jamba; vLLM, TGI y Ollama requieren soporte especifico de Jamba que no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI21-Jamba2-3B-heretic-ru-rp-GGUF (este) | 3.029.337.472 totales (MoE, activos no disponibles) | Recomendado 4096 tokens | Sin benchmarks publicados | Apache 2.0 | GGUF, llama.cpp |
| AI21-Jamba2-3B-heretic-ru-rp (base no cuantizado) | 3.029.337.472 | No disponible | Sin benchmarks publicados | Apache 2.0 | Checkpoint para el que se genero la cuantizacion |
| AI21-Jamba2-3B (modelo original de AI21 Labs) | 3B (MoE) | No disponible en esta ficha | No disponible | Apache 2.0 | Disponible en Hugging Face como `ai21labs/AI21-Jamba2-3B` |
| Alternativas de roleplay en ruso de ~3B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad no evaluada: el autor declara que la calidad de los dialogos en ruso no se ha medido y que pueden aparecer repeticiones y formulaciones poco naturales.
- Entrenamiento muy reducido: el ajuste QLoRA se hizo sobre 250 dialogos, lo que limita la generalizacion y favorece el sobreajuste a los estilos del dataset Arketov.
- Modificacion de pesos por ablacion: el proceso "heretic" puede degradar capacidades generales del modelo base (coherencia, seguridad, conocimiento) sin que se haya cuantificado el impacto.
- Monolingue: los metadatos solo declaran ruso; el rendimiento en castellano u otros idiomas no esta garantizado.
- Ventana de contexto: el autor recomienda 4096 tokens; no se documenta el maximo real soportado ni el comportamiento en contextos largos.
- Compatibilidad del formato: los archivos GGUF de arquitectura Jamba requieren versiones de llama.cpp con soporte para esa arquitectura; otros runners pueden no cargarlos.
- Riesgo de alucinacion: no se ha medido; en un modelo de 3B con ajuste minimo sobre roleplay es esperable en consultas factuales.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste tienen sus propios terminos que deben revisarse antes de produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha, sin senales de mantenimiento o validacion por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp-GGUF
- Modelo base del ajuste: https://huggingface.co/bypassing-everything/AI21-Jamba2-3B-heretic-ru-rp
- Modelo original de AI21 Labs: https://huggingface.co/ai21labs/AI21-Jamba2-3B
- Dataset de roleplay en ruso: https://huggingface.co/datasets/Arketov/hieunguyenminh_roleplay-deduped-ShareGPT_ru
