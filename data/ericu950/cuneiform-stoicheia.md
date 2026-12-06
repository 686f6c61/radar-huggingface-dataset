# Ericu950/cuneiform-stoicheia

## Resumen

cuneiform-stoicheia es un modelo de nivel de signo especializado en texto cuneiforme, desarrollado por Eric Cullhed (usuario Ericu950). Su tarea principal es la restauracion de signos perdidos en roturas de tablillas de arcilla y la recuperacion de pasajes paralelos en una biblioteca de tablillas, informando de la tablilla y la linea de las que procede cada restauracion. Se entreno sobre corpora en sumerio, acadico, hitita y otros conjuntos menores.

El modelo tiene 174.046.720 parametros y se distribuye en formato safetensors bajo una libreria PyTorch, con un repositorio de 4,6 GB que incluye el paquete Python `cuneiform_stoicheia`, un vocabulario y ejemplos. No es un modelo de lenguaje generativo de proposito general: opera a nivel de signo sobre transliteraciones cuneiformes, lo que lo convierte en una herramienta de filologia asistida mas que en un asistente conversacional.

Su relevancia actual radica en la combinacion de restauracion automatica con recuperacion de paralelos documentada (tablilla y linea de origen), un enfoque poco habitual en el procesamiento de lenguas antiguas. La model card indica que la documentacion completa esta pendiente de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo a nivel de signo; detalles no publicados) |
| Parametros totales | 174.046.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sumerio, acadico, hitita y corpora menores (segun model card) |
| Licencia | CC BY-NC-SA 4.0 (pesos, vocabulario y ejemplos); paquete Python incluido: MIT |
| Formato de pesos | safetensors (`model.safetensors`; `model_a/b/c.safetensors` para ensemble de tres semillas) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de transformer, mecanismo de atencion ni tamano de contexto). Se describe como un modelo de nivel de signo para texto cuneiforme, con capacidad de restaurar signos en roturas y de consultar una biblioteca de paralelos para fundamentar cada restauracion. Se distribuyen tres modelos entrenados con semillas distintas (`model_a/b/c.safetensors`) que pueden cargarse en modo ensemble mediante `load_model(path, ensemble=True)`.

Los datos de entrenamiento proceden de la Cuneiform Digital Library Initiative (CDLI), el Open Richly Annotated Cuneiform Corpus (Oracc) y sus proyectos, la electronic Babylonian Library (eBL) y el Thesaurus Linguarum Hethaeorum digitalis (TLHdig). La model card no especifica numero de tokens, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La biblioteca de paralelos se distribuye aparte como dataset en formato Parquet (`library.parquet`).

## Capacidades

- Restauracion de signos perdidos en roturas de tablillas cuneiformes.
- Recuperacion de pasajes paralelos en una biblioteca de tablillas, con indicacion de tablilla y linea de origen.
- Procesamiento de transliteraciones en sumerio, acadico e hitita.
- Modo ensemble con tres semillas entrenadas para promediar predicciones.
- Integracion como paquete Python (`load_model`, `Library`, `restore`).
- Aplicacion web local para Linux, macOS y Windows que descarga el modelo y la biblioteca en el primer arranque.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Restauracion asistida de tablillas danadas: dado un texto transliterado con lagunas marcadas, el modelo propone los signos faltantes y el filologo los valida; es adecuado porque se entreno especificamente sobre roturas simuladas y reales de corpora sumerios, acadicos e hititas.
- Identificacion de paralelos textuales: al procesar una tablilla, el modelo recupera pasajes de la biblioteca y reporta tablilla y linea, lo que acelera la busqueda manual de duplicados y variantes en ediciones criticas.
- Edicion de textos literarios y escolares: para textos de la electronic Babylonian Library, el modelo ofrece restauraciones con base documental, util en la preparacion de ediciones con aparato critico.
- Investigacion sobre hitita: con el corpus TLHdig, sirve para proponer restauraciones en tablillas hititas y localizar paralelos dentro de ese corpus.
- Docencia de lenguas antiguas: la aplicacion web local permite a estudiantes experimentar con restauraciones y ver de que tablilla procede cada propuesta, sin necesidad de infraestructura en la nube.
- Creacion de pipelines filologicos reproducibles: el paquete Python y los pesos en safetensors permiten integrar la restauracion en flujos de procesamiento por lotes sobre colecciones CDLI u Oracc.
- Evaluacion de hipotesis de restauracion: el modo ensemble de tres semillas ayuda a medir la estabilidad de una propuesta antes de aceptarla en una publicacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre tablillas de test reservadas (sin texto de test ni duplicados entre los textos de entrenamiento), media de tres modelos entrenados. En las tres primeras filas, el porcentaje indica signos restaurados incorrectamente (menor es mejor):

| Prueba | Modelo solo | Con la biblioteca |
|---|---|---|
| Sumerio y acadico, dano simulado | 36,3 % | 29,2 % |
| Hitita (TLHdig), dano simulado | 43,0 % | 39,0 % |
| Textos literarios y eruditos eBL, dano simulado | 47,9 % | 44,6 % |
| Roturas reales respondidas por otro manuscrito (320 casos): restaurados exactamente, % (mayor es mejor) | 40,2 % | 62,8 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 174 millones de parametros, la huella de pesos en fp32 ronda los 0,7 GB y en fp16 unos 0,35 GB, a lo que hay que sumar el vocabulario y la biblioteca de paralelos.
- GPU recomendadas: no disponibles; por tamano, el modelo es apto para GPU de consumo, aunque no se documentan requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de parametros, aunque no hay confirmacion del autor.
- Opciones de despliegue: paquete Python propio (`cuneiform_stoicheia`), aplicacion web local via `uv`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de restauracion de texto cuneiforme ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La licencia CC BY-NC-SA 4.0 prohibe el uso comercial de pesos, vocabulario y ejemplos; los datos de entrenamiento incluyen ediciones de la electronic Babylonian Library, que son no comerciales.
- El modelo opera sobre transliteraciones a nivel de signo, no sobre imagenes de tablillas; no sustituye la autopsia del original.
- Las tasas de error en dano simulado son elevadas (29,2 % a 47,9 % de signos restaurados incorrectamente), por lo que toda propuesta requiere revision filologica.
- En roturas reales, incluso con la biblioteca, solo se restauro exactamente el 62,8 % de los casos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma mas alla de los corpora cubiertos.
- La documentacion completa esta pendiente de publicacion, lo que limita la reproducibilidad de detalles de entrenamiento.
- El repositorio incluye varios ficheros de pesos (modelo unico y tres semillas), lo que exige seleccionar el adecuado y gestionar el espacio de 4,6 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ericu950/cuneiform-stoicheia
- Dataset de la biblioteca de paralelos: https://huggingface.co/datasets/Ericu950/cuneiform-stoicheia-library
- Repositorio de codigo y cuaderno de demostracion: https://github.com/ericu9500/cuneiform-stoicheia
- Aplicacion web local: https://raw.githubusercontent.com/ericu9500/cuneiform-stoicheia/main/app/app.py
