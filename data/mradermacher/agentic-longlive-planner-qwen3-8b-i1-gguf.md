# mradermacher/Agentic-LongLive-Planner-Qwen3-8B-i1-GGUF

## Resumen

Agentic-LongLive-Planner-Qwen3-8B es un modelo derivado de Qwen3-8B, publicado por Efficient-Large-Model y redistribuido en formato GGUF por mradermacher bajo el identificador Agentic-LongLive-Planner-Qwen3-8B-i1-GGUF. El nombre sugiere un ajuste orientado a planificacion agentica y a contextos largos ("LongLive"), construido sobre la base de Qwen3-8B de Alibaba. El repositorio es exclusivamente una coleccion de cuantizaciones GGUF generadas con el pipeline de mradermacher (variantes i1, basadas en imatrix), no el modelo original en precision completa.

La model card del repositorio es practicamente vacia: solo incluye metadatos internos del proceso de cuantizacion (version de quantize, tipo de conversion, lista de cuantizaciones generadas). No se documentan licencia, idiomas, pipeline, contexto ni datos de entrenamiento. El propio autor remite al repositorio fuente Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B para obtener informacion sobre el modelo base.

Por tanto, esta ficha describe lo que se puede verificar (formato GGUF, origen Qwen3-8B, conjunto de cuantizaciones) y marca explicitamente como "no disponible" todo aquello que la informacion proporcionada no cubre. Es relevante para desarrolladores que quieran ejecutar el modelo en local con llama.cpp u Ollama, pero no debe tomarse como sustituto de la documentacion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; no confirmado en la informacion disponible) |
| Parametros totales | 8B (nominal, segun nombre del modelo); el campo safetensors del repo indica 2.657.484, dato no consistente con un modelo de 8B y probablemente referido a un artefacto auxiliar |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo original Agentic-LongLive-Planner-Qwen3-8B. El nombre indica que parte de Qwen3-8B, un transformer decoder-only de Alibaba, y que se ha sometido a algun tipo de ajuste orientado a planificacion agentica y contextos largos, pero no se documenta el dataset, el numero de tokens, ni si hubo RLHF, DPO o destilacion.

Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado las variantes GGUF con cuantizacion i1 (imatrix), usando el repositorio Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B como fuente y conversion de tipo "hf". Las cuantizaciones i1 suelen ofrecer mejor calidad que las k-quants clasicas a igual tamano, especialmente en modelos pequenos, gracias al uso de matrices de importancia calibradas.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas de Qwen3-8B, no verificadas en esta ficha.
- Planificacion agentica: el nombre del modelo sugiere entrenamiento especifico para descomposicion de tareas y multi-step reasoning, aunque no se documenta.
- Contexto largo: la etiqueta "LongLive" apunta a ventanas de contexto extendidas, sin cifra confirmada.
- Tool calling / function calling: probable por herencia de Qwen3, no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Ejecucion local de un planificador agentico: usar las cuantizaciones Q4_K_M o Q5_K_M con llama.cpp u Ollama para probar flujos de planificacion multi-paso en una maquina de desarrollo sin GPU dedicada.
- Prototipado de agentes con contexto largo: desplegar la variante Q6_K o Q8 (si estuviera disponible) para evaluar tareas que requieran mantener estado conversacional extenso, aprovechando la orientacion "LongLive" del modelo.
- Integracion en pipelines de CI/CD para generacion de codigo asistida: usar una cuantizacion Q4_K_S en un servidor con llama.cpp server y consumirla via API compatible con OpenAI.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite medir la degradacion de calidad entre Q2_K y Q6_K sobre las mismas tareas de planificacion.
- Despliegue en edge o portatiles: las variantes IQ2_XXS e IQ3_XXS reducen el peso a pocos GB, utiles para demos en hardware limitado.
- Investigacion sobre ajuste fino de Qwen3-8B: comparar el comportamiento del modelo ajustado frente al Qwen3-8B base en tareas de planificacion para caracterizar el efecto del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 8B, aproximada por cuantizacion):
  - Q2_K / IQ2_XXS: en torno a 3-4 GB.
  - Q4_K_M / IQ4_XS: en torno a 5-6 GB.
  - Q5_K_M: en torno a 6-7 GB.
  - Q6_K: en torno a 7-8 GB.
  - FP16 (no incluido en este repo): en torno a 16 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4/Q5; RTX 4090 o A100/H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs de 8 GB o mas; las IQ2/IQ3 caben en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores compatibles con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Agentic-LongLive-Planner-Qwen3-8B (i1-GGUF) | 8B (nominal) | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Qwen3-8B (base oficial) | 8B | 32K nativo, extensible | Apache 2.0 (segun publicacion de Alibaba) | safetensors, GGUF | Hugging Face (Qwen) |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Hugging Face (Meta) |
| Mistral 7B Instruct | 7B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face (Mistral) |

La comparativa con Qwen3-8B es la mas directa, ya que el modelo deriva de el; sin embargo, no se dispone de datos de rendimiento del ajuste para cuantificar la mejora en tareas de planificacion.

## Limitaciones y advertencias

- La model card no documenta licencia; no se puede asumir uso comercial sin consultar el repositorio fuente Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B.
- No hay informacion sobre sesgos, alucinacion o dominios de especialidad del ajuste.
- El campo safetensors del repo (2.657.484 parametros) es inconsistente con un modelo de 8B; conviene verificar el contenido real del repositorio antes de confiar en el.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad en tareas de razonamiento y planificacion; no se recomiendan para produccion.
- No se confirma soporte multilingue ni tool calling; verificar en el modelo fuente antes de integrarlo en agentes.
- Al ser un ajuste comunitario sobre Qwen3-8B, puede heredar limitaciones del modelo base no documentadas en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Agentic-LongLive-Planner-Qwen3-8B-i1-GGUF
- Modelo fuente: https://huggingface.co/Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- Qwen3-8B oficial: https://huggingface.co/Qwen/Qwen3-8B
