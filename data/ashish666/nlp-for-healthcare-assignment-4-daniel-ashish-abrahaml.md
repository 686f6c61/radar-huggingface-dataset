# Ashish666/NLP-for-Healthcare-Assignment-4-Daniel-Ashish-Abrahaml

## Resumen

Se trata de un conjunto de checkpoints academicos para generacion de informes de radiografia de torax, desarrollado por Daniel Ashish Abraham en el curso "NLP for Healthcare (CL3.411)" del IIIT Hyderabad. No es un modelo fundacional nuevo, sino dos adaptadores PEFT y dos conectores MLP entrenados sobre dos modelos preexistentes congelados: el encoder visual `openai/clip-vit-base-patch16` y el modelo de lenguaje `Qwen/Qwen2.5-0.5B-Instruct`.

La arquitectura sigue el patron de un VLM ligero de tipo conector: las caracteristicas visuales del CLIP (768 dimensiones) se proyectan mediante una MLP de dos capas (768 -> 1024 -> 896) hasta el espacio de embeddings del decoder Qwen2.5-0.5B (896 dimensiones), y sobre las proyecciones de atencion del decoder se aplica un adaptador LoRA de rango 8. El objetivo declarado es la tarea image-to-text aplicada a radiografias de torax en ingles.

Su relevancia es limitada fuera del contexto docente: el repositorio tiene 0 descargas y 0 likes, el tamano total es de 0.0 GB (solo pesos de adaptadores y conectores, sin pesos base), y no incluye resultados de evaluacion publicados en la informacion disponible. Sirve como referencia de un pipeline de fine-tuning eficiente en parametros (1,7 M en el conector y 1,08 M en el LoRA) para un caso de uso clinico concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con conector MLP de 2 capas (768 -> 1024 -> 896) sobre CLIP ViT-B/16 congelado + decoder Qwen2.5-0.5B-Instruct congelado con LoRA en atencion |
| Parametros totales | No disponible (solo se reportan parametros entrenables: 1.705.856 en el conector y 1.081.344 en el adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) para los conectores; safetensors para el adaptador LoRA (`adapter_model.safetensors`) con `adapter_config.json` |

## Arquitectura y entrenamiento

El sistema combina un encoder visual `openai/clip-vit-base-patch16` congelado, que produce representaciones de 768 dimensiones, y un conector MLP de dos capas que las proyecta a 896 dimensiones para alinearlas con el espacio de embeddings de `Qwen/Qwen2.5-0.5B-Instruct`. El decoder permanece congelado salvo por un adaptador LoRA de rango 8 y alpha 16 aplicado exclusivamente a las proyecciones de autoatencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en las 24 capas del decoder. El entrenamiento se organiza en dos etapas: una primera etapa de entrenamiento del conector (mejor perdida de validacion 2.15354) y una segunda etapa "compliant" que entrena conjuntamente conector y LoRA (mejor perdida de validacion 1.80342).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El pipeline declarado es image-to-text y los tags indican dominio de radiologia de torax (`radiology`, `chest-xray`).

## Capacidades

- Generacion de texto a partir de imagenes (image-to-text) en el dominio especifico de radiografias de torax.
- Descripcion de hallazgos radiologicos en ingles, orientada a la redaccion de informes.
- Fine-tuning eficiente en parametros mediante LoRA sobre proyecciones de atencion.
- Capacidad de razonamiento y generacion de texto general heredada del decoder Qwen2.5-0.5B-Instruct, aunque no se documenta su rendimiento tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): vision via CLIP; no se documentan otras.

## Casos de uso

- Generacion automatica de borradores de informes de radiografia de torax: el modelo recibe una imagen de rayos X y produce texto descriptivo en ingles, util como primer borrador que un radiologo revisa y corrige.
- Prototipado academico de pipelines VLM con conector MLP: sirve como plantilla reproducible para cursos o investigacion inicial sobre alineacion vision-lenguaje con parametros entrenables minimos (menos de 3 M en total).
- Experimentos de ablacion de LoRA: los dos checkpoints de conector (etapa 1 y etapa 2 compliant) permiten comparar el efecto del ajuste conjunto conector+LoRA frente al conector solo, con perdidas de validacion de 2.15354 y 1.80342.
- Base para fine-tuning adicional en subdominios radiologicos: al mantener congelados CLIP y Qwen2.5-0.5B, el coste de adaptar el modelo a un nuevo conjunto de imagenes es bajo y cabe en GPU de consumo.
- Demostraciones docentes de evaluacion de modelos medicos: util para ilustrar metricas de generacion de informes (BLEU, ROUGE, RadGraph) sobre un modelo pequeno y controlado.
- Integracion en entornos de investigacion con requisitos de trazabilidad: la licencia Apache 2.0 y el desglose de checkpoints permiten auditar que pesos se usaron en cada etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos reportados son las perdidas de validacion de las dos etapas de entrenamiento (2.15354 para el conector de etapa 1 y 1.80342 para el conector compliant de etapa 2), que no son comparables con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la composicion (CLIP ViT-B/16 + Qwen2.5-0.5B en precision completa) el conjunto deberia caber en torno a 3-5 GB de VRAM, aunque no se confirma en la informacion.
- GPU recomendadas: no se especifican; por tamano, una RTX 3060/4060 con 8 GB o superior seria suficiente para inferencia en fp16.
- Cabe en GPU de consumo: previsiblemente si, dado que el decoder tiene 0.5B parametros y el encoder CLIP ViT-B/16 es de tamano base; no confirmado en la documentacion.
- Opciones de despliegue: no se documentan; al usar checkpoints `.pt` y un adaptador PEFT, requeriria cargar manualmente CLIP, Qwen2.5-0.5B y los pesos del conector, sin soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ashish666/NLP-for-Healthcare-Assignment-4 | Base 0.5B + CLIP ViT-B/16; ~2.8 M entrenables | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | No disponible en la informacion | Sin datos en esta ficha | Apache 2.0 | Hugging Face |
| openai/clip-vit-base-patch16 | ~150 M (ViT-B/16) | No aplica (encoder visual) | Sin datos en esta ficha | No disponible en la informacion | Hugging Face / OpenAI |
| Modelos VLM medicos dedicados (p. ej. LLaVA-Med, Med-Flamingo) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos base declarados, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo academico de asignatura: no hay evidencia de validacion clinica ni de evaluacion con metricas estandar de generacion de informes.
- Riesgo de alucinacion: al ser un VLM de 0.5B con un conector entrenado en un dataset no documentado, la probabilidad de generar hallazgos inexistentes es alta; no debe usarse en decisiones clinicas.
- Sesgos conocidos: no documentados; el entrenamiento en un unico dominio (radiografia de torax) y en ingles limita la generalizacion.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto efectiva no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos base (Qwen2.5-0.5B y CLIP ViT-B/16) tienen sus propias condiciones que deben respetarse.
- Caveat de produccion: el repositorio no incluye los pesos base ni scripts de inferencia; el tamano de 0.0 GB indica que solo contiene adaptadores y conectores, por lo que su despliegue exige reconstruir manualmente el pipeline.
- Ausencia de cuantizaciones publicadas (GGUF, AWQ, GPTQ) y de soporte declarado en servidores de inferencia estandar.
- Repositorio sin descargas ni likes: no hay senales de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ashish666/NLP-for-Healthcare-Assignment-4-Daniel-Ashish-Abrahaml
- Modelo base del decoder: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base del encoder visual: https://huggingface.co/openai/clip-vit-base-patch16
- Perfil del autor: https://huggingface.co/Ashish666
