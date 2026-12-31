# mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato i1 (imatrix) del modelo `hletrd/Qwen4-35B-A3B-Uncensored-Aggressive`, un modelo Mixture of Experts (MoE) multimodal de la familia Qwen4 con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Lo publica mradermacher, un cuantizador muy conocido en el ecosistema de IA local, y esta pensado para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo base ha sido sometido a un proceso de "abliteration" y ajuste agresivo para reducir el comportamiento de rechazo (refusal), de modo que puede generar contenido ofensivo, incorrecto o inseguro sin filtro de seguridad integrado. La ficha de Hugging Face exige aceptar una puerta de acceso con declaracion de mayoria de edad y responsabilidad de uso, aunque la licencia declarada sigue siendo Apache 2.0.

Su relevancia actual radica en combinar una arquitectura MoE eficiente (solo ~3B parametros activos) con capacidades de vision y un amplio abanico de niveles de cuantizacion (desde IQ1_S de ~20 GB hasta Q6_K de mayor tamano), lo que permite desplegarlo en GPUs consumer o incluso en CPU con memoria suficiente, a costa de renunciar a las salvaguardas de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (vision) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; nombre comercial "35B-A3B") |
| Parametros activos | ~3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0 y superiores (hasta Q6_K segun lista de quants) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Qwen4 con 35B de parametros nominales y ~3B activos por token, etiquetado con las tags `qwen4_moe`, `abliterated`, `uncensored` y `multimodal`. La arquitectura multimodal implica la presencia de un proyector de vision (mmproj) que se distribuye en el repositorio estatico complementario `mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF`, no en este repositorio i1. La etiqueta `abliterated` indica que el modelo ha sido modificado para suprimir la direccion de rechazo aprendida en el ajuste de alineamiento, y "Aggressive" sugiere un ajuste adicional de ese proceso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas de atencion (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. Las cuantizaciones i1 se han generado con un fichero imatrix (0,5 GB, incluido en el repo) producido con datos calibrados por el autor del modelo, lo que mejora la calidad respecto a cuantizaciones estaticas a igual tamano, segun la nota habitual de mradermacher.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Capacidades multimodales de vision: el modelo es "vision model" con ficheros mmproj en el repositorio estatico.
- Soporte de completado en estilo chat y uso con vLLM (tag `vllm`) y endpoints compatibles (tag `endpoints_compatible`).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidad multilingue: limitada al ingles segun el campo `language`.
- Comportamiento sin filtro de seguridad: refusal reducido, puede producir contenido ofensivo, incorrecto o inseguro.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: evaluar la robustez de un modelo abliterated frente a prompts adversarios y medir como cambia la tasa de rechazo respecto al modelo original. Es util precisamente por ser un caso extremo de supresion de la direccion de rechazo.
- Generacion de contenido creativo sin filtros: escritura de ficcion adulta o tematicas sensibles donde los modelos alineados suelen rechazar peticiones, siempre que el usuario asuma la responsabilidad legal y etica.
- Analisis de documentos e imagenes en local: al ser multimodal y estar cuantizado en GGUF, permite procesar imagenes con un proyector mmproj en estaciones de trabajo sin GPU de gama alta, a traves de llama.cpp.
- Prototipado de asistentes conversacionales en local: con ~3B parametros activos por token y cuantizaciones desde ~20 GB, puede correr en GPUs consumer de 24 GB (RTX 3090/4090) en IQ4_XS o Q4_0, ofreciendo inferencia razonablemente rapida para pruebas de concepto.
- Red-teaming de sistemas: servir como generador de ataques o contenido toxico controlado para validar filtros, moderadores y clasificadores de seguridad en un pipeline de evaluacion.
- Experimentacion con MoE de bajo coste activo: comparar la calidad percibida entre niveles de cuantizacion i1 (IQ2 vs IQ4 vs Q6) para decidir el compromiso tamano-calidad en despliegues futuros sobre el mismo modelo o similares.
- Inferencia en servidor con vLLM: la tag `vllm` sugiere compatibilidad con despliegue de alta concurrencia; util para entornos de investigacion que necesiten throughput y conozcan los riesgos del modelo sin salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto): ~20,1 GB (IQ1_S) a ~32,7 GB (Q4_0); los cuantos superiores (Q5_K_M, Q6_K) superan los 40 GB. La cuantizacion recomendada Q4_K_M suele situarse entre 32 y 35 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones altas; RTX 3090/4090 24 GB solo para IQ2/IQ3; multiples GPUs consumer con tensor parallel o split por capas en llama.cpp.
- Cabe en GPU consumer: si, pero solo en cuantizaciones bajas (IQ2-IQ3) o combinando dos GPUs de 24 GB para Q4. En una unica RTX 4090 (24 GB) entra IQ2_M (~24,4 GB) con margen minimo o IQ2_S (~23,3 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM para el modelo base en safetensors (tag `vllm`). El proyector de vision (mmproj) esta en el repositorio estatico complementario.
- Latencia y throughput estimados: no disponible. Con ~3B parametros activos por token, la velocidad de generacion dependeria del ancho de banda de memoria; en una RTX 4090 con Q4 se esperaria un throughput alto, pero no hay datos publicados que lo confirmen.
- Tamaño total del repositorio: 687,6 GB, por contener todos los niveles de cuantizacion; solo se descargan los ficheros elegidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este (Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF) | 56,4B totales / ~3B activos | no disponible | apache-2.0 | GGUF via Hugging Face | Cuantizacion i1/GGUF de un modelo abliterated multimodal |
| Modelo base hletrd/Qwen4-35B-A3B-Uncensored-Aggressive | 56,4B totales / ~3B activos | no disponible | apache-2.0 (segun este repo) | Safetensors en Hugging Face | Pesos originales, sin cuantizar |
| Qwen4-35B-A3B sin abliterar (familia Qwen) | 35B-A3B | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada sobre el modelo original de Qwen4 |

No se dispone de informacion sobre benchmarks ni sobre otros modelos comparables en la informacion proporcionada para establecer una comparativa numerica.

## Limitaciones y advertencias

- Modelo sin filtro de seguridad integrado: el comportamiento de rechazo se ha reducido deliberadamente; puede generar contenido ofensivo, incorrecto o inseguro. El autor exige aceptar explicitamente que el uso es responsabilidad del usuario y que el contenido sexual con menores esta prohibido.
- Puerta de acceso en Hugging Face con declaracion de mayoria de edad y registro de usuario/email.
- Riesgo de alucinacion: no hay datos especificos publicados; los procesos de abliteracion suelen degradar puntualmente la calidad y el alineamiento.
- Idiomas: solo ingles segun los metadatos; no hay soporte multilingue declarado.
- Contexto maximo: no disponible; hay que consultar la configuracion del modelo base en el repositorio hletrd antes de planificar ventanas largas.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; verificar el LICENSE del repositorio base y del original de Qwen.
- Cuantizaciones inferiores a Q2 tienen calidad muy reducida segun las notas del propio autor ("very low quality", "for the desperate"); no recomendables en produccion.
- El archivo mmproj para vision no esta en este repositorio, sino en el repo estatico complementario; sin el, las capacidades multimodales no funcionan.
- Los metadatos del Hub indican 56,4B parametros de pesos, no 35B; comprobar el tamaño real y la arquitectura exacta antes de dimensionar hardware.

## Enlaces

- Repositorio GGUF i1 (este modelo): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Repositorio estatico de cuantizaciones y mmproj: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Pagina indice de mradermacher para este modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF
- README de referencia sobre uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
