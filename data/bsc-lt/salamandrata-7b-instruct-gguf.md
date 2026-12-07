# BSC-LT/salamandraTA-7B-instruct-GGUF

## Resumen

SalamandraTA-7B-instruct-GGUF es la version cuantizada en formato GGUF del modelo SalamandraTA-7b-instruct (v3), un modelo de traduccion automatica desarrollado por el grupo de Machine Translation del AI Institute del Barcelona Supercomputing Center (BSC). El modelo base parte de Salamandra-7b, sobre el que se realizo un preentrenamiento continuado con datos monolingues y paralelos, seguido de un ajuste por instrucciones especifico para tareas de traduccion. Esta version GGUF ha sido cuantizada de FP16 a Q4_K_M (4 bits con K-quant medium) mediante Llama.cpp, reduciendo el peso a aproximadamente 4,85 GB.

El modelo cubre 40 idiomas mas 3 variedades, incluyendo lenguas europeas (castellano, catalan, gallego, euskera, asturiano, aragones, occitano, irlandes, gales, islandes, etc.) y no europeas como arabe, japones, hindi, coreano y chino simplificado. Esta disenado especificamente para traduccion a nivel de frase, parrafo y documento, e incorpora en esta version tareas relacionadas como traduccion con terminologia controlada, traduccion de texto estructurado (HTML, XML), posedicion de traducciones y reconocimiento de entidades nombradas.

La relevancia de esta ficha radica en que ofrece una via de despliegue local y autoalojado de un modelo de traduccion de calidad institucional, con licencia GPL-3.0 y compatibilidad con vLLM y llama.cpp, lo que facilita su integracion en pipelines de traduccion con requisitos de privacidad y aislamiento de red. Es importante senalar que el modelo no es conversacional: carece de capacidades de chat y no fue entrenado con instrucciones de dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 7.768.117.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium); el modelo original en FP16 esta disponible en el repo base |
| Idiomas soportados | 40 idiomas + 3 variedades: bg, ca, cs, cy, da, de, el, en, es, et, eu, fi, fr, ga, gl, hr, hu, it, lt, lv, mt, nl, nb, no, oc, pl, pt, ro, ru, sl, sk, sr, sv, uk, ast, an, ar, ja, hi, ko, zh, is |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (archivo `salamandraTA_7B_v3_q4_k_m.gguf`, ~4,85 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7.768 millones de parametros, derivado de Salamandra-7b mediante preentrenamiento continuado sobre datos monolingues y paralelos. Sobre esa base se aplico un ajuste por instrucciones orientado exclusivamente a tareas de traduccion, no a dialogo general. El modelo base resultante de ese preentrenamiento continuado (SalamandraTA-7b-base) no ha sido publicado y esta reservado para uso interno del BSC.

La version v3 anade capacidades especificas mas alla de la traduccion generica: traduccion con terminologia controlada, traduccion de texto estructurado (HTML, XML), posedicion y reconocimiento de entidades nombradas. La cuantizacion Q4_K_M introduce una diferencia de 1 a 2 puntos BLEU respecto al modelo en precision completa, segun indica la model card. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica a nivel de frase, parrafo y documento entre 40 idiomas y 3 variedades.
- Traduccion con terminologia controlada (terminology-aware machine translation).
- Traduccion de texto estructurado como HTML y XML.
- Posedicion de traducciones (translation post-editing).
- Reconocimiento de entidades nombradas (NER).
- Cobertura multilingue amplia: lenguas europeas minoritarias (asturiano, aragones, occitano, gales, irlandes, islandes, euskera, catalan, gallego) y lenguas no europeas (arabe, japones, hindi, coreano, chino simplificado).
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo conversacional ni de modo de razonamiento (thinking mode).
- No tiene capacidades de vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir parrafos y documentos completos entre los 40 idiomas soportados, lo que lo hace adecuado para mantener documentacion en varios idiomas de forma automatizada.
- Localizacion de sitios web y contenido HTML/XML: al soportar traduccion de texto estructurado, puede integrarse en pipelines de localizacion que procesan plantillas HTML o ficheros XML preservando el marcado.
- Posedicion en flujos de traduccion profesional: los traductores pueden usar el modelo para generar un borrador y poseditar, reduciendo el esfuerzo manual en pares de idiomas con buen rendimiento.
- Traduccion con glosarios terminologicos: en sectores como legal, medico o administrativo, el modelo permite aplicar terminologia controlada para garantizar consistencia terminologica.
- Extraccion de entidades en corpus multilingues: la capacidad de NER permite procesar textos en varios idiomas para identificar nombres propios, organizaciones y lugares en tareas de analisis documental.
- Despliegue autoalojado con requisitos de privacidad: gracias a su formato GGUF y a la guia de despliegue con llama.cpp y mt-wrapper, puede ejecutarse en infraestructura propia con aislamiento de red, ofreciendo APIs compatibles con Google Translate v2 y DeepL v2.
- Traduccion en entornos con recursos limitados: la cuantizacion Q4_K_M (~4,85 GB) permite ejecutar el modelo en GPU de consumo, facilitando su uso en estaciones de trabajo o servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que la cuantizacion Q4_K_M presenta una diferencia de 1 a 2 puntos BLEU respecto al modelo en precision completa, sin aportar cifras absolutas de BLEU ni resultados en otros conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (~4,85 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB); para despliegues de mayor throughput se pueden usar A100 o H100, aunque el modelo es pequeno para estas GPU.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), vLLM (soportado segun la model card, con ejemplo de codigo para vllm 0.7.3 y torch 2.5.1), y el wrapper mt-wrapper del BSC para APIs compatibles con Google Translate v2 y DeepL v2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SalamandraTA-7B-instruct-GGUF | 7,77 B | no disponible | 40 + 3 variedades | GPL-3.0 | GGUF (Q4_K_M) |
| Salamandra-7b (BSC) | 7 B | no disponible | multilingue europeo | no disponible en la informacion | safetensors |
| Modelos de traduccion dedicados de gran tamano (p. ej. NLLB-200) | variable | no disponible | hasta 200 idiomas | licencia especifica del modelo | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, cobertura idiomatica, licencia y formato.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para traduccion y tareas relacionadas; carece de capacidades de chat y no fue entrenado con instrucciones conversacionales.
- Puede contener sesgos u otras distorsiones no intencionadas, segun advierte la propia model card.
- Riesgo de alucinacion en traducciones de textos ambiguos o con terminologia muy especializada; se recomienda posedicion o validacion humana en contextos criticos.
- La cuantizacion Q4_K_M implica una perdida de 1 a 2 puntos BLEU respecto al modelo en precision completa.
- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial es posible, pero las obras derivadas distribuidas deben compartirse bajo la misma licencia. Es necesario revisar la compatibilidad con el producto o servicio antes de integrarlo.
- El modelo base SalamandraTA-7b-base no esta publicado y esta reservado para uso interno del BSC, lo que limita la reproducibilidad del entrenamiento.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentos muy largos.
- La responsabilidad de mitigar riesgos y cumplir la normativa aplicable sobre IA recae en los terceros que desplieguen el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BSC-LT/salamandraTA-7B-instruct-GGUF
- Modelo base (v3): https://huggingface.co/BSC-LT/salamandraTA-7b-instruct
- Salamandra-7b: https://huggingface.co/BSC-LT/salamandra-7b
- Rama v1 del repositorio GGUF: https://huggingface.co/BSC-LT/salamandraTA-7B-instruct-GGUF/tree/v1
- Guia de despliegue autoalojado (ingles): https://huggingface.co/BSC-LT/salamandraTA-7B-instruct-GGUF/blob/main/DEPLOYMENT.md
- Guia de despliegue autoalojado (catalan): https://huggingface.co/BSC-LT/salamandraTA-7B-instruct-GGUF/blob/main/DEPLOYMENT.ca.md
- Repositorio mt-wrapper: https://github.com/langtech-bsc/mt-wrapper
- Llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de vLLM: https://docs.vllm.ai/en/stable/models/engine_args.html
- Proyecto Aina: https://projecteaina.cat/
- Proyecto ILENIA: https://proyectoilenia.es/
