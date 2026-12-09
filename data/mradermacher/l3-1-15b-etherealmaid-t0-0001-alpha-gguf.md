# mradermacher/L3.1-15B-EtherealMaid-t0.0001-alpha-GGUF

## Resumen

L3.1-15B-EtherealMaid-t0.0001-alpha-GGUF es la version cuantizada en formato GGUF del modelo fusionado mergekit-community/L3.1-15B-EtherealMaid-t0.0001-alpha, un merge de modelos basados en Llama 3.1 creado con la herramienta mergekit. El modelo original combina pesos de modelos de la familia Llama 3.1 mediante la tecnica de fusion indicada en su nombre (alpha 0.0001), dando como resultado un modelo de 15.009.845.312 parametros (aproximadamente 15 mil millones). Esta version GGUF ha sido generada por mradermacher, un conocido publicador de cuantizaciones para la comunidad, e incluye 14 variantes de cuantizacion estatica desde Q2_K hasta Q8_0.

El modelo resuelve el problema de ejecutar un modelo de 15B en hardware de consumo mediante cuantizacion, permitiendo su despliegue con llama.cpp, Ollama u otros runners compatibles con GGUF. Al ser un merge de modelos Llama 3.1, hereda la arquitectura transformer decoder-only de dicha familia, aunque la model card no detalla la composicion exacta del merge ni los modelos de origen individuales.

Es relevante para desarrolladores que buscan un modelo conversacional de tamano medio (15B) con licencia derivada de Llama 3.1 y que necesitan ejecutarlo en GPUs de consumo o CPU. Sin embargo, la informacion publicada es muy escasa: no hay benchmarks, no se detalla el dataset de entrenamiento ni las tecnicas de alineacion, y la licencia no esta declarada explicitamente en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1, via mergekit) |
| Parametros totales | 15.009.845.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.1, presumiblemente 128K, no confirmado en la model card) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (merge) de modelos de la familia Llama 3.1 realizada con mergekit, segun indican las etiquetas del repositorio. El nombre "t0.0001-alpha" sugiere el uso de una tecnica de merge con un parametro alpha de 0.0001, probablemente un merge tipo TIES o similar, aunque la model card no especifica la configuracion exacta ni los modelos donantes. La arquitectura subyacente es la de Llama 3.1: transformer decoder-only con atencion por grupos (GQA) y activacion SwiGLU, con 15 mil millones de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Al tratarse de un merge de pesos, no hay entrenamiento adicional: los pesos se combinan matematicamente a partir de los modelos originales. Esta version concreta es una cuantizacion estatica (no imatrix) del modelo base, generada por mradermacher con cuantizacion de tensores de salida (output_tensor_quantised: 1). Existe una version con cuantizacion imatrix en el repositorio hermano indicado en la model card.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento basico y respuesta a instrucciones, heredado de los modelos Llama 3.1 fusionados.
- Capacidades de codigo y matematicas presumiblemente presentes por herencia de Llama 3.1, aunque no verificadas en la model card.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno y desplegarse localmente con llama.cpp u Ollama, lo que permite iterar sin costes de API.
- Experimentacion con fusiones de modelos: util para investigadores que quieran evaluar el efecto de merges de Llama 3.1 en tareas conversacionales, comparando esta variante con el modelo base.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (9,2 GB) o Q5_K_M (10,8 GB) cabe en GPUs de 12-16 GB de VRAM, permitiendo inferencia local en estaciones de trabajo.
- Generacion de texto creativo y roleplay: el nombre "EtherealMaid" sugiere un ajuste orientado a personajes o narrativa, adecuado para experimentos de escritura asistida.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 14 variantes, util para medir el impacto de la cuantizacion en calidad y velocidad en un modelo de 15B.
- Base para fine-tuning ligero: al ser un modelo de 15B en GGUF, puede servir como referencia para comparar con adaptaciones LoRA sobre el modelo base en safetensors.
- Educacion y demostraciones: permite mostrar tecnicas de merge y cuantizacion en cursos o talleres con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~5,8 GB
  - IQ3_XS: ~6,5 GB
  - Q3_K_S / IQ3_S: ~6,8 GB
  - IQ3_M: ~7,0 GB
  - Q3_K_M: ~7,5 GB
  - Q3_K_L: ~8,1 GB
  - IQ4_XS: ~8,4 GB
  - Q4_K_S: ~8,7 GB
  - Q4_K_M: ~9,2 GB
  - Q5_K_S: ~10,5 GB
  - Q5_K_M: ~10,8 GB
  - Q6_K: ~12,4 GB
  - Q8_0: ~16,1 GB
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4070 Ti / 4080 16 GB para Q6_K; RTX 4090 24 GB o A100/H100 para Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, desde Q2_K (6 GB) hasta Q6_K (12,4 GB) en GPUs de 8-16 GB; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runner compatible con GGUF. Tambien es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L3.1-15B-EtherealMaid (este) | 15,0B | no disponible | no disponible | GGUF | Merge de Llama 3.1, solo ingles |
| Llama 3.1 8B Instruct | 8,0B | 128K | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial de Meta, mas pequeno |
| Llama 3.1 70B Instruct | 70,0B | 128K | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial de Meta, mucho mayor |
| Qwen2.5 14B Instruct | 14,7B | 32K (128K en Turbo) | Apache 2.0 | safetensors, GGUF | Alternativa multilingue con licencia permisiva |

La comparacion con Llama 3.1 8B y 70B es relevante porque este modelo deriva de la misma familia; el 15B se situa entre ambos en tamano. Qwen2.5 14B es una alternativa de tamano similar con licencia Apache 2.0 y mejor soporte multilingue declarado. No hay datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; al derivar de Llama 3.1, es probable que herede la Llama 3.1 Community License, pero debe verificarse antes de uso comercial.
- Modelo unicamente en ingles; no se garantiza calidad en castellano u otros idiomas.
- Al ser un merge de pesos sin documentacion de entrenamiento, el riesgo de alucinacion y comportamientos inconsistentes es mayor que en modelos oficialmente alineados.
- No hay benchmarks publicados que permitan evaluar su calidad real frente a alternativas.
- La longitud de contexto no se especifica; aunque Llama 3.1 soporta 128K, el merge podria no preservar esa capacidad.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- El modelo tiene muy poca traccion (311 descargas, 1 like), lo que reduce la validacion comunitaria y el soporte.
- No se documentan capacidades de tool calling ni de agente; no asumir su disponibilidad en produccion.
- El repositorio ocupa 123,1 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/L3.1-15B-EtherealMaid-t0.0001-alpha-GGUF
- Modelo base (merge): https://huggingface.co/mergekit-community/L3.1-15B-EtherealMaid-t0.0001-alpha
- Version imatrix: https://huggingface.co/mradermacher/L3.1-15B-EtherealMaid-t0.0001-alpha-i1-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#L3.1-15B-EtherealMaid-t0.0001-alpha-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
