# cortex-ai-nova/Tendo-plus-plus

## Resumen

Tendo++ es un modelo de lenguaje trilingue (kazajo, ruso e ingles) desarrollado por cortex-ai-nova, obtenido mediante ajuste fino del modelo base Qwen/Qwen3.5-2B. Su proposito principal es aumentar la presencia de kazajo en modelos compactos: el autor fija un objetivo de aproximadamente un 35 % de kazajo en la mezcla de entrenamiento, manteniendo ruso e ingles utiles para conversacion, traduccion, resumenes y tareas basicas de codigo y matematicas.

El ajuste se realizo con LoRA (rsLoRA, r=32, alpha=32) posteriormente fusionado en el modelo base, con 1.550 pasos de optimizacion (2 epocas x 775), 12.834 ejemplos de entrenamiento y 500 de evaluacion, empaquetados en 3.098 filas, sobre una NVIDIA T4. El modelo se publica con licencia Apache 2.0 y pesos en safetensors bajo la etiqueta custom_code, con un tamano de repositorio de 4,7 GB.

Su relevancia radica en cubrir un hueco poco atendido: asistentes pequenos que funcionen en hardware modesto y que traten el kazajo como lengua de primera clase, con dominios adicionales (finanzas, legal, medico, ciberseguridad, atencion al cliente) incorporados a traves de conjuntos de datos de instruccion. La etiqueta de pipeline declarada es image-text-to-text, aunque la model card lo describe como modelo de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B, ajustado con LoRA/rsLoRA y fusionado; etiqueta custom_code |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | kk (kazajo), ru (ruso), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta con LoRA en configuracion rsLoRA (r=32, alpha=32), que se fusiona despues en el modelo base. El entrenamiento consta de 1.550 pasos de optimizacion (2 epocas de 775 pasos), con 12.834 ejemplos de entrenamiento y 500 de evaluacion empaquetados en 3.098 filas. Se utilizo AdamW de 8 bits, tasa de aprendizaje 1e-4 con planificador coseno, weight decay 0.01, NEFTune con valor 5, parada temprana y calculo de la perdida unicamente sobre las respuestas del asistente, en una NVIDIA T4.

La mezcla de datos abarca decenas de conjuntos de instruccion y conversacion: kazajo (AmanMussa/kazakh-instruction-v2, saillab/alpaca-kazakh-cleaned, issai/kazqad, issai/kazparc), ruso (IlyaGusev/ru_turbo_saiga, saiga_scored, gazeta), multilingue (CohereLabs/aya_dataset, aya_collection_language_split, Helsinki-NLP/opus-100), genericos de instruccion y dialogo (smoltalk, tulu-3-sft-mixture, oasst2, no_robots, dolly-15k, Magpie, FineTome-100k, OpenHermes-2.5, OpenThoughts3-1.2M), matematicas (gsm8k, OpenMathInstruct-2, NuminaMath-CoT/TIR, MetaMathQA, orca-math, MathInstruct), codigo (Magicoder, OpenCodeInstruct, CodeAlpaca, evol-codealpaca, mbpp), y dominios verticales (finance-alpaca, Finance-Instruct-500k, open-australian-legal-qa, Trendyol Cybersecurity, medical-o1-reasoning-SFT, ChatDoctor, medmcqa, PubMedQA), ademas de resumen y atencion al cliente (xlsum, dialogsum, Bitext customer-support, squad, trivia_qa). La model card no detalla el numero total de tokens ni el proceso de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en kazajo, ruso e ingles.
- Traduccion con el kazajo como par, en ambos sentidos.
- Resumen de articulos y dialogos (cocido con xlsum y dialogsum).
- Respuesta a preguntas y QA de conocimiento (squad, trivia_qa).
- Razonamiento de nivel escolar, matematicas y logica basica.
- Generacion de codigo sencillo en Python y otros lenguajes.
- Redaccion de cartas, mensajes y felicitaciones.
- Conocimiento de instruccion vertical: finanzas, legal, medico, ciberseguridad y atencion al cliente.
- Prototipado de sistemas de atencion al cliente.
- Uso en investigacion sobre modelos de lengua kazaja.
- No se mencionan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think); la model card no las confirma.

## Casos de uso

- Atencion al cliente en kazajo y ruso: el modelo se ha entrenado con bitext customer-support y datos de dialogo, por lo que puede gestionar conversaciones multi-turno de soporte en los idiomas de la region; la longitud de contexto no esta publicada, asi que conviene validar el comportamiento con historiales largos.
- Traduccion kazajo-ruso-ingles: incluye opus-100 y aya en la mezcla, lo que permite usarlo como traductor borrador en flujos internos o pipelines de contenido, con revision humana obligatoria.
- Resumen de noticias y actas en kazajo: entrenado con xlsum y dialogsum, sirve para condensar articulos o transcripciones; util en redacciones y equipos administrativos de la region.
- Asistente educativo de matematicas escolares: datasets como gsm8k, MetaMathQA y OpenMathInstruct-2 lo habilitan para resolver problemas de nivel escolar y explicar pasos, con verificacion humana de resultados.
- Prototipado de chatbots verticales: dispone de datos de finanzas, legal, medicina y ciberseguridad, por lo que es adecuado para maquetas y demostraciones de asistentes especializados antes de pasar a un modelo mayor.
- Generacion de codigo auxiliar: entrenado con Magicoder, CodeAlpaca y mbpp, puede escribir scripts sencillos en Python y explicar fragmentos, util para tareas de automatizacion de baja criticidad.
- Investigacion en modelos kazajos compactos: el diseno (LoRA sobre Qwen3.5-2B, mezcla con objetivo de ~35 % de kazajo) sirve como linea base reproducible para experimentos academicos en lenguas de Asia Central.
- Redaccion asistida de correspondencia oficial: permite borrar cartas y comunicaciones en kazajo, ruso o ingles; conveniente en administraciones publicas y pymes que trabajan en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que la calidad aun no se ha comparado con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no declara numero verificado de parametros y no publica cuantizaciones cuantificadas. El repositorio ocupa 4,7 GB en safetensors.
- GPU recomendadas: el autor indica que el ajuste se hizo en una NVIDIA T4 y que el objetivo es que funcione en hardware modesto; no se listan GPU de inferencia concretas.
- Cabe en GPU de consumo: no confirmado, aunque el caracter compacto del modelo base (Qwen3.5-2B) apunta a que es viable en tarjetas de gama media si se cuantiza; el autor no lo verifica.
- Opciones de despliegue: transformers con custom_code; el autor no publica variantes GGUF ni configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tendo-plus-plus | No disponible | No disponible | kk, ru, en | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (modelo base) | ~2.000 millones (segun nombre) | No disponible en la informacion | Multilingue general | Apache 2.0 | Hugging Face |
| Alternativas especificas en kazajo | No disponible | No disponible | — | — | — |

No se dispone en la informacion proporcionada de resultados de rendimiento para comparar Tendo++ con el modelo base ni con otros modelos kazajos.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte que puede afirmar hechos falsos con seguridad.
- Errores gramaticales en kazajo y mezcla de idiomas (kazajo con ruso) posibles.
- Parte de los datos de entrenamiento procede de traduccion automatica o generacion por modelos, lo que introduce ruido y sesgos.
- No debe usarse para decisiones medicas, legales o financieras; aunque la mezcla incluya datasets de esos dominios, el autor lo desaconseja explicitamente.
- Sin ajuste ni pruebas de seguridad dedicadas.
- Calidad no comparada con el modelo base: no hay evaluaciones cuantitativas publicadas.
- Longitud de contexto no especificada: limita el uso en tareas con entradas largas sin validacion previa.
- Etiqueta de pipeline image-text-to-text en los metadatos, lo que puede confundir en herramientas que autoseleccion Agua la tarea; la model card describe un modelo de texto.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion de seguridad y la dependencia del modelo base Qwen3.5-2B desaconsejan desplegarlo sin guardarrailes adicionales.
- Repositorio sin descargas ni likes ni cambios desde su creacion el 24 de diciembre de 2026: se trata de un modelo recien publicado, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/Tendo-plus-plus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Datasets citados (seleccion): https://huggingface.co/datasets/AmanMussa/kazakh-instruction-v2, https://huggingface.co/datasets/saillab/alpaca-kazakh-cleaned, https://huggingface.co/datasets/issai/kazqad, https://huggingface.co/datasets/issai/kazparc, https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/Helsinki-NLP/opus-100
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
