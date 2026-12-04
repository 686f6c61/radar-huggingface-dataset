# mseo3/klear8b-planswap-pcdpo-h256-bcall-v1-s25

## Resumen

klear8b-planswap-pcdpo-h256-bcall-v1-s25 es un ajuste fino de un modelo de la familia Qwen3 con 8.190.735.360 parametros (aproximadamente 8,2 mil millones), publicado por el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. El modelo parte de un checkpoint intermedio del propio autor (klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800) y se entrena con una variante de DPO denominada "plan-contrast DPO" (pcdpo), cuyo objetivo es que el modelo genere el mismo cuerpo de respuesta independientemente del plan que se le indique, es decir, que el plan funcione como una cabecera de formato y no condicione el contenido de la respuesta.

El entrenamiento se realizo sobre 5.427 pares construidos a partir de un juez automatico: para un mismo cuerpo de respuesta verificado por el juez, se toma como elegida la version generada bajo el plan correcto y como rechazada la generada bajo un plan de contraste. La perdida se calcula unicamente sobre los primeros 256 tokens del cuerpo tras la cabecera del plan, con beta 2.0, learning rate constante de 1e-6, normalizacion por media y sin termino KL. Se trata de un experimento de investigacion muy especifico, con solo 25 descargas y sin model card extendida, orientado a estudiar la separacion entre planificacion y generacion en modelos de 8B.

Por su naturaleza, no es un modelo de proposito general listo para produccion: es un artefacto de investigacion sobre formatos de plan y alineamiento contrastivo, con capacidades heredadas de Qwen3 pero sin evaluacion publica de rendimiento. Su relevancia actual es metodologica, como ejemplo de entrenamiento DPO aplicado a la estructura de la respuesta y no solo a su contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags) |
| Parametros totales | 8.190.735.360 (aproximadamente 8,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bf16 es cuantizable a GGUF/AWQ por herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3 (decoder-only transformer), heredada del checkpoint base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez parece ser el resultado de una cadena de ajustes SFT y RL del autor. El entrenamiento de este checkpoint concreto es un DPO con perdida contrastiva de plan: se parte de 5.427 pares generados a partir del dataset privado mseo3/klear8b-planfmt-revmask-sft (plan_swap_points_v1/pcdpo_v1), donde el par elegido y el rechazado comparten el mismo cuerpo de respuesta verificado por un juez y difieren solo en el plan de cabecera. La perdida se restringe a los primeros 256 tokens del cuerpo posterior a la cabecera del plan (h256), con beta 2.0, learning rate constante de 1e-6, normalizacion por media (plan_dpo_norm=mean), tokens de respuesta como unidad (plan_dpo_tokens=response), KL desactivado y 32 pares por paso durante 1 epoch (169 pasos).

El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200, y los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto. El repositorio incluye un MANIFEST.md5 con el md5 de cada fichero, subido en ultimo lugar, lo que permite verificar la integridad de la descarga. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo Qwen3 base, aunque no se documentan evaluaciones especificas.
- Generacion condicionada por plan: el objetivo del entrenamiento es que el cuerpo de la respuesta sea invariante al plan indicado en la cabecera, manteniendo el formato de plan.
- Soporte de tool calling / function calling: el nombre del checkpoint incluye "bcall", lo que sugiere entrenamiento con llamadas a herramientas, aunque no se detalla en la model card.
- Razonamiento multi-paso y agentes: el script de entrenamiento (train_plan_format_grpo.sh, replay de agente) apunta a escenarios de agente, sin documentacion adicional.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible; la model card no menciona etiquetas think ni modos de razonamiento extendido.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre separacion plan-contenido: utilizar el checkpoint para reproducir el experimento de plan-contrast DPO y medir si el cuerpo de la respuesta se mantiene estable al cambiar la cabecera de plan; es el uso principal para el que fue disenado.
- Evaluacion de metodos DPO alternativos: comparar la perdida restringida a los primeros 256 tokens del cuerpo frente a DPO estandar sobre pares completos, usando este checkpoint como referencia experimental.
- Generacion de respuestas con formato de plan fijo: en pipelines internos donde se requiere que la salida siga una cabecera de plan predefinida y el contenido no dependa de ella, con validacion previa por parte del equipo.
- Punto de partida para nuevos ajustes: al estar en bf16 y safetensors con licencia Apache 2.0, puede servir como inicializacion para SFT o RL posteriores en el mismo linaje klear8b.
- Pruebas de robustez de formato: analizar como varian las salidas al alterar el plan de cabecera, util para estudiar sesgos de formato en modelos de 8B.
- Reproducibilidad de entrenamiento: verificar la integridad de pesos mediante MANIFEST.md5 y reproducir el pipeline mopdRL con el script indicado en 4 GPU H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, alrededor de 4,5-5 GB, mas overhead.
- GPU recomendadas: H200 (usadas en el entrenamiento), A100 80 GB o H100 para servicio en bf16 con contexto largo; RTX 4090 (24 GB) para inferencia en bf16 ajustada o cuantizada.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF; el formato nativo es safetensors bf16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-bcall-v1-s25 | 8,2B | no disponible | Apache 2.0 | Hugging Face (25 descargas) | Ajuste DPO experimental sobre linaje klear8b |
| Qwen3 8B (base de la familia) | aproximadamente 8B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo generalista del que deriva la arquitectura |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | Hugging Face | Alternativa generalista de tamano similar, con benchmarks publicos |
| Mistral 7B | 7,3B | 32K | Apache 2.0 | Hugging Face | Alternativa generalista de tamano similar, con benchmarks publicos |

No se dispone de datos de rendimiento del checkpoint para una comparacion cuantitativa; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion: sin model card extendida, sin evaluaciones publicas y con solo 25 descargas; no debe usarse en produccion sin validacion propia.
- Sesgos conocidos: no documentados; al heredar de Qwen3 y de ajustes del autor, pueden persistir sesgos del modelo base y del dataset privado de planes.
- Riesgo de alucinacion: no evaluado; el entrenamiento DPO sobre formato de plan no aborda la veracidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento es privado y no se detalla su procedencia, lo que conviene revisar antes de un despliegue comercial.
- Dependencia del formato de plan: el comportamiento esta fuertemente condicionado por la cabecera de plan; fuera de ese formato el rendimiento puede degradarse de forma no documentada.
- Integridad de pesos: se recomienda verificar MANIFEST.md5 tras la descarga, ya que el autor lo incluye explicitamente para ese fin.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-bcall-v1-s25
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (repositorio no enlazado en la model card)
- Paper, blog o demo: no disponibles
