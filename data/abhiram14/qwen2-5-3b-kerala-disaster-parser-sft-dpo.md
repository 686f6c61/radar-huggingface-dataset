# Abhiram14/qwen2.5-3b-kerala-disaster-parser-sft-dpo

## Resumen

El modelo `Abhiram14/qwen2.5-3b-kerala-disaster-parser-sft-dpo` es un adaptador QLoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo desarrolla el usuario Abhiram14 y su proposito es convertir informes de desastres redactados en manglish (malayalam transliterado al alfabeto latino), malayalam en Unicode y variedades de ingles de Kerala en JSON estricto y estructurado. Resuelve un problema muy concreto: la extraccion de entidades e incidentes a partir de mensajes informales en redes sociales o canales de mensajeria durante episodios de monzon y catastrofes en Kerala.

El entrenamiento sigue una pipeline de dos etapas, SFT seguido de DPO, sobre el modelo instruct de Qwen2.5 de 3.000 millones de parametros. El adaptador pesa aproximadamente 0,2 GB, lo que indica que solo se publican los pesos del adaptador y no una fusion completa del modelo. La licencia declarada es Apache-2.0 y el repositorio se creo el 1 de diciembre de 2026, con 27 descargas y ningun "like" en el momento de redactar esta ficha.

Es relevante porque demuestra un patron habitual en IA open source: adaptar un modelo pequeno y multilingue a una tarea de extraccion estricta con datos muy especificos de una region. No obstante, la informacion publicada es minima (no hay pipeline declarado, ni idiomas listados, ni benchmarks), por lo que muchas de las especificaciones que siguen se deducen del modelo base y de los tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador QLoRA; el adaptador se entrena sobre Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3.090 millones en el modelo base; el adaptador QLoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | QLoRA implica entrenamiento con cuantizacion de 4 bits del modelo base; la model card no detalla los formatos de inferencia publicados |
| Idiomas soportados | no disponibles de forma oficial; los tags indican malayalam, manglish y variedades de ingles de Kerala, ademas de los idiomas heredados de Qwen2.5 |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo QLoRA sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. La model card indica una pipeline de dos etapas: primero un ajuste supervisado (SFT) y despues optimizacion por preferencias con DPO. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros ni el rango y alpha del adaptador LoRA. Tampoco se especifica si el entrenamiento utilizo datos sinteticos, informes reales de desastres o una mezcla de ambos.

La innovacion tecnica principal no esta en la arquitectura, sino en el objetivo: forzar la salida a JSON estricto a partir de entradas ruidosas y multilingues (manglish, malayalam Unicode e ingles regional). El uso de DPO sugiere que se optimizo la preferencia por respuestas bien formadas y fieles frente a salidas mal estructuradas. No hay informacion sobre tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Extraccion de informacion estructurada: convierte informes de desastres en JSON estricto con campos presumiblemente definidos por el autor (no publicados).
- Comprension de manglish: interpreta malayalam escrito con alfabeto latino, habitual en mensajes informales de Kerala.
- Comprension de malayalam en Unicode y de ingles regional de Kerala.
- Generacion de texto y razonamiento basicos heredados del modelo base Qwen2.5-3B-Instruct.
- Capacidad multilingue general heredada de Qwen2.5, aunque el ajuste se centra en el dominio de desastres de Kerala.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la model card.

## Casos de uso

- Gestion de emergencias durante el monzon: el modelo puede procesar mensajes ciudadanos en manglish y malayalam y devolver un JSON con ubicacion, tipo de incidente y severidad, lo que facilita el triaje automatico en salas de crisis.
- Monitorizacion de redes sociales: integrado en un pipeline que recoge publicaciones y las normaliza a JSON, permite agregar reportes de inundaciones, deslizamientos o rescates en tiempo casi real.
- Enrutamiento de avisos a organismos: la salida estructurada puede alimentar un sistema de tickets que asigne cada incidente al organismo competente segun el tipo y la localizacion.
- Normalizacion de datos para analitica: convierte informes heterogeneos en registros tabulares consistentes para su posterior analisis estadistico o visualizacion en paneles.
- Asistencia a operadores humanos: actua como preprocesador que resume y estructura mensajes entrantes antes de que un operador los revise, reduciendo el tiempo de lectura.
- Prototipado de asistentes regionales: sirve como base para experimentos de comprension de manglish en entornos de investigacion con recursos limitados, dado su tamano de 3.000 millones de parametros y su licencia permisiva.
- Validacion de formularios: puede usarse para comprobar que un informe contiene los campos minimos exigidos y senalar los que faltan en la respuesta JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 3.000 millones de parametros, la VRAM depende del modelo base. En cuantizacion de 4 bits se puede estimar en torno a 2-3 GB; en FP16, alrededor de 6-7 GB. Estas cifras son estimaciones a partir del tamano del modelo base, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM puede ejecutar el modelo base en cuantizacion de 4 bits; para FP16 se recomienda una RTX 3090, RTX 4090 o superior. En entornos de servidor, A100 o H100 ofrecen mayor throughput.
- Cabe en GPU consumer: si, siempre que se cuantice el modelo base; el adaptador en si ocupa unos 0,2 GB.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-3B-Instruct y aplicar el adaptador. Es compatible con librerias como Transformers + PEFT, y el modelo fusionado podria desplegarse con vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abhiram14/qwen2.5-3b-kerala-disaster-parser-sft-dpo | 3.000 M (base) + adaptador | no disponible (base: 32.768) | Extraccion JSON de desastres en manglish/malayalam | Apache-2.0 | Hugging Face, adaptador PEFT |
| Qwen/Qwen2.5-3B-Instruct | 3.000 M | 32.768 | Instrucciones generales multilingues | Apache-2.0 | Hugging Face, pesos completos |
| Qwen/Qwen2.5-7B-Instruct | 7.000 M | 32.768 | Instrucciones generales multilingues | Apache-2.0 | Hugging Face, pesos completos |
| Modelos especializados en malayalam (por ejemplo, variantes de indicBERT o modelos de IA Indic) | variable | variable | Comprension del malayalam | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo ajustado, por lo que la comparativa se limita a parametros, contexto y licencia. El modelo base Qwen2.5-3B-Instruct es la referencia natural para evaluar la ganancia del ajuste, pero no se han publicado metricas que la cuantifiquen.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta el esquema JSON de salida, los campos esperados, el dataset de entrenamiento ni los hiperparametros.
- Riesgo de alucinacion: al ser un modelo de 3.000 millones de parametros ajustado para extraccion, puede inventar campos o valores cuando la entrada es ambigua o esta fuera del dominio de desastres.
- Sesgo regional: el ajuste se centra en Kerala y en el dominio de desastres; su comportamiento fuera de ese contexto no esta evaluado.
- Limitaciones de idioma: no se declaran idiomas oficiales; el rendimiento en malayalam formal o en otros idiomas distintos del manglish y el ingles regional es incierto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tambien es Apache-2.0, por lo que no se anaden restricciones conocidas. Aun asi, conviene verificar la licencia del modelo base en el momento del despliegue.
- Al ser un adaptador, requiere descargar el modelo base completo; el repositorio de 0,2 GB no es autosuficiente.
- No hay benchmarks ni evaluacion de calidad publicados, por lo que no se recomienda su uso en produccion sin una validacion propia sobre datos representativos.
- El modelo se creo en diciembre de 2026 y cuenta con muy pocas descargas; no hay evidencia de mantenimiento o soporte por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abhiram14/qwen2.5-3b-kerala-disaster-parser-sft-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
