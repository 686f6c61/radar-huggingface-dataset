# mradermacher/Yoshino2-1B-i1-GGUF

## Resumen

Yoshino2-1B-i1-GGUF es un conjunto de cuantizaciones en formato GGUF, generadas con el metodo imatrix (importance matrix), del modelo base Yoshino2-1B de yoshinoai. El trabajo de cuantizacion lo firma mradermacher, un autor conocido en el ecosistema de llama.cpp por publicar versiones cuantizadas de modelos open source. El modelo base tiene 1.080.632.832 parametros (aproximadamente 1B) y esta orientado a tareas de razonamiento y conversacion, segun las etiquetas de la model card.

La relevancia de esta publicacion reside en que ofrece variantes de muy bajo peso (desde 0,5 GB en IQ1/IQ2 hasta 1,0 GB en Q6_K) que permiten ejecutar un modelo de 1B en hardware muy modesto, incluidas CPU y GPUs de gama baja, mediante llama.cpp y sus derivados. El repositorio acumula 3008 descargas y se distribuye bajo licencia MIT.

No se dispone de informacion sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada, por lo que esos apartados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta transformers; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 1.080.632.832 (aproximadamente 1,08B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original esta en formato transformers/Hugging Face |
| Tamano del repo | 13,8 GB (incluye todas las variantes cuantizadas y el fichero imatrix) |
| Herramienta de cuantizacion | mradermacher (metodo imatrix, version de cuantizacion 2) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base Yoshino2-1B. Las etiquetas de la model card indican que se trata de un modelo de tipo transformer (libreria `transformers`), orientado a razonamiento y conversacion, y que fue destilado a partir del dataset `en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill`. Esto sugiere un proceso de destilacion desde un modelo mayor (Nemotron-3.5-Lightning-30B-A3B, presumiblemente un MoE de 30B con 3B activos) hacia un modelo denso de 1B, aunque el detalle del procedimiento, el numero de tokens de entrenamiento y la composicion del dataset no se especifican.

El proceso de cuantizacion documentado corresponde a mradermacher: cuantizaciones de tipo `i1` generadas con importance matrix (imatrix), que ponderan la cuantizacion segun la importancia de cada tensor para reducir la perdida de calidad respecto a cuantizaciones estaticas equivalentes. Se incluye el fichero `.imatrix.gguf` (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se mencionan innovaciones adicionales como decodificacion especulativa, atencion lineal ni modos de pensamiento explicitos.

## Capacidades

- Generacion de texto conversacional en ingles, segun las etiquetas `conversational` y `en`.
- Razonamiento: la model card etiqueta el modelo como `reasoning` y `distillation`, lo que indica que fue entrenado o destilado para tareas de razonamiento.
- Destilacion desde Nemotron-3.5-Lightning-30B-A3B, lo que sugiere capacidades heredadas del modelo profesor, aunque no se detallan cuales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible (la etiqueta `reasoning` sugiere cierta capacidad, pero no hay confirmacion).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido en local: gracias a las variantes IQ2/IQ3 de 0,5-0,7 GB, el modelo puede cargarse en un portatil con CPU y 4-8 GB de RAM usando llama.cpp u Ollama, lo que permite experimentar con un modelo de razonamiento sin GPU dedicada.
- Asistentes conversacionales en ingles de bajo coste: el modelo puede gestionar dialogos multi-turno basicos en aplicaciones donde el presupuesto de computo es minimo (por ejemplo, un chatbot embebido en una aplicacion de escritorio o en un dispositivo edge).
- Generacion de texto en pipelines de CI/CD: la variante Q4_K_M (0,8 GB) permite incluir un modelo generativo ligero en tests automatizados, generacion de resumenes de logs o documentacion tecnica sin depender de APIs externas.
- Educacion e investigacion sobre destilacion: al estar etiquetado como `distillation` y derivar de un dataset de destilacion de Nemotron, sirve como caso de estudio para analizar como se comporta un modelo de 1B destilado de un MoE de 30B.
- Evaluacion de cuantizaciones: el repositorio incluye 25 variantes GGUF y el fichero imatrix, lo que lo convierte en un banco de pruebas util para medir el impacto de la cuantizacion (de IQ1_S a Q6_K) en perplejidad y calidad de generacion sobre un mismo modelo base.
- Despliegue en entornos con memoria muy restringida: las variantes IQ1_S/IQ1_M (0,5 GB) permiten ejecutar el modelo en dispositivos con menos de 1 GB de RAM libre, aunque el propio autor advierte que son "for the desperate" y de baja calidad.
- Integracion en aplicaciones de razonamiento ligero: para tareas de clasificacion, extraccion de informacion o respuesta a preguntas simples en ingles, un modelo de 1B cuantizado a Q4_K_M ofrece un equilibrio razonable entre tamano y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,5 GB (IQ1_S/IQ1_M) y 1,0 GB (Q6_K) solo para los pesos; hay que anadir el espacio del contexto KV cache, que depende de la longitud de contexto (no disponible). En la practica, entre 1 y 2 GB de memoria total para las variantes Q4-Q6.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (GTX 1050 Ti, RTX 3050, RTX 4060, etc.). En GPUs de datacenter (A100, H100) el modelo quedaria infrautilizado; su uso tendria sentido solo por agregacion de muchas instancias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en iGPU con memoria unificada.
- Cabe en CPU: si, con llama.cpp; las variantes Q4_K_M (0,8 GB) son adecuadas para CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, kobold.cpp y cualquier runtime compatible con GGUF. Tambien es posible usar el modelo base en transformers con vLLM o TGI, aunque el repositorio aqui descrito solo contiene GGUF.
- Latencia y throughput estimados: no disponibles. En un modelo de 1B cuantizado a Q4 en CPU moderna se espera un throughput del orden de decenas de tokens por segundo, pero no hay datos publicados en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yoshino2-1B-i1-GGUF | 1,08B | no disponible | MIT | GGUF (imatrix) | Destilado de Nemotron-3.5-Lightning-30B-A3B; solo ingles; 25 cuantizaciones |
| Yoshino2-1B (base) | 1,08B | no disponible | MIT | transformers/safetensors | Modelo original sin cuantizar |
| Modelos de ~1B comparables (p. ej. Llama 3.2 1B, Qwen2.5 1.5B) | 1-1,5B | 128K-32K segun modelo | licencias propias | GGUF y safetensors | No se dispone de datos comparativos de rendimiento para Yoshino2-1B |

No se dispone de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: en`; no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinacion: al tratarse de un modelo de 1B, la tasa de alucinacion y la fidelidad factual son previsiblemente limitadas; no hay datos de evaluacion que lo cuantifiquen.
- Cuantizaciones extremas: el propio autor advierte que IQ1_S e IQ1_M son "for the desperate" y "mostly desperate", y que Q2_K_S es de "very low quality". Para uso en produccion se recomienda Q4_K_M o superior.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que impide planificar aplicaciones con conversaciones largas o documentos extensos.
- Sin datos de entrenamiento ni de sesgos: no se documenta la composicion del dataset de destilacion, por lo que no se pueden evaluar sesgos conocidos.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base y del dataset de destilacion (Nemotron-3.5-Lightning-30B-A3B-Distill) por si imponen condiciones adicionales.
- Fecha de creacion en metadatos: el repositorio indica 2026-11-08 como fecha de creacion, lo que puede ser un error de metadatos o una fecha futura; no afecta al uso pero conviene tenerlo en cuenta.
- Sin soporte documentado de tool calling ni de agentes: no se debe asumir que el modelo maneje function calling sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Yoshino2-1B-i1-GGUF
- Modelo base: https://huggingface.co/yoshinoai/Yoshino2-1B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Yoshino2-1B-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#Yoshino2-1B-i1-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
