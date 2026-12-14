# mradermacher/Lunar-Memories-26B-A4B-i1-GGUF

## Resumen

Lunar-Memories-26B-A4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Sorihon/Lunar-Memories-26B-A4B, un merge de tipo MoE (mezcla de expertos) con 25.971.339.550 parametros totales y aproximadamente 4B de parametros activos por token, segun indica el sufijo A4B del nombre. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema de cuantizaciones GGUF con imatrix, y el modelo base procede de un merge generado con mergekit.

El modelo esta orientado a conversacion en ingles y se distribuye bajo la libreria transformers con soporte para endpoints compatibles. Su relevancia actual radica en que permite ejecutar localmente un modelo MoE de casi 26B parametros con calidad de cuantizacion variable (desde IQ1_S de 8,6 GB hasta Q6_K de 23,3 GB), lo que lo hace accesible en GPUs de consumo y estaciones de trabajo con memoria limitada.

Al tratarse de un merge cuantizado por un tercero, no se dispone de informacion sobre la arquitectura interna exacta, los datos de entrenamiento ni los benchmarks del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de merge; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 |
| Parametros activos | Aproximadamente 4B (segun sufijo A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit a partir de componentes no especificados en la informacion proporcionada. La nomenclatura A4B sugiere una arquitectura MoE con aproximadamente 4 mil millones de parametros activos de un total de casi 26 mil millones, lo que reduciria el coste computacional por token en inferencia. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado.

La cuantizacion realizada por mradermacher utiliza el esquema i1 con fichero imatrix, que mejora la calidad frente a cuantizaciones estaticas para tamanos equivalentes. El autor indica que los IQ-quants suelen ser preferibles frente a cuants no-IQ de tamano similar. Se proporciona tambien un fichero imatrix independiente de 0,2 GB para quienes deseen crear sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modelo de tipo conversational segun las etiquetas del Hub.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidad de razonamiento y codigo: no confirmada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (17,3 GB) o IQ4_XS (14,4 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Prototipado de aplicaciones de chat con API compatible: al estar etiquetado como endpoints_compatible, puede servirse mediante servidores compatibles con OpenAI y usarse como backend en entornos de desarrollo.
- Experimentacion con arquitecturas MoE en inferencia local: con unos 4B de parametros activos, permite estudiar el comportamiento de modelos MoE de gran tamano total en hardware modesto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantizacion, lo que permite medir el impacto de la precision en calidad y velocidad en un mismo modelo.
- Educacion e investigacion en tecnicas de merge y cuantizacion: util para estudiar el efecto de mergekit y del esquema imatrix en la calidad final del modelo.
- Generacion de texto en entornos con VRAM limitada: las variantes IQ2 y IQ3 (9,6-14,2 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, aunque con perdida de calidad documentada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,6 GB (IQ1_S, calidad muy baja) y 23,3 GB (Q6_K, calidad casi equivalente a Q6_K estatico). La variante recomendada Q4_K_M ocupa 17,3 GB y la IQ4_XS 14,4 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente; GPUs de 16 GB para IQ4_XS o Q4_K_S; GPUs de 12 GB para IQ2_M o IQ3_S con calidad reducida.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB, con cuantizaciones IQ4_XS o inferiores) y GPUs de 12 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles. Al ser MoE con unos 4B activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas en la informacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables explicitamente referenciados en la informacion proporcionada. Como referencia estructural, se puede comparar con otros MoE cuantizados de tamano similar:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Lunar-Memories-26B-A4B-i1-GGUF | 25,97B | ~4B | no disponible | no disponible | GGUF |
| Alternativas MoE ~26B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado alternativas concretas con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la ficha del modelo base Sorihon/Lunar-Memories-26B-A4B antes de usarlo en produccion.
- Modelo solo en ingles: no se declara soporte multilingue.
- Al ser un merge cuantizado por un tercero, no hay garantia de calidad respecto al modelo original; el autor advierte de que las cuantizaciones IQ1 e IQ2 son de calidad baja ("for the desperate", "mostly desperate").
- Riesgo de alucinacion: no evaluado en la informacion disponible; todo modelo conversacional sin benchmarks publicados debe tratarse con cautela.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificar la ficha del modelo base.
- Sesgos conocidos: no disponibles.
- El repositorio ocupa 309 GB por incluir todas las variantes; descargar solo la cuantizacion deseada.
- No se han publicado evaluaciones de seguridad ni de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lunar-Memories-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-26B-A4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Lunar-Memories-26B-A4B-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Lunar-Memories-26B-A4B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
