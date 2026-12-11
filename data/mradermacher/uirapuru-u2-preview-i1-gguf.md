# mradermacher/Uirapuru-U2-Preview-i1-GGUF

## Resumen

Uirapuru-U2-Preview-i1-GGUF es la versión cuantizada con imatrix del modelo Uirapuru-U2-Preview, desarrollado originalmente por SynastriaNetworks y convertido a formato GGUF por mradermacher. Se trata de un modelo de aproximadamente 56.380 millones de parámetros (56,4 B) orientado a generación de código, uso como agente y conversación, con especial atención al portugués. La cuantización con imatrix permite ejecutar un modelo de este tamaño en hardware más modesto manteniendo una calidad superior a las cuantizaciones estáticas equivalentes.

El modelo base está etiquetado como "preview", lo que indica que se trata de una versión preliminar sujeta a cambios. La información pública disponible sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada: la model card del repositorio cuantizado se limita a describir el proceso de cuantización y no detalla las características técnicas del modelo original. Esto obliga a tratar muchos parámetros como "no disponible" en esta ficha.

La relevancia de esta ficha radica en que documenta una de las pocas vías prácticas de ejecutar un modelo de 56 B en local mediante llama.cpp u otros motores compatibles con GGUF, con cuantizaciones que van desde IQ1_S hasta Q6_K. El repositorio fue creado en diciembre de 2026 y, en el momento de la consulta, no registra descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el ecosistema transformers; sin confirmar) |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ4_XS, IQ4_NL (small), Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | portugues (pt) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix); pesos originales en safetensors en el repositorio base |
| Tamano del repositorio | 54,1 GB |
| Modelo base | SynastriaNetworks/Uirapuru-U2-Preview |
| Cuantizador | mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Uirapuru-U2-Preview: la model card del repositorio cuantizado no describe si se trata de un transformer denso, un MoE o una arquitectura hibrida. El unico dato estructural fiable es el recuento de parametros en safetensors (56.376.690.560), que situa al modelo en la franja de 56 B, un tamano tipico de modelos densos de gran escala. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias.

En cuanto al proceso de cuantizacion, el repositorio aplica cuantizaciones ponderadas con imatrix (matriz de importancia) generadas a partir del propio modelo, lo que mejora la calidad de las cuantizaciones de baja precision frente a las estaticas. El repositorio incluye un fichero imatrix (0,5 GB) para que terceros puedan generar sus propias cuantizaciones. La model card menciona que se trata de un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico (mradermacher/Uirapuru-U2-Preview-GGUF). No se confirma en la informacion disponible que el modelo incluya realmente capacidades multimodales mas alla de esa nota generica del cuantizador.

## Capacidades

- Generacion de texto conversacional en portugues, segun las etiquetas del repositorio ("conversational", "portuguese").
- Generacion y asistencia en codigo, segun la etiqueta "code".
- Uso como agente, segun la etiqueta "agent".
- Compatibilidad con endpoints (etiqueta "endpoints_compatible" en los tags de Hugging Face).
- Capacidad de vision: la model card del cuantizador indica que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico; no se confirma en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: solo portugues confirmado; el resto no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistencia conversacional en portugues: el modelo puede mantener dialogos multi-turno en portugues gracias a su naturaleza conversacional y a su volumen de parametros, adecuado para respuestas matizadas en atencion al usuario de habla portuguesa.
- Generacion de codigo en flujos de desarrollo: con la etiqueta "code", puede emplearse para autocompletar funciones, generar tests o explicar fragmentos de codigo dentro de un IDE o pipeline, siempre que se valide la salida.
- Agentes automatizados de proposito general: la etiqueta "agent" sugiere su uso en bucles de razonamiento multi-paso y orquestacion de herramientas, aunque la ausencia de documentacion sobre tool calling obliga a validar esta capacidad empiricamente.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en equipos con 16-24 GB de VRAM o incluso en CPU con suficiente RAM, lo que facilita prototipado sin infraestructura de GPU dedicada.
- Traduccion y redaccion en portugues: util para equipos que necesitan generar o revisar contenido en portugues (Brasil o Portugal) con un modelo autoalojado y sin dependencia de APIs externas.
- Investigacion sobre cuantizacion: el fichero imatrix incluido y la amplia gama de cuantizaciones lo convierten en un caso de estudio para medir la degradacion de calidad entre IQ1 y Q6_K en un modelo de 56 B.
- Fine-tuning o evaluacion comparativa: al estar disponible el modelo base en safetensors, puede servir como punto de partida para ajuste fino o para comparativas de rendimiento entre cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Como referencia orientativa para 56 B: Q2_K en torno a 20-22 GB, Q3_K_M en torno a 26-28 GB, Q4_K_M en torno a 33-35 GB, Q5_K_M en torno a 39-41 GB y Q6_K en torno a 46-48 GB (estimaciones aproximadas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas (Q5/Q6) con contexto largo; A100 40 GB o RTX 6000 Ada para Q4_K_M; RTX 4090 (24 GB) solo para cuantizaciones IQ2/IQ3 o Q4 con contexto reducido y offload parcial.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones IQ2/IQ3 o Q4_K_S con offload de capas a CPU; en GPUs de 16 GB solo con cuantizaciones IQ1/IQ2 muy agresivas y calidad degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; el repositorio base en safetensors permite vLLM o TGI, pero esta version cuantizada esta pensada para llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uirapuru-U2-Preview-i1-GGUF | 56,4 B | no disponible | no disponible | GGUF (imatrix) | Enfoque en portugues, codigo y agentes; version preview |
| Uirapuru-U2-Preview (base) | 56,4 B | no disponible | no disponible | safetensors | Modelo original de SynastriaNetworks |
| Uirapuru-U2-Preview-GGUF (estatico) | 56,4 B | no disponible | no disponible | GGUF (estatico) | Cuantizaciones sin imatrix del mismo modelo |

No se dispone de informacion suficiente para comparar con modelos de otros desarrolladores (por ejemplo, alternativas de 50-70 B en portugues) sin inventar datos. La comparativa se limita, por tanto, a las variantes del propio modelo.

## Limitaciones y advertencias

- Version "preview": el modelo base esta etiquetado como preliminar y puede cambiar o retirarse sin aviso.
- Idiomas: solo el portugues esta confirmado; el rendimiento en castellano, ingles u otros idiomas no esta documentado.
- Licencia no disponible: no puede confirmarse el uso comercial; es imprescindible verificar la licencia del modelo base (SynastriaNetworks/Uirapuru-U2-Preview) antes de desplegarlo en produccion.
- Riesgo de alucinacion: sin benchmarks publicados ni documentacion de entrenamiento, no es posible estimar la fiabilidad factual del modelo.
- Cuantizaciones agresivas: las variantes IQ1/IQ2 degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Capacidades de vision y tool calling no verificadas: las etiquetas las sugieren, pero no hay documentacion que las confirme.
- Sin adopcion comunitaria: cero descargas y cero "likes" en el momento de la consulta, lo que implica ausencia de validacion independiente.
- Contexto desconocido: no se puede planificar el uso con documentos largos sin conocer la ventana de contexto real.

## Enlaces

- Repositorio Hugging Face (cuantizado imatrix): https://huggingface.co/mradermacher/Uirapuru-U2-Preview-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Uirapuru-U2-Preview-GGUF
- Modelo base: https://huggingface.co/SynastriaNetworks/Uirapuru-U2-Preview
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Uirapuru-U2-Preview-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
