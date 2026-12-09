# mradermacher/Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion-GGUF

## Resumen

Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion-GGUF es la version cuantizada en formato GGUF del modelo NexesMess/Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion, un merge de modelos de la familia Llama 3.x de Meta con 70.553.722.944 parametros totales. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de quants GGUF en Hugging Face, que distribuye los pesos en multiples niveles de compresion para facilitar su uso en llama.cpp y entornos de inferencia local.

El modelo subyacente es un merge construido con mergekit (asi lo indican las etiquetas del repositorio) que combina variantes de Llama 3.x de 70B, incluyendo una version "abliterated" (con las capas de rechazo atenuadas) y componentes de la familia L3.3. El resultado es un modelo conversacional en ingles, sin pipeline declarado y sin licencia especificada en la ficha de Hugging Face.

La relevancia de esta publicacion es practica: pone a disposicion de la comunidad los pesos de un merge de 70B en formatos GGUF que van desde los 26,5 GB (Q2_K) hasta los 75,1 GB (Q8_0), lo que permite desplegar el modelo en configuraciones de hardware muy diversas, desde estaciones de trabajo con GPU de consumo hasta servidores multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.x), fusion via mergekit |
| Parametros totales | 70.553.722.944 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); original en safetensors |
| Tamano del repo | 481,3 GB |
| Modelo base | NexesMess/Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es un merge de pesos (weight fusion) construido con mergekit, no un entrenamiento desde cero. Combina variantes de Llama 3.x de 70B, entre ellas una version "abliterated" que elimina o atenua la direccion de rechazo en el espacio de activaciones, y componentes de la familia L3.3. La arquitectura subyacente es la de Llama 3.x: transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de Llama 3, con 70.553.722.944 parametros totales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La naturaleza del merge implica que las capacidades heredadas dependen de los modelos origen, pero la ficha no documenta la receta exacta de fusion ni los hiperparametros empleados. El trabajo de mradermacher se limita a la cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) de los pesos originales en safetensors a GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la familia Llama 3.x.
- Razonamiento y respuesta a instrucciones, con las capacidades del modelo base de 70B.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que cambia el perfil de seguridad respecto al modelo original.
- Soporte de conversaciones multi-turno (etiqueta "conversational" en el repo).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingues limitadas al ingles segun la ficha.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: con el quant Q4_K_M (42,6 GB) el modelo cabe en una GPU de 48 GB o en configuraciones multi-GPU de consumo, permitiendo ejecutar un 70B en local sin depender de la nube.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno y es adecuado para experimentar con variantes sin filtros de rechazo en entornos de investigacion controlados.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar la direccion de rechazo, comparandolo con el Llama 3.x original.
- Despliegue en llama.cpp u Ollama: los GGUF de mradermacher estan pensados para estos runners, lo que facilita montar un servidor de inferencia con API compatible con OpenAI mediante herramientas como llama-server.
- Evaluacion de merges comunitarios: util para investigadores que quieran medir el efecto de la fusion de pesos frente a los modelos origen en tareas de razonamiento y generacion.
- Generacion de texto creativo y redaccion en ingles: el modelo de 70B ofrece coherencia y riqueza lexica superiores a modelos mas pequenos, adecuado para tareas de escritura asistida.
- Fine-tuning posterior sobre los pesos originales en safetensors: el repo base permite partir de los pesos sin cuantizar para adaptaciones con LoRA o QLoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha de Hugging Face no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~26,5 GB de pesos, mas overhead de contexto; requiere al menos 32 GB de VRAM o descarga parcial a RAM.
  - Q3_K_M: ~34,4 GB; requiere 40-48 GB de VRAM para caber completo.
  - Q4_K_S / Q4_K_M: ~40,4-42,6 GB; requiere 48 GB de VRAM (A6000, L40S, A100 80GB) o reparto entre dos GPU de 24 GB.
  - Q5_K_M: ~50 GB; requiere 64 GB de VRAM o descarga parcial.
  - Q6_K: ~58 GB; requiere 64-80 GB de VRAM.
  - Q8_0: ~75,1 GB; requiere 80 GB de VRAM (A100 80GB, H100 80GB) o multi-GPU.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB, RTX A6000 48GB. En consumer, dos RTX 4090 de 24 GB pueden alojar quants Q3 o Q4 con reparto.
- En una sola GPU de consumo (RTX 4090 24GB) no cabe completo; es posible con descarga parcial a RAM (offloading), con latencia mucho mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-server con API compatible con OpenAI, y transformers para los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion-GGUF | 70,55B | no disponible | no disponible | GGUF en HF |
| Llama 3.3 70B Instruct (Meta) | 70,55B | 128K (segun ficha oficial de Meta) | Llama 3.3 Community License | safetensors y GGUF comunitarios |
| Llama 3.1 70B Instruct (Meta) | 70,55B | 128K (segun ficha oficial de Meta) | Llama 3.1 Community License | safetensors y GGUF comunitarios |
| Qwen2.5 72B Instruct | 72,7B | 128K (segun ficha oficial de Qwen) | Apache 2.0 | safetensors y GGUF comunitarios |

La comparativa es orientativa: los datos de contexto y licencia de los modelos de referencia provienen de sus fichas oficiales, mientras que el modelo de esta ficha no documenta esos valores. El principal diferenciador del merge es su naturaleza abliterated y su origen comunitario, frente a los modelos oficiales con licencias y evaluaciones publicadas.

## Limitaciones y advertencias

- Licencia no especificada: la ficha no declara licencia, lo que impide determinar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- El modelo es un merge comunitario sin evaluaciones publicadas; su calidad y comportamiento no estan validados por benchmarks.
- La variante abliterated reduce los rechazos del modelo, lo que aumenta el riesgo de generar contenido inapropiado o danino y complica el cumplimiento de politicas de contenido.
- Idioma limitado al ingles segun la ficha; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion propio de los modelos de 70B sin fases de alineacion documentadas en el merge.
- La receta de fusion no esta documentada, por lo que no se puede auditar que componentes contribuyen a que capacidades.
- Los quants Q2_K y Q3_K_S degradan la calidad de forma notable; para uso serio se recomienda Q4_K_M o superior.
- El repo ocupa 481,3 GB, lo que exige espacio de almacenamiento considerable si se descargan varios quants.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en pipelines automatizados sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion-GGUF
- Modelo base: https://huggingface.co/NexesMess/Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion
- Quants imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama_3.x_70b_FLDx2-L3.3_abliterated_fusion-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre quantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
