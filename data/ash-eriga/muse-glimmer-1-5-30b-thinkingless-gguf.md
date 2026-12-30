# Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Thinkingless-GGUF es la exportación en formato GGUF del modelo multimodal de texto e imagen Muse-Glimmer-1.5-30B-Thinkingless, una variante "merged" sin entrenamiento adicional del modelo base meta-models/Muse-Glimmer-1.5-30B. El autor del repositorio de cuantizaciones es Ash-Eriga, y el modelo base original procede de meta-models. La variante Thinkingless aplica una edición de espacio de pesos (Weight-Space Programming) de rango 1 que modifica 11 tensores de atención concretos, eliminando la necesidad de un modo de razonamiento explícito en la inferencia.

El repositorio publica 13 archivos GGUF con cuantizaciones entre IQ3_XS (11,58 GiB) y Q8_0 (27,84 GiB), además de dos proyectores multimodales de visión (BF16 de 3,59 GiB y Q8_0 de 1,91 GiB) y dos adaptadores LoRA de 452 KiB. Todos los archivos mantienen los 11 tensores Thinkingless en BF16 exacto para no degradar la edición de pesos al comprimir. Con 27.854.794.240 parámetros (unos 27,9 mil millones), el modelo está pensado para ejecutarse en llama.cpp con soporte de muse-glimmer (build b13805 o superior) y es relevante ahora porque demuestra que una modificación de pesos de rango 1 puede sobrevivir a cuantizaciones de 3 y 4 bits, cosa poco habitual en la literatura de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen); no se especifican más detalles en la model card |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores de visión BF16 y Q8_0; adaptadores LoRA F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp), con proyectores mmproj y LoRA en GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificarla como modelo multimodal de texto e imagen (pipeline `image-text-to-text`) de 27,9 mil millones de parámetros. La variante Thinkingless no se entrena desde cero: es una fusión de pesos (merged) que aplica una edición de espacio de pesos de rango 1 sobre el modelo meta-models/Muse-Glimmer-1.5-30B, concretamente sobre los 11 tensores de atención `blk.{3,7,11,15,19,23,27,31,35,39}.attn_output.weight` y `blk.51.attn_gate.weight`.

El autor mantiene esos 11 tensores en BF16 exacto en todas las cuantizaciones para preservar la edición. Las cuantizaciones calibradas con imatrix (IQ2_XS a Q6_K) usan la matriz de importancia (`imatrix_unsloth.gguf_file`) del repositorio unsloth/Muse-Glimmer-1.5-30B-GGUF. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni la aplicación de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y tareas de razonamiento (los benchmarks de GPQA-Diamond y LiveCodeBench v6 se mencionan en el repositorio base).
- Comprensión de imágenes: el pipeline es `image-text-to-text` y se incluyen proyectores `mmproj` para visión en llama.cpp.
- Modo de razonamiento reducido o ausente ("thinkingless"), al sustituir por pesos el comportamiento de razonamiento del modelo original.
- Soporte de etiquetas think en el modelo original; la variante Thinkingless reduce su dependencia.
- Compatibilidad con plantillas Jinja (`--jinja`) y, por extensión, con conversaciones multi-turno.
- El modelo admite el parámetro `reasoning_effort` con valores "high" o "xhigh", según indica la model card.
- No se documentan capacidades de tool calling, agentes, audio ni multilingüismo explícito.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: con Q4_K_M (16,17 GiB) el modelo cabe en GPUs de 24 GB como la RTX 4090 o RTX 3090, permitiendo ejecución privada sin depender de APIs en la nube.
- Despliegue en servidores con llama-server: la receta oficial (`llama-server -hf ...:Q4_K_M --jinja --temp 0.6 --top-p 0.95`) permite levantar un endpoint HTTP compatible con clientes OpenAI para integrar el modelo en aplicaciones internas.
- Análisis de documentos con imágenes: usando el proyector `mmproj` BF16 o Q8_0, el modelo puede procesar capturas, diagramas o figuras junto a texto, útil para resúmenes técnicos.
- Evaluación de cuantizaciones para investigación: el repositorio permite estudiar cómo sobrevive una edición de rango 1 (Thinkingless) frente a compresión de 3 a 8 bits, comparando la variante con control ortogonal (`thinkingless_control.gguf`).
- Aplicaciones con presupuesto de memoria estricto: las variantes IQ3_XS y Q3_K_S (11,58 y 12,09 GiB) permiten desplegar el modelo en GPUs de 16 GB con contexto moderado.
- Generación de código y razonamiento en pipelines de desarrollo: el modelo original reporta resultados en LiveCodeBench v6 y puede usarse como asistente local de programación junto a herramientas que consuman el endpoint de llama-server.
- Servidores multiusuario autoalojados con baja concurrencia: Q5_K_M y Q6_K (18,82 y 21,63 GiB) ofrecen mayor fidelidad para organizaciones con GPUs de 24 a 32 GB.

## Benchmarks y rendimiento

La model card de la cuantización no publica resultados de benchmarks propios. Remite al repositorio base (Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless) para los benchmarks de GPQA-Diamond con contexto de 64k y LiveCodeBench v6 en los cuatro niveles de esfuerzo de razonamiento.

| Benchmark | Resultado | Fuente |
|---|---|---|
| GPQA-Diamond (64k) | No disponible en esta ficha; publicado en el repositorio base | Model card |
| LiveCodeBench v6 | No disponible en esta ficha; publicado en el repositorio base | Model card |

## Requisitos de hardware

- VRAM estimada para solo texto: aproximadamente 12 a 16 GiB en cuantizaciones QB/Q4 (IQ3_XS 11,58 GiB hasta Q4_K_M 16,17 GiB); 19 a 22 GiB en Q5_K_M y Q6_K; 28 GiB en Q8_0.
- Con visión: añadir 1,91 GiB (mmproj Q8_0) o 3,59 GiB (mmproj BF16) de VRAM.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para mayor contexto y concurrencia; RTX 4090 o RTX 3090 (24 GB) para Q4_K_M o Q5_K_M.
- GPU de consumo: cabe en RTX 4090 (24 GB) con Q4_K_M, Q5_K_M o Q6_K (este último con poco margen para contexto); en GPUs de 16 GB solo hasta cuantizaciones de 3 a 4 bits con contexto corto.
- Despliegue: llama.cpp (build b13805 o superior con soporte muse-glimmer), concretamente `llama-server`; no se mencionan vLLM, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles; dependen de la cuantización y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Thinkingless (GGUF) | 27,85B | No disponible | Apache 2.0 | GGUF en HF |
| Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless (base) | 27,85B | No disponible | Apache 2.0 | Pesos completos en HF |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 27,85B | No disponible | Apache 2.0 (según el modelo base) | GGUF en HF |

No hay datos públicos en la información disponible sobre modelos competidores de la misma categoría; se recomienda comparar dentro de la familia Muse-Glimmer.

## Limitaciones y advertencias

- La edición de pesos de Thinkingless es una intervención de rango 1; aunque los tensores implicados se preservan en BF16, puede introducir sesgos o degradaciones no medidas en tareas distintas a las evaluadas.
- Riesgo de alucinación: no hay datos sobre tasas de alucinación en la model card; conviene evaluación manual antes de producción.
- La model card no especifica los idiomas soportados; no se recomienda asumir un rendimiento homogéneo en castellano.
- Se desconocen la longitud máxima de contexto y las limitaciones de memoria de visión; el repositorio base sugiere evaluaciones con contexto de 64k, pero no lo confirma como límite.
- Licencia Apache 2.0: permite uso comercial con atribución, aunque el modelo original proviene de meta-models/Muse-Glimmer-1.5-30B y conviene verificar la compatibilidad de licencias en la cadena de modelos.
- Requiere una versión específica de llama.cpp (b13805 o superior) con soporte muse-glimmer; versiones anteriores no cargarán el formato.
- Los archivos están en cuantizaciones de 11,58 a 27,84 GiB con un repo total de 216,9 GB; descargarlos individualmente para ahorrar espacio.

## Enlaces

- Hugging Face del repositorio GGUF: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless-GGUF
- Modelo base: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless
- Repositorio de calibración imatrix: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo original meta-models/Muse-Glimmer-1.5-30B: no se proporciona URL directa en la model card
- llama.cpp: https://github.com/ggml-org/llama.cpp (referencia a la versión b13805 o superior)
