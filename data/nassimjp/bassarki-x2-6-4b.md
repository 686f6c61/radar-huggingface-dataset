# nassimjp/Bassarki-X2.6-4B

## Resumen

Bassarki-X2.6-4B (بڅرکی, "chispa" en pastún) es un ajuste fino orientado al pastún del modelo Spark-X2.6-4B, desarrollado por el usuario nassimjp. El modelo parte de una base de 4.112.079.360 parámetros y se ha entrenado mediante QLoRA con Unsloth sobre una única GPU RTX 4070 Ti Super de 16 GB de VRAM, lo que demuestra que es posible adaptar un modelo de 4B a un idioma de bajos recursos con hardware de consumo.

El objetivo del proyecto es mejorar el seguimiento de instrucciones y la capacidad de razonamiento en pastún (código ISO `ps`), un idioma con escasa representación en los corpus de entrenamiento de los grandes modelos. Para ello se utilizó el dataset nazo-istadlal-beta, compuesto por 500 ejemplos, y se adaptaron únicamente las proyecciones de atención y MLP mediante LoRA con rango 32.

La relevancia actual del modelo reside en dos factores: por un lado, amplía la cobertura lingüística del ecosistema open source hacia el pastún; por otro, su model card documenta un fallo concreto de incompatibilidad entre la implementación personalizada del modelo base (`modeling_spark.py`) y la cuantización 4-bit de bitsandbytes, junto con el parche necesario para reproducir el entrenamiento. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RMSNorm, Grouped-Query Attention con RoPE parcial y MLP con compuerta (GELU); capas de atención deslizante y atención completa intercaladas mediante `layer_types` |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la longitud maxima de secuencia usada en entrenamiento fue de 2048 tokens) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) usada en el entrenamiento QLoRA; el repositorio publica pesos en safetensors sin cuantizar |
| Idiomas soportados | Pastún (`ps`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True` y código personalizado) |

## Arquitectura y entrenamiento

La arquitectura se hereda sin cambios del modelo base Spark-X2.6-4B: normalización RMSNorm calculada en float32 por estabilidad numérica, atención con consultas agrupadas (GQA) y embeddings posicionales rotatorios aplicados de forma parcial según el tipo de capa, y un MLP con compuerta GELU. Las capas alternan atención de ventana deslizante con atención completa, controladas por el campo `layer_types`. Durante el ajuste fino solo se adaptaron las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y del MLP (`gate_proj`, `up_proj`, `down_proj`).

El entrenamiento se realizó con QLoRA (cuantización 4-bit NF4, dtype de cómputo bfloat16) mediante Unsloth, TRL y PEFT, con rango LoRA 32, alpha 64, dropout 0,0 y sin rsLoRA, LoFTA ni DoRA. Los hiperparámetros principales fueron: 3 épocas, tasa de aprendizaje 3e-5, tamaño de lote 1 sin acumulación de gradientes, 500 pasos de optimizador, warmup de 3 pasos, optimizador adamw_8bit, scheduler lineal y longitud máxima de secuencia de 2048. El dataset nazo-istadlal-beta aportó 500 ejemplos de instrucciones y razonamiento en pastún, sin empaquetado y sin entrenamiento sobre las completaciones. El pico de VRAM durante el entrenamiento se situó entre 4 y 6 GB.

La innovación técnica destacable no está en la arquitectura sino en el diagnóstico documentado: la línea `hidden_states.to(self.mlp.gate_proj.weight.dtype)` de `Spark2_5DecoderLayer.forward()` casteaba las activaciones a `torch.uint8` bajo bitsandbytes 4-bit, provocando el error `"baddbmm_cuda" not implemented for 'Byte'`. El autor propone un método `_compute_dtype()` que devuelve bfloat16 cuando el peso está empaquetado en uint8.

## Capacidades

- Generación de texto conversacional en pastún e inglés.
- Seguimiento de instrucciones en pastún, objetivo principal del ajuste fino.
- Razonamiento e inferencia básicos en pastún, según la descripción del dataset de entrenamiento.
- Generación de código y matemáticas: capacidad heredada del modelo base, no evaluada específicamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este ajuste.
- Capacidades multilingües limitadas a pastún e inglés según los metadatos.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no soportados.

## Casos de uso

- Atención al cliente en pastún: el modelo puede mantener conversaciones multi-turno en pastún para sectores como telecomunicaciones o banca en Afganistán y la diáspora, aprovechando el ajuste específico sobre instrucciones en ese idioma.
- Traducción asistida pastún-inglés: útil como motor de borrador en pipelines de traducción donde luego interviene un revisor humano, dado el soporte declarado de ambos idiomas.
- Generación de contenido educativo en pastún: redacción de explicaciones, resúmenes y preguntas de práctica para materiales escolares, un ámbito con escasez de herramientas lingüísticas.
- Prototipado de asistentes conversacionales de bajo coste: al caber en una GPU de consumo de 16 GB en cuantización 4-bit, permite desplegar un chatbot local sin infraestructura cloud.
- Investigación en lingüística computacional del pastún: sirve como punto de partida para experimentos de ajuste fino con QLoRA sobre idiomas de bajos recursos, replicando la receta documentada.
- Moderación y clasificación de texto en pastún: con ajuste adicional sobre datos etiquetados, puede emplearse para detectar contenido inapropiado en comunidades de habla pastún.
- Extracción de información de documentos: generación de respuestas extractivas sobre textos en pastún en flujos de digitalización de archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 8,2 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización 4-bit, alrededor de 2,5-3 GB para pesos.
- GPU recomendadas: RTX 4070 Ti Super (16 GB) o superiores para bfloat16; RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB para cuantización 4-bit.
- Cabe en GPU de consumo: sí, confirmado por el propio entrenamiento en una RTX 4070 Ti Super de 16 GB con un pico de 4-6 GB en QLoRA.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); text-generation-inference está etiquetado en el repositorio. No se documenta soporte verificado de vLLM, llama.cpp u Ollama, y la dependencia de `modeling_spark.py` personalizado complica estos runners.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de despliegue: tras aplicar el parche del bug de cuantización, es necesario borrar la caché de módulos (`rm -rf ~/.cache/huggingface/modules/transformers_modules/`) y cargar desde la carpeta local, no desde el ID del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bassarki-X2.6-4B | 4,11B | No disponible | ps, en | Apache 2.0 | Ajuste fino QLoRA sobre Spark-X2.6-4B; requiere código personalizado |
| Spark-X2.6-4B (modelo base) | 4,11B | No disponible | No disponible | No disponible | Base sin ajuste en pastún; misma arquitectura |
| Modelos multilingües de ~4B (p. ej. Qwen, Llama) | 3-4B | 8K-128K según variante | Decenas de idiomas | Licencias variables | Cobertura de pastún mucho menor; sin ajuste específico |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- El ajuste se realizó con solo 500 ejemplos, lo que limita la profundidad y generalización de la mejora en pastún.
- Riesgo elevado de alucinación en dominios especializados, dado el tamaño del modelo y el escaso volumen de datos de ajuste.
- El modelo base contiene código personalizado (`modeling_spark.py`) con un bug conocido de incompatibilidad con bitsandbytes 4-bit; sin el parche documentado, el entrenamiento QLoRA falla.
- La longitud de contexto efectiva no está documentada; el entrenamiento usó 2048 tokens como máximo.
- Cobertura lingüística limitada a pastún e inglés; el rendimiento en otros idiomas no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no verificadas en esta ficha.
- Sin validación con benchmarks públicos ni métricas de evaluación publicadas; el rendimiento real en producción es incierto.
- El repositorio no registra "likes" y tiene un volumen de descargas moderado (554), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/Bassarki-X2.6-4B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nassimjp/nazo-istadlal-beta
- Perfil del autor: https://huggingface.co/nassimjp
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
