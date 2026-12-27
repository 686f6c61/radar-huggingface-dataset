# amoamoamo123/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version sin filtros de seguridad (abliterated) del modelo Qwen/Qwen4-35B-A3B de Alibaba, distribuida como cuantizaciones GGUF listas para llama.cpp y Ollama. El trabajo de abliteration corre a cargo de huihui-ai (con pesos abliterados derivados de Unsloth), y este repositorio concreto lo publica el usuario amoamoamo123 en formato GGUF con variantes provenientes de Unsloth, ISTA-DASLab y ukisai-Swift. El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) con 35.000 millones de parametros totales y unos 3.000 millones activos.

La relevancia actual del modelo radica en combinar dos tendencias: por un lado, los modelos MoE de razonamiento eficiente en tokens (etiquetas de "efficient-thinking" y "token-efficient") orientados a tareas agenticas y de terminal; por otro, la tecnica de abliteration, que elimina los pesos responsables de las negativas del modelo mediante manipulacion de direcciones en el espacio de activaciones. Esto permite ejecutar un modelo de categoria fronteriza en GPU de consumo thanks a las cuantizaciones GGUF de bajo bit-depth, a cambio de perder las garantias de seguridad del modelo original.

El proyecto debe tratarse como experimental: el repo acumula 0 descargas y 0 likes, ocupa 880,7 GB (sumando toda la matriz de cuantizaciones) y se actualizo el 26 de diciembre de 2026, un dia despues de su creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 35B nominales (19.105.054.720 en metadatos del Hub) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama.cpp con `-c 262144`) |
| Tipos de cuantizacion | GGUF mixto: desde UD-IQ1_S hasta BF16; variantes GSQ-RCO (ISTA-DASLab) y Swift (ukisai) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama); base en transformers/safetensors implicita |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B es una arquitectura MoE (mixture of experts) de Qwen4 disenada para razonamiento con bajo gasto de tokens, con soporte multimodal (texto e imagen). El nombre A3B indica aproximadamente 3.000 millones de parametros activos por token sobre un total de 35.000 millones, lo que hace viable la inferencia en GPU de consumo cuando se cuantiza a 4 bits o menos. El context window alcanza los 262.144 tokens, lo que permite manejar documentos extensos o historiales de agente largos en una sola pasada.

Sobre el modelo base se aplico abliteration, una tecnica que identifica la direccion en el espacio de activaciones asociada con las negativas de seguridad y la elimina (aqui solo en las capas 3 a 31, indexadas desde 0). El autor indica que es una implementacion "cruda" de concepto usando el enfoque de remove-refusals-with-transformers (Sumandora) sin TransformerLens. Los pesos abliterados para las variantes Unsloth, ISTA-DASLab y ukisai-Swift provienen en su mayoria de Unsloth y se combinan con cuantizaciones GSQ-RCO o mixed-precision. No se detalla en la model card el dataset de entrenamiento original del Qwen4-35B-A3B ni si hubo RLHF/DPO, por lo que esos datos quedan como "no disponible".

## Capacidades

- Generacion de texto en contexto largo (hasta 262.144 tokens).
- Razonamiento matematico y logico con modo de pensamiento optimizado en tokens ("efficient-thinking", "token-efficient").
- Modalidad image-text-to-text: compresion de imagenes combinada con texto.
- Soporte de agentes y razonamiento multi-paso, incluida evaluacion tipo terminal-bench.
- Integracion con llama.cpp (ejemplo oficial con `llama-cli`) y Ollama (`ollama run huihui_ai/Qwen4-abliterated`).
- Cuantizaciones de 1 bit a 16 bits para ajustar el balance memoria/calidad.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Abliterated: sin filtros de seguridad del modelo original, lo que reduce resistencias hacia contenido sensible.

## Casos de uso

- Despliegue en GPU unica de consumo: las cuantizaciones UD-IQ1_S a UD-Q4_K_XL permiten ejecutar el modelo en 16-24 GB de VRAM, ideal para desarrollo local de agentes sin infraestructura cloud.
- Razonamiento agente en entornos de terminal: su afinidad con terminal-bench y su modo de pensamiento eficiente lo hacen util en bots que ejecutan comandos y planifican tareas paso a paso.
- Asistente de codigo con contexto largo: la ventana de 262.144 tokens permite cargar repositorios completos o conjuntos de archivos en una sesion.
- Analisis multimodal de documentos: la pipeline image-text-to-text sirve para extraer datos de capturas, diagramas o paginas escaneadas combinadas con consultas en texto.
- Investigacion sobre abliteration y seguridad: util para medir como cambia la tasa de negativas, la calidad y los sesgos tras eliminar las capas 3-31.
- Evaluacion de cuantizacion mixta (GSQ-RCO, Swift y Unsloth): permite comparar distintas tecnicas de cuantizacion a igual bit-depth, aprovechando que el repo agrupa las tres familias.
- Generacion de texto de larga duracion: articulos o informes extensos con coherencia global gracias al contexto de 262k tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia, con los 19-35B parametros efectivos del MoE):
  - UD-IQ1_S (~1 bit): 5-8 GB.
  - UD-Q4_K_XL (~4 bits): 16-20 GB.
  - Q5/Q6: 24-32 GB.
  - BF16 (pesos completos): 70-80 GB.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; RTX 4090 24 GB o RTX 3090 24 GB funciona bien con Q4 cuantizado; RTX 4070 12 GB o superiores pueden usar IQ2/IQ3.
- Cabe en GPU de consumo (RTX 3060 12 GB en adelante) usando cuantizaciones de 1 a 3 bits, a costa de degradacion de calidad.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-c 262144`), Ollama (`ollama run huihui_ai/Qwen4-abliterated`), patch-unsloth para aplicar abliteration sobre cualquier variante de Unsloth, ISTA-DASLab o ukisai.
- Latencia y throughput: no disponible. El contexto de 262k tokens exige atencion de tipo KV cache considerable; en GPU de consumo puede ser necesario usar CUDA offload parcial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF (este) | 35B (3B activos) | 262.144 | Apache-2.0 | GGUF en Hub, Ollama |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | 262.144 | Apache-2.0 | Transformers, vLLM |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (3B activos) | 262.144 | Apache-2.0 | GGUF en Hub |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B (3B activos) | 262.144 | Apache-2.0 | GGUF en Hub |

Nota: los modelos comparables son las tres fuentes de GGUF que el propio repo agrupa (Unsloth, ISTA-DASLab y ukisai-Swift). Las diferencias estriban en la tecnica de cuantizacion (mixed-precision, GSQ-RCO, Swift) y en si incorporan abliteration.

## Limitaciones y advertencias

- Safety filtering reducido: el modelo puede generar contenido sensible, controvertido o inapropiado. Apto solo para investigacion o entornos controlados.
- No apto para audiencias generales ni produccion publica sin revision humana.
- Risk de alucinacion: el Qwen4-35B-A3B base no incluye benchmarks publicados en este repo; la abliteration puede degradar la calidad en tareas que dependian de la alineacion original.
- Abliteration solo en capas 3-31: el autor la describe como "proof-of-concept" y cruda; puede haber negativas residuales o artefactos.
- Idiomas no especificados: no hay garantia de cobertura multilingue mas alla del Qwen4 base.
- Licencia Apache-2.0: permite uso comercial, pero las salidas pueden incurrir en responsabilidad legal o etica no cubierta por el autor.
- Repo con 0 descargas y creado dias atras: sin validacion de la comunidad; no recomendable en pipelines criticos sin auditoria previa.
- El repo pesa 880,7 GB por agregar todas las cuantizaciones; descargar solo la variante necesaria.
- Contexto de 262k en llama.cpp requiere version reciente y puede consumir VRAM significativa por KV cache.

## Enlaces

- Repositorio GGUF: https://huggingface.co/amoamoamo123/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo fuente de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- GGUF Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tecnica abliteration (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://github.com/ollama/ollama/releases
- Ollama modelo: https://ollama.com/huihui_ai/Qwen4-abliterated
- Docs Unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- patch-unsloth README: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/main/patch-unsloth
- Donacion Ko-fi (autor): https://ko-fi.com/huihuiai
