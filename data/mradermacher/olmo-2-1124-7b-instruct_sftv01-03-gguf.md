# mradermacher/OLMo-2-1124-7B-Instruct_SFTv01.03-GGUF

## Resumen

OLMo-2-1124-7B-Instruct_SFTv01.03-GGUF es la version cuantizada en formato GGUF del modelo ajustado por Neelectric a partir de OLMo-2-1124-7B-Instruct de AI2 (Allen Institute for AI). El ajuste fino (SFT) se realizo con el framework TRL sobre el dataset Neelectric/OpenR1-Math-cn_k12-86k, orientado a matematicas de nivel escolar. Las cuantizaciones las genera mradermacher, publicador habitual de conversiones GGUF en Hugging Face.

El modelo original tiene 7.298.617.344 parametros (aproximadamente 7,3 mil millones) y esta disenado para generacion de texto conversacional. Su relevancia practica radica en que ofrece una alternativa abierta y ejecutable localmente, con cuantizaciones desde 3,0 GB (Q2_K) hasta 14,7 GB (f16), lo que permite desplegarlo en hardware de consumo.

No obstante, la informacion disponible es limitada: no se detallan la longitud de contexto, la licencia, ni resultados de benchmarks especificos para este ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de OLMo-2-1124-7B-Instruct; detalles especificos no disponibles) |
| Parametros totales | 7.298.617.344 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base OLMo-2-1124-7B-Instruct pertenece a la familia OLMo 2 de AI2, una arquitectura transformer de tipo decoder-only con 7,3 mil millones de parametros. Sobre esa base, Neelectric aplico un ajuste fino supervisado (SFT) usando TRL y el pipeline de open-r1, con el dataset Neelectric/OpenR1-Math-cn_k12-86k, un conjunto orientado a problemas matematicos de educacion escolar.

Los detalles exactos de la arquitectura interna (numero de capas, dimension de cabezas de atencion, uso de RMSNorm o SwiGLU, etc.) no se recogen en la informacion disponible. Tampoco hay datos sobre si se aplicaron tecnicas de RLHF o DPO adicionales. La conversion a GGUF realizada por mradermacher incluye cuantizaciones estaticas; existe una version alternativa con cuantizaciones de tipo imatrix (i1) alojada en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico, reforzado por el dataset de ajuste fino orientado a matematicas de nivel escolar (OpenR1-Math-cn_k12).
- Ajuste especifico para tareas de resolucion de problemas matematicos de contenido K-12.
- Soporte de conversacion multi-turno (etiqueta `conversational` en la model card).
- Compatibilidad con endpoints tipo transformers.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Tutoria matematica para estudiantes de educacion primaria y secundaria: el ajuste sobre OpenR1-Math-cn_k12 permite generar explicaciones paso a paso de problemas de aritmetica, algebra y geometria escolar. Util para plataformas educativas que necesitan contenido en ingles.
- Generacion de respuestas en chatbots de bajo coste: con cuantizaciones Q4_K_M (4,6 GB), puede desplegarse en servidores modestos o estaciones de trabajo, sirviendo como modelo de referencia para prototipos conversacionales.
- Evaluacion comparativa de ajustes finos: investigadores que estudian el efecto del SFT sobre OLMo-2 pueden usar esta variante como punto de comparacion frente al modelo original de AI2.
- Investigacion sobre cuantizacion: la variedad de cuantizaciones (desde Q2_K hasta f16) permite medir la degradacion de calidad en tareas matematicas conforme baja la precision.
- Educacion offline en entornos sin conexion: al ejecutarse localmente con llama.cpp o Ollama, sirve para generar ejercicios y explicaciones en aulas con hardware limitado y sin acceso a internet.
- Experimentacion en ensenanza de modelos de lenguaje: el modelo y sus cuantizaciones son utiles en cursos para ilustrar el flujo completo SFT -> cuantizacion GGUF -> inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB (Q2_K), 4,3-4,6 GB (Q4_K_S/Q4_K_M, recomendadas), 5,3 GB (Q5_K_M), 7,9 GB (Q8_0) y 14,7 GB para f16, sin contar el espacio adicional para la ventana de contexto y el estado de la clave/valor.
- GPU recomendadas para f16: A100 40 GB, H100, o cualquier GPU con 16 GB o mas (RTX 4090, RTX A4000 16 GB).
- GPU recomendadas para cuantizaciones Q4: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 3080 10 GB, o incluso tarjetas de 6-8 GB con cuantizaciones Q3.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas usando Q3/Q4; tambien es viable en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como TGI o vLLM en modos parciales. La versión original en safetensors puede desplegarse con transformers, vLLM, TGI.
- Latencia y throughput: no disponible (no se proporcionan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OLMo-2-1124-7B-Instruct_SFTv01.03 (este) | 7,3 B | no disponible | no disponible | Hugging Face (GGUF) |
| OLMo-2-1124-7B-Instruct (AI2, original) | 7,3 B | no disponible en esta ficha | Apache 2.0 (segun la familia OLMo 2) | Hugging Face |
| Mistral-7B-Instruct | 7,3 B | 32 K | Apache 2.0 | Hugging Face, GGUF |
| Llama 3.1 8B Instruct | 8 B | 128 K | Llama 3.1 Community License | Hugging Face, GGUF |

La comparativa se limita a modelos comparables de 7-8 B; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa. La licencia de este ajuste concreto no consta en la informacion disponible, por lo que conviene verificar el repositorio base Neelectric/OLMo-2-1124-7B-Instruct_SFTv01.03 antes de uso comercial.

## Limitaciones y advertencias

- Licencia no declarada en la model card ni en los metadatos; es imprescindible verificar la licencia del modelo base Neelectric/OLMo-2-1124-7B-Instruct_SFTv01.03 y la del original AI2 OLMo-2-1124-7B-Instruct antes de cualquier uso comercial.
- Solo idioma ingles declarado (en); el rendimiento en castellano no esta garantizado ni documentado.
- Ajuste fino especializado en matematicas escolares: puede degradar capacidades generales del modelo base OLMo-2 fuera de ese dominio.
- Riesgo de alucinacion inherente a modelos de 7 B: en tareas facticas o de calculo complejo los resultados deben validarse.
- Longitud de contexto no disponible: no puede planificarse su uso en contextos largos sin verificar el valor en el repositorio base.
- Cuantizaciones muy agresivas (Q2_K, Q3_K_S) pueden degradar significativamente la calidad en razonamiento matematico; se recomienda Q4_K_M o superior.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso estructurado; no asumirlas sin evaluacion.
- Repositorio con 374 descargas y 0 likes: comunidad muy pequena, poca validacion externa; es un ajuste experimental.
- No se han publicado benchmarks; la calidad no puede compararse objetivamente con la version original ni con otros modelos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/OLMo-2-1124-7B-Instruct_SFTv01.03-GGUF
- Modelo base (safetensors): https://huggingface.co/Neelectric/OLMo-2-1124-7B-Instruct_SFTv01.03
- Version alternativa con cuantizaciones imatrix: https://huggingface.co/mradermacher/OLMo-2-1124-7B-Instruct_SFTv01.03-i1-GGUF
- Pagina de overview de mradermacher para este modelo: https://hf.tst.eu/model#OLMo-2-1124-7B-Instruct_SFTv01.03-GGUF
- Guia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
