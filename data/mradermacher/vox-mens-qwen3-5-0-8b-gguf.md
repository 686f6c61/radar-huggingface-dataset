# mradermacher/vox-mens-qwen3.5-0.8b-GGUF

## Resumen

vox-mens-qwen3.5-0.8b-GGUF es la distribucion en formato GGUF del modelo vox-mens-qwen3.5-0.8b, publicada por mradermacher a partir de los pesos originales de vox-foundation. Se trata de una adaptacion afinada del modelo Qwen3.5 de 0.8B de parametros, orientada a tareas de generacion de texto, conversacion y codigo en ingles. El repositorio contiene unicamente cuantizaciones estaticas, sin versiones ponderadas ni imatrix, y esta pensado para su uso con llama.cpp y herramientas compatibles con GGUF.

El modelo base emplea una arquitectura basada en Qwen3.5 con gated delta networks, segun las etiquetas de la model card, y fue afinado mediante QLoRA y RS-LoRA sobre datasets de la organizacion vox-foundation (vox-mens-data-vox-lang y vox-mens-eval-vox-lang-bench). Con 752.393.024 parametros reales y una licencia Apache 2.0, resulta relevante para quienes necesitan un modelo pequeno, ligero y desplegable en hardware modesto con fines de experimentacion o prototipado.

La ficha se centra en la version GGUF cuantizada, que abarca desde Q2_K (0.5 GB) hasta f16 (1.6 GB), lo que permite ejecutarlo en CPU, GPUs de gama baja y entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con gated delta networks (segun etiquetas del autor) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la familia Qwen3.5, segun indican las etiquetas `qwen3-5` y `qwen3_5`, e incorpora gated delta networks, un mecanismo de atencion lineal recurrente que reduce el coste computacional en secuencias largas. El proceso de ajuste se realizo con QLoRA (cuantizacion de bajo rango) y RS-LoRA, tecnicas de adaptacion eficiente en parametros, sobre los datasets vox-mens-data-vox-lang y vox-mens-eval-vox-lang-bench de vox-foundation. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La version publicada por mradermacher es una conversion a GGUF de tipo estatico, generada con `convert_type: hf` y `output_tensor_quantised: 1`. No se han publicado cuantizaciones ponderadas ni imatrix en el momento de la ficha. La model card no detalla innovaciones adicionales como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo, segun la etiqueta `code`.
- Razonamiento basico y respuesta a instrucciones (modelo afinado con LoRA).
- Compatibilidad con text-generation-inference y vLLM, segun etiquetas.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo, con menos de 800 millones de parametros, puede ejecutarse en CPU o GPU de gama baja para validar flujos de dialogo antes de escalar a modelos mayores.
- Generacion de codigo en entornos con recursos limitados: su cuantizacion Q4_K_M (0.6 GB) permite integrarlo en herramientas de autocompletado o generacion de snippets en maquinas sin GPU dedicada.
- Educacion y experimentacion: util para investigadores que quieran estudiar el comportamiento de modelos Qwen3.5 pequenos y el efecto de las cuantizaciones GGUF en la calidad de salida.
- Despliegue en dispositivos edge: el tamano reducido (desde 0.5 GB en Q2_K) facilita su inclusion en entornos con memoria restringida, como Raspberry Pi o mini-PC.
- Filtrado y clasificacion de texto: puede emplearse para tareas de etiquetado o resumen breve en ingles dentro de pipelines ligeros.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes que permiten medir el impacto de la cuantizacion en perplejidad y calidad, util para calibrar decisiones de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0.5 GB (Q2_K) hasta 1.6 GB (f16), mas el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4060). Para f16 se recomienda al menos 4 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base declara compatibilidad con text-generation-inference y vLLM (para pesos safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vox-mens-qwen3.5-0.8b-GGUF | 752 M | no disponible | Apache 2.0 | GGUF | Afinado QLoRA/RS-LoRA, solo ingles |
| Qwen3 0.6B | ~600 M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original de la familia Qwen |
| Llama 3.2 1B | ~1.2 B | 128 K | Llama 3.2 Community | safetensors, GGUF | Multilingue, contexto amplio |
| Gemma 2 2B | ~2.6 B | 8 K | Gemma Terms | safetensors, GGUF | Mayor tamano, requiere mas VRAM |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento comparativos para este modelo concreto.

## Limitaciones y advertencias

- Solo soporta ingles, lo que limita su uso en entornos en castellano u otros idiomas.
- No se han publicado datos de sesgos, evaluaciones de seguridad ni tasas de alucinacion.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con entradas largas.
- Al ser un modelo pequeno (752 M), su capacidad de razonamiento complejo y conocimiento factual es limitada en comparacion con modelos de mayor tamano.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia de las respuestas.
- No se han publicado cuantizaciones ponderadas ni imatrix, lo que puede afectar la calidad en comparacion con otras distribuciones.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de un uso comercial.
- El repositorio registra 0 descargas y 1 like en el momento de la ficha, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vox-mens-qwen3.5-0.8b-GGUF
- Modelo base: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-0.8b
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#vox-mens-qwen3.5-0.8b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
