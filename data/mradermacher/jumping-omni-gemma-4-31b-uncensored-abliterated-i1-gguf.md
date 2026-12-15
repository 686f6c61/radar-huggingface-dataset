# mradermacher/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF es una cuantización en formato GGUF, generada por mradermacher mediante el método i1 (imatrix), del modelo base master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated. Este modelo base deriva de la familia Gemma 4 de Google en su variante densa de 31B parámetros (30.697.345.596 pesos según los metadatos del Hub) y ha sido sometido a un proceso de "abliteration" y post-entrenamiento para eliminar los mecanismos de rechazo, dando lugar a un modelo con comportamiento "zero-refusal" y modo dual de censura.

El modelo es multimodal (VLM), con soporte de visión, y está orientado a tareas de programación, razonamiento, uso como agente y evaluación tipo EvalPlus. La cuantización i1 ofrece un abanico amplio de niveles de compresión, desde IQ1_S (~7,3 GB) hasta Q6_K y superiores, lo que permite desplegarlo en hardware muy variado, desde GPUs de consumo hasta servidores.

Su relevancia radica en combinar un modelo denso de 31B con capacidades de visión y un perfil sin restricciones de contenido, algo poco habitual en la familia Gemma oficial. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque la naturaleza "uncensored" implica riesgos adicionales de seguridad que conviene evaluar antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, 31B) con componentes multimodales (VLM) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, entre otros |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1/imatrix); pesos originales en safetensors/transformers en el modelo base |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 en configuración densa de 31B parámetros, con arquitectura transformer estándar y componentes multimodales para procesamiento de visión (etiquetado como VLM). No se dispone de información detallada sobre el número de capas, dimensión de atención, mecanismos de atención (global/local, sliding window, etc.) ni sobre la composición exacta del dataset de entrenamiento del modelo base.

El proceso de "abliteration" aplicado por el autor del modelo base (master-is-six) modifica los pesos para eliminar direcciones de activación asociadas al rechazo, produciendo un comportamiento "zero-refusal" y un "dual-mode-uncensored". La model card menciona post-entrenamiento y etiquetas relacionadas con razonamiento, código y agentes, pero no detalla si hubo RLHF, DPO u otras técnicas específicas. La cuantización i1 de mradermacher utiliza un fichero imatrix (0,1 GB) para ponderar la cuantización por importancia de activaciones, lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multietapa y modo de pensamiento (etiquetas think, según las etiquetas del modelo).
- Generación y asistencia de código, con orientación a evaluación tipo EvalPlus.
- Capacidades multimodales de visión (VLM): el modelo base es un modelo de visión-lenguaje, con ficheros mmproj disponibles en el repositorio estático.
- Uso como agente y razonamiento multi-paso (etiqueta "agent").
- Comportamiento "zero-refusal" / "uncensored" / "dual-mode-uncensored": el modelo no aplica rechazos por contenido.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y pipeline conversacional.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Evaluación de seguridad y red-teaming: el perfil "zero-refusal" lo hace útil como modelo de referencia para estudiar comportamientos sin filtros y calibrar sistemas de moderación propios, comparando sus respuestas con las de modelos alineados.
- Investigación en abliteration: permite reproducir y analizar el efecto de la eliminación de direcciones de rechazo sobre capacidades (código, razonamiento) usando los distintos niveles de cuantización i1 como variable de control.
- Asistencia de código en local: con cuantizaciones Q4_K_M (~18-19 GB) o IQ4_XS (~16,8 GB) puede ejecutarse en GPUs de consumo de gama alta (RTX 4090 24 GB) para autocompletado, refactorización y generación de tests en entornos sin conexión.
- Análisis de imágenes en flujos internos: al ser un VLM, puede describir capturas, extraer texto de imágenes o resumir diagramas en pipelines documentales, siempre que se acepte el riesgo de contenido no filtrado.
- Generación de datos sintéticos: su ausencia de rechazos facilita la creación de datasets de instrucciones y respuestas en dominios sensibles para entrenamiento posterior, con revisión humana obligatoria.
- Despliegue en estaciones de trabajo con llama.cpp/Ollama: las cuantizaciones IQ2/IQ3 (8,8-16,7 GB) permiten ejecutar el modelo en equipos con 16-24 GB de VRAM o incluso en CPU con RAM suficiente, para prototipado y pruebas de concepto.
- Agentes autónomos experimentales: las etiquetas "agent" y "reasoning" sugieren uso en cadenas de razonamiento multi-paso, aunque sin garantías de robustez en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del modelo mencionan "evalplus" y "coding", pero no se incluyen puntuaciones numéricas (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF y overhead de contexto/KV cache):
  - IQ1_S (~7,3 GB): ~8-9 GB de VRAM.
  - IQ2_M (~11,0 GB): ~12-13 GB.
  - IQ3_M (~14,5 GB): ~16 GB.
  - IQ4_XS (~16,8 GB): ~18-19 GB.
  - Q4_K_M (~19 GB, según tabla parcial): ~21-22 GB.
  - Q6_K y superiores: >24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para IQ4_XS/Q4_K_M; RTX 3090 (24 GB) similar; A100 40/80 GB y H100 para cuantizaciones altas y contexto largo; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para IQ3_M o inferiores.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones IQ4_XS o Q4_K_M; en GPUs de 16 GB con IQ3_M o IQ3_S; en GPUs de 12 GB con IQ2_M o inferiores (calidad reducida).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; para el modelo base en transformers, vLLM/TGI si se dispone de los pesos originales. Los ficheros mmproj para visión están en el repositorio estático.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated (i1 GGUF) | 30,7B denso | No disponible | Si (VLM) | Apache 2.0 | Zero-refusal, cuantizaciones i1 desde 7,3 GB |
| Gemma 4 31B oficial (familia Google) | ~31B denso | No disponible | Si (variante VLM) | Gemma Terms (uso comercial con restricciones) | Alineado, con rechazos; no es una cuantización i1 pública equivalente |
| Modelos densos 30-34B abliterated (p. ej. variantes de Qwen/Llama) | ~30-34B | Variable | No en la mayoria | Variable (Apache 2.0 / Llama) | Sin visión en muchos casos; cuantizaciones GGUF disponibles |

La comparativa detallada con puntuaciones no está disponible en la información proporcionada. La principal diferencia frente al Gemma 4 oficial es el proceso de abliteration y la licencia Apache 2.0 declarada, junto con la disponibilidad de cuantizaciones i1 de amplio rango.

## Limitaciones y advertencias

- El modelo está deliberadamente "uncensored" y "abliterated": no aplica rechazos, por lo que puede generar contenido dañino, ilegal o inseguro. No es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, especialmente en cuantizaciones bajas (IQ1/IQ2), donde la calidad degrada notablemente (la propia tabla del autor marca IQ1 como "for the desperate" y Q2_K_S como "very low quality").
- Idiomas soportados limitados a inglés y chino según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin verificarla en el modelo base.
- Aunque la licencia declarada es Apache 2.0, el modelo base deriva de Gemma 4, cuyos términos originales pueden imponer condiciones adicionales; conviene revisar la licencia del modelo base antes de uso comercial.
- La cuantización i1 requiere el fichero imatrix solo para crear cuantizaciones propias; para inferencia basta el GGUF elegido.
- El repositorio ocupa 334,8 GB por incluir todas las cuantizaciones; la descarga debe hacerse fichero a fichero.
- No hay información sobre tool calling, agentes en producción ni benchmarks verificables; cualquier uso en esos ámbitos requiere evaluación propia.
- Los ficheros mmproj para visión están en el repositorio estático, no en este repositorio i1; hay que descargarlos por separado para usar la modalidad de imagen.

## Enlaces

- Repositorio Hugging Face (i1 GGUF): https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Página de resumen de cuantizaciones del autor: https://hf.tst.eu/model#Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF
- Guía de uso de GGUF (referencia citada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
