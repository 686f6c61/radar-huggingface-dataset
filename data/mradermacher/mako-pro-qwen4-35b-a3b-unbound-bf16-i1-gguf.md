# mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF

## Resumen

Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF es una cuantizacion en formato GGUF, generada con ficheros imatrix (quants ponderados), del modelo SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16, una variante derivada de la familia Qwen4 en configuracion Mixture-of-Experts (MoE) con 35B de parametros totales y 3B activos por token. El trabajo de cuantizacion lo firma mradermacher, que publica tanto quants estaticos como quants imatrix con el objetivo de facilitar la ejecucion local del modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo base combina tecnicas de merge y delta-transplant sobre pesos en BF16, con etiquetas que apuntan a capacidades de codigo y multimodalidad, y una ventana de contexto y arquitectura interna que no se detallan en la informacion disponible. Al tratarse de un MoE de 35B con solo 3B activos, el atractivo principal es obtener calidad de un modelo grande con coste de inferencia cercano al de un modelo de 3B, siempre que se disponga de memoria suficiente para cargar todos los expertos.

La relevancia actual radica en que estos quants permiten desplegar el modelo en estaciones de trabajo con GPU de consumo o incluso en CPU con memoria RAM amplia, algo inviable con el BF16 original (56.376.690.560 parametros). La licencia Apache 2.0 facilita su uso comercial, aunque el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun etiquetas qwen4_moe y moe; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (fichero .imatrix.gguf); quants estaticos disponibles en el repositorio hermano (Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 26,0 GB); el modelo base en BF16 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un Mixture-of-Experts de la familia Qwen4, con 35B de parametros totales y 3B activos, entrenado en BF16. Las etiquetas del repositorio mencionan tecnicas de merge y delta-transplant, lo que sugiere que el modelo SharkQuant se construyo combinando pesos de modelos previos mediante trasplante de deltas, una tecnica habitual para fusionar capacidades de distintos checkpoints sin reentrenar desde cero. Tambien aparece la etiqueta swift, que podria referirse al framework de ajuste fino Swift, aunque no se confirma en la model card.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF, DPO u otras fases de alineamiento, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. El proceso de cuantizacion empleado por mradermacher es el estandar de quants imatrix ponderados, que calibran la importancia de cada tensor con un dataset de calibracion para reducir la perdida de calidad en tipos de cuantizacion bajos (Q2, Q3, IQ2, IQ3).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational y el pipeline de transformers.
- Capacidades de programacion, segun la etiqueta coding; no se detallan benchmarks ni lenguajes.
- Capacidades multimodales: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj (si los hay) se encuentran en el repositorio de quants estaticos.
- Razonamiento multi-paso y agentes: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en una estacion de trabajo con llama.cpp usando un quant Q4_K_M o IQ4_XS, ofreciendo sugerencias de codigo y explicaciones en ingles sin depender de API externas, gracias a su naturaleza MoE que activa solo 3B parametros por token.
- Analisis de imagenes en local: al ser un modelo de vision, puede emplearse para describir imagenes, extraer texto o responder preguntas sobre capturas, cargando el fichero mmproj junto con el GGUF principal en llama.cpp.
- Chat conversacional en ingles para equipos tecnicos: con la etiqueta conversational y licencia Apache 2.0, es adecuado para integrarlo en herramientas internas de documentacion o soporte en ingles.
- Prototipado de agentes con memoria larga: aunque la longitud de contexto no esta documentada, el despliegue con llama.cpp permite ajustar el contexto segun la VRAM disponible, util para pruebas de pipelines multi-turno.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el fichero imatrix y multiples tipos de quant, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad para decidir el punto de equilibrio en produccion.
- Despliegue en servidores sin GPU: los quants Q2_K_S o IQ2_XXS reducen el peso lo suficiente para ejecutar el modelo en CPU con RAM amplia, util para entornos de laboratorio o pruebas offline.
- Fine-tuning ligero posterior: al estar disponible el modelo base en BF16 y la licencia Apache 2.0, se puede partir de el para ajustes especificos de dominio antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del quant elegido. El repo completo ocupa 26,0 GB; los quants Q4_K_M o IQ4_XS de un modelo de 35B MoE suelen situarse en el rango de 18-22 GB, mientras que Q2_K_S o IQ2_XXS pueden bajar a 10-13 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados.
- GPU recomendadas: para quants de alta calidad (Q5/Q6) se requiere una GPU con 24 GB o mas (RTX 3090, RTX 4090, A6000); para quants Q4 o inferiores puede bastar con 16-24 GB; en entornos de servidor, A100 40/80 GB o H100 permiten cargar el modelo completo en BF16 o quants altos con contexto amplio.
- GPU de consumo: si cabe en RTX 4090 (24 GB) con quants Q4/IQ4 y contexto moderado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo con quants Q2/Q3 o descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, koboldcpp y servidores compatibles con GGUF; para el modelo base en BF16, transformers y vLLM/TGI si la arquitectura Qwen4 MoE esta soportada.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos, el throughput por token deberia ser notablemente superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF (imatrix) | Quantizacion de mradermacher de un merge Qwen4 MoE; solo ingles |
| Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF (estatico) | Repositorio hermano con quants estaticos y mmproj |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16 | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | BF16 | Modelo base sin cuantizar |
| Qwen MoE de referencia (p. ej. Qwen3-30B-A3B) | 30B totales / 3B activos | no disponible en esta ficha | Apache 2.0 (segun familia Qwen) | safetensors, GGUF | Alternativa de la misma familia y tamano activo; datos no verificados en esta busqueda |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Sesgos: no hay informacion sobre sesgos conocidos; al ser un merge de modelos, puede heredar sesgos de los checkpoints originales.
- Alucinacion: no hay evaluaciones publicadas de fidelidad; como todo LLM, puede generar contenido incorrecto, especialmente en quants muy agresivos (Q2/IQ2).
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Cuantizacion: los quants de baja precision (Q2_K_S, IQ1_S, IQ2_XXS) degradan la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base SharkQuant y de los componentes Qwen4 originales.
- Multimodalidad: los ficheros mmproj no estan en este repositorio, sino en el de quants estaticos; sin ellos, el modelo no procesa imagenes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria que confirme el comportamiento real de los quants.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16
- Quants estaticos (incluye mmproj): https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
