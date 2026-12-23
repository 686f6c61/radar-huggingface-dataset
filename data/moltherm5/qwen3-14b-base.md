# moltherm5/Qwen3-14B-Base

## Resumen

Qwen3-14B-Base es la variante base (solo preentrenamiento, sin ajuste por instrucciones) de la familia Qwen3 de modelos de lenguaje de la serie Qwen, desarrollada por el equipo Qwen (Alibaba). Se trata de un modelo causal denso de 14.800 millones de parametros (13.200 millones sin contar los embeddings) disenado para generacion de texto y como punto de partida para ajuste fino posterior.

El modelo se entrena sobre un corpus de 36 billones de tokens en 119 idiomas, triplicando la cobertura linguistica de Qwen2.5, con una mezcla reforzada de datos de codigo, STEM, razonamiento, libros y datos sinteticos. Incorpora mejoras arquitectonicas como qk layernorm y un preentrenamiento en tres fases que extiende la longitud de secuencia hasta 32.768 tokens en la ultima etapa.

Es relevante porque ofrece una base densa de tamano medio (14B) con contexto de 32K y licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en una unica GPU de gama alta o en configuraciones cuantizadas sobre GPU de consumo. La ficha corresponde a la reproduccion publicada por el usuario moltherm5 en Hugging Face, que replica la model card oficial de Qwen3-14B-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA y qk layernorm |
| Parametros totales | 14,8B (13,2B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 119 idiomas (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 11,8 GB, libreria transformers) |
| Numero de capas | 40 |
| Cabezas de atencion | 40 para Q, 8 para KV (GQA) |
| Etapa de entrenamiento | Preentrenamiento (modelo base, sin instrucciones) |

## Arquitectura y entrenamiento

Qwen3-14B-Base es un transformer causal denso de 40 capas con atencion de consulta agrupada (GQA) de 40 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria de la cache KV durante la inferencia. Incluye qk layernorm en todas las capas, una refinacion arquitectonica introducida en Qwen3 para mejorar la estabilidad del entrenamiento. La familia Qwen3 combina modelos densos y MoE; esta variante concreta es densa, por lo que no emplea enrutamiento de expertos ni perdida de balanceo de carga por lotes global (esa tecnica se aplica solo a los modelos MoE).

El preentrenamiento se estructura en tres fases: la primera se centra en modelado general del lenguaje y adquisicion de conocimiento; la segunda refuerza habilidades de razonamiento como STEM, codigo y logica; y la tercera amplia la comprension de contexto largo extendiendo la longitud de secuencia hasta 32K tokens. El corpus total asciende a 36 billones de tokens en 119 idiomas, con una mezcla mas rica de datos de alta calidad que incluye codigo, STEM, razonamiento, libros, multilingue y datos sinteticos. Los hiperparametros (learning rate scheduler, batch size) se ajustaron mediante estudios de scaling law especificos para modelos densos y MoE. No se indica en la informacion disponible si hubo fases de RLHF o DPO; al tratarse de un modelo base, lo esperable es que no las incluya.

## Capacidades

- Generacion de texto autoregresiva en 119 idiomas.
- Razonamiento y conocimiento general adquiridos en la fase 1 del preentrenamiento.
- Habilidades reforzadas de STEM, codigo y razonamiento logico tras la fase 2.
- Comprension de contexto largo de hasta 32.768 tokens tras la fase 3.
- Capacidad de servir como base para ajuste fino supervisado, RLHF/DPO o destilacion.
- No dispone de modo de razonamiento explicito tipo thinking, ya que es un modelo base sin ajuste por instrucciones.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente en la informacion proporcionada; al ser un modelo base, estas funciones no estan integradas de fabrica.

## Casos de uso

- Ajuste fino supervisado para dominio especifico: partir de Qwen3-14B-Base y entrenar con datos propios (legal, medico, financiero) para obtener un modelo especializado con contexto de 32K tokens, aprovechando que la licencia Apache 2.0 permite uso comercial.
- Generacion de codigo tras ajuste: la fase 2 del preentrenamiento refuerza codigo y STEM, por lo que es una base adecuada para fine-tuning en tareas de autocompletado o generacion de codigo en pipelines internos.
- Modelo de referencia para investigacion en scaling laws y tecnicas de preentrenamiento: su tamano 14B y su documentacion detallada de fases permiten reproducir experimentos de ajuste y evaluacion comparativa.
- Destilacion hacia modelos mas pequenos: usar Qwen3-14B-Base como profesor para generar datos sinteticos y entrenar modelos de 1B-3B desplegables en edge.
- Razonamiento STEM en entornos educativos: con ajuste por instrucciones, el modelo puede resolver problemas matematicos y cientificos gracias al refuerzo de la fase 2.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite tareas de resumen o extraccion sobre contratos, informes o articulos extensos una vez ajustado.
- Generacion multilingue: los 119 idiomas del corpus lo hacen util como base para aplicaciones de traduccion o atencion al cliente en varios idiomas tras el ajuste correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen3 (https://qwenlm.github.io/blog/qwen3/) para los resultados detallados de evaluacion, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 28-30 GB solo para pesos, mas cache KV; requiere GPU de 40 GB o superior.
- Cuantizacion a 8 bits: alrededor de 15-16 GB de pesos, cabe en una RTX 4090 (24 GB) o A6000 (48 GB) con margen para cache KV.
- Cuantizacion a 4 bits: aproximadamente 8-9 GB de pesos, viable en RTX 4080/4090 y en GPUs de 12-16 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 o A6000 para desarrollo con cuantizacion.
- Opciones de despliegue: transformers (version >= 4.51.0, obligatoria para evitar el error KeyError: 'qwen3'), vLLM, TGI, llama.cpp y Ollama para formatos GGUF (no se confirma en la informacion disponible la disponibilidad de GGUF oficial para esta reproduccion concreta).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-14B-Base | 14,8B (13,2B sin embeddings) | 32.768 | Apache 2.0 | Hugging Face (reproduccion de moltherm5) |
| Qwen2.5-14B | 14,8B aprox. | 32.768 (ampliable) | Apache 2.0 | Hugging Face oficial |
| Llama 3.1 8B | 8B | 128.000 | Llama 3.1 Community License | Meta / Hugging Face |
| Mistral 7B v0.3 | 7,3B | 32.768 | Apache 2.0 | Mistral AI / Hugging Face |

Qwen3-14B-Base se situa en el segmento denso de 14B con contexto de 32K y licencia permisiva. Frente a Qwen2.5-14B, amplia la cobertura linguistica de 29 a 119 idiomas y refuerza el preentrenamiento en razonamiento y codigo. Frente a Llama 3.1 8B, ofrece casi el doble de parametros pero menor contexto nominal (32K frente a 128K). Frente a Mistral 7B v0.3, duplica el tamano con la misma licencia Apache 2.0. No se dispone de datos de benchmarks en la informacion proporcionada para comparar rendimiento numerico.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni sigue instrucciones sin fine-tuning previo.
- Riesgo de alucinacion inherente a modelos preentrenados; no se documentan mecanismos de mitigacion en la informacion disponible.
- La model card no detalla sesgos conocidos ni composicion exacta del dataset; el corpus de 36 billones de tokens en 119 idiomas puede arrastrar sesgos culturales y linguisticos no cuantificados.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la reproduccion corresponde al usuario moltherm5 y no al repositorio oficial de Qwen; conviene verificar la integridad de los pesos antes de usarla en produccion.
- Requiere transformers >= 4.51.0; versiones anteriores fallan con KeyError: 'qwen3'.
- El contexto maximo de 32.768 tokens puede ser insuficiente para tareas que requieran ventanas mayores (por ejemplo, analisis de libros completos o repositorios extensos).
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse en esta variante base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una reproduccion reciente y no verificada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm5/Qwen3-14B-Base
- Blog oficial de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Technical report (arXiv): https://arxiv.org/abs/2505.09388
