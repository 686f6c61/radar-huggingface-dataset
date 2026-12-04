# mseo3/klear8b-planswap-pcdpo-h256-bcall-v1-s100

## Resumen

Klear8b-planswap-pcdpo-h256-bcall-v1-s100 es un ajuste fino del modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, desarrollado por el usuario mseo3. Se trata de un modelo de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) derivado de la familia Qwen3, según indican las etiquetas del repositorio. El modelo se distribuye en formato safetensors con licencia Apache 2.0.

El ajuste consiste en una fase de DPO (Direct Preference Optimization) con planes de contraste, denominada pcdpo v1, ejecutada hasta el paso 100. El objetivo es alinear la generación del cuerpo de respuesta (body) con el plan que lo precede: se construyen pares donde el mismo cuerpo verificado por un juez se presenta bajo el plan correcto (elegido) y bajo un plan de contraste (rechazado), de modo que el modelo aprenda a producir respuestas coherentes con el plan declarado.

Es un modelo de nicho, orientado a la investigación sobre formato de planes y alineación condicionada por plan, no un modelo generalista de producción. El repositorio tiene 27 descargas y ningún "like", lo que sugiere un uso experimental dentro de un pipeline de investigación propio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun tags del repo); detalles no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 exacto; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que actúa tanto de inicialización como de referencia durante el entrenamiento (init = ref = A s800, commit @aecf3caa). Sobre esa base se aplica una fase de DPO con planes de contraste (pcdpo v1) en el paso 100, brazo h256. La pérdida se calcula sobre el span de los primeros 256 tokens del cuerpo de respuesta que siguen a la cabeza de plan, usando el fichero train_pcdpo_h256.parquet.

Los pares de preferencia se construyen con el mismo cuerpo y verificado por un juez: como elegido se usa el cuerpo bajo el plan que realmente sigue, y como rechazado el mismo cuerpo bajo un plan de contraste. Se emplean 5.427 pares extraídos del dataset privado mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit @19ca293d). Hiperparámetros: beta 2.0, learning rate constante de 1e-6, plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivada, 32 pares por paso y 1 época equivalente a 169 pasos. El entrenamiento se ejecutó con el código mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 (entorno brewster). Los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto, y se publica un MANIFEST.md5 con el md5 de cada fichero.

## Capacidades

- Generación de texto condicionada por un plan previo: el ajuste está específicamente diseñado para que el cuerpo de la respuesta sea coherente con el plan declarado.
- Razonamiento estructurado en formato de plan seguido de respuesta (herencia del pipeline planfmt del modelo base).
- Alineación por preferencias sobre el span inicial del cuerpo (primeros 256 tokens tras la cabeza de plan).
- Tool calling / function calling: el nombre del checkpoint incluye "bcall", lo que sugiere entrenamiento con llamadas a herramientas, aunque no se detalla en la model card.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.
- Soporte de agentes multi-paso: no documentado explícitamente; el entrenamiento usa replay de agente de respuesta fija.

## Casos de uso

- Investigación sobre alineación condicionada por plan: permite estudiar cómo varía la generación del cuerpo de respuesta cuando se fuerza un plan de contraste, gracias a los pares plan/cuerpo construidos con verificación por juez.
- Evaluación de robustez ante planes incorrectos: al haber sido entrenado con planes rechazados, sirve para medir la sensibilidad del modelo a planes incoherentes en pipelines de razonamiento estructurado.
- Experimentos de DPO con pérdida restringida a un span: útil para replicar la configuración h256 (primeros 256 tokens) y comparar con otras ventanas de pérdida.
- Generación de respuestas con formato de plan explícito: adecuado en entornos de investigación donde se requiere que la salida siga una estructura plan-cuerpo verificable.
- Base para nuevos ajustes de alineación: al ser un checkpoint intermedio (paso 100), sirve como punto de partida para continuar el entrenamiento DPO o combinar con otras fases.
- Reproducción de pipelines con tool calling en investigación: el sufijo "bcall" indica entrenamiento orientado a llamadas, útil para estudiar la interacción plan-herramienta en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB solo para pesos (tamaño del repo), más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100/H200 para entrenamiento o contextos largos; el entrenamiento se realizó en 4x H200.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB requeriría cuantización, que no se publica oficialmente.
- Opciones de despliegue: vLLM, TGI o transformers con safetensors; no hay GGUF publicado, por lo que llama.cpp/Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-bcall-v1-s100 | 8,19 B | no disponible | Apache 2.0 | Hugging Face (27 descargas) |
| Modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8,2 B (derivado) | no disponible | no disponible | Hugging Face (repo del autor) |
| Qwen3 8B (familia de origen) | ~8 B | no disponible en esta ficha | Apache 2.0 (habitual en Qwen3) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con muy poca tracción (27 descargas, 0 likes); no hay evidencia de validación externa.
- El dataset de preferencias es privado, lo que impide auditar la composición y posibles sesgos de los pares plan/cuerpo.
- La pérdida se restringe a los primeros 256 tokens del cuerpo; la alineación más allá de ese span no está garantizada.
- No se documentan idiomas soportados ni evaluación multilingüe.
- Riesgo de alucinación y de deriva respecto al plan en contextos fuera de la distribución de entrenamiento (planes no vistos).
- El nombre "bcall" sugiere tool calling, pero no se especifica el esquema ni la fiabilidad en producción.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de documentación desaconseja su despliegue en producción sin evaluación propia.
- El checkpoint corresponde al paso 100 de una fase DPO; puede no ser el punto óptimo de convergencia.
- El autor publica un MANIFEST.md5 para verificar integridad; conviene comprobarlo antes de usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-bcall-v1-s100
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft
- Código de entrenamiento: mopdRL (commit 8d0c8da5), script train_plan_format_grpo.sh
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
