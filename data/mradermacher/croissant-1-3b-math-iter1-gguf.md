# mradermacher/Croissant-1.3B-Math-iter1-GGUF

## Resumen

Croissant-1.3B-Math-iter1-GGUF es la version cuantizada en formato GGUF del modelo Croissant-1.3B-Math-iter1, un modelo de lenguaje de 1.345 millones de parametros especializado en matematicas y desarrollado originalmente por AdrienB134. Esta version ha sido generada por mradermacher, un conocido creador de cuantizaciones GGUF, y esta pensada para su uso con llama.cpp y otras herramientas compatibles con este formato.

El modelo parte de una arquitectura transformer tipo Llama, con 1.345.423.360 parametros totales, y ha sido entrenado mediante SFT (supervised fine-tuning) utilizando las librerias unsloth y trl, segun los tags de la model card. Su especializacion declarada es el razonamiento matematico, lo que lo hace relevante para tareas de resolucion de problemas numericos en entornos con recursos limitados.

La relevancia actual de esta ficha radica en que ofrece una via sencilla para desplegar un modelo pequeno y especializado en matematicas en hardware de consumo, gracias a las multiples cuantizaciones disponibles (desde Q2_K de 0,7 GB hasta f16 de 2,8 GB). El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado del modelo base Croissant-1.3B-Math-iter1) |
| Parametros totales | 1.345.423.360 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Croissant-1.3B-Math-iter1 sigue una arquitectura transformer de tipo Llama, con 1.345 millones de parametros. Segun los tags de la model card, el entrenamiento se realizo mediante SFT (supervised fine-tuning) utilizando las herramientas unsloth y trl, lo que sugiere un proceso de ajuste supervisado sobre un modelo preentrenado, orientado especificamente a tareas matematicas.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio GGUF no incluye estos detalles, y la informacion proporcionada no permite confirmarlos. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con especial enfasis en razonamiento matematico y resolucion de problemas numericos.
- Entrenamiento mediante SFT orientado a tareas de matematicas, segun la denominacion del modelo.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con text-generation-inference y transformers.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Resolucion de problemas matematicos en entornos educativos: el modelo puede generar explicaciones paso a paso de ejercicios aritmeticos y algebraicos, aprovechando su ajuste especifico en matematicas y su bajo requisito de hardware.
- Asistente de estudio offline: al caber en cuantizaciones de menos de 1 GB, puede desplegarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, ofreciendo ayuda matematica sin conexion.
- Prototipado rapido de aplicaciones de razonamiento numerico: los desarrolladores pueden integrar el modelo en pipelines de prueba gracias a su compatibilidad con text-generation-inference y su licencia Apache 2.0.
- Generacion de problemas matematicos sinteticos: util para crear datasets de entrenamiento o ejercicios de practica, dado su ajuste en el dominio.
- Filtrado y clasificacion de contenido numerico: el modelo puede procesar y etiquetar expresiones o resultados matematicos en tareas de preprocesamiento.
- Educacion asistida por ordenador en aulas con recursos limitados: su reducido tamano permite desplegarlo en Raspberry Pi o mini-PCs con cuantizaciones Q2_K o Q3_K.
- Evaluacion comparativa de cuantizaciones: sirve como caso de estudio para medir la degradacion de calidad matematica entre Q2_K y Q8_0 en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB (Q2_K) hasta 2,8 GB (f16), segun la tabla de cuantizaciones de la model card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; para f16 se recomienda al menos 4 GB. No se requieren A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun tags), transformers con soporte GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Croissant-1.3B-Math-iter1-GGUF | 1.345 M | no disponible | Apache 2.0 | GGUF | Especializado en matematicas, solo ingles |
| Qwen2.5-Math-1.5B | 1.500 M | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Especializado en matematicas, multilingue |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Proposito general, no especializado en matematicas |

La comparativa con Qwen2.5-Math-1.5B y TinyLlama-1.1B se ofrece como referencia de categoria (modelos de ~1-1,5B parametros), pero no se dispone de datos de rendimiento del modelo Croissant para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un modelo de 1.345 millones de parametros, su capacidad de razonamiento complejo es limitada en comparacion con modelos de mayor tamano; es probable que falle en problemas matematicos de nivel avanzado.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos, especialmente en pasos intermedios de calculo.
- No se documentan sesgos conocidos, pero al entrenarse presumiblemente con datos en ingles puede heredar sesgos de esos corpus.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad en tareas matematicas, donde la precision numerica es critica; se recomienda Q5_K_M o superior para uso serio.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de despliegues con conversaciones largas.
- No se han publicado evaluaciones independientes de calidad; el modelo tiene muy pocas descargas (48) y cero likes, lo que sugiere escasa validacion por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Croissant-1.3B-Math-iter1-GGUF
- Modelo base: https://huggingface.co/AdrienB134/Croissant-1.3B-Math-iter1
- Pagina de conveniencia de cuantizaciones: https://hf.tst.eu/model#Croissant-1.3B-Math-iter1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
