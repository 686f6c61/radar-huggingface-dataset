# mradermacher/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una recopilacion de cuantizaciones estaticas en formato GGUF del modelo Qwen4-35B-A3B-abliterated, publicado por el usuario mradermacher. Se trata de una variante "abliterated" del modelo Qwen4-35B-A3B, es decir, una version en la que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para reducir el comportamiento de negativa ante ciertas peticiones. El resultado es un modelo conversacional que responde con menos restricciones que el original.

El modelo base emplea una arquitectura Mixture of Experts (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, segun indica el propio nombre del modelo. Sin embargo, el dato real de parametros reportado en la informacion del repositorio asciende a 56.376.690.560 parametros, lo que sugiere que la cifra del nombre comercial no coincide con el recuento efectivo de pesos. Esta discrepancia debe tenerse en cuenta al planificar el despliegue.

La relevancia de esta publicacion es practica: ofrece el modelo en una bateria de cuantizaciones GGUF (desde Q2_K hasta Q8_0 e IQ4_XS) que permiten ejecutarlo en hardware de consumo mediante llama.cpp u Ollama. No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, y no incluye model card propia mas alla de las etiquetas de generacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. El nombre "A3B" indica un esquema de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token, pero el repositorio no documenta el numero de expertos, el mecanismo de enrutamiento ni la dimension de las capas. El recuento real de parametros (56,4 mil millones) difiere notablemente de la cifra de 35 mil millones del nombre, lo que impide confirmar la configuracion exacta sin acceso a los pesos originales.

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La unica innovacion documentada es el proceso de "abliteration" aplicado por el autor del modelo base (mrfakename), que consiste en identificar y ablacionar las direcciones de activacion asociadas al rechazo de peticiones. Las cuantizaciones de este repositorio se generaron con un pipeline estandar (quantize_version 2, convert_type hf) sin modificaciones adicionales sobre los pesos.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica un ajuste orientado a dialogo multi-turno.
- Respuestas con menos restricciones de rechazo: la ablacion reduce la probabilidad de negativas ante peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el modelo puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Ejecucion local en CPU y GPU: al estar en formato GGUF, es compatible con llama.cpp y derivados.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en una GPU de consumo con memoria suficiente, sin depender de servicios en la nube.
- Investigacion sobre alineacion y rechazo: el modelo sirve como objeto de estudio para analizar el efecto de la ablacion sobre la distribucion de respuestas y la utilidad percibida.
- Prototipado de asistentes conversacionales: el ajuste conversacional y el formato GGUF facilitan iteraciones rapidas con llama.cpp u Ollama antes de comprometerse con infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye doce variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo.
- Generacion de texto creativo sin filtros comerciales: util para experimentacion literaria o de guion donde se busca explorar respuestas menos censuradas, con revision humana obligatoria.
- Pruebas de robustez y red teaming: la variante abliterated es util para estudiar como se comporta un modelo sin las capas de rechazo habituales y disenar mitigaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,4 mil millones de parametros totales, una cuantizacion Q4_K_M requiere aproximadamente 32-35 GB de memoria; Q8_0 se acerca a los 60 GB; Q2_K puede situarse en torno a 20 GB. Estas cifras son estimaciones basadas en el recuento de parametros, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0); RTX 4090 (24 GB) solo admite las cuantizaciones mas agresivas (Q2_K) con offload parcial a RAM; configuraciones multi-GPU con 2x RTX 3090/4090 (48 GB combinados) permiten Q4_K_M.
- Cabe en GPU de consumo: parcialmente. En una unica RTX 4090 no cabe en Q4 o superior; si en Q2_K con riesgo de degradacion de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 56,4B reales / ~3B activos | no disponible | no disponible | GGUF | Variante abliterated, cuantizaciones multiples |
| Qwen4-35B-A3B (original) | 35B nominales | no disponible | no disponible | safetensors | Modelo base sin ablacion |
| Modelos MoE abliterated de la familia Qwen | variable | no disponible | no disponible | GGUF y safetensors | Alternativas de la misma practica de ablacion |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La ablacion de rechazo puede aumentar la probabilidad de generar contenido danino, sesgado o inexacto; requiere filtros y revision humana en cualquier uso en produccion.
- El recuento real de parametros (56,4B) no coincide con el nombre comercial (35B), lo que complica estimar requisitos de memoria a partir de la ficha del autor.
- No hay model card sustantiva: se desconocen datos de entrenamiento, idiomas, sesgos y evaluaciones.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial.
- El repositorio tiene cero descargas y cero likes, sin validacion de la comunidad.
- El formato GGUF limita el despliegue a llama.cpp y derivados; no es compatible directamente con vLLM o TGI.
- Riesgo de alucinacion no cuantificado por ausencia de benchmarks.
- La fecha de creacion (2026-12-07) es posterior a la consulta habitual de modelos; conviene verificar la procedencia y autenticidad del repositorio antes de usarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base referenciado: https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated
