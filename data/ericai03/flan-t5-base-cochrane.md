# EricAI03/flan-t5-base-cochrane

## Resumen

flan-t5-base-cochrane es un ajuste fino supervisado de google/flan-t5-base, publicado por el usuario EricAI03, orientado a la simplificacion de resumenes de revisiones sistematicas biomedicas a lenguaje llano para publico general. El modelo parte de la arquitectura encoder-decoder T5 de Google, con 247.577.856 parametros totales, y se ha entrenado sobre el dataset GEM/cochrane-simplification, un corpus paralelo de abstracts tecnicos de la Cochrane Library y sus versiones en lenguaje sencillo.

La relevancia del modelo es acotada pero concreta: cubre una tarea de nicho (simplificacion de texto medico) donde los modelos generalistas suelen producir salidas demasiado tecnicas o excesivamente libres. Al ser un T5-base, su huella es minima (repo de 1,0 GB en safetensors) y puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace adecuado para prototipos y pipelines de divulgacion cientifica de bajo coste.

Se trata de un modelo pequeno, sin informacion publicada sobre composicion del dataset, numero de tokens de entrenamiento ni proceso de alineacion. La model card esta generada automaticamente y deja varias secciones sin completar, por lo que la evaluacion debe apoyarse en las metricas declaradas (SARI 37,28 y BLEU 14,52 en el conjunto de evaluacion) y en las limitaciones propias de un T5-base ajustado con 4 epocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), base |
| Parametros totales | 247.577.856 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrada truncada a 512 tokens en el ejemplo de uso; salida con max_new_tokens=384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion a 8 y 4 bits via herramientas externas, no documentado por el autor) |
| Idiomas soportados | no disponible (el dataset de origen es en ingles; no se declaran idiomas en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/flan-t5-base, un transformer encoder-decoder con atencion completa y mecanismo de relative position bias propio de la familia T5. FLAN-T5-base incorpora instruccion-tuning previo sobre una mezcla de tareas de NLP, lo que explica que el autor indique la necesidad de anteponer el prefijo de instruccion "Simplify the following medical abstract for a general audience:\n\n" en cada inferencia. El ajuste se realiza sobre el dataset GEM/cochrane-simplification, que empareja abstracts tecnicos de revisiones sistematicas Cochrane con sus resumenes en lenguaje llano.

Los hiperparametros documentados son: learning rate 1e-4, batch de entrenamiento efectivo 32 (batch 8 con acumulacion de gradientes de 4), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal, 4 epocas y semilla 42. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; por el tipo de tarea y el framework (Trainer de Transformers) se trata de aprendizaje supervisado estandar sobre pares abstract-resumen. Las versiones de framework declaradas son Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Simplificacion de texto biomedico: convierte abstracts tecnicos de revisiones sistematicas en resumenes en lenguaje llano.
- Generacion de resumenes extractivos y abstractivos en el dominio medico, con control de longitud via max_new_tokens.
- Generacion condicionada por instruccion (prefijo textual), herencia del instruction-tuning de FLAN-T5.
- Decodificacion con beam search (num_beams=4) y penalizacion de n-gramas repetidos (no_repeat_ngram_size=3) segun el ejemplo del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta disenado para ello.
- Capacidades multilingues: no declaradas; el corpus de entrenamiento es en ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Divulgacion cientifica en portales de salud: el modelo recibe el abstract de una revision Cochrane y devuelve un resumen en lenguaje llano que puede publicarse como capa divulgativa, reduciendo el trabajo editorial manual.
- Generacion de fichas para pacientes: a partir de abstracts sobre intervenciones clinicas, producir textos de lectura facil para paneles informativos en hospitales o webs de asociaciones de pacientes.
- Preprocesado en pipelines de revision sistematica: simplificar automaticamente los abstracts recuperados en busquedas bibliograficas para triaje rapido por revisores no especialistas.
- Prototipado de asistentes de salud de bajo coste: al caber en CPU y en GPUs de consumo, sirve para demos y pruebas de concepto antes de escalar a modelos mayores.
- Enriquecimiento de bases de datos biomedicas: generar una version simplificada por registro en repositorios tipo PubMed o Cochrane para habilitar busqueda semantica sobre lenguaje natural.
- Educacion sanitaria: producir material docente simplificado a partir de literatura tecnica para cursos de grado o formacion de cuidadores.
- Normalizacion de lenguaje en comunicacion interna: adaptar resumenes tecnicos a boletines internos de hospitales o autoridades sanitarias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas adicionales; los datos provienen de la tabla de entrenamiento de la model card):

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 | Epoca 4 (final) |
|---|---|---|---|---|
| Validation loss | 2,0561 | 2,0212 | 2,0017 | 1,9983 |
| SARI | 36,97 | 37,50 | 37,52 | 37,28 |
| BLEU | 13,77 | 14,56 | 14,73 | 14,52 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para pesos (247,6 M de parametros) mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En FP16/BF16: alrededor de 0,5 GB de pesos, ejecutable en GPUs integradas y en CPU.
- En cuantizacion de 8 bits: ~0,25 GB; en 4 bits: ~0,13 GB (no documentado por el autor, estimacion a partir del numero de parametros).
- GPU recomendadas: cualquier GPU moderna; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. Tambien funciona en CPU con latencias aceptables para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs dedicadas de los ultimos 10 anos y en muchas integradas.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (tag endpoints_compatible), y conversion a ONNX o GGUF mediante herramientas externas (no documentada por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flan-t5-base-cochrane | 247,6 M | no disponible (entrada truncada a 512) | Simplificacion medica | apache-2.0 | Hugging Face |
| google/flan-t5-base | 247,6 M | 512 tokens | Generacion text2text general | apache-2.0 | Hugging Face |
| google/t5-base | 220 M | 512 tokens | Generacion text2text general | apache-2.0 | Hugging Face |
| Modelos de simplificacion medica de mayor tamano (p. ej. variantes de 1-3 B) | no disponible | no disponible | Simplificacion medica | variable | variable |

La comparativa con alternativas especificas de simplificacion medica no esta disponible en la informacion proporcionada; los unicos puntos de referencia solidos son el modelo base y t5-base, ambos de proposito general y sin ajuste en el dominio Cochrane.

## Limitaciones y advertencias

- Modelo de 247,6 M de parametros: la calidad de simplificacion esta acotada por la capacidad del T5-base; es previsible una fidelidad limitada en abstracts largos o con terminologia muy especializada.
- Riesgo de alucinacion y de omision de matices clinicos: al reescribir contenido medico, puede introducir imprecisiones o perder salvedades relevantes; requiere revision humana antes de cualquier uso publico.
- Sesgos: no documentados por el autor; el dataset Cochrane tiene sesgo hacia temas y poblaciones cubiertos por revisiones sistematicas, y el modelo hereda los sesgos de FLAN-T5.
- Idioma: el entrenamiento es en ingles; no se declara soporte de castellano ni de otros idiomas, por lo que su uso en espanol no esta validado.
- Contexto: la entrada se trunca a 512 tokens en el ejemplo del autor; abstracts mas largos pueden perder informacion.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre procedencia y composicion exacta del dataset de entrenamiento.
- Model card incompleta: secciones de descripcion, datos de entrenamiento y limitaciones estan sin completar ("More information needed"), lo que dificulta la reproducibilidad.
- No apto para uso clinico directo: no debe emplearse para decisiones diagnosticas o terapeuticas sin validacion especifica y supervision medica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EricAI03/flan-t5-base-cochrane
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset de entrenamiento: https://huggingface.co/datasets/GEM/cochrane-simplification
- Repositorio GEM benchmark: no disponible en la informacion proporcionada
- Paper de FLAN-T5: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
