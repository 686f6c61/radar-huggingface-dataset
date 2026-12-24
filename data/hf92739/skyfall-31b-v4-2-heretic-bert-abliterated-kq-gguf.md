# hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF es una distribucion en formato GGUF cuantizado del modelo base hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated, publicado por el usuario hf92739 el 22 de diciembre de 2026. Se trata de una asignacion de tipos de cuantizacion por tensor generada con la herramienta knapquant, que a partir de un GGUF de precision completa, una matriz de importancia (imatrix) y un presupuesto de bytes selecciona un tipo GGUF para cada tensor buscando el minimo dano predicho. El modelo hereda la etiqueta "mistral" del repositorio base, tiene 31.352.980.480 parametros y una licencia Apache 2.0.

La variante publicada en este repositorio es KQ-IQ3_S, de 13,5 GB, pensada para encajar en tarjetas graficas de 16 GB de VRAM. El modelo base es a su vez una variante "abliterated" (con las direcciones de rechazo intervenidas) y "heretic", orientada a conversacion sin filtros restrictivos marcados. La relevancia de esta publicacion reside en que demuestra un flujo reproducible de cuantizacion por tensor con presupuesto fijo de bytes, un enfoque similar al que ISTA-DASLab describe para sus publicaciones GSQ + RCO, pero sin aplicar RCO ni GSQ, solo busqueda de asignacion y ensamblado.

El repositorio esta etiquetado como compatible con endpoints de Hugging Face y con pipeline conversacional. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni datos de entrenamiento del modelo base, que no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta "mistral"; detalles de arquitectura no disponibles) |
| Parametros totales | 31.352.980.480 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KQ-IQ3_S (asignacion por tensor con tipos entre IQ2_XXS y Q8_0); archivo publicado de 13,5 GB; se incluye imatrix (25,8 MB) para generar cuantizaciones propias |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base esta etiquetado con el tag "mistral", por lo que la arquitectura subyacente es de transformer de tipo Mistral, aunque no se especifican capas, dimensiones, cabezas de atencion ni contexto maximo. El modelo base tiene 31.352.980.480 parametros. Ademas, la denominacion incluye "bert" y "abliterated": no hay informacion que aclare si la intervencion BERT se refiere a algun componente concreto o a una tecnica de modificacion de pesos del modelo; los detalles de la abliteracion y del proceso "heretic" no se documentan en la informacion proporcionada.

La cuantizacion se ha realizado con knapquant siguiendo cinco pasos reproducibles: primero se cuantiza cada tensor a todos los tipos (de IQ2_XXS a Q8_0) con la imatrix y llama-quantize estandar, guardando tipos y estadisticas de error; despues se puntua el modelo a precision completa contra un conjunto de evaluacion y se guardan los logits; a continuacion se miden las tasas de KL de cada tensor cuantizado respecto al modelo a precision completa; se generan mapas de asignacion para distintos presupuestos de bytes con un solver de mochila (mkcp); y finalmente se ensamblan los tensores en un GGUF conforme al mapa de asignacion. El autor indica explicitamente que no se realiza RCO ni GSQ. La calibracion de la imatrix emplea tres conjuntos de datos: OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Conversacion multirrunda (conversational pipeline), si bien no se documentan detalles de plantilla de chat ni contexto efectivo.
- Generacion de texto sin las restricciones de rechazo habituales del modelo original, al tratarse de una variante abliterated.
- No se dispone de informacion sobre capacidades de tool calling, razonamiento multi-paso, vision, audio, matemticas o codigo.
- El repositorio esta marcado como compatible con endpoints de Hugging Face.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion creativa de ficcion: la imatrix se calibro con un conjunto de datos de ficcion (SaladTechnologies/fiction-1b), por lo que la precision de los pesos cuantizados esta optimizada para texto narrativo; el modelo puede usarse para redaccion de relatos, dialogos y continuaciones.
- Asistente conversacional local en GPU de 16 GB: el archivo IQ3_S de 13,5 GB permite ejecutar un modelo de 31B en tarjetas consumer con 16 GB de VRAM mediante llama.cpp, lo que facilita prototipado y pruebas sin infraestructura en la nube.
- Investigacion sobre cuantizacion por tensor: el repositorio incluye la imatrix y la metodologia completa, de modo que otros investigadores pueden reproducir los mapas de asignacion o generar sus propias cuantizaciones con distintos presupuestos de bytes.
- Evaluacion de tecnicas de abliteracion: el modelo base intervenido puede servir para experimentos sobre comportamiento de rechazo y seguridad en modelos abiertos, comparando el modelo con su version no abliterated.
- Despliegue de bajo coste con llama.cpp u Ollama: al ser GGUF estandar, compatible con llama.cpp, es integrable en servidores modestos; el tag "endpoints_compatible" indica que puede servirse a traves de la infraestructura de endpoints de Hugging Face.
- Generacion de texto en pipelines offline o con datos sensibles: la ejecucion local evita el envio de prompts a terceros, adecuado para entornos con restricciones de privacidad, siempre que la licencia Apache 2.0 y los terminos del modelo base se respeten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni metricas similares para el modelo base ni para la cuantizacion KQ-IQ3_S; solo se describe la tasa de KL por tensor como criterio interno de busqueda de la asignacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para el archivo KQ-IQ3_S de 13,5 GB, segun la propia tabla de releases del autor.
- GPU recomendadas: el archivo esta pensado para tarjetas de 16 GB (por ejemplo, RTX 4080, RTX 4090, A4000, RTX 5080 segun disponibilidad); no se documentan pruebas en A100 ni H100, donde cabria con holgura y podria usarse el archivo imatrix para generar cuantizaciones mayores.
- Consumer GPU: cabe en GPU consumer con 16 GB de VRAM o mas; en tarjetas de 12 GB o menos habria que descargar parte de las capas a CPU o generar otra cuantizacion de menor tamano con la imatrix incluida (tipos IQ2_XXS disponibles).
- Opciones de despliegue: llama.cpp (el autor indica que el GGUF usa el formato estandar y se ejecuta en llama.cpp sin modificaciones), Ollama (formato GGUF compatible), y endpoints de Hugging Face (tag "endpoints_compatible"). No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF (IQ3_S) | 31,35B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF, 13,5 GB, 880 descargas |
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated (modelo base) | 31,35B | no disponible | sin benchmarks publicados | Apache 2.0 | precision completa en GGUF/otros formatos no detallados |
| Alternativas de 31B-34B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos del mismo tamano y categoria para una comparacion cuantitativa fiable; por tanto, la comparativa se limita al modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser una cuantizacion IQ3_S, la perdida de precision respecto al modelo base puede aumentar el riesgo de respuestas incorrectas o incoherentes, especialmente en tareas de razonamiento.
- Contenido sin filtros: la variante abliterated anula las direcciones de rechazo habituales, por lo que puede generar contenido sensible (violencia, contenido para adultos, instrucciones daninas); no es adecuada para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Licencia y atribucion: el modelo se publica bajo Apache 2.0, que permite uso comercial con atribucion; no obstante, la licencia del modelo base original no esta documentada en la informacion proporcionada y conviene verificarla antes de un despliegue comercial.
- Idiomas y contexto: no se dispone de informacion sobre idiomas soportados ni longitud de contexto, lo que impide garantizar el rendimiento en castellano o en conversaciones largas.
- Dependencia de la imatrix: la calidad de la cuantizacion depende de los conjuntos de calibracion usados (datos sin censura, ficcion y wikitext); puede degradarse en dominios no representados, como codigo o jerga tecnica.
- Sin RCO ni GSQ: el autor indica que no se aplica ni RCO ni GSQ, por lo que la cuantizacion es una busqueda de asignacion por tensor sin las tecnicas de correccion posteriores de las recetas GSQ + RCO, con el consiguiente mayor error potencial.
- Reproducibilidad de la imatrix: se proporciona la imatrix (25,8 MB) para generar cuantizaciones propias, pero no se detallan los comandos exactos empleados ni la version de llama-quantize.
- Escaso respaldo de la comunidad: 880 descargas y 0 likes en el momento de la consulta; no existe historial de mantenimiento ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Herramienta knapquant: https://github.com/MissingPackage/knapquant
- README de knapquant: https://github.com/MissingPackage/knapquant/README (referenciado en la model card como README del repositorio)
- Archivo imatrix: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/imatrix.gguf
- Archivo KQ-IQ3_S: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/skyfall4.2-31b-heretic-kq-iq3_s.gguf
- Dataset de calibracion: https://huggingface.co/datasets/OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data
- Dataset de ficcion: https://huggingface.co/datasets/SaladTechnologies/fiction-1b
- Dataset wikitext: https://huggingface.co/datasets/Salesforce/wikitext
