# mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF es la version cuantizada con imatrix del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, publicada por mradermacher. Se trata de una adaptacion (post-entrenamiento con SFT y RL) del modelo Qwen4 en su variante MoE de 35B de parametros con aproximadamente 3B activos por token (etiqueta 35b-a3b), orientada a tareas multimodales (vision), codigo, matematicas, razonamiento, agentes y roleplay, y presentada explicitamente como "uncensored" (sin filtros de rechazo). El autor del modelo base es el usuario master-is-six.

El repositorio que nos ocupa contiene unicamente pesos en formato GGUF generados con cuantizacion ponderada por imatrix, pensados para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.). El repositorio estatico hermano contiene los cuantos estandar y los ficheros mmproj necesarios para la parte de vision. La licencia declarada es Apache 2.0 y los idiomas soportados segun la model card son ingles y chino.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Qwen4 con arquitectura MoE y capacidades multimodales; por otro, advierte de que la informacion publicada es muy escasa (cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin benchmarks y con una discrepancia notable entre la etiqueta "35B" y el recuento real de parametros en safetensors, 56.376.690.560). Todo ello obliga a tratar los datos con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiquetas qwen4-moe, moe, 35b-a3b); multimodal con vision |
| Parametros totales | 56.376.690.560 (recuento real en safetensors del modelo base); la etiqueta comercial indica 35B |
| Parametros activos | aproximadamente 3B por token (según etiqueta 35b-a3b); no confirmado en detalle |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L (no listado), Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M; fichero imatrix incluido |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como qwen4-moe y 35b-a3b, lo que indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sin embargo, el recuento real de parametros del repositorio base en safetensors es de 56.376.690.560, cifra que no cuadra con la etiqueta y que conviene tener en cuenta al planificar el despliegue. El modelo es multimodal (vision) y dispone de ficheros mmproj en el repositorio estatico para habilitar la entrada de imagenes en llama.cpp.

El proceso de entrenamiento declarado incluye post-entrenamiento con SFT y RL (etiquetas post-trained, sft, rl) y una fase descrita como "enhanced-reference". Tambien aparece la etiqueta mtp, que en la familia Qwen suele asociarse a multi-token prediction. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni los detalles del pipeline de RLHF/DPO. La calificacion "uncensored" indica que el autor ha eliminado o reducido los mecanismos de rechazo del modelo original, lo que afecta directamente a las advertencias de uso.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational).
- Razonamiento y resolucion de problemas (etiqueta reasoning).
- Generacion y comprension de codigo (etiqueta coding).
- Matematicas (etiqueta math).
- Capacidades multimodales de vision mediante ficheros mmproj (etiqueta multimodal, vision).
- Soporte de agentes y flujos multi-paso (etiqueta agent).
- Roleplay y personificacion (etiqueta roleplay), reforzado por el caracter "uncensored".
- Multilinguismo limitado a ingles y chino segun la model card.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta etiquetado como roleplay y uncensored, por lo que puede mantener personajes y tramas sin los rechazos tipicos de modelos alineados; su ventana de contexto, aunque no documentada, permite conversaciones multi-turno prolongadas.
- Asistencia de codigo en local: con cuantizaciones Q4_K_M o Q5_K_M cabe en equipos de gama alta y permite autocompletado, explicacion y refactorizacion de codigo sin enviar datos a la nube.
- Analisis de documentos con imagenes: gracias a los ficheros mmproj del repositorio estatico, puede procesar capturas, diagramas o graficos junto a texto, util para extraer informacion de informes escaneados.
- Razonamiento matematico asistido: la etiqueta math sugiere capacidad para resolver problemas paso a paso; adecuado para tutoria o generacion de ejercicios en ingles y chino.
- Prototipado de agentes: la etiqueta agent indica que puede encadenar pasos; se usaria como nucleo de un agente local en llama.cpp con herramientas externas orquestadas por el desarrollador, ya que el tool calling nativo no esta documentado.
- Experimentacion en investigacion sobre alineacion: al ser uncensored, sirve para estudiar el comportamiento de modelos sin filtros y comparar con variantes alineadas, siempre en entornos controlados.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs consumer con VRAM limitada, a costa de perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo pesa 26,0 GB, pero las cuantizaciones individuales varian; las IQ2/IQ3 pueden ocupar del orden de 10-15 GB y las Q5_K_M/Q6_K superan los 20 GB. No se dispone de cifras exactas por cuanto en la informacion proporcionada.
- GPU recomendadas: para cuantizaciones altas (Q5/Q6) se requiere una GPU con 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100); para cuantizaciones bajas (IQ2/IQ3) podria bastar con 12-16 GB.
- Cabe en GPU consumer: si, en modelos como RTX 4090 (24 GB) con cuantizaciones Q4/Q5, y en RTX 3060/4060 Ti (12-16 GB) con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la parte de vision requiere cargar el fichero mmproj correspondiente del repositorio estatico.
- Latencia y throughput: no disponibles. Al ser MoE con unos 3B activos, el throughput por token deberia ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF | 56,4B reales (etiqueta 35B-A3B) | no disponible | Apache 2.0 | GGUF | Vision, uncensored, MoE |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (base) | 56,4B reales | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF (estatico) | 56,4B reales | no disponible | Apache 2.0 | GGUF | Cuantos estandar y mmproj |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa con alternativas como Qwen2.5-VL o Mixtral.

## Limitaciones y advertencias

- El modelo esta marcado como "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido ofensivo, ilegal o peligroso. No es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo elevado de alucinacion, especialmente en tareas factuales y en chino, idioma para el que no se documenta calidad.
- Solo soporta ingles y chino segun la model card; el rendimiento en castellano no esta garantizado.
- Discrepancia entre la etiqueta "35B" y los 56,4B reales de parametros: puede provocar errores al estimar requisitos de memoria.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- No hay benchmarks publicados ni descargas/likes, lo que impide validar la calidad del modelo.
- Aunque la licencia es Apache 2.0, el caracter uncensored y el origen del post-entrenamiento (SFT/RL no documentados) plantean riesgos legales y eticos en uso comercial.
- La parte de vision requiere ficheros mmproj del repositorio estatico; en este repositorio i1 no se incluyen.
- El modelo base es una adaptacion no oficial de Qwen4; no hay garantia de soporte ni mantenimiento por parte de Alibaba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Repositorio estatico (cuantos estandar y mmproj): https://huggingface.co/mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
