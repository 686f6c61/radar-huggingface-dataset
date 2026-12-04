# mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF es una distribucion de cuantizaciones GGUF generada por mradermacher a partir del modelo base Cyber-Tiel-Neuromancer-27B-A3B, publicado por ManniX-ITA. No se trata de un modelo entrenado desde cero por mradermacher, sino de una conversion a formato GGUF con cuantizaciones ponderadas mediante imatrix, pensada para ejecucion en CPU y GPUs de consumo a traves de llama.cpp y herramientas compatibles.

El modelo base tiene 26.213.016.704 parametros totales (aproximadamente 26,2 mil millones) segun los tensores safetensors, y el sufijo "A3B" del nombre sugiere una arquitectura de mezcla de expertos (MoE) con alrededor de 3 mil millones de parametros activos por token, aunque la model card no confirma explicitamente esta arquitectura. El repositorio ocupa 10,1 GB y contiene un conjunto amplio de cuantizaciones que van desde IQ1_S hasta Q6_K.

La relevancia de esta ficha es practica: permite a desarrolladores e investigadores disponer de una version ejecutable localmente de un modelo conversacional de gran tamano, con opciones de cuantizacion que abarcan desde configuraciones muy agresivas (para hardware limitado) hasta configuraciones de alta fidelidad. La informacion publica disponible es escasa, por lo que muchos campos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con ~3B activos, sin confirmar) |
| Parametros totales | 26.213.016.704 (~26,2 B) |
| Parametros activos | no disponible (~3 B segun el sufijo A3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo base ni su proceso de entrenamiento. Se trata de una publicacion de cuantizaciones: el autor indica que son cuantizaciones ponderadas con imatrix del modelo ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B, y los metadatos internos confirman un proceso de conversion desde pesos Hugging Face (convert_type: hf) con quantize_version 2 y tensor de salida cuantizado.

El sufijo "27B-A3B" del nombre del modelo base sugiere una arquitectura de mezcla de expertos con aproximadamente 27 mil millones de parametros totales y 3 mil millones activos, pero no hay documentacion publica en la informacion proporcionada que confirme la composicion del dataset, el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo base esta orientado a dialogos multi-turno.
- Razonamiento y generacion de texto general: capacidades esperables en un modelo de ~27B, aunque no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Ejecucion local en CPU y GPU de consumo: garantizada por el formato GGUF y el amplio rango de cuantizaciones.

## Casos de uso

- Despliegue local en estaciones de trabajo sin GPU dedicada: las cuantizaciones bajas (IQ1_S a Q2_K) permiten cargar el modelo en RAM de sistema con llama.cpp, util para pruebas de concepto y desarrollo offline.
- Prototipado de asistentes conversacionales: la orientacion conversacional del modelo base lo hace adecuado para construir chatbots de prueba con contexto multi-turno, aunque la ventana de contexto no este documentada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de 20 variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Investigacion sobre modelos MoE: si se confirma la arquitectura de mezcla de expertos con ~3B activos, sirve para estudiar el equilibrio entre coste de inferencia y calidad en hardware modesto.
- Integracion en pipelines con Ollama o llama.cpp: al ser GGUF, se puede servir mediante herramientas estandar para aplicaciones de escritorio o entornos sin infraestructura de GPU profesional.
- Generacion de texto asistida en entornos con requisitos de privacidad: la inferencia totalmente local evita enviar datos a servicios externos, adecuado para prototipos en entornos sensibles.
- Fine-tuning o experimentation posterior: las cuantizaciones Q4_K_M y Q5_K_M sirven como base para evaluar el modelo antes de invertir en la version completa en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: depende de la cuantizacion. Como referencia aproximada para ~26,2 B parametros: IQ1_S ~6-7 GB, Q2_K ~9-10 GB, Q3_K_M ~12-13 GB, Q4_K_M ~16-17 GB, Q5_K_M ~19-20 GB, Q6_K ~22-23 GB. Estas cifras son estimaciones por tamano de pesos y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: para Q4_K_M en adelante se recomienda una GPU con 24 GB de VRAM (RTX 3090, RTX 4090) o superior; para cuantizaciones altas en produccion, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ3 o mediante offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables, y no se dispone de benchmarks publicados del modelo base que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible; antes de cualquier uso comercial debe verificarse la licencia del modelo base (ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B).
- No se documentan idiomas soportados; el rendimiento en castellano es desconocido.
- No se documenta la longitud de contexto; planificar aplicaciones con ventanas largas es arriesgado sin verificacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Las cuantizaciones agresivas (IQ1, IQ2) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Al ser una conversion de terceros, pueden existir diferencias respecto al modelo base original; conviene contrastar resultados con los pesos safetensors.
- No hay informacion sobre sesgos conocidos del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
