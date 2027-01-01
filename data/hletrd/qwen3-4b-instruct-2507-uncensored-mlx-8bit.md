# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit

## Resumen

hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit es una distribucion cuantizada a 8 bits en formato MLX del modelo Qwen3-4B-Instruct-2507, publicado por el usuario hletrd. Se trata de una variante "uncensored" (etiquetada como abliterated) que elimina o atenua los mecanismos de rechazo del modelo base, manteniendo la arquitectura y el conocimiento del original. El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de la familia Qwen3 desarrollado por Alibaba, orientado a generacion de texto y conversacion.

La relevancia de esta ficha radica en tres aspectos: la cuantizacion 8-bit en MLX permite ejecutar un modelo de 4B en hardware Apple Silicon con un consumo de memoria reducido; la modificacion abliterated cambia el comportamiento ante solicitudes sensibles; y el acceso esta restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de la descarga. El repositorio ocupa 4,3 GB y utiliza safetensors junto con la libreria MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | no disponible (el recuento no verificado no permite inferir el tamano) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 pertenece a la familia Qwen3 de Alibaba, con arquitectura transformer densa. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni la longitud de contexto nativa del modelo base. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Sobre esta version concreta, la model card indica que se trata de una variante abliterated (sin censura), es decir, se han modificado los pesos para suprimir la direccion de rechazo aprendida durante el alineamiento. No se dispone de informacion sobre el metodo exacto de abliteracion, los datos usados para identificar la direccion de rechazo ni el impacto cuantificado en las capacidades del modelo. La cuantizacion a 8 bits en MLX es una conversion post-entrenamiento realizada con la libreria MLX de Apple.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino y coreano.
- Razonamiento y respuesta a instrucciones heredadas del modelo Instruct-2507.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Qwen3, aunque no se detallan en la informacion disponible).
- Comportamiento "uncensored": el modelo tiende a no rechazar solicitudes que el modelo base filtraria, segun la etiqueta abliterated.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo de razonamiento extendido.
- No se dispone de informacion sobre capacidades multimodales (vision, audio).

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar el efecto de la abliteracion comparando respuestas con el modelo base Qwen3-4B-Instruct-2507 en el mismo conjunto de prompts.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido, generando respuestas que un modelo alineado rechazaria y verificando si los filtros externos las detectan.
- Prototipado local en Apple Silicon: la cuantizacion 8-bit en MLX permite ejecutar inferencia en un Mac con memoria unificada, sin necesidad de GPU dedicada, para pruebas de concepto de generacion de texto.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, dialogos o escenarios que requieren tono o tematica que el modelo base rechazaria.
- Analisis de datos sinteticos: generacion de conversaciones o textos de dominio especifico para entrenar o evaluar otros modelos, aprovechando la menor tasa de rechazo.
- Educacion y demostraciones: mostrar en un entorno controlado como funciona la cuantizacion MLX y la modificacion de pesos en modelos open source, con un modelo pequeno y accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,3 GB en disco; la VRAM o memoria unificada necesaria para inferencia sera del orden de esa cifra mas el overhead de ejecucion, aunque no se proporciona un dato oficial.
- Al estar en formato MLX, el despliegue esta orientado a hardware Apple Silicon (chips M1, M2, M3, M4 y variantes Pro, Max y Ultra).
- No se dispone de informacion sobre compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni sobre despliegue en vLLM, llama.cpp, Ollama o TGI, ya que los pesos estan en formato MLX.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | no disponible | no disponible | Apache 2.0 | safetensors (MLX 8-bit) | Variante abliterated, acceso restringido |
| Qwen/Qwen3-4B-Instruct-2507 | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base alineado, acceso abierto |
| Otras cuantizaciones MLX de Qwen3-4B | no disponible | no disponible | Apache 2.0 | safetensors (MLX) | Diferentes niveles de cuantizacion, sin modificacion abliterated |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion abliterated puede degradar la coherencia, la precision factual y la adherencia a instrucciones en comparacion con el modelo base; no se aportan metricas que cuantifiquen este efecto.
- Riesgo elevado de generar contenido sensible, ofensivo o inapropiado, ya que se han suprimido los mecanismos de rechazo; no es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion propio de modelos de 4B, potencialmente agravado por la modificacion de pesos.
- Idiomas soportados limitados a ingles, chino y coreano; no se garantiza un buen rendimiento en castellano.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede limitar la distribucion en flujos automatizados.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de moderacion traslada al desplegador la responsabilidad legal sobre el contenido generado.
- No se dispone de informacion sobre el proceso de abliteracion ni sobre verificaciones de seguridad del autor.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper referenciado en tags: arxiv:2505.09388 (https://arxiv.org/abs/2505.09388)
- Libreria MLX: https://github.com/ml-explore/mlx
