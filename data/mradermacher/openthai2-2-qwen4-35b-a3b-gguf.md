# mradermacher/OpenThai2.2-Qwen4-35b-a3b-GGUF

## Resumen

OpenThai2.2-Qwen4-35b-a3b es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el proyecto OpenThai (organización iapp), orientado a tareas de razonamiento, codigo, vision-lenguaje y tool calling en tailandes e ingles. Esta ficha corresponde concretamente a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo base combina la arquitectura Qwen (etiquetada como "Qwen4" en el nombre) con un diseno MoE de 35b-a3b, es decir, aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token. Los pesos en safetensors del modelo base suman 56.376.690.560 parametros reales, una cifra superior a la nominal del nombre, probablemente por incluir el encoder de vision y embeddings. La licencia Apache 2.0 facilita su adopcion comercial.

La relevancia de esta publicacion radica en que ofrece una via practica de despliegue local de un modelo bilingue tailandes-ingles con capacidades multimodales y de agente, algo poco comun en el ecosistema open source, donde los modelos especializados en tailandes suelen ser de menor tamano o carecer de cuantizaciones GGUF mantenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, con modulo de vision-lenguaje |
| Parametros totales | 56.376.690.560 (pesos safetensors del modelo base) |
| Parametros activos | aproximadamente 3 mil millones (denominacion a3b) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, mmproj Q8_0 y mmproj F16 |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. La model card del repositorio cuantizado es una plantilla generada automaticamente por mradermacher y no incluye datos de entrenamiento del modelo original. Lo que si se deduce de las etiquetas es que se trata de un modelo MoE con capacidades de vision-lenguaje, razonamiento y tool calling, construido sobre una base Qwen (probablemente Qwen2.5 o una variante posterior) adaptada al tailandes.

El repositorio incluye ficheros mmproj en cuantizaciones Q8_0 y F16, lo que confirma la presencia de un proyector multimodal para entrada de imagenes. La naturaleza MoE con aproximadamente 3 mil millones de parametros activos implica que, aunque el modelo completo ocupa decenas de gigabytes, el coste computacional por token es comparativamente bajo, lo que favorece el throughput en inferencia. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa, atencion lineal o mecanismos hibridos.

## Capacidades

- Generacion de texto conversacional multi-turno en tailandes e ingles.
- Razonamiento y resolucion de problemas, segun la etiqueta "reasoning" del repositorio.
- Generacion y comprension de codigo.
- Capacidades de vision-lenguaje: procesamiento de imagenes mediante el proyector mmproj incluido.
- Tool calling y function calling, segun la etiqueta "tool-calling".
- Soporte para flujos de agente y razonamiento multi-paso.
- Capacidades multilingues limitadas a tailandes e ingles.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integracion con APIs de inferencia.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno con usuarios tailandeses y cambiar a ingles cuando sea necesario, aprovechando su naturaleza bilingue y su capacidad de tool calling para consultar sistemas internos.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal, puede extraer informacion de facturas, formularios o capturas de pantalla en tailandes, un escenario frecuente en digitalizacion de pymes tailandesas.
- Generacion de codigo en entornos de desarrollo: con soporte de tool calling, puede integrarse en asistentes de IDE o pipelines de CI/CD para autocompletar, revisar o explicar codigo, manteniendo comentarios en tailandes o ingles.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecutar el modelo en equipos con suficiente RAM o VRAM, sin depender de servicios en la nube.
- Agentes autonomos de investigacion: su capacidad de razonamiento multi-paso y tool calling lo hace adecuado para tareas de recuperacion y sintesis de informacion en fuentes tailandesas.
- Traduccion tecnica tailandes-ingles: util para localizar documentacion, contratos o material formativo entre ambos idiomas.
- Analisis de imagenes en contextos educativos o de accesibilidad: descripcion de contenido visual en tailandes para usuarios con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (tamano del fichero GGUF): Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB; F16 no listado en el repositorio cuantizado.
- Proyector multimodal adicional: mmproj Q8_0 0,7 GB; mmproj F16 1,0 GB.
- Para cargar el modelo completo en VRAM se necesitan GPUs de 40-80 GB (A100 80 GB, H100 80 GB) segun cuantizacion. Las cuantizaciones Q2_K a Q4_K_M pueden caber en configuraciones multi-GPU consumer (por ejemplo, dos RTX 4090 de 24 GB) o en equipos con 32-48 GB de RAM y offloading parcial a CPU.
- No cabe en una unica GPU consumer de 24 GB en ninguna cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros frontends compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI si el soporte de la arquitectura esta disponible.
- Latencia y throughput: no disponibles. La naturaleza MoE con aproximadamente 3 mil millones de parametros activos sugiere un throughput superior al de un modelo denso de 35 mil millones, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b (este) | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF y safetensors | MoE bilingue th/en con vision y tool calling |
| Qwen2.5-32B | 32 B densos | 128 K (segun version) | Apache 2.0 | Amplia | Sin especializacion en tailandes; sin vision en todas las variantes |
| Typhoon (SCB 10X) | 7-8 B tipicamente | variable | Apache 2.0 en versiones recientes | GGUF y safetensors | Especializado en tailandes, menor tamano y sin MoE |
| Sea-Lion (AI Singapore) | 7-9 B tipicamente | variable | Apache 2.0 | safetensors y GGUF | Enfoque en lenguas del sudeste asiatico |

La comparacion con modelos de 7-9 B especializados en tailandes es la mas directa en cuanto a dominio linguistico, aunque este modelo es sustancialmente mayor en parametros totales. Frente a Qwen2.5-32B la diferencia clave es la especializacion bilingue y el diseno MoE.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos, evaluaciones de seguridad ni datos de alineacion del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no hay benchmarks publicados que permitan estimar su fiabilidad.
- Cobertura linguistica limitada a tailandes e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en tareas de contexto largo.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) degradan la calidad; la propia model card recomienda Q4_K_S, Q4_K_M o superiores para uso practico.
- El repositorio cuantizado no incluye cuantizaciones ponderadas ni imatrix, que suelen ofrecer mejor calidad a igual tamano; el autor indica que pueden no estar disponibles.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original en iapp/OpenThai2.2-Qwen4-35b-a3b antes de un despliegue comercial, especialmente en lo relativo a datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su calidad o estabilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OpenThai2.2-Qwen4-35b-a3b-GGUF
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Pagina de descargas del autor: https://hf.tst.eu/model#OpenThai2.2-Qwen4-35b-a3b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
