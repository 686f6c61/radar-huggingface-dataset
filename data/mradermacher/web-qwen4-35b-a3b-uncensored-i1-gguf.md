# mradermacher/Web-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo Web-Qwen4-35B-A3B-Uncensored, publicada por el usuario mradermacher. El modelo base, desarrollado por master-is-six, es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) especializado en desarrollo web y frontend (Three.js, WebGL, UI/UX, estetica visual) y etiquetado como "uncensored", lo que implica que se ha reducido o eliminado el alineamiento de seguridad habitual. La nomenclatura "Qwen4" sugiere que deriva de la familia Qwen, aunque no se aporta confirmacion oficial en la informacion disponible.

El repositorio contiene unicamente pesos cuantizados en formato GGUF, no los pesos originales en safetensors. El dato real de parametros totales en safetensors es de 55.518.065.792 (unos 55,5 mil millones), cifra que no concuerda con el "35B-A3B" del nombre (que indicaria 35 mil millones totales y 3 mil millones activos); esta discrepancia no se explica en la model card. El repositorio ocupa 678 GB e incluye 23 variantes de cuantizacion, desde IQ1_S hasta Q6_K.

El interes de esta ficha radica en que es una de las pocas publicaciones que combina un modelo MoE orientado a codigo web con cuantizaciones i1/imatrix, lo que permite desplegarlo en hardware de consumo. No obstante, la ausencia de benchmarks, de datos de entrenamiento y de una model card tecnica detallada limita seriamente cualquier evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles no disponibles |
| Parametros totales | 55.518.065.792 (segun safetensors); el nombre indica 35B-A3B |
| Parametros activos | 3B segun el nombre (35B-A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix/weighted): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un MoE con etiquetas qwen4_moe, qwen4-35b-a3b y qwen4-moe, lo que apunta a una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token. Sin embargo, el recuento real de parametros en safetensors (55,5 mil millones) contradice esa cifra, y no se ofrece explicacion alguna. No se detalla el numero de expertos, la estrategia de enrutamiento ni el tipo de atencion (completa, lineal o hibrida).

Respecto al entrenamiento, las etiquetas mencionan post-trained, sft, rl y enhanced-reference, lo que sugiere un pipeline de preentrenamiento seguido de supervised fine-tuning y aprendizaje por refuerzo, ademas de un posible mecanismo de referencia aumentada. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del RLHF/DPO. La etiqueta "uncensored" indica que se ha aplicado un proceso de desalineamiento o fine-tuning sin filtros de seguridad, pero no se documenta la metodologia. Tampoco se describe ninguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo orientado a frontend y desarrollo web: HTML, CSS, JavaScript, Three.js y WebGL.
- Razonamiento sobre diseno UI/UX y estetica visual (etiquetas aesthetic, ui-ux).
- Capacidades multimodales: la model card indica explicitamente "This is a vision model", con archivos mmproj en el repositorio estatico asociado.
- Soporte de tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Modo thinking o capacidades especiales de razonamiento extendido: no documentado.
- Capacidades multilingues limitadas a en y zh segun la model card.

## Casos de uso

- Generacion de interfaces web: el modelo puede producir componentes HTML/CSS/JS completos a partir de descripciones en lenguaje natural, aprovechando su especializacion en frontend y su entrenamiento en codigo web.
- Prototipado de escenas 3D con Three.js: dado su entrenamiento en Three.js y WebGL, es adecuado para generar codigo de escenas interactivas, shaders y animaciones directamente utilizables en un navegador.
- Asistencia en diseno UI/UX: puede proponer paletas, jerarquias visuales y estructuras de layout, apoyandose en las etiquetas aesthetic y ui-ux de su entrenamiento.
- Analisis de capturas de pantalla o maquetas: al ser un modelo de vision, puede recibir imagenes de referencia (junto con los archivos mmproj del repo estatico) y generar el codigo correspondiente.
- Desarrollo de demos tecnicas y prototipos rapidos: con cuantizaciones Q4_K_M de 36,1 GB, puede desplegarse en estaciones de trabajo con GPU de 48 GB para iterar sobre prototipos sin depender de APIs externas.
- Experimentacion en investigacion sobre desalineamiento: al estar etiquetado como uncensored, sirve para estudiar el comportamiento de modelos sin filtros de seguridad en entornos controlados y con supervision humana.
- Generacion de contenido creativo sin restricciones de filtrado: util en entornos de investigacion o artisticos donde se requiere ausencia de rechazos por politicas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de archivo como referencia; la VRAM real requiere margen adicional para el contexto y los buffers de inferencia):
  - i1-IQ1_S: 19,9 GB
  - i1-IQ2_M: 24,1 GB
  - i1-Q3_K_M: 29,1 GB
  - i1-IQ4_XS: 31,1 GB
  - i1-Q4_K_S: 34,8 GB
  - i1-Q4_K_M: 36,1 GB
  - i1-Q5_K_M: 40,9 GB
  - i1-Q6_K: 51,1 GB
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas (Q5, Q6) con contexto largo; A100 40 GB o RTX 6000 Ada 48 GB para Q4_K_M; RTX 4090 24 GB solo para cuantizaciones IQ1/IQ2 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con cuantizaciones IQ2 (21,9-24,1 GB) y contexto muy limitado; en RTX 3090 24 GB de forma similar. Las cuantizaciones Q4 o superiores no caben en GPU de consumo de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo; no disponible para despliegue en esos motores.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos (segun el nombre), el throughput por token deberia ser superior al de un modelo denso de 35B, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificables de modelos comparables en la informacion proporcionada. La comparacion se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored (este) | 55,5B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF (i1) | Especializado en web/frontend, uncensored, vision |
| Modelos Qwen MoE de referencia | no disponible | no disponible | no disponible | no disponible | No se aportan datos verificables |
| Alternativas densas de ~30-35B | no disponible | no disponible | no disponible | no disponible | No se aportan datos verificables |

No disponible una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B-A3B) y el recuento real de parametros en safetensors (55,5B); no se explica en la model card.
- Ausencia total de benchmarks, datos de entrenamiento y detalles de arquitectura, lo que impide evaluar su calidad real.
- Etiqueta "uncensored": el modelo ha sido desalineado y puede generar contenido danino, ofensivo o ilegal; no es apto para produccion sin moderacion externa.
- Riesgo elevado de alucinacion por la falta de documentacion sobre el proceso de entrenamiento y el posible sesgo del dataset.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento aceptable en castellano.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos y posibles reclamaciones de terceros.
- El repositorio solo contiene GGUF; no incluye los pesos originales en safetensors, lo que limita su uso para fine-tuning o investigacion sobre los pesos completos.
- La model card es una plantilla generica de mradermacher; no aporta informacion tecnica sustantiva sobre el modelo base.
- El reducido numero de likes (1) y la ausencia de validacion por parte de la comunidad sugieren que el modelo no ha sido ampliamente probado.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Pagina de resumen del autor: https://hf.tst.eu/model#Web-Qwen4-35B-A3B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
