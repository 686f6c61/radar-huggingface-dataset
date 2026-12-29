# miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-GGUF

## Resumen
Muse-Glimmer-1.5-30B-S2S-OPSD-GGUF es una coleccion de cuantizaciones GGUF generadas por el usuario miyurusagarage a partir del modelo base meta-models/Muse-Glimmer-1.5-30B, al que se ha fusionado un adaptador denominado S2S-OPSD (rango r=16, alpha=32, aplicado en las capas L24 a L51). El objetivo es ofrecer versiones comprimidas de un modelo denso de aproximadamente 27.850 millones de parametros (etiquetado como 30B) ejecutables en llama.cpp con requisitos de VRAM reducidos, manteniendo los embeddings de tokens (token_embd.weight) en BF16 sin cuantizar.

La relevancia de esta publicacion radica en el uso de una asignacion de precision por capas basada en sensibilidad LDLQ (LDLQ-sensitivity) y una matriz de importancia (imatrix) calibrada con muestras autogeneradas de razonamiento y codigo. Esto permite obtener archivos de 11,06 GB (2,5 bpw) y 13,09 GB (3,1 bpw) con pesos efectivos en GPU de 8,28 GB y 10,15 GB respectivamente, lo que situa al modelo en el rango de GPU de consumo de gama alta.

Al tratarse de una publicacion reciente (creada y actualizada el 29 de diciembre de 2026), con 0 descargas y 13 likes, la informacion disponible se limita a los metadatos del repositorio y a la model card del autor; no hay datos sobre entrenamiento, benchmarks ni idiomas publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica mas detalle; derivado de meta-models/Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF a 2,5 bpw y 3,1 bpw (asignacion de bits por capa basada en sensibilidad LDLQ, con imatrix); token_embd.weight mantenido en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el autor referencia tambien variantes EXL3 a 2,50 bpw y 3,05 bpw en repos separados |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B mas alla de su naturaleza densa y su origen en meta-models. Lo que si se detalla es el proceso de cuantizacion: se parte del modelo base fusionado con el adaptador S2S-OPSD (r=16, alpha=32, en las capas 24 a 51), se calcula una matriz de importancia (imatrix) autogenerada a partir de muestras de razonamiento y codigo, y se asigna una precision por capa mediante un metodo empirico de sensibilidad LDLQ.

Los embeddings de tokens se conservan en BF16 sin cuantizar, lo que segun el autor supone 0,00 GB de VRAM adicional en llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco se especifica el contenido exacto del adaptador S2S-OPSD ni el metodo de fusion empleado.

## Capacidades
- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multiturno.
- Razonamiento y codigo: la imatrix se calibro con muestras autogeneradas de razonamiento y codigo, lo que sugiere que el modelo base trabaja en estas areas, aunque no se documentan resultados cuantitativos.
- Ejecucion local con llama.cpp: los pesos GGUF son compatibles con llama.cpp y con endpoints compatibles (tag "endpoints_compatible").
- Cuantizacion sensible a la precision: la asignacion LDLQ permite mantener calidad en capas criticas a bajos bpw.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Inferencia local en GPU de consumo: las variantes de 2,5 bpw (8,28 GB de pesos en GPU) y 3,1 bpw (10,15 GB) permiten ejecutar un modelo de casi 28.000 millones de parametros en tarjetas como RTX 4090 (24 GB) o RTX 4080 (16 GB), reservando el resto de VRAM para KV cache.
- Asistentes conversacionales en local: el tag "conversational" y el formato GGUF con llama.cpp hacen que el modelo sea adecuado para prototipos de chat multiturno sin depender de la nube.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden comparar las variantes 2,5 bpw y 3,1 bpw (y sus equivalentes EXL3) para medir el impacto de la asignacion LDLQ en tareas de razonamiento y codigo.
- Generacion de codigo en entornos con memoria limitada: al haber calibrado la imatrix con muestras de codigo, el modelo puede usarse en completado o generacion de codigo en estaciones de trabajo con 16 GB de VRAM, integrable en flujos de llama.cpp.
- Despliegue en servidores con endpoints compatibles: el tag "endpoints_compatible" sugiere su uso detras de servidores tipo llama.cpp server o wrappers compatibles con API de chat.
- Experimentacion con adaptadores fusionados: el repositorio sirve como referencia reproducible de la fusion de un LoRA (S2S-OPSD) sobre un modelo base y su posterior cuantizacion.
- Fine-tuning ligero posterior: aunque no esta documentado, el formato GGUF es de solo lectura para fine-tuning; para adaptar se requeriria el modelo base o los safetensors originales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de tamano de archivo y VRAM estimada:

| Variante | Tamano del archivo | Pesos estimados en GPU | VRAM minima estimada (openevals) |
|---|---|---|---|
| GGUF 2,5 bpw | 11,063 GB | 8,28 GB | 13,38 GB |
| GGUF 3,1 bpw | 13,094 GB | 10,15 GB | 15,25 GB |
| EXL3 2,50 bpw (repo separado) | 12,441 GB en safetensors | 8,301 GB | No disponible |
| EXL3 3,05 bpw (repo separado) | 14,308 GB en safetensors | 10,167 GB | No disponible |

No se han encontrado comparaciones de calidad (perplejidad, MMLU, HumanEval u otras) en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: 13,38 GB minimos para la variante 2,5 bpw y 15,25 GB para la 3,1 bpw, segun las estimaciones del autor para openevals (incluyen pesos y overhead de ejecucion).
- GPU recomendadas: RTX 4090 (24 GB) para ambas variantes con margen para contexto; RTX 4080 / 4080 Super (16 GB) para la variante 2,5 bpw o la 3,1 bpw en contextos cortos; GPUs profesionales como A100, H100 o L40S sobran para la variante 3,1 bpw y permiten contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores para la variante 2,5 bpw; en 24 GB o superiores con mayor comodidad para la 3,1 bpw.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con endpoints GGUF; no se menciona vLLM, Ollama ni TGI en la informacion disponible, aunque Ollama suele soportar GGUF genericos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes para comparar rendimiento frente a alternativas. La unica comparativa posible es entre las propias variantes del repositorio y sus equivalentes EXL3, resumida a continuacion:

| Variante | Formato | Tamano en disco | Pesos en GPU | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-S2S-OPSD GGUF 2,5 bpw | GGUF | 11,063 GB | 8,28 GB | Apache-2.0 |
| Muse-Glimmer-1.5-30B-S2S-OPSD GGUF 3,1 bpw | GGUF | 13,094 GB | 10,15 GB | Apache-2.0 |
| Muse-Glimmer-1.5-30B-S2S-OPSD EXL3 2,50 bpw | safetensors EXL3 | 12,441 GB | 8,301 GB | Apaches-2.0 (heredada del repo, no verificada) |
| Muse-Glimmer-1.5-30B-S2S-OPSD EXL3 3,05 bpw | safetensors EXL3 | 14,308 GB | 10,167 GB | Apache-2.0 (heredada del repo, no verificada) |

No hay informacion sobre modelos comparables de terceros ni sobre el modelo base sin cuantizar.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser una cuantizacion de un modelo base sin documentacion publica en el repositorio, se heredan los sesgos del modelo original, que no se describen.
- Riesgo de alucinacion: no se han publicado evaluaciones; las cuantizaciones agresivas (2,5 bpw) suelen degradar la fidelidad en tareas de razonamiento y matematicas, aunque la asignacion LDLQ busca mitigarlo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (meta-models/Muse-Glimmer-1.5-30B) y del adaptador S2S-OPSD, cuyo origen no se documenta.
- Caveats para produccion: el repositorio tiene 0 descargas y fue creado el mismo dia de su actualizacion; no hay datos de calidad ni de estabilidad. Los tamaños y estimaciones de VRAM provienen del propio autor y no han sido verificados externamente. Las variantes EXL3 residen en repositorios distintos y no se incluyen aqui.

## Enlaces
- Repositorio GGUF: https://huggingface.co/miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante EXL3 2,50 bpw: https://huggingface.co/miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw
- Variante EXL3 3,05 bpw: https://huggingface.co/miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
