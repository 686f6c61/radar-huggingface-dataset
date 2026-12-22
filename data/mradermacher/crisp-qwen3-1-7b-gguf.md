# mradermacher/CRISP-Qwen3-1.7B-GGUF

## Resumen

CRISP-Qwen3-1.7B-GGUF es la distribucion en formato GGUF de CRISP-Qwen3-1.7B, un modelo de lenguaje de 1.720.574.976 parametros derivado de la familia Qwen3. El modelo original fue desarrollado por el usuario yunjae-won y esta orientado a matematicas y razonamiento mediante destilacion de conocimiento (knowledge distillation). Esta version GGUF ha sido generada por mradermacher para facilitar su ejecucion en entornos locales con llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo parte de una base Qwen3 de 1.7B y ha sido ajustado sobre el dataset yunjae-won/openthoughts_math_30k_opsd_split, lo que sugiere un entrenamiento centrado en problemas matematicos y trazas de razonamiento. Su relevancia practica reside en que ofrece un modelo pequeno (por debajo de 2.000 millones de parametros) cuantizado en multiples precisiones, desde Q2_K (0,9 GB) hasta f16 (3,5 GB), lo que permite desplegarlo en GPUs de consumo e incluso en CPU.

Al tratarse de una cuantizacion estatica del modelo original, sus capacidades y limitaciones son las heredadas de CRISP-Qwen3-1.7B. No se dispone de informacion detallada sobre arquitectura interna, longitud de contexto, licencia ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles internos no disponibles) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |
| Tamano del repositorio | 16,0 GB |
| Modelo base | yunjae-won/CRISP-Qwen3-1.7B |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Qwen3-1.7B, una arquitectura transformer decoder-only de la familia Qwen3. El ajuste se ha realizado mediante destilacion de conocimiento (knowledge distillation) sobre el dataset yunjae-won/openthoughts_math_30k_opsd_split, un conjunto de aproximadamente 30.000 muestras orientadas a matematicas y trazas de razonamiento. La model card referencia el paper arXiv:2612.15491, aunque no se incluyen detalles del metodo en la informacion proporcionada.

No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Esta version concreta es una cuantizacion estatica (quantize_version 2, convert_type hf) generada por mradermacher; no se han publicado cuantizaciones ponderadas o con imatrix para este modelo.

## Capacidades

- Generacion de texto en ingles con enfasis en matematicas y razonamiento.
- Razonamiento matematico y resolucion de problemas, segun el dataset de entrenamiento (openthoughts_math_30k_opsd_split).
- Destilacion de conocimiento: el modelo ha sido entrenado para reproducir trazas de razonamiento de un modelo mayor (segun la etiqueta knowledge-distillation).
- Conversacion multi-turno (etiqueta conversational en el Hub).
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion.

## Casos de uso

- Tutoria matematica en local: el modelo puede resolver problemas aritmeticos y algebraicos paso a paso, y su tamano (1,7B) permite ejecutarlo en un portatil con GPU integrada o CPU mediante llama.cpp.
- Prototipado de pipelines de razonamiento: util como banco de pruebas para evaluar tecnicas de destilacion y trazas de razonamiento antes de escalar a modelos mayores.
- Asistente de estudio offline: al caber en 1-2 GB en cuantizacion Q4_K_M, puede integrarse en aplicaciones de escritorio o moviles sin conexion a internet.
- Generacion de explicaciones matematicas en entornos educativos: el ajuste sobre datos de matematicas lo hace adecuado para generar soluciones comentadas en ingles.
- Evaluacion de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite comparar calidad frente a tamano en tareas de razonamiento matematico.
- Integracion en pipelines de CI para pruebas de regresion de modelos pequenos: su bajo coste de inferencia permite ejecutar evaluaciones frecuentes en hardware modesto.
- Chat conversacional ligero en ingles: la etiqueta conversational indica soporte para dialogos multi-turno, aunque sin datos de contexto maximo verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K: ~0,9 GB de pesos; ~1,5 GB de VRAM con overhead.
  - Q4_K_M: ~1,2 GB de pesos; ~2 GB de VRAM con overhead.
  - Q8_0: ~1,9 GB de pesos; ~2,5 GB de VRAM con overhead.
  - f16: ~3,5 GB de pesos; ~4 GB de VRAM con overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para f16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso GTX 1650 de 4 GB en cuantizaciones bajas).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier motor compatible con GGUF. El modelo base tambien puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CRISP-Qwen3-1.7B-GGUF | 1,7B | No disponible | No disponible | GGUF | Especializado en matematicas via destilacion |
| Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | No disponible | safetensors/GGUF | Modelo generalista del que deriva |
| Modelos matematicos de ~1,5-2B (p. ej. Qwen2.5-Math-1.5B) | ~1,5B | No disponible en esta ficha | No disponible | safetensors/GGUF | Alternativa de tamano similar orientada a matematicas |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; al derivar de Qwen3 y entrenarse en ingles, es probable que herede sesgos del modelo base y del dataset de matematicas.
- Riesgo de alucinacion: no cuantificado; los modelos pequenos de 1,7B tienden a alucinar en tareas fuera de su dominio de entrenamiento (matematicas).
- Limitaciones de contexto o idioma: solo ingles segun la etiqueta de idioma; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial. Es imprescindible consultar la licencia del modelo base yunjae-won/CRISP-Qwen3-1.7B antes de usarlo en produccion.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad en tareas de razonamiento matematico; se recomienda Q4_K_M o superior.
- No se han publicado cuantizaciones ponderadas o con imatrix para este modelo, lo que puede afectar ligeramente la calidad frente a otras distribuciones GGUF.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/CRISP-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#CRISP-Qwen3-1.7B-GGUF
- Paper referenciado (arXiv:2612.15491): https://arxiv.org/abs/2612.15491
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
