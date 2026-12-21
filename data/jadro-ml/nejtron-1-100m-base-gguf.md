# Jadro-ML/Nejtron-1-100M-Base-GGUF

## Resumen

Nejtron-1-100M-Base-GGUF es la distribucion en formato GGUF del modelo base Nejtron-1-100M-Base, un modelo de lenguaje pequeno de 105,4 millones de parametros desarrollado desde cero por Jadro ML sobre el conjunto de datos TinyStories (cuentos infantiles sencillos en ingles). El repositorio recopila las conversiones a GGUF generadas con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp, cubriendo desde F16 hasta cuantizaciones de 1 bit, lo que permite ejecutar el modelo en practicamente cualquier dispositivo con llama.cpp, LM Studio, Ollama u otras aplicaciones basadas en esta biblioteca.

El modelo es estrictamente un modelo base: no esta ajustado para chat ni para seguir instrucciones. Su tarea es la continuacion de texto a partir de un inicio de cuento. Esta orientacion lo convierte en una pieza de interes para investigacion sobre modelos pequenos, experimentacion con cuantizacion extrema y estudios de escalado en dominios sinteticos y controlados, mas que para aplicaciones de produccion generales.

Su relevancia actual radica en dos factores: por un lado, el reducido tamano (entre 19,4 MB y 211,1 MB segun cuantizacion) lo hace viable en entornos muy limitados de memoria; por otro, el repositorio documenta de forma exhaustiva el comportamiento de todas las cuantizaciones de llama.cpp, incluida la degradacion hasta 1 bit, lo que resulta util como referencia tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 105.404.160 (105,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo de lenguaje pequeno de 105,4 millones de parametros. El modelo fue entrenado desde cero por Jadro ML sobre TinyStories, un corpus de cuentos infantiles sencillos en ingles generado y publicado por Ronen Eldan y Yuanzhi Li (arXiv:2305.07759). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; al tratarse de un modelo base, es previsible que no se haya aplicado ajuste por instrucciones.

En el proceso de cuantizacion se empleo una importance matrix calculada sobre texto de entrenamiento de TinyStories para las cuantizaciones distintas de F16 y Q8_0. La tabla de tokens se mantiene a mayor precision en todas las variantes, lo que explica que los bits por peso reales queden por encima de lo que sugiere el nombre del tipo de cuantizacion en un modelo tan pequeno. Los archivos detienen la generacion al final de cada cuento mediante el token `<|endoftext|>` y no anteponen `<s>` al prompt, replicando el formato de entrenamiento.

## Capacidades

- Generacion de texto en ingles mediante continuacion de un prompt (modo base, no conversacional).
- Produccion de cuentos infantiles sencillos y coherentes a nivel local, dentro del dominio TinyStories.
- Funcionamiento con cuantizaciones extremas: segun la model card, todas las variantes hasta IQ1_S siguen escribiendo historias legibles en una prueba rapida; solo Q1_0 falla (repite una palabra de forma indefinida).
- Ejecucion en llama.cpp y aplicaciones derivadas (LM Studio, Ollama y otras).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre modelos pequenos: el modelo permite estudiar el comportamiento de un transformer de 105 M de parametros entrenado en un dominio sintetico controlado (TinyStories), sin el coste computacional de modelos mayores.
- Experimentos de cuantizacion extrema: el repositorio ofrece 30 variantes desde F16 hasta 1 bit, lo que facilita medir la degradacion de calidad y el limite practico de compresion en un modelo pequeno.
- Educacion y divulgacion: sirve para explicar de forma practica que es un modelo base, como se diferencia de un modelo ajustado por instrucciones y como funciona la continuacion de texto con llama.cpp.
- Pruebas de integracion en herramientas basadas en llama.cpp: util para validar pipelines con LM Studio, Ollama u otros clientes antes de desplegar modelos mayores, dado el reducido tamano de los archivos.
- Generacion de cuentos infantiles en ingles a nivel local: con los archivos recomendados (F16, Q8_0, Q5_K_M o Q4_K_M) se pueden producir historias cortas a partir de un inicio, en entornos sin GPU.
- Demostraciones en dispositivos con memoria muy limitada: las variantes de menor tamano (desde IQ1_S, 25,8 MB, hasta Q2_0, 33,3 MB) permiten ejecutar el modelo en dispositivos embebidos o entornos restringidos, siempre asumiendo la perdida de calidad.
- Referencia para comparativas de cuantizacion en publicaciones tecnicas: la documentacion del repositorio sobre bits por peso, tamanos y comportamiento de cada variante puede citarse como caso de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 20 MB (IQ1_S) y 211 MB (F16) solo para los pesos; el consumo adicional depende de la longitud de contexto y del backend.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer es sobrada y la ejecucion en CPU es completamente viable.
- Cabe en cualquier GPU consumer (GTX, RTX, integradas) y en CPU; tambien en dispositivos embebidos con decenas o cientos de MB de memoria libre.
- Opciones de despliegue: llama.cpp (`llama-completion` con `-no-cnv` para modo continuacion de texto), LM Studio, Ollama y otras aplicaciones basadas en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nejtron-1-100M-Base-GGUF | 105,4 M | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Nejtron-1-100M-Base (original) | 105,4 M | No disponible | Apache-2.0 | Pesos originales en Hugging Face |
| TinyStories (modelos de referencia de Eldan y Li) | No disponible | No disponible | No disponible | Paper arXiv:2305.07759 |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usar modo chat no tiene sentido segun la propia model card.
- Solo ingles; no hay soporte multilingue.
- Entrenado exclusivamente en TinyStories, por lo que su dominio es muy estrecho (cuentos infantiles sencillos) y su comportamiento fuera de ese dominio es impredecible.
- Riesgo de alucinacion y de incoherencias fuera del dominio de entrenamiento; no apto para tareas factuales.
- Las cuantizaciones por debajo de los archivos recomendados degradan la calidad; Q1_0 esta documentada como rota (repite una palabra).
- No dispone de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines de produccion que requieran esas capacidades.
- Licencia Apache-2.0 permisiva para uso comercial, pero el dataset TinyStories esta bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuye el modelo o se derivan obras.
- Los archivos no anaden el token `<s>` al inicio del prompt y detienen la generacion en `<|endoftext|>`; integrarlo en pipelines que esperen otro formato requiere adaptacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
