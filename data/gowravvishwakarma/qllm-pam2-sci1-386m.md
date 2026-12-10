# gowravvishwakarma/qllm-pam2-sci1-386m

## Resumen

qllm-pam2-sci1-386m es un modelo de generacion de texto de 386 millones de parametros desarrollado por el usuario gowravvishwakarma en Hugging Face. Se trata de un modelo experimental que no sigue la arquitectura transformer clasica, sino que implementa Phase-Associative Memory (PAM2) con regla delta, un mecanismo de memoria asociativa por fases que prescinde del mecanismo de atencion tradicional. Forma parte del proyecto QLLM, una linea de investigacion sobre arquitecturas alternativas al transformer.

El modelo esta orientado a generacion de texto en ingles y se distribuye con licencia MIT, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face. Con 386 millones de parametros y un tamano de repositorio de 1,5 GB, se situa en la categoria de modelos pequenos, adecuados para experimentacion e inferencia en hardware modesto.

Su relevancia radica en su caracter no convencional: propone una arquitectura attention-free y no-transformer que busca resolver las limitaciones de coste cuadratico de la atencion mediante memoria asociativa por fases. El modelo referencia el paper arXiv:2604.05030 y esta etiquetado con conceptos como o1-inference y delta-rule, lo que sugiere interes en razonamiento iterativo y actualizacion de estado. No se dispone de informacion publica sobre el volumen de entrenamiento ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phase-Associative Memory (PAM2) con regla delta; attention-free, no-transformer |
| Parametros totales | 386 millones (386M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 1,5 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La arquitectura se basa en Phase-Associative Memory (PAM2), un mecanismo de memoria asociativa que sustituye la atencion por un esquema de almacenamiento y recuperacion de asociaciones mediante fases. Incorpora la llamada regla delta (delta-rule), un mecanismo de actualizacion de estado que permite modificar la memoria de forma incremental en lugar de recalcularla por completo, lo que en principio reduce el coste computacional frente a la atencion cuadratica. El modelo se etiqueta explicitamente como attention-free y non-transformer, lo que lo situa en la familia de arquitecturas alternativas (junto a SSM, RWKV o retencion lineal).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La etiqueta o1-inference sugiere que el modelo puede estar disenado para inferencia con razonamiento iterativo o cadenas de pensamiento, pero no hay documentacion publica que lo confirme. El paper de referencia es arXiv:2604.05030, que presumiblemente describe el mecanismo PAM2, aunque su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles: el pipeline declarado es text-generation y el unico idioma soportado es el ingles.
- Arquitectura attention-free: no emplea atencion tradicional, lo que puede ofrecer ventajas de eficiencia en secuencias largas, aunque no se documenta la longitud de contexto efectiva.
- Memoria asociativa por fases: capacidad teorica de recuperar asociaciones aprendidas mediante el mecanismo PAM2 y la regla delta.
- Inferencia orientada a razonamiento: la etiqueta o1-inference apunta a un diseno para razonamiento iterativo, sin detalles publicos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la etiqueta o1-inference sugiere interes, pero no se confirma).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas para estudiar el comportamiento de PAM2 y la regla delta frente a la atencion clasica, permitiendo comparar curvas de perdida, estabilidad y eficiencia en secuencias largas.
- Experimentacion academica con modelos no-transformer: investigadores pueden reproducir o extender los experimentos del paper arXiv:2604.05030 usando este checkpoint de 386M como punto de partida.
- Generacion de texto en ingles en entornos de recursos limitados: con 386M de parametros, el modelo puede ejecutarse en GPU de consumo si se confirma el formato de pesos y la cuantizacion disponible, aunque esto no esta documentado.
- Pruebas de concepto de inferencia iterativa: la etiqueta o1-inference permite explorar si el modelo mantiene coherencia en cadenas de razonamiento multi-paso, aunque sin benchmarks publicos los resultados son inciertos.
- Educacion y divulgacion: util para explicar mecanismos de memoria asociativa y reglas de actualizacion de estado en cursos de aprendizaje profundo, al ser un modelo pequeno y de licencia permisiva.
- Fine-tuning ligero sobre dominios especificos en ingles: su tamano reducido y licencia MIT facilitan el ajuste en tareas de generacion de texto acotadas, siempre que se valide previamente su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Para un modelo de 386M en FP16 se requieren aproximadamente 0,8 GB de pesos; en FP32, unos 1,5 GB; en cuantizacion de 8 bits, alrededor de 0,4 GB; en 4 bits, unos 0,2 GB. Estas cifras son estimaciones teoricas basadas en el numero de parametros, no datos confirmados del modelo.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 2-4 GB de VRAM deberia poder alojar los pesos, pero la compatibilidad con kernels especificos de PAM2 no esta documentada.
- Cabe en GPU de consumo: probablemente si (RTX 3060, RTX 4060, etc.), sujeto a que exista implementacion compatible con la arquitectura.
- Opciones de despliegue: no disponible. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI; al ser una arquitectura no-transformer, es probable que requiera codigo de inferencia especifico del proyecto QLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qllm-pam2-sci1-386m | 386M | no disponible | PAM2 (attention-free) | MIT | Gated en Hugging Face |
| Qwen2.5-0.5B | 494M | 32K (tipico en la familia) | Transformer | Apache 2.0 | Publico |
| SmolLM2-360M | 360M | 8K (tipico) | Transformer | Apache 2.0 | Publico |
| RWKV-6 (variantes pequenas) | ~400M-1.5B | variable | RNN lineal | Apache 2.0 | Publico |

Nota: los datos de los modelos comparables corresponden a conocimiento general de la familia y no se han verificado en la informacion proporcionada; se incluyen solo como referencia de categoria. No hay benchmarks del modelo qllm-pam2-sci1-386m que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso automatizado.
- Sin benchmarks publicos: no hay resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones, por lo que su calidad real es desconocida.
- Documentacion escasa: no se detallan contexto, datos de entrenamiento, cuantizaciones ni formato de pesos, lo que dificulta su integracion en produccion.
- Solo ingles: no soporta castellano ni otros idiomas segun los metadatos.
- Arquitectura no estandar: al ser attention-free y no-transformer, es probable que no funcione con herramientas habituales (vLLM, llama.cpp, TGI) sin adaptaciones especificas.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano, agravado por la ausencia de evaluaciones publicas.
- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos en ingles, puede reflejar sesgos de ese corpus.
- Licencia MIT: permisiva para uso comercial, pero el acceso gated y la falta de garantias tecnicas aconsejan validacion exhaustiva antes de desplegarlo.
- Madurez: modelo experimental con 12 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gowravvishwakarma/qllm-pam2-sci1-386m
- Paper de referencia: https://arxiv.org/abs/2604.05030
- Repositorio del proyecto QLLM: no disponible en la informacion proporcionada
- Demo o space asociado: no disponible en la informacion proporcionada
