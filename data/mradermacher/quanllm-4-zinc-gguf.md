# mradermacher/QuanLLM-4-Zinc-GGUF

## Resumen

QuanLLM-4-Zinc es un modelo de lenguaje de aproximadamente 27.320 millones de parametros, distribuido originalmente por el usuario meaworm bajo licencia Apache 2.0. Esta ficha cubre concretamente la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo y en entornos de inferencia basados en llama.cpp. El modelo esta orientado a tareas de codigo e ingenieria de software, segun las etiquetas de la model card original (code, software-engineering), y se presenta como un ajuste fino supervisado (SFT) con adaptadores LoRA sobre una base multimodal.

La relevancia de esta publicacion reside en el formato: al ofrecer cuantizaciones estaticas desde Q2_K hasta Q8_0, junto con los ficheros mmproj para el componente multimodal, el modelo pasa de requerir infraestructura de servidor a poder desplegarse en estaciones de trabajo con GPU de gama alta o incluso en configuraciones de memoria unificada. No obstante, la informacion publica disponible es muy limitada: la model card del cuantizador es generica y no incluye detalles sobre arquitectura interna, datos de entrenamiento ni resultados de evaluacion.

El repositorio ocupa 192,6 GB e incluye el conjunto completo de cuantizaciones, desde los 11,4 GB de Q2_K hasta los 29,2 GB de Q8_0. El modelo declara soporte unicamente para ingles y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; presumiblemente transformer multimodal, sin confirmar) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 192,6 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Las etiquetas de la model card indican que se trata de un modelo multimodal (tag "multimodal") construido mediante SFT y adaptadores LoRA sobre una base no especificada, con especializacion declarada en codigo e ingenieria de software. El recuento de parametros (27,3 mil millones) situa al modelo en la franja de los modelos de clase 27B-32B, pero no se confirma si emplea atencion completa, atencion lineal, arquitectura hibrida o mezcla de expertos. La presencia de ficheros mmproj en el repositorio GGUF confirma que el modelo incorpora un proyector multimodal para entrada de imagenes, aunque no se detalla el codificador visual empleado.

Respecto a los datos de entrenamiento, no se han publicado el numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El cuantizador indica que las cuantizaciones son estaticas y que no se han generado variantes con imatrix (weighted/imatrix quants) en el momento de la publicacion, lo que sugiere que la calidad de las cuantizaciones de baja precision puede ser inferior a la de variantes optimizadas con matriz de importancia.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (tag "conversational").
- Especializacion declarada en generacion de codigo y tareas de ingenieria de software.
- Procesamiento multimodal de imagenes mediante el proyector mmproj incluido en el repositorio.
- Ajuste fino supervisado (SFT) con adaptadores LoRA, orientado a seguir instrucciones.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision avanzada o audio: no disponible en la informacion publicada (solo se confirma el componente multimodal de imagen).

## Casos de uso

- Asistencia a la programacion en local: el modelo puede emplearse como copiloto de codigo en entornos sin conexion, cargando la cuantizacion Q4_K_M (17,1 GB) en una GPU de 24 GB y usandolo a traves de llama.cpp u Ollama para autocompletado y explicacion de fragmentos de codigo.
- Revision de codigo en pipelines de CI: integrado como servicio local, el modelo puede analizar diffs y generar comentarios de revision, aprovechando su especializacion en ingenieria de software y su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.
- Documentacion tecnica automatizada: generacion de docstrings, READMEs y comentarios a partir de codigo fuente, en ingles, con la cuantizacion Q5_K_M (19,8 GB) para mayor fidelidad.
- Analisis de capturas de pantalla y diagramas: gracias al proyector multimodal mmproj, el modelo puede recibir imagenes junto con texto, lo que permite describir diagramas de arquitectura o interpretar capturas de errores en flujos de depuracion.
- Prototipado de agentes de codigo en investigación: al ser un modelo de 27B con licencia permisiva, resulta adecuado para experimentar con pipelines de generacion y ejecucion de codigo en laboratorios con una sola GPU A100 de 40 GB (Q8_0, 29,2 GB).
- Despliegue en estaciones de trabajo con memoria unificada: las cuantizaciones Q3_K_M (13,8 GB) o IQ4_XS (15,8 GB) permiten ejecutar el modelo en equipos con 16-24 GB de memoria compartida entre CPU y GPU, util para desarrolladores individuales que necesitan un asistente de codigo privado.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantizacion del mismo modelo, lo que lo convierte en un banco de pruebas practico para medir el impacto de la cuantizacion en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de cada fichero GGUF mas overhead de contexto):
  - Q2_K: ~11,4 GB de pesos; ~14-16 GB con contexto moderado.
  - Q3_K_M: ~13,8 GB de pesos; ~16-18 GB en uso.
  - IQ4_XS: ~15,8 GB de pesos; ~18-20 GB en uso.
  - Q4_K_M: ~17,1 GB de pesos; ~20-22 GB en uso.
  - Q5_K_M: ~19,8 GB de pesos; ~23-25 GB en uso.
  - Q6_K: ~22,6 GB de pesos; ~26-28 GB en uso.
  - Q8_0: ~29,2 GB de pesos; ~32-34 GB en uso.
- GPU recomendadas: A100 40 GB o H100 para Q8_0; A100 40 GB, L40S 48 GB o RTX 6000 Ada para Q6_K y Q5_K_M; RTX 4090 (24 GB) para Q4_K_M y Q5_K_S con contexto limitado; RTX 3090 (24 GB) para Q4_K_S.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizaciones Q4_K_S, Q4_K_M e IQ4_XS; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia tipo endpoint, aunque no se detalla.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QuanLLM-4-Zinc (esta ficha) | 27,3B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en codigo, multimodal, solo ingles |
| Qwen2.5-Coder-32B | 32,5B | 128K (modelo base) | Apache 2.0 | safetensors, GGUF | Referencia en codigo open source; contexto y benchmarks publicos |
| Gemma 2 27B | 27B | 8K | Gemma license | safetensors, GGUF | Tamano comparable; licencia no Apache |
| Codestral 22B | 22B | 32K | MNPL (no comercial) | safetensors, GGUF | Especializado en codigo; licencia restrictiva |

La comparacion con Qwen2.5-Coder-32B es la mas directa por tamano, licencia y orientacion a codigo; sin embargo, QuanLLM-4-Zinc no publica contexto ni resultados de evaluacion, lo que impide una comparacion cuantitativa rigurosa. Frente a Codestral 22B, la licencia Apache 2.0 de QuanLLM-4-Zinc es una ventaja clara para uso comercial, aunque la falta de benchmarks impide validar la calidad.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar la calidad del modelo en codigo, matematicas o razonamiento antes de desplegarlo.
- Model card del cuantizador generica: no documenta la arquitectura, el contexto ni los datos de entrenamiento del modelo base.
- Idioma limitado al ingles: no se declara soporte de castellano ni de otros idiomas, por lo que su uso en produccion en espanol no esta respaldado.
- Riesgo de alucinacion: sin datos de evaluacion ni de alineacion (RLHF/DPO no documentados), el riesgo de generar codigo incorrecto o APIs inexistentes es alto y debe mitigarse con tests automatizados.
- Cuantizaciones estaticas sin imatrix: las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el cuantizador recomienda Q4_K_S o Q4_K_M como equilibrio.
- Repositorio de 192,6 GB: descargar el conjunto completo es costoso; conviene descargar solo el fichero GGUF necesario y el mmproj correspondiente.
- Trazabilidad limitada: el modelo base (meaworm/QuanLLM-4-Zinc) no cuenta con documentacion publica detallada en la informacion disponible, lo que dificulta auditar su procedencia y sesgos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no exime de cumplir las obligaciones de atribucion ni de las posibles restricciones de las dependencias del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QuanLLM-4-Zinc-GGUF
- Modelo base: https://huggingface.co/meaworm/QuanLLM-4-Zinc
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#QuanLLM-4-Zinc-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del cuantizador: https://www.nethype.de/
