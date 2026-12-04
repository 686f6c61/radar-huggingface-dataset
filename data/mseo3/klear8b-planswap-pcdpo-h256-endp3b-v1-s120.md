# mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-s120

## Resumen

klear8b-planswap-pcdpo-h256-endp3b-v1-s120 es un ajuste fino por preferencias del modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, desarrollado por el usuario mseo3. Se trata de un experimento de alineacion mediante DPO (Direct Preference Optimization) con una variante propia que el autor denomina "plan-contrast DPO" (pcdpo): en lugar de comparar respuestas completas, se comparan cuerpos de respuesta identicos bajo dos planes distintos, uno elegido y otro de contraste. El modelo tiene 8.190.735.360 parametros (8,19 mil millones), se distribuye en formato safetensors con precision bf16 y se publica bajo licencia Apache 2.0.

El interes tecnico del modelo reside en su metodologia de entrenamiento mas que en sus capacidades finales: el autor aisla el efecto del "plan" (la estructura de razonamiento previa a la respuesta) sobre la calidad del cuerpo generado, manteniendo constante el texto de la respuesta. Esto permite entrenar al modelo para que seleccione mejores planes de razonamiento sin modificar directamente el contenido de la respuesta. El checkpoint publicado corresponde al paso 120 de un entrenamiento de 169 pasos (una epoca), con un span de perdida limitado a los primeros 256 tokens del cuerpo tras la cabecera del plan.

Se trata de un modelo de investigacion con muy poca traccion (20 descargas, 0 likes) y documentacion minima: la model card solo describe el proceso de entrenamiento, sin especificar idiomas, benchmarks ni casos de uso. La informacion disponible no permite confirmar capacidades mas alla de las heredadas del modelo base, que no esta documentado publicamente en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, segun tags) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionado desde FSDP mediante verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, un checkpoint de 8,19 B de parametros etiquetado como qwen3 en Hugging Face, lo que sugiere una arquitectura transformer decoder-only de la familia Qwen3. Sobre esa base se aplica un ajuste DPO con una variante denominada plan-contrast DPO (pcdpo). La innovacion metodologica es el emparejamiento: para cada par de preferencia se usa el mismo cuerpo de respuesta y verificado por un juez (chosen) bajo el plan que lo precede, frente a ese mismo cuerpo bajo un plan de contraste (rejected). Asi, la senal de preferencia se concentra en la calidad del plan de razonamiento y no en el contenido de la respuesta.

Los detalles de entrenamiento son concretos: 5.427 pares extraidos de un dataset privado (mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1), beta 2.0, learning rate constante de 1e-6, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 epoca equivalente a 169 pasos. El span de perdida cubre los primeros 256 tokens del cuerpo tras la cabecera del plan. El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 en el run pcdpo_h256_endp3b. Los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto, y el repositorio incluye un MANIFEST.md5 con la suma de verificacion de cada fichero.

## Capacidades

- Generacion de texto y razonamiento por planes: el entrenamiento esta disenado explicitamente para mejorar la seleccion de planes de razonamiento antes de generar la respuesta.
- Razonamiento multi-paso: la estructura de "plan head" mas cuerpo sugiere un formato de planificacion explicita, aunque la model card no detalla el formato exacto de las etiquetas.
- Codigo y matematicas: no confirmado en la informacion disponible; depende de las capacidades heredadas del modelo base, no documentadas aqui.
- Tool calling / function calling: no disponible.
- Soporte de agentes: el pipeline de entrenamiento usa "fixed_response_agent replay", lo que indica un entorno de agente durante el entrenamiento, pero no se documenta soporte de agentes en inferencia.
- Capacidades multilingues: no disponible.
- Modo thinking o vision: no disponible.

## Casos de uso

- Investigacion sobre alineacion de razonamiento: el modelo sirve como referencia reproducible para estudiar como el DPO sobre planes afecta a la calidad del razonamiento sin alterar el cuerpo de la respuesta; util para grupos que investigan metodos de preferencia alternativos al DPO estandar.
- Experimentos de planificacion explicita: se puede usar para generar planes de razonamiento y evaluar si el plan seleccionado conduce a respuestas mas correctas, comparando con el checkpoint base s800.
- Reproduccion de experimentos: al incluir MANIFEST.md5 y codigo publico (mopdRL), permite replicar el entrenamiento y comparar el efecto del paso 120 frente a otros checkpoints de la misma serie.
- Evaluacion de robustez de DPO: util como caso de estudio de DPO con KL desactivado y learning rate bajo, para analizar deriva respecto al modelo de referencia.
- Generacion de texto general: al ser un modelo de 8,19 B en bf16, puede ejecutar tareas de generacion de texto heredadas del base, aunque sin garantias documentadas de calidad.
- Base para nuevos ajustes: punto de partida para fine-tuning posterior en tareas especificas, dado que la licencia Apache 2.0 permite uso comercial y modificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 20-24 GB para contextos moderados.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40 GB, H100, H200 para entrenamiento (el autor uso 4x H200); para inferencia, una RTX 4090 de 24 GB podria alojar los pesos en bf16 con contexto limitado, o en cuantizacion 8 bits con mas margen.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16 con contexto corto, o en GPUs de 16 GB solo tras cuantizacion a 8 bits o inferior.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversion a GGUF) son viables por la arquitectura tipo Qwen3; no se documenta compatibilidad verificada con Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-endp3b-v1-s120 | 8,19 B | no disponible | Apache 2.0 | DPO sobre planes, checkpoint de investigacion |
| Qwen3-8B (familia de referencia) | ~8 B | no disponible en esta ficha | Apache 2.0 (segun familia) | Base arquitectonica probable; sin datos de rendimiento aqui |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | 8,19 B | no disponible | Apache 2.0 | Modelo base y referencia del DPO |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion con documentacion minima: no se declaran idiomas, contexto, benchmarks ni casos de uso validados.
- Riesgo de alucinacion: no evaluado; al ser un ajuste DPO con KL desactivado, la deriva respecto al modelo de referencia no esta cuantificada.
- Sesgos: no documentados; dependen del dataset privado de 5.427 pares y del juez que los verifico.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El checkpoint corresponde al paso 120 de 169; no es el modelo final de la serie y puede estar en un estado intermedio de convergencia.
- El dataset de entrenamiento es privado, lo que limita la auditabilidad de la senal de preferencia.
- No hay versiones cuantizadas publicadas ni pipelines de inferencia documentados; el despliegue requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-s120
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de entrenamiento (privado): mseo3/klear8b-planfmt-revmask-sft
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
