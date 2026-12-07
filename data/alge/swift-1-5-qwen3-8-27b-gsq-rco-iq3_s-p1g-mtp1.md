# AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G MTP1 es una cuantizacion GGUF de un modelo derivado de la familia Qwen3, publicada por el usuario AlGe sobre el modelo base ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF. Se trata de una build de fichero unico pensada para inferencia local con llama.cpp y Ollama, con un vocabulario reducido (130.020 tokens) y una cabeza MTP1 reentrenada para decodificacion especulativa integrada. El modelo esta orientado a codificacion agentica y trabajo de conocimiento.

La relevancia de esta publicacion no esta en el modelo base sino en el empaquetado: combina cuantizacion IQ3_S, poda de vocabulario con el conjunto P1G (ASCII, matematicas, griego, box-drawing, glifos de estado, unidades y moneda) y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa sin modelo borrador externo. El resultado es un GGUF de 11,579 GB con contexto nativo de 262.144 tokens y un limite practico que depende de la memoria disponible para la cache KV.

El modelo declara 26.109.305.856 parametros totales en safetensors y esta publicado bajo la licencia Swift Open License v1.0, con la base Qwen bajo Apache 2.0. No es una release oficial de UkisAI. La model card advierte explicitamente de que no debe anadirse YaRN, ya que el contexto nativo ya es de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (tag qwen3_8), con cabeza MTP1 para decodificacion especulativa |
| Parametros totales | 26.109.305.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos (rope freq_base 10.000.000); limite practico segun VRAM |
| Tipos de cuantizacion | IQ3_S (este fichero); variantes q8_0 y q4_0 mencionadas para cache KV |
| Idiomas soportados | en |
| Licencia | swift-open-license-1.0 (base Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (fichero unico de 11.578.975.968 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen3 (identificado en los tags como qwen3_8) con atencion estandar y un contexto nativo de 262.144 tokens configurado con `qwen35.rope.freq_base=10,000,000`. Sobre el modelo base se aplica una poda de vocabulario al conjunto P1G, que parte de P1M y anade letras griegas, caracteres de dibujo de cajas, glifos de estado, unidades y simbolos de moneda, con un coste de 748 tokens adicionales (~3,4 MB) respecto a P1M. El vocabulario final es de 130.020 tokens. La innovacion principal es la cabeza MTP1 reentrenada, tomada de un donante (Safasfly/lnieuwenhuis) e injertada en el modelo: las 15/15 tensores `blk.64.*` coinciden con el donante y los 851/851 tensores no-cabeza coinciden con el fichero P1G de cabeza estandar. El tokenizer mantiene 1.878/1.878 piezas identicas antes del transplante de cabeza.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en la informacion proporcionada. La model card menciona que el donante de la cabeza MTP midio en su A/B con P2 un incremento de +13,3% en contexto agentico caliente, +12,4% en chat y +7,9% en longitud aceptada en held-out, pero no se detalla el proceso de entrenamiento de la cabeza.

## Capacidades

- Generacion de texto conversacional y de trabajo de conocimiento.
- Codificacion agentica: la build esta optimizada para agentes de codigo y tareas multi-paso.
- Decodificacion especulativa integrada mediante cabeza MTP1, sin modelo borrador externo.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; el tag `agentic-coding` sugiere uso en pipelines con herramientas, pero no se detalla el formato.
- Salida con identificadores griegos, arboles y diagramas de cajas, glifos de estado, unidades y moneda gracias al vocabulario P1G.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes de codigo en local: el modelo puede ejecutar bucles multi-paso de edicion y verificacion con contexto largo (262k tokens nativos) y decodificacion especulativa MTP1 que acelera la generacion de borradores en llama.cpp con `--spec-type ngram-mod,draft-mtp --spec-draft-n-max 4`.
- Asistente de terminal y CLI: el vocabulario P1G incluye box-drawing y glifos de estado, lo que evita fallbacks de 2-4 bytes al generar tablas, arboles de directorios y salidas con simbolos de estado, mejorando la legibilidad y reduciendo tokens.
- Documentacion tecnica con notacion matematica y griega: la inclusion de letras griegas y simbolos matematicos en el vocabulario permite generar formulas e identificadores sin fragmentacion de tokens.
- Trabajo de conocimiento con unidades y moneda: informes financieros o tecnicos que requieren simbolos de moneda y unidades se benefician del vocabulario extendido.
- Despliegue en estaciones de trabajo de 16 GB: con cuantizacion IQ3_S y cache KV q4_0 se estiman hasta ~226k tokens de contexto headless o ~75k con escritorio Windows, suficiente para sesiones largas de agente.
- Servicio de chat conversacional local via Ollama: el repo incluye un fichero `params` con `draft_num_predict 4` y `num_ctx 16384`, lo que permite arrancar con `ollama run` sin configuracion adicional.
- Inferencia en GUI con Unsloth Studio: la herramienta detecta la cabeza MTP y activa decodificacion especulativa por defecto, recomendando una peticion a la vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones relativas del donante de la cabeza MTP (+13,3% en contexto agentico caliente, +12,4% en chat, +7,9% en longitud aceptada held-out) y remite a la tabla de rendimiento medida en el repo completo, que no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 11,579 GB en disco; en inferencia con cache KV f16 se estiman ~56k tokens de contexto headless en 16 GB, ~18k con escritorio Windows; con q8_0 ~113k / ~37k; con q4_0 ~226k / ~75k.
- Contexto completo de 262k requiere el fork de KV-streaming.
- GPU recomendadas: no especificadas en la model card; por tamano, cabe en GPUs consumer de 16 GB (por ejemplo RTX 4080/4090 con cuantizacion IQ3_S y cache KV cuantizada) y en A100/H100 para contexto completo.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con las limitaciones de contexto indicadas.
- Opciones de despliegue: llama.cpp (verificado con b12359), Ollama (via `ollama run hf.co/...`), Unsloth Studio (GUI). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la tabla de rendimiento medida esta en el repo completo, no incluida aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G MTP1 (este) | 26,1B | 262.144 | IQ3_S, GGUF | swift-open-license-1.0 | Hugging Face, Ollama, llama.cpp |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1G-MTP (cabeza estandar) | 26,1B | 262.144 | IQ3_S, GGUF | swift-open-license-1.0 | Hugging Face |
| Swift 1.5 Qwen3.8-27B GSQ-RCO IQ3_S P1M | 26,1B | 262.144 | IQ3_S, GGUF | swift-open-license-1.0 | Hugging Face (repo completo de variantes) |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo ingles declarado; no hay soporte multilingue confirmado.
- No es una release oficial de UkisAI; es una cuantizacion de terceros sobre un modelo derivado.
- Licencia Swift Open License v1.0: es necesario revisar `LICENSE`, `LICENSE-APACHE-2.0`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial; la base Qwen es Apache 2.0 pero la licencia del derivado es distinta.
- No anadir YaRN (`--rope-scaling yarn`): la model card advierte que puede degradar la calidad y la aceptacion de borradores a 95k, ya que el contexto nativo ya es de 262.144.
- La decodificacion especulativa requiere `draft_num_predict 4`; con `0` se desactiva y se pierde la ventaja de la cabeza MTP1.
- Con la cabeza MTP1, Unsloth Studio recomienda una peticion a la vez; el throughput concurrente puede degradarse.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Los limites de contexto en 16 GB son estimaciones; deben medirse con el monitor de VRAM del runtime.
- El contexto completo de 262k solo es viable con el fork de KV-streaming.

## Enlaces

- Hugging Face: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP1
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Repo completo de variantes: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1M
- Gemelo con cabeza estandar: https://huggingface.co/AlGe/Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S-P1G-MTP
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE
