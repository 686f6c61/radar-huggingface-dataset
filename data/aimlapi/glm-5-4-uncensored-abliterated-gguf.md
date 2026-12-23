# aimlapi/GLM-5.4-Uncensored-Abliterated-GGUF

## Resumen

GLM-5.4-Uncensored-Abliterated-GGUF es un repositorio de cuantizaciones GGUF del modelo GLM-5.4 de Z.ai, publicadas por el usuario aimlapi con el objetivo de reducir los rechazos (refusals) mediante una tecnica de abliteracion aplicada a los pesos. El modelo base, zai-org/GLM-5.4, es un transformer de tipo mixture-of-experts (MoE) orientado a generacion de texto en ingles y chino, segun las etiquetas del propio repositorio.

Es relevante ahora porque el repositorio se presenta como una alternativa para ejecucion local de un modelo de gran tamano sin las restricciones de rechazo del modelo original, pero en el momento de la consulta **los archivos aun estan en preparacion y no hay nada descargable**. La unica build anunciada es IQ1_M con un tamano estimado de 175-190 GB. El autor ofrece ademas acceso al modelo a traves de una API compatible con OpenAI en aimlapi.com.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun etiquetas del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (en preparacion) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | "other", con nombre glm-5.4 y enlace a LICENSE; el modelo original es de Z.ai |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio deriva del modelo zai-org/GLM-5.4, etiquetado como MoE en los tags. La model card no proporciona detalles sobre el numero de parametros totales o activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la metodologia exacta de abliteracion empleada para reducir los rechazos en los pesos.

La unica informacion tecnica adicional es que se trata de una cuantizacion del modelo base (base_model_relation: quantized) y que los archivos GGUF estan en preparacion, con pruebas de rechazo (refusal tests) previstas para cuando se publiquen los pesos. El modelo original Z.ai enlaza recetas de despliegue para vLLM y SGLang.

## Capacidades

- Generacion de texto en ingles y chino.
- Reduccion de rechazos (refusals) mediante abliteracion de pesos, segun la descripcion del autor.
- Capacidades de razonamiento, codigo o matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio): no documentadas; la model card indica "Text only".
- Modo thinking: no documentado.

## Casos de uso

- Generacion de texto en local sin censura: el modelo esta pensado para ejecutarse en hardware propio con pesos GGUF y evitar los rechazos del modelo original en consultas sensibles o de seguridad ofensiva.
- Investigacion sobre seguridad y alineacion: permite estudiar el comportamiento de modelos abliterados frente a los originales, comparando tasas de rechazo y calidad de respuesta.
- Evaluacion de cuantizaciones extremas: la build IQ1_M (175-190 GB) sirve para analizar el impacto de cuantizaciones de muy baja precision en un modelo MoE de gran tamano.
- Despliegue via API compatible con OpenAI: el autor ofrece el endpoint `aimlapi/glm-5.4-uncensored` en aimlapi.com para integraciones sin GPU local.
- Procesamiento de texto bilingue ingles-chino: util para pipelines que requieran generacion en ambos idiomas.
- Experimentacion con recetas de servido: el modelo base enlaza recetas de vLLM y SGLang que pueden aplicarse al modelo cuantizado cuando este disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las pruebas de rechazo se anadiran junto con los archivos, que aun no estan publicados.

## Requisitos de hardware

- VRAM estimada: la unica build anunciada (IQ1_M) ocupa 175-190 GB, lo que exige un sistema con al menos esa cantidad de memoria (VRAM o RAM mas swap/offload).
- GPU recomendadas: no disponible; por el tamano, se requiere hardware de clase servidor (multi-GPU A100/H100 o similar) o configuracion con offload a CPU.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) con la build IQ1_M anunciada.
- Opciones de despliegue: llama.cpp u otros runners GGUF; el modelo base enlaza recetas para vLLM y SGLang.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-Uncensored-Abliterated-GGUF | no disponible (MoE) | no disponible | glm-5.4 (other) | En preparacion, sin archivos |
| zai-org/GLM-5.4 (base) | no disponible (MoE) | no disponible | glm-5.4 (other) | Disponible en Hugging Face |
| Otras builds abliteradas de modelos MoE | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Los archivos GGUF aun estan en preparacion: no hay nada descargable en el momento de la consulta.
- La abliteracion reduce los rechazos, lo que implica un mayor riesgo de generar contenido danino, sesgado o inapropiado; no se han publicado pruebas de rechazo.
- La cuantizacion IQ1_M es de muy baja precision y previsiblemente degrada la calidad respecto al modelo original.
- Solo se documentan ingles y chino como idiomas soportados.
- La licencia es "other" con nombre glm-5.4; es necesario revisar el archivo LICENSE de Z.ai antes de cualquier uso comercial.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/GLM-5.4-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- API sin GPU (AI/ML API): https://aimlapi.com/uncensored-ai
- Receta vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- Cookbook SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Discord del autor: https://discord.gg/pnv9K7D3Dg
