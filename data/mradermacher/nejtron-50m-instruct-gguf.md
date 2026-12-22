# mradermacher/Nejtron-50M-Instruct-GGUF

## Resumen

Nejtron-50M-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-1-50M-Instruct, desarrollado originalmente por Jadro-ML y cuantizado por mradermacher. Se trata de un modelo de lenguaje de muy pequeno tamano (aproximadamente 51,9 millones de parametros) orientado a generacion de texto conversacional en ingles, con un enfoque en instrucciones y chat.

El modelo esta construido sobre una arquitectura tipo Llama (transformers) y su nombre y etiquetas lo vinculan al dataset TinyStories, lo que sugiere un entrenamiento orientado a historias cortas y texto sencillo. Su principal relevancia radica en que permite ejecutar un modelo de chat instructivo en hardware extremadamente modesto, incluso en CPU o GPUs de gama baja, gracias a sus cuantizaciones GGUF de entre 0,1 y 0,2 GB.

Al estar disponible bajo licencia Apache 2.0 y en multiples formatos de cuantizacion (Q2_K hasta f16), es util para experimentacion, prototipado rapido, investigacion sobre modelos pequenos y despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformers) |
| Parametros totales | 51.919.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es Nejtron-1-50M-Instruct, de Jadro-ML, con arquitectura tipo Llama implementada en la libreria transformers. Con 51,9 millones de parametros, es un modelo de escala muy reducida. Las etiquetas del repositorio incluyen "llama", "tinystories", "small-language-model", "chat" e "instruct", lo que indica que fue entrenado o ajustado con datos de TinyStories (historias cortas y sencillas en ingles) y posteriormente refinado para seguir instrucciones y mantener conversaciones.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF la realiza mradermacher mediante conversion estatica desde el modelo original en transformers; no se ofrecen cuantizaciones ponderadas o imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles, orientada a historias cortas y texto sencillo (herencia de TinyStories).
- Modo conversacional e instructivo: el modelo esta ajustado para seguir instrucciones y mantener intercambios de chat.
- Generacion de texto creativo de baja complejidad (relatos breves, descripciones simples).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (etiqueta "en").
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado rapido de chatbots: permite montar un asistente conversacional minimo en ingles en cuestion de segundos, sin GPU, gracias a sus cuantizaciones de ~0,1 GB.
- Educacion y demostraciones: util para ensenar conceptos de inferencia LLM, cuantizacion GGUF y despliegue local en portatiles o Raspberry Pi.
- Generacion de micro-relatos: adecuado para producir historias cortas y sencillas en ingles, aprovechando su entrenamiento con TinyStories.
- Pruebas de pipelines de inferencia: sirve como modelo de humo para validar integraciones con llama.cpp, Ollama o servidores compatibles con endpoints, antes de pasar a modelos mayores.
- Experimentacion academica sobre modelos pequenos: permite estudiar comportamientos de modelos de ~50M de parametros, efectos de la cuantizacion en calidad y latencia.
- Despliegue en entornos embebidos o sin GPU: al caber en menos de 200 MB, puede ejecutarse en dispositivos con memoria muy limitada para tareas de generacion de texto basica.
- Filtrado o generacion de texto corto en aplicaciones offline: util en escenarios sin conexion donde se requiere un generador de texto ligero en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,1 y 0,2 GB segun cuantizacion (Q2_K ~0,1 GB; f16 ~0,2 GB).
- GPU recomendadas: cualquier GPU consumer es sobrada; el modelo cabe en CPU y en GPUs integradas. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (incluso GTX 1050, iGPU o Raspberry Pi) y en CPU convencional.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints; el repo esta marcado como "endpoints_compatible". Tambien puede usarse con transformers cargando el modelo base en safetensors (no incluido en este repo).
- Latencia y throughput estimados: no disponibles; por el tamano (51,9M de parametros), se espera baja latencia y alto throughput incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nejtron-50M-Instruct-GGUF | 51,9M | no disponible | Apache 2.0 | GGUF | Modelo TinyStories en ingles, cuantizado por mradermacher |
| Nejtron-1-50M-Instruct (base) | 51,9M | no disponible | Apache 2.0 | safetensors (transformers) | Modelo original de Jadro-ML |
| TinyStories-33M (modelos de referencia del dataset) | ~33M | no disponible | variable | safetensors | Modelos de investigacion sobre TinyStories; comparacion orientativa, datos no disponibles en esta ficha |
| Modelos Llama pequenos (p. ej. Llama 3.2 1B) | ~1.000M | hasta 128K (segun version) | Llama Community License | safetensors, GGUF | Mucho mayores y mas capaces; no directamente comparables en escala |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con TinyStories, el vocabulario y los temas estan sesgados hacia historias infantiles y texto sencillo.
- Riesgo de alucinacion: alto en tareas de conocimiento factual, dado el reducido tamano y el enfoque del dataset de entrenamiento.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada y probablemente sea corta por su escala.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones adicionales conocidas.
- Caveats para produccion: no es apto para tareas que requieran razonamiento complejo, codigo, matematicas o conocimiento general; su uso realista es experimental o educativo. Al ser una cuantizacion estatica, la calidad puede degradarse en cuantizaciones bajas (Q2_K, Q3_K_S); se recomienda Q4_K_M o superior para uso general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nejtron-50M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nejtron-50M-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
