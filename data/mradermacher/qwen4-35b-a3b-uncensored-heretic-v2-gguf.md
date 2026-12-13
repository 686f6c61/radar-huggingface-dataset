# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es una distribucion de pesos en formato GGUF del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, publicada por el usuario mradermacher. El modelo base es una variante "abliterated" o "decensored" (sin alineamiento de rechazo) de la familia Qwen4, con arquitectura Mixture of Experts (MoE) y 35 mil millones de parametros activos sobre un total real de 56.376.690.560 parametros segun los tensores safetensors del repositorio.

Esta ficha cubre exclusivamente la version cuantizada estatica en GGUF, pensada para inferencia local con llama.cpp y derivados (Ollama, LM Studio, koboldcpp). El repositorio incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de un proyector multimodal (mmproj) que sugiere capacidades de vision en el modelo base, aunque la model card no lo detalla.

La relevancia de esta publicacion es practica: permite ejecutar un MoE de gran tamano en hardware de consumo mediante cuantizacion, a costa de asumir los riesgos de un modelo sin filtros de seguridad y con escasa documentacion tecnica propia. La model card del cuantizador no aporta datos de entrenamiento, benchmarks ni contexto maximo; toda la informacion tecnica disponible procede de los metadatos del repositorio y de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun etiquetas del repositorio; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors) |
| Parametros activos | 35B (indicado en el nombre del modelo; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros activos por token sobre un total de 56,4B. Esta discrepancia entre el nombre comercial (35B-A3B) y el recuento real de parametros es habitual en modelos MoE, donde solo un subconjunto de expertos se activa en cada paso. No se dispone de informacion sobre el numero de expertos, la dimension del hidden state, el numero de capas ni el mecanismo de enrutamiento, ya que la model card del cuantizador no los documenta.

Respecto al entrenamiento, la model card no incluye numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. La etiqueta "heretic" y "abliterated" indica que el modelo base ha sido modificado para eliminar el comportamiento de rechazo (refusal) tipico de los modelos alineados, probablemente mediante tecnicas de abliteration sobre las direcciones de rechazo en el espacio de activaciones. No hay publicacion tecnica asociada en la informacion disponible que describa el procedimiento exacto.

## Capacidades
- Generacion de texto conversacional en ingles y japones.
- Razonamiento y respuesta multi-turno, segun la etiqueta "conversational".
- Capacidades multimodales presumibles: el repositorio incluye ficheros mmproj (proyector visual), lo que sugiere soporte de entrada de imagenes en el modelo base, aunque no se documenta en la model card.
- Comportamiento sin filtros de rechazo (uncensored/decensored), orientado a evitar negativas del modelo ante peticiones que un modelo alineado rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso
- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se comporta un MoE sin filtros de rechazo frente a su version alineada, comparando tasas de negativa, toxicidad y utilidad en dominios sensibles bajo entornos controlados.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas que los modelos alineados suelen declinar, ejecutada localmente con llama.cpp y cuantizacion Q4_K_M o Q5_K_M.
- Procesamiento de texto en japones e ingles: traduccion, resumen y reescritura de documentos bilingues, aprovechando el soporte declarado de ambos idiomas.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S y Q4_K_M (35-37 GB) permiten ejecutar el modelo en una RTX 4090 de 24 GB solo con offloading parcial a CPU, o en configuraciones con 48 GB de VRAM.
- Analisis de imagenes con el proyector multimodal: si el modelo base conserva la torre visual, puede emplearse para descripcion de imagenes y VQA en local usando los ficheros mmproj junto con el GGUF principal.
- Experimentacion con cuantizacion extrema: las variantes Q2_K (25,7 GB) y Q3_K_S (27,9 GB) permiten probar el modelo en hardware mas limitado, evaluando la degradacion de calidad frente a Q8_0 (60,4 GB).
- Base para fine-tuning o destilacion en dominios especificos: al estar licenciado bajo Apache 2.0, puede usarse como punto de partida para ajustes posteriores, siempre que se asuman las implicaciones eticas de partir de un modelo sin alineamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. Tampoco se aportan mediciones de perplejidad por tipo de cuantizacion, mas alla de la referencia generica a un grafico externo de ikawrakow sobre calidad de cuantizaciones.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantizacion. Q2_K ~26 GB, Q3_K_M ~30 GB, Q4_K_M ~37 GB, Q5_K_M ~42 GB, Q6_K ~52 GB, Q8_0 ~60 GB. El proyector multimodal anade 0,7-1,0 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 sin offloading; 2x RTX 4090 (48 GB) para Q4_K_M; RTX 4090 24 GB solo con offloading parcial a RAM del sistema.
- Cabe en GPU de consumo: si, con cuantizaciones Q2_K a Q4_K_S y offloading parcial; las cuantizaciones altas requieren multiples GPU o mucha RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este modelo segun la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con 35B activos, el coste por token es inferior al de un denso de 56B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF (este) | 56,4B totales / 35B activos | no disponible | Apache 2.0 | GGUF | Variante sin alineamiento, EN/JA |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 (base) | 56,4B totales / 35B activos | no disponible | Apache 2.0 | safetensors | Modelo original del que deriva esta cuantizacion |
| Qwen4-35B-A3B (original, si existe publicacion oficial) | 35B activos | no disponible | no disponible | no disponible | Referencia de la familia; sin datos verificados en la informacion disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias
- Modelo sin alineamiento: las tecnicas de abliteration eliminan los rechazos, lo que incrementa el riesgo de generar contenido toxico, ilegal o danino. No es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo conversacional sin datos de entrenamiento documentados, la tasa de alucinacion es desconocida.
- Idiomas limitados: solo se declaran ingles y japones; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto desconocido: no se documenta la ventana de contexto, lo que impide planificar cargas de trabajo con documentos largos.
- Documentacion tecnica escasa: la model card del cuantizador no describe el modelo base, el entrenamiento ni las modificaciones aplicadas; no hay paper ni repositorio de referencia en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica sobre las salidas del modelo. La licencia del modelo base debe verificarse en su repositorio.
- Cuantizaciones bajas: Q2_K y Q3_K_S degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- Fecha de creacion futura en los metadatos (2026-12-07): inconsistencia que sugiere datos de publicacion no verificados.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
