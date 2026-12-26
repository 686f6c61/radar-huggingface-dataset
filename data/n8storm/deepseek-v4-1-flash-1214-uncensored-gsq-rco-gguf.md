# N8STORM/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una redistribución en formato GGUF de pesos cuantizados del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario N8STORM a partir del trabajo de AtomicChat. Se trata de una variante "uncensored" en la que se ha fusionado un adaptador de rango uno (LoRA) sobre los pesos GSQ-RCO para eliminar la dirección de rechazo del modelo original, manteniendo el resto de la arquitectura sin cambios.

El paquete ofrece seis builds cuantizados diferentes en GGUF (IQ1_M, IQ2_XXS, IQ2_XS y Q2_K-Fast, algunos con tablas "Engram" alternativas), todos con la edición ya aplicada. Los tamaños de descarga oscilan entre 222,88 GB y 303,70 GB repartidos en siete shards por build, lo que indica un modelo de escala muy grande pensado para ejecutarse en hardware de servidor con decenas de GPU o con offload masivo a CPU.

Su relevancia hoy radica en que permite ejecutar localmente una versión sin filtros de rechazo de un modelo DeepSeek reciente, algo de interés para investigación en seguridad, evaluación de sesgos y despliegues que requieren control total sobre los pesos. La información disponible no incluye detalles sobre arquitectura, contexto, benchmarks ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; se mencionan bloques con proyecciones `attn_output_b`, `ffn_down_shexp` y `engram_kv`) |
| Parametros totales | No disponible (el recuento en Hugging Face está sin verificar; no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 8192`, pero no confirma el máximo del modelo) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, además de variantes con tablas Engram en Q2_K, Q3_K e IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | MIT (la misma que el modelo base) |
| Formato de pesos | GGUF (siete shards por build, más un LoRA opcional y un proyector de visión opcional) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre los datos de entrenamiento del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. La única información técnica concreta aparece en la descripción del procedimiento de fusión: el adaptador LoRA de rango uno (`DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`, 122 pares de tensores) se fusionó sobre los pesos GSQ-RCO de AtomicChat con escala 2.0, aplicando 82 de esos pares en los 40 bloques del modelo. La fusión afecta a 40 tensores `attn_output_b`, 40 tensores `ffn_down_shexp` y dos proyecciones `engram_kv`, realizando la operación en FP32 y convirtiendo de nuevo las filas editadas a Q5_K. Los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales.

Los shards 1 a 3 son idénticos a los del modelo base de AtomicChat y los shards 4 a 7 contienen las modificaciones. El objetivo de la fusión es eliminar la dirección de rechazo (refusal direction) del modelo, técnica conocida como abliteración, mediante un adaptador que actúa específicamente sobre las proyecciones de salida de atención y de las redes feed-forward sin alterar los tensores de expertos. No se dispone de información sobre el proceso de entrenamiento original, el dataset, ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en formato GGUF alineado con `llama.cpp` (pipeline `text-generation`).
- Soporte declarado de entrada de imágenes: la guía del autor menciona ejecutar el modelo con texto e imágenes, mediante un proyector de visión opcional que no está incluido en los shards.
- Variante sin filtros de rechazo: la abliteración aplicada busca que el modelo no decline peticiones por criterios de seguridad.
- Generación con decodificación especulativa opcional, mediante un "DSpark draft model" mencionado como componente opcional no incluido.
- Compatibilidad con `llama-server` usando `--jinja` para el plantillado de chat.
- Comportamiento multilingüe observado en la prueba realizada: respondió correctamente a una pregunta sobre París, pero a un prompt inicial en ruso contestó en inglés, lo que apunta a una alineación idiomática débil.
- Capacidades de razonamiento, matemáticas, código o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de seguridad y red-teaming de modelos: permitiría analizar cómo se comporta una versión sin dirección de rechazo frente a prompts adversarios, útil para estudiar mecanismos de alineación en modelos DeepSeek.
- Investigación sobre abliteración: comparar el comportamiento del modelo base frente a esta variante ayuda a medir el impacto de la eliminación de la dirección de rechazo sobre la calidad general.
- Despliegue privado con control total: para organizaciones que requieren pesos locales de un modelo tipo Flash y prefieren evitar restricciones de contenido, siempre que asuman el riesgo de salidas inapropiadas.
- Generación de texto creativo sin filtros: escritura de narrativa o guiones en los que las restricciones de contenido de los modelos comerciales limitan el resultado.
- Benchmarking de cuantización extrema: las builds IQ1_M e IQ2 capturan los efectos de la cuantización agresiva sobre un modelo de gran tamaño, útil para estudiar degradación de calidad.
- Demostraciones locales con Atomic Chat: el ecosistema AtomicChat ofrece una guía oficial para ejecutar el modelo, que puede emplearse en talleres o tutoriales.
- No es un modelo adecuado para atención al cliente, generación de código en producción sin filtros ni aplicaciones donde el fallo de seguridad sea crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única prueba de generación documentada se realizó sobre la build IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16), usando una A100 de 80 GB con offload a CPU: el modelo identificó correctamente París, respondió en inglés a un prompt inicial en ruso y mostró repeticiones. Las otras cinco builds no cuentan con pruebas de generación en esta revisión.

## Requisitos de hardware

- Tamaños de descarga: entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast), repartidos en siete shards cada una.
- No cabe en ninguna GPU de consumo: el peso de los ficheros excede la VRAM de cualquier RTX (incluida la 4090 con 24 GB) y de la mayoría de GPUs profesionales individuales.
- GPU recomendadas: la única configuración probada por el autor es una A100 de 80 GB con offload a CPU, insuficiente por sí sola para contener el modelo completo en VRAM en la build IQ2_XXS (222,88 GB de pesos).
- Configuraciones realistas: múltiples A100/H100 de 80 GB interconectadas, o servidores con mucho más de 256 GB de RAM y SSD NVMe para offload.
- Opciones de despliegue: `llama.cpp` mediante `llama-server -ngl 99 --jinja`, o Atomic Chat. Las builds con tablas Engram Q2_K o Q3_K requieren `llama.cpp` específicamente; Maya DS4 solo soporta tablas IQ4_NL.
- El ejemplo de comando usa `-c 8192` de contexto; no se recomienda asumir mayor ventana sin verificar el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano de descarga | Formato | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (N8STORM) | 222,9–303,7 GB | GGUF (7 shards) | MIT | Variante abliterada publicada por N8STORM |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (AtomicChat) | No disponible en esta ficha | GGUF | MIT | Base cuantizada sin edición de censura |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | No disponible | GGUF | MIT | Versión anterior de la familia uncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | No disponible | Safetensors presumiblemente | MIT | Referencia oficial del modelo base |

No se dispone de modelos comparables cuantificados con parámetros verificables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante abliterada: carece intencionalmente de filtros de rechazo, con el consiguiente riesgo de generar contenido ilegal, ofensivo o peligroso. No está recomendado para aplicaciones orientadas al público.
- Riesgo alto de alucinación no cuantificado: los benchmarks no están disponibles y la única prueba cualitativa describe respuestas repetitivas y un idioma incorrecto en la primera prueba.
- No se aconseja cargar el LoRA completo sobre el modelo con pesos base, ya que altera también los tensores de expertos y produce un resultado distinto al de esta fusión.
- Los resultados de versiones anteriores solo son aplicables a los pesos previos; no deben extrapolarse a esta revisión.
- Los ficheros de 200–300 GB y el requisito de múltiples GPUs o offload intensivo limitan su uso práctico a entornos con infraestructura de servidor.
- La cuantización a IQ1_M e IQ2 puede degradar la calidad de forma notable; utilizable como referencia de extrema compresión.
- No hay datos sobre idiomas soportados ni sobre el comportamiento multilingüe más allá del incidente reportado con un prompt en ruso.
- La licencia MIT permite uso comercial, pero el usuario asume toda responsabilidad sobre el contenido generado sin filtros.
- El proyector de visión y el modelo draft no están incluidos: las capacidades de imagen y decodificación especulativa requieren descargas adicionales.
- No se realizaron pruebas de generación en cinco de las seis builds publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/N8STORM/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior (Flash 1017 uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine (releases): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de la comunidad: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API alternativa (AIMLAPI): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
