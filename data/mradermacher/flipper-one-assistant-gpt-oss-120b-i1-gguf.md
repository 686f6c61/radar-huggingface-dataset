# mradermacher/flipper-one-assistant-gpt-oss-120b-i1-GGUF

## Resumen

Flipper-one-assistant-gpt-oss-120b-i1-GGUF es una cuantizacion en formato GGUF del modelo espressocheese/flipper-one-assistant-gpt-oss-120b, publicada por mradermacher. Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 116.829.156.672 parametros totales, orientado a tareas conversacionales y etiquetado con los identificadores flipper-one y delphyn-ultra. El autor de la cuantizacion aplica el metodo i1 (imatrix) para generar versiones comprimidas que van desde IQ1 hasta Q4_K_M.

El modelo base deriva de la familia gpt-oss-120b, lo que sugiere una arquitectura MoE disenada para razonamiento y conversacion. La publicacion de cuantizaciones GGUF permite ejecutar el modelo en hardware de consumo y en entornos con llama.cpp u otros motores compatibles, algo inviable con los pesos originales en safetensors dado el tamano del repositorio (1444 GB).

La relevancia de esta ficha radica en que ofrece una via practica de despliegue local de un modelo de 120B parametros mediante cuantizaciones que ocupan entre 66 y 88 GB, con la advertencia de que la licencia cc-by-nc-4.0 restringe el uso comercial. La informacion disponible sobre el modelo base es limitada: la model card no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun tags del repositorio |
| Parametros totales | 116.829.156.672 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M (metodo i1/imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (cuantizaciones i1); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo es de tipo mixture-of-experts, con 116.829.156.672 parametros totales. No se detalla el numero de parametros activos por token, el numero de expertos, la dimension oculta ni el mecanismo de enrutamiento. El modelo base se identifica como espressocheese/flipper-one-assistant-gpt-oss-120b, lo que lo vincula a la familia gpt-oss-120b, pero la model card de la cuantizacion no aporta detalles sobre la arquitectura interna mas alla del tag mixture-of-experts.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La cuantizacion i1 aplicada por mradermacher utiliza ficheros imatrix para ponderar la compresion, lo que en la practica mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas, segun las notas del propio autor.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag conversational y el idioma declarado (en).
- Razonamiento y asistencia general, derivado de la familia gpt-oss-120b, aunque no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama usando las cuantizaciones Q4_K_M (88 GB) o Q4_K_S (81 GB) para mantener conversaciones multi-turno en entornos sin conexion, aunque el contexto maximo no esta documentado.
- Prototipado de agentes conversacionales: dado su caracter de modelo assistant, sirve para experimentar con flujos de dialogo antes de migrar a infraestructura mayor, con la salvedad de que la licencia no comercial limita su uso en productos.
- Investigacion academica sobre cuantizacion: las multiples variantes i1 (desde IQ1 hasta Q4_K_M) permiten estudiar el impacto de la compresion en la calidad de un MoE de 120B parametros, comparando perplejidad entre cuantizaciones.
- Evaluacion de modelos MoE de gran tamano en hardware limitado: las versiones IQ2 e IQ3 (66 GB) permiten ejecutar un modelo de 116B parametros en estaciones de trabajo con 64-96 GB de RAM o VRAM, algo imposible con los pesos completos.
- Generacion de texto en pipelines de investigacion: integrable via llama.cpp o servidores compatibles con la API de OpenAI (tag endpoints_compatible) para tareas de generacion por lotes en ingles.
- Experimentacion con tecnicas de cuantizacion imatrix: el repositorio incluye el fichero imatrix (0,4 GB) para que otros usuarios generen sus propias cuantizaciones, lo que lo convierte en material de referencia para estudiar el metodo i1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 66 GB (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, Q2_K, IQ4_XS) y 88 GB (Q4_K_M); la opcion equilibrada Q4_K_S ocupa 81 GB y Q4_1 73,6 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, se requieren configuraciones multi-GPU o GPU con 80 GB (A100 80GB, H100) para las cuantizaciones mayores, o reparto entre VRAM y RAM del sistema.
- Cabe en GPU de consumo: no en una sola unidad; las cuantizaciones de 66 GB podrian ejecutarse en configuraciones con dos GPU de 48 GB o mediante offloading a RAM del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| flipper-one-assistant-gpt-oss-120b (i1-GGUF) | 116,8B (MoE) | no disponible | cc-by-nc-4.0 | GGUF | Cuantizaciones i1 de 66-88 GB |
| gpt-oss-120b (familia base) | ~120B (MoE) | no disponible | no disponible | safetensors | Modelo original del que deriva |
| flipper-one-assistant-gpt-oss-120b-GGUF (estatico) | 116,8B (MoE) | no disponible | cc-by-nc-4.0 | GGUF | Cuantizaciones estaticas del mismo autor |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Idioma limitado al ingles segun la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "mostly desperate" o "very low quality".
- El contexto maximo no esta documentado, lo que impide planificar despliegues con ventanas largas.
- El repositorio ocupa 1444 GB en total, por lo que la descarga selectiva de una sola cuantizacion es imprescindible.
- No se especifican parametros activos ni detalles de enrutamiento del MoE, lo que dificulta estimar el coste real de inferencia.
- El modelo base no incluye model card detallada en la informacion proporcionada; la trazabilidad de su entrenamiento es limitada.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/flipper-one-assistant-gpt-oss-120b-i1-GGUF
- Modelo base: https://huggingface.co/espressocheese/flipper-one-assistant-gpt-oss-120b
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/flipper-one-assistant-gpt-oss-120b-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#flipper-one-assistant-gpt-oss-120b-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
