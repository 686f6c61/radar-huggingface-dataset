# mradermacher/AdvLlama-3.1-8B-GGUF

## Resumen

AdvLlama-3.1-8B-GGUF es la distribucion en formato GGUF del modelo resaro/AdvLlama-3.1-8B, un ajuste fino (SFT) sobre la base de Meta Llama 3.1 de 8.000 millones de parametros. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, que en este caso ofrece once variantes de cuantizacion estatica (desde Q2_K hasta f16) para facilitar la inferencia en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles.

El modelo base fue entrenado por resaro con las librerias Unsloth y TRL, aplicando un ajuste supervisado (SFT) orientado a conversacion en ingles. Al derivar de Llama 3.1, hereda la arquitectura transformer decoder-only con atencion por grupos (GQA) y una ventana de contexto nativa de 128.000 tokens, aunque la model card del autor no detalla la composicion del dataset de ajuste ni hiperparametros de entrenamiento.

La relevancia de esta ficha es practica: el repositorio GGUF permite ejecutar un modelo de 8B en hardware modesto (desde 3,3 GB en Q2_K) sin necesidad de infraestructura de servidor, lo que lo hace util para prototipado local, despliegue en el borde y experimentacion con variantes ajustadas de Llama 3.1. La licencia no aparece declarada en la informacion disponible, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1), con GQA |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (la base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; no se ofrecen quants imatrix/weighted) |

## Arquitectura y entrenamiento

El modelo base resaro/AdvLlama-3.1-8B es un ajuste fino supervisado (SFT) sobre Llama 3.1 8B, realizado con Unsloth y TRL segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. La arquitectura subyacente es la de Llama 3.1: transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion por grupos (GQA) y RoPE para codificacion posicional, con 8.000 millones de parametros densos.

La contribucion de este repositorio es exclusivamente la cuantizacion a GGUF mediante el pipeline de mradermacher (convert_type hf, quantize_version 2, output_tensor_quantised 1). Se trata de cuantizaciones estaticas: el autor indica que no ha generado quants ponderados/imatrix y que no tiene previsto hacerlo salvo peticion expresa en la seccion de discusiones de la comunidad.

## Capacidades

- Generacion de texto conversacional en ingles, derivada del ajuste SFT sobre Llama 3.1.
- Razonamiento y respuesta a instrucciones propias de un modelo 8B ajustado por SFT.
- Generacion de codigo basica, heredada de las capacidades de Llama 3.1 8B.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 3.1.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Prototipado local en estaciones de trabajo: con la variante Q4_K_M (5,0 GB) el modelo cabe en GPU de consumo de 8 GB o en CPU con 16 GB de RAM, permitiendo iterar sobre prompts sin coste de API.
- Despliegue en el borde o en dispositivos con recursos limitados: la variante Q2_K (3,3 GB) permite ejecucion en mini-PC o portatiles modestos mediante llama.cpp u Ollama.
- Experimentacion con variantes ajustadas de Llama 3.1: util para investigadores que quieran comparar el comportamiento del ajuste SFT de resaro frente al modelo base sin depender de pesos de 16 GB.
- Generacion de texto offline en entornos sin conectividad: al ser un GGUF autocontenido, se puede empaquetar en aplicaciones de escritorio o herramientas internas que no pueden llamar a APIs externas.
- Chatbot de dominio acotado en ingles: el ajuste SFT permite adaptar el tono conversacional, aunque requiere validacion previa de calidad frente al Llama 3.1 original.
- Pipeline de evaluacion de cuantizaciones: las once variantes permiten medir la degradacion de perplejidad y calidad entre Q2_K y f16 para decidir el punto de equilibrio en produccion.
- Fine-tuning adicional sobre GGUF: no es el caso de uso principal, pero la variante f16 (16,2 GB) sirve como referencia de pesos completos para re-cuantizar o convertir a otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas overhead de contexto. Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuants altos; A100/H100 solo si se busca throughput alto con contexto largo.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 4-6 GB (con contexto corto) hasta Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; el repositorio esta etiquetado como endpoints_compatible, por lo que tambien puede servirse mediante endpoints compatibles con la API de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AdvLlama-3.1-8B-GGUF (este) | 8,03B | no disponible (base 128k) | no disponible | GGUF | Ajuste SFT de Llama 3.1 8B, solo ingles |
| Llama 3.1 8B Instruct | 8,03B | 128k | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial de Meta, multilingue, referencia de calidad |
| Mistral 7B Instruct | 7,24B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva y buen rendimiento en 7B |
| Qwen2.5 7B Instruct | 7,62B | 128k | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Multilingue, buen rendimiento en codigo y matematicas |

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no se puede asumir uso comercial sin verificar la licencia del modelo base resaro/AdvLlama-3.1-8B y de Llama 3.1.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior al de Llama 3.1 original.
- Riesgo de alucinacion inherente a los modelos de 8B ajustados por SFT, especialmente en dominios especializados no cubiertos por el dataset de ajuste.
- No se documentan sesgos especificos, pero al derivar de Llama 3.1 hereda los sesgos conocidos de ese modelo base.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente la perplejidad; para produccion se recomienda Q4_K_M o superior.
- No hay quants imatrix/weighted disponibles, lo que limita la calidad en tamanos pequenos frente a alternativas de otros publicadores.
- La fecha de actualizacion del repositorio (2026-12-11) es posterior a la de creacion y no se acompana de changelog; conviene verificar la integridad de los archivos antes de desplegar.
- El modelo base tiene solo 166 descargas y 1 like, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AdvLlama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/resaro/AdvLlama-3.1-8B
- Pagina de overview del publicador: https://hf.tst.eu/model#AdvLlama-3.1-8B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
