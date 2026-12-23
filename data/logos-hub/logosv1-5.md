# LOGOS-Hub/LOGOSv1.5

## Resumen

LOGOS v1.5 (Language Of Generative Objects in Science) es un modelo de lenguaje cientifico de tipo mixture-of-experts desarrollado por LOGOS-Hub, construido como ajuste fino de Qwen/Qwen3.5-35B-A3B. Su objetivo es unificar lenguaje natural y "lenguaje cientifico" (secuencias de proteinas, moleculas pequenas, reacciones quimicas, materiales, DNA y RNA) en un unico vocabulario y un unico conjunto de parametros, de modo que un solo modelo pueda igualar a modelos especialistas en tareas de secuencias cientificas sin perder sus capacidades generales de lenguaje.

El modelo cuenta con 35.107.181.936 parametros totales segun los metadatos del Hub y se distribuye en formato safetensors con un repositorio de 70,2 GB. La model card indica que el entrenamiento de pre-entrenamiento se realizo sobre dos corpus que suman 394,38 mil millones de tokens (250B de corpus general y 144,38B de corpus cientifico), con cuatro flujos de datos y un ajuste fino conjunto posterior.

Es relevante ahora porque propone una alternativa a la fragmentacion actual entre modelos de lenguaje generales y modelos especializados en biologia o quimica: en lugar de encadenar varios modelos, LOGOS v1.5 pretende resolver tanto preguntas cientificas en lenguaje natural como tareas de modelado de secuencias dentro de la misma arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts autoregresiva (arquitectura Qwen3.5, tag `qwen3_5_moe`) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LOGOS v1.5 se basa en Qwen/Qwen3.5-35B-A3B, un modelo autoregresivo de tipo mixture-of-experts, y hereda su arquitectura. La innovacion principal no esta en el bloque transformer sino en la representacion: el modelo comparte un unico vocabulario entre secuencias cientificas y texto natural, y emplea tokens de frontera para delimitar entidades cientificas incrustadas en prosa. La gramatica cientifica unificada de LOGOS v1, que cubria proteinas, moleculas pequenas, reacciones quimicas y materiales, se amplia en v1.5 para incluir DNA y RNA.

El pre-entrenamiento utiliza dos corpus que suman 394,38 mil millones de tokens. El corpus general (250B tokens) se compone de matematicas (35,1%), texto general (30,8%), codigo (22,3%), STEM (8,4%) y otras fuentes (3,4%). El corpus cientifico (144,38B tokens) incluye pares pregunta-respuesta cientificos (35,2%), entidades cientificas (33,7%), descripciones de objetos (25,6%) y articulos cientificos (5,5%). Sobre esos datos se construyen cuatro flujos de pre-entrenamiento: texto general, secuencias cientificas nativas, un flujo de Q&A (prompt en lenguaje natural, seguido de enunciados en gramatica LOGOS y una respuesta en texto plano o estructurado) y un flujo de texto libre con entidades cientificas marcadas mediante tokens de frontera. Tras el pre-entrenamiento se aplica un ajuste fino conjunto. No se detalla en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles con capacidades generales de lenguaje heredadas de Qwen3.5-35B-A3B.
- Modelado de secuencias biologicas y quimicas en gramatica LOGOS: proteinas, anticuerpos, moleculas pequenas, reacciones quimicas (incluida retrosintesis), materiales, DNA y RNA.
- Razonamiento cientifico en lenguaje natural, con la hipotesis de que los patrones aprendidos en secuencias cientificas mejoran la respuesta a preguntas cientificas formuladas en texto.
- Traduccion implicita entre lenguaje natural y lenguaje cientifico mediante ejemplos emparejados en el entrenamiento.
- Plantillas de tareas cientifico-linguisticas (seis tareas documentadas en la seccion 3.1 del informe tecnico), con campos como `{protein_sequence}` que se sustituyen por la secuencia correspondiente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion y generacion de proteinas: el modelo puede recibir una secuencia en gramatica LOGOS y generar variantes o describir propiedades en lenguaje natural, aprovechando el entrenamiento conjunto sobre secuencias nativas y pares Q&A cientificos.
- Diseno asistido de anticuerpos: con las tareas de secuencias de anticuerpos incluidas en la gramatica, se puede usar para proponer secuencias candidatas y acompanarlas de una justificacion textual, reduciendo el salto entre el modelo generativo y el informe biologico.
- Retrosintesis y planificacion de rutas quimicas: el modelo cubre reacciones quimicas y retrosintesis dentro de la misma gramatica que las moleculas, lo que permite plantear una molecula objetivo y obtener rutas sinteticas expresadas en el mismo lenguaje estructurado.
- Analisis de DNA y RNA: la ampliacion de la gramatica a acidos nucleicos en v1.5 permite tareas de modelado de secuencias genomicas y transcripcionales junto a preguntas en lenguaje natural sobre esas secuencias.
- Descubrimiento de materiales: el modelo puede generar y comparar representaciones de materiales en gramatica LOGOS, apoyandose en el 25,6% del corpus cientifico dedicado a descripciones de objetos.
- Asistente de literatura cientifica: con el 5,5% del corpus cientifico compuesto por articulos y el flujo de texto libre con entidades marcadas, el modelo puede responder preguntas sobre articulos y extraer entidades cientificas citadas en prosa.
- Evaluacion comparativa frente a especialistas: util como linea base unica para medir si un modelo generalista iguala a modelos especializados en tareas de secuencias, tal como plantea el informe tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card hace referencia a una seccion de evaluacion y a un informe tecnico (arXiv:2612.37338), pero los valores numericos no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35,1 mil millones de parametros totales, en precision bf16 los pesos ocuparian aproximadamente 70 GB, lo que coincide con el tamano del repositorio (70,2 GB); en cuantizacion de 8 bits rondaria los 35 GB y en 4 bits unos 18 GB, aunque estas cifras son estimaciones basadas en el numero de parametros y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, un despliegue en bf16 requeriria GPUs de clase A100/H100 de 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible. En cuantizacion de 4 bits podria aproximarse a GPUs de 24 GB, pero no hay confirmacion del autor ni de la comunidad.
- Opciones de despliegue: no disponible. Al ser un modelo safetensors basado en Qwen3.5 MoE, seria compatible con frameworks que soporten esa arquitectura (vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF), pero no se documenta en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOGOS v1.5 | 35,1B (MoE) | no disponible | Lenguaje cientifico unificado (proteinas, moleculas, DNA/RNA, materiales) + texto | cc-by-4.0 | Hugging Face (LOGOS-Hub/LOGOSv1.5) |
| LOGOS v1 (LOGOS-8B) | 8B (aproximado, segun nombre) | no disponible | Gramatica cientifica unificada para proteinas, moleculas, reacciones y materiales | no disponible | Hugging Face (LOGOS-Hub/LOGOS-8B) |
| Qwen/Qwen3.5-35B-A3B | 35B (MoE) | no disponible | Modelo base generalista de lenguaje | no disponible | Hugging Face |

La comparativa con modelos especialistas externos (por ejemplo, modelos de proteinas o de retrosintesis) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se declara soporte multilingue.
- Riesgo de alucinacion en respuestas cientificas: no se documentan tasas de error ni evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base Qwen3.5-35B-A3B, cuya licencia no se detalla en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.
- No se publican datos de cuantizacion, contexto maximo, parametros activos ni benchmarks en la informacion disponible, lo que dificulta estimar costes de despliegue y rendimiento real.
- Al ser un ajuste fino sobre Qwen3.5-35B-A3B, hereda las limitaciones del modelo base, que no se detallan aqui.
- La gramatica cientifica LOGOS requiere usar plantillas y tokens de frontera especificos; un uso fuera de esas plantillas puede degradar la calidad de las salidas.

## Enlaces

- Hugging Face: https://huggingface.co/LOGOS-Hub/LOGOSv1.5
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.37338
- Repositorio GitHub: https://github.com/LOGOS-Hub/LOGOS-v1.5
- Modelo predecesor LOGOS v1 (8B): https://huggingface.co/LOGOS-Hub/LOGOS-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
