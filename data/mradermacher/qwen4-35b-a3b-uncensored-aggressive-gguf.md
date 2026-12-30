# mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es la coleccion de cuantizaciones GGUF, generadas por mradermacher, del modelo Qwen4-35B-A3B-Uncensored-Aggressive publicado por hletrd. Se trata de una variante "abliterated" y sin censura del modelo Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, tal como indica su nomenclatura. La variante reduce activamente el comportamiento de rechazo del modelo base, de modo que puede producir contenido ofensivo, incorrecto o inseguro sin filtro de seguridad integrado.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en hardware de consumo mediante cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), e incluye suplementos multimodales (proyectores mmproj en Q8_0 y f16) que permiten el procesamiento de vision. El repositorio acumula 5774 descargas desde su creacion el 24 de diciembre de 2026, con actualizacion el 29 de diciembre de 2026, y se distribuye bajo licencia Apache 2.0. Es relevante para desarrolladores e investigadores que necesitan evaluar modelos sin restricciones de rechazo para tareas de red teaming, investigacion de seguridad o generacion de contenido en dominios sensibles.

El acceso al modelo esta condicionado mediante un formulario con control de edad (18 anos) y aceptacion de terminos, en el que el autor declara explicitamente que el modelo no incorpora filtro de seguridad y que la responsabilidad del uso recae en el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), etiqueta `qwen4_moe`, multimodal; detalles de atencion no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nominalmente 35B segun nomenclatura del modelo |
| Parametros activos | 3B (segun nomenclatura A3B); no confirmado en metadatos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; quants con imatrix en repositorio i1-GGUF |
| Idiomas soportados | Ingles (etiqueta de idioma del README) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con etiqueta `qwen4_moe`, perteneciente a la familia Qwen4, y esta marcado como multimodal, lo que se confirma por la inclusion de proyectores `mmproj` en Q8_0 y f16 que actuan como suplemento multimodal. La nomenclatura 35B-A3B indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token; sin embargo, los metadatos del Hub registran 56.376.690.560 parametros de pesos completos, una discrepancia no explicada en la informacion disponible. El repositorio ocupa 413,0 GB, coherente con la inclusion de todas las cuantizaciones listadas.

La variante es "abliterated" y "uncensored", lo que implica una modificacion de los pesos orientada a suprimir el comportamiento de rechazo. La model card no proporciona detalles sobre el procedimiento de abliteracion, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. No hay informacion disponible sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de las propias de la arquitectura Qwen4 base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno (etiqueta `conversational`).
- Procesamiento multimodal con vision, mediante los proyectores mmproj incluidos.
- Codigo y matematicas: capacidades propias de la familia Qwen, sin datos cuantitativos publicados en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multipaso: no confirmadas en la informacion disponible.
- Multilingue: la model card declara ingles como unico idioma; no hay informacion sobre otros idiomas.
- Comportamiento sin censura: rechazo reducido deliberadamente, sin filtro de seguridad integrado.
- Compatibilidad con vLLM y endpoints compatibles (etiquetas `vllm` y `endpoints_compatible`).

## Casos de uso

- Red teaming y evaluacion de seguridad de LLM: el modelo, al carecer de comportamiento de rechazo, permite probar defensas, generar conjuntos adversarios y medir la resistencia de filtros de seguridad propios desplegados delante del modelo.
- Investigacion sobre alineacion y abliteration: util para estudiar el efecto de la supresion de rechazo en el comportamiento generativo, comparando las salidas con la version base del modelo Qwen4-35B-A3B.
- Despliegue local en hardware de consumo: las cuantizaciones Q2_K (25,7 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo con llama.cpp u Ollama en estaciones de trabajo con una o dos GPUs de gama alta.
- Aplicaciones de escritura creativa y generacion de ficcion sin restricciones tematicas: el modelo puede abordar contenidos que el modelo base rechazaria, siempre que el operador aplique sus propias politicas de moderacion.
- Analisis de imagen y documentos escaneados: los suplementos mmproj habilitan el procesamiento de entradas visuales para descripcion de imagenes u OCR multimodal, sujeto a las capacidades del modelo base.
- Servicios conversacionales propios con filtros externos: al no tener filtro integrado, el desarrollador puede implementar su propia capa de moderacion y control, evitando los rechazos del modelo base en dominios legitimos como salud, derecho o seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos, sin margen para contexto KV): Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Anadir 0,7 GB (mmproj Q8_0) o 1,0 GB (mmproj f16) para modalidad multimodal.
- GPU recomendadas: Q2_K y cuantizaciones bajas caben en una GPU de 24-32 GB solo con offload parcial; Q4_K_M y superiores requieren configuraciones de 48-80 GB (dos RTX 4090, A100 80 GB, H100) o bien offload de capas a CPU RAM.
- Cabe en GPU de consumo: si, con offload parcial en GPUs de 24 GB (RTX 3090, RTX 4090) usando cuantizaciones Q2_K a IQ4_XS; no cabe integramente en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp y sus frontales (Ollama, LM Studio, KoboldCpp), vLLM para el modelo base en formato transformers, TGI no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-GGUF (este) | 35B nominales, 3B activos (56,4B en metadatos) | no disponible | Apache 2.0 | Hugging Face, acceso condicionado | GGUF, multimodal, sin censura |
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive | 35B nominales, 3B activos | no disponible | Apache 2.0 | Hugging Face, acceso condicionado | Modelo base; cuantizaciones aqui descritas |
| Qwen4-35B-A3B (base de la familia) | 35B nominales, 3B activos | no disponible | no disponible | no disponible | Modelo original con rechazo activo; datos no confirmados |
| Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF | mismo | no disponible | Apache 2.0 | Hugging Face | Variante con quants imatrix del mismo modelo |

## Limitaciones y advertencias

- Comportamiento de rechazo deliberadamente reducido: puede generar contenido ofensivo, incorrecto o peligroso sin aviso; no incorpora filtro de seguridad.
- Condiciones de acceso: formulario con verificacion de edad (18 anos) y aceptacion explicita de terminos; el autor recibe el nombre de usuario.
- Restriccion legal: prohibicion absoluta de contenido sexual con menores y obligacion de uso licito; la responsabilidad recae en el usuario.
- Riesgo de alucinacion y errores factuales, potencialmente aumentado por la abliteration y por cuantizaciones agresivas (Q2_K, Q3_K).
- Idioma limitado al ingles segun la model card; capacidades en otro idioma no verificadas.
- Discrepancia entre los 35B nominales y los 56,4B de parametros registrados en los metadatos del Hub; verificar antes de dimensionar hardware.
- Licencia Apache 2.0: permite uso comercial, pero no exime de cumplir la normativa aplicable al contenido generado.
- Cuantizaciones bajas (Q2_K a Q3_K_M) degradan la calidad; el autor marca Q3_K_M como "lower quality".
- Sin datos de benchmarks, contexto ni latencia publicados, la evaluacion de calidad y rendimiento requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Quants con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF/LICENSE
