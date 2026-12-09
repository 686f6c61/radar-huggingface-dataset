# mradermacher/EuroLLM1.5-9B-Base-i1-GGUF

## Resumen

EuroLLM1.5-9B-Base-i1-GGUF es la version cuantizada en formato GGUF del modelo base EuroLLM1.5-9B-Base, desarrollado originalmente por el proyecto utter-project (consorcio europeo EuroLLM). Esta publicacion corre a cargo de mradermacher, un conocido creador de cuantizaciones en la comunidad de llama.cpp, que aplica cuantizacion con imatrix (importance matrix) para preservar la calidad del modelo original en tamanos reducidos. El objetivo del modelo base es ofrecer un LLM multilingue de cobertura europea amplia, cubriendo las 24 lenguas oficiales de la UE mas otros idiomas relevantes.

El modelo cuenta con 9.152.319.488 parametros (aproximadamente 9,15 mil millones) y esta disenado como modelo base, es decir, sin ajuste de instrucciones ni alineamiento conversacional (no es un modelo instruct). Su relevancia radica en dos factores: por un lado, la cobertura linguistica europea (incluyendo idiomas de bajos recursos como gaélico, maltes, esloveno, estonio o lituano) y, por otro, la disponibilidad de cuantizaciones GGUF que permiten ejecutarlo en hardware de consumo mediante llama.cpp u Ollama.

Esta publicacion concreta ofrece 26 variantes de cuantizacion, desde IQ1_S (2,4 GB) hasta Q6_K (7,6 GB), lo que permite desplegar el modelo en GPUs consumer con 4-8 GB de VRAM. La licencia Apache 2.0 facilita su uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base, no instruct) |
| Parametros totales | 9.152.319.488 (~9,15 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base original |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer decoder-only de 9,15 mil millones de parametros. El repositorio corresponde exclusivamente a la cuantizacion GGUF; los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) pertenecen a la model card del modelo base utter-project/EuroLLM1.5-9B-Base, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion: mradermacher utiliza cuantizacion con imatrix (importance matrix), un metodo que calcula la importancia de cada tensor mediante un corpus de calibracion y ajusta la cuantizacion para minimizar la perdida de perplejidad. Las variantes i1 (IQ-quants) suelen superar en calidad a las cuantizaciones estaticas de tamano equivalente. El repositorio incluye tambien el fichero imatrix original (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto autoregresiva en 35 idiomas, con enfasis en lenguas europeas (incluidas las 24 oficiales de la UE mas catalan, gallego, euskera no incluido, y otras).
- Capacidad de modelado de lenguaje base: completado de texto, continuacion de documentos, generacion condicionada por prompt.
- Multilingueidad amplia: cobertura de idiomas de bajos recursos como gaélico (ga), maltes (mt), esloveno (sl), estonio (et), lituano (lt) y letón (lv).
- Capacidad de servir como base para fine-tuning en tareas downstream (clasificacion, extraccion, generacion especializada).
- No dispone de modo instruct ni de etiquetas think: es un modelo base sin alineamiento conversacional.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico (propio de modelos instruct).
- No se documenta soporte de vision, audio ni otras modalidades.

## Casos de uso

- Fine-tuning para lenguas europeas de bajos recursos: el modelo base puede ajustarse con datasets especificos para gaélico, maltes o esloveno, tareas donde los LLM mayoritarios tienen cobertura limitada, aprovechando su entrenamiento multilingue previo.
- Generacion de texto y completado en produccion editorial: uso como motor de continuacion o reescritura en 35 idiomas, desplegado con llama.cpp en servidores modestos gracias a las cuantizaciones de 4-5 GB.
- Investigacion linguistica comparada: analisis de competencia multilingue en un unico modelo de 9B, util para estudiar sesgos y calidad por idioma sin depender de APIs externas.
- Base para modelos instruct especializados: partir de esta cuantizacion para experimentar con LoRA o QLoRA en entornos con VRAM limitada (una RTX 4090 puede alojar la variante Q4_K_M de 5,7 GB y dejar espacio para adaptadores).
- Despliegue en edge o entornos sin conectividad: la variante IQ2_M (3,4 GB) permite ejecutar el modelo en dispositivos con 4-6 GB de RAM/VRAM, util para aplicaciones offline en kioscos o dispositivos empotrados.
- Prototipado rapido de pipelines NLP: usar el modelo como componente de generacion en demos y pruebas de concepto antes de invertir en modelos mayores, con la ventaja de la licencia Apache 2.0.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye 26 variantes y el fichero imatrix, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en la calidad multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio de cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes; los datos de rendimiento corresponderian a la model card del modelo base utter-project/EuroLLM1.5-9B-Base, no incluida en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): IQ1_S ~2,4 GB; IQ2_M ~3,4 GB; IQ3_M ~4,4 GB; Q4_K_M ~5,7 GB; Q5_K_M ~6,6 GB; Q6_K ~7,6 GB. Anadir 0,5-2 GB adicionales para KV cache segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para las variantes mayores; A100/H100 para despliegues de alta concurrencia con el modelo sin cuantizar en safetensors.
- Cabe en GPU consumer: si. La variante Q4_K_M (5,7 GB) funciona en GPUs de 8 GB; IQ2_M (3,4 GB) en GPUs de 4-6 GB; las variantes IQ1 requieren ~3 GB.
- Opciones de despliegue: llama.cpp (referencia para GGUF), Ollama, LM Studio, text-generation-webui, koboldcpp. Para el modelo base sin cuantizar: vLLM, TGI, transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EuroLLM1.5-9B-Base (esta ficha, GGUF) | 9,15 B | no disponible | 35 | Apache 2.0 | GGUF |
| EuroLLM-9B (version anterior) | ~9 B | no disponible | 24 UE + otros | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B | 8,03 B | 128 K | ~8 principales | Llama 3.1 Community | safetensors, GGUF |
| Mistral 7B v0.3 | 7,24 B | 32 K | ~5 principales | Apache 2.0 | safetensors, GGUF |
| Salamandra 7B (BSC) | 7 B | 8 K | 35 europeos | Apache 2.0 | safetensors, GGUF |

La ventaja diferencial de EuroLLM1.5-9B frente a Llama 3.1 8B o Mistral 7B es la cobertura de 35 idiomas con enfasis en lenguas europeas de bajos recursos; su desventaja es que es un modelo base sin alineamiento instruct y con menos datos publicos de benchmarks. Salamandra 7B (BSC) es el competidor mas directo en el nicho europeo multilingue.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni mantiene conversaciones multi-turno; requiere fine-tuning para tareas de instruccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; al no estar alineado, puede generar contenido factualmente incorrecto sin senales de calibracion.
- Sesgos potenciales derivados de los datos de entrenamiento, no documentados en la informacion disponible; la cobertura desigual entre idiomas puede amplificar sesgos en lenguas de bajos recursos.
- Longitud de contexto no especificada en esta ficha; verificar en la model card del modelo base antes de usarlo con documentos largos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar la licencia y condiciones del modelo base utter-project/EuroLLM1.5-9B-Base, que puede incluir clausulas de acceso (gated) adicionales.
- Las cuantizaciones de baja calidad (IQ1_S, IQ2_XXS, Q2_K_S) degradan notablemente la perplejidad; el propio autor las etiqueta como "for the desperate" o "very low quality". Para produccion se recomienda Q4_K_M o superior.
- El rendimiento en idiomas no europeos (zh, ru, ko, ja, ar, hi) puede ser inferior al de modelos nativos de esos idiomas, ya que el foco del entrenamiento es europeo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/EuroLLM1.5-9B-Base-i1-GGUF
- Modelo base: https://huggingface.co/utter-project/EuroLLM1.5-9B-Base
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/EuroLLM1.5-9B-Base-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#EuroLLM1.5-9B-Base-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
