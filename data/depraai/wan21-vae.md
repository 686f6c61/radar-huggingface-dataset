# DepraAI/wan21-vae

## Resumen

DepraAI/wan21-vae es un repositorio espejo (mirror) del VAE (autoencoder variacional) de Wan 2.1, el modelo de generacion de video de Alibaba. El autor, DepraAI, publica una copia byte a byte del archivo `wan_2.1_vae.safetensors` sin modificar, con el objetivo de que la aplicacion BekAI pueda descargarlo desde un repositorio propio. El archivo pesa 253.815.318 bytes (aproximadamente 0,3 GB) y su SHA256 coincide con el original alojado en `Comfy-Org/Wan_2.1_ComfyUI_repackaged`.

No se trata de un modelo de lenguaje, sino de un componente de compresion latente para video: el VAE que codifica y decodifica frames entre el espacio de pixeles y el espacio latente utilizado por el modelo de difusion Wan 2.1. Su relevancia es practica: cualquier pipeline que ejecute Wan 2.1 (por ejemplo, en ComfyUI) necesita exactamente este archivo para funcionar, y este repositorio ofrece una copia verificable con licencia Apache 2.0.

La model card esta redactada en turco y no aporta informacion sobre arquitectura interna, datos de entrenamiento ni capacidades del VAE. Toda la informacion tecnica disponible se limita al archivo, su hash y su origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para video; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`wan_2.1_vae.safetensors`, 253.815.318 bytes) |

## Arquitectura y entrenamiento

El repositorio contiene unicamente el archivo de pesos del VAE de Wan 2.1 en formato safetensors. No se proporciona informacion sobre el numero de capas, dimensiones del espacio latente, factor de compresion temporal o espacial, ni sobre el proceso de entrenamiento (datos, tokens de video, funcion de perdida, tecnicas de regularizacion). La model card indica explicitamente que los archivos no han sido modificados y que los valores SHA256 coinciden con el original, por lo que las caracteristicas tecnicas son las del VAE oficial de Wan 2.1 publicado por Alibaba, aunque no se detallan en este repositorio.

El hash SHA256 del archivo es `2fc39d31359a4b0a64f55876d8ff7fa8d780956ae2cb13463b0223e15148976b`, y el origen declarado es el repositorio `Comfy-Org/Wan_2.1_ComfyUI_repackaged` en el commit `d6258323e1`.

## Capacidades

- Codificacion y decodificacion de video entre espacio de pixeles y espacio latente, como componente del pipeline de generacion de video Wan 2.1.
- Integracion con ComfyUI y flujos de trabajo basados en difusion para video.
- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni razonamiento.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues ni modo de razonamiento.
- No dispone de capacidades de vision, audio o thinking mode.

## Casos de uso

- Generacion de video con Wan 2.1 en ComfyUI: el VAE es necesario para decodificar los latentes producidos por el modelo de difusion y obtener los frames finales en pixeles. Se usa como nodo VAE Decode en el grafo.
- Reconstruccion de video desde latentes: en pipelines de investigacion sobre difusion en video, permite comprobar la calidad de reconstruccion del autoencoder antes de entrenar o ajustar el modelo de difusion.
- Evaluacion de calidad de compresion latente: investigadores que comparan VAE de distintos modelos de video pueden usar este archivo como referencia reproducible gracias al hash SHA256 publicado.
- Despliegue en aplicaciones como BekAI: el proposito declarado del repositorio es servir como fuente de descarga para la aplicacion BekAI, que necesita el archivo sin modificaciones.
- Reproducibilidad de pipelines: al ser una copia byte a byte con hash verificado, permite auditar que el VAE usado en produccion coincide con el original.
- Entrenamiento o fine-tuning de modelos de video condicionados: el VAE se emplea para precomputar latentes del dataset de video antes de entrenar modelos de difusion sobre esos latentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el archivo pesa aproximadamente 0,3 GB en disco, pero el consumo en VRAM depende de la resolucion y duracion del video procesado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del archivo sugiere que cabe en cualquier GPU con al menos 1 GB de VRAM libre, pero no se confirma en la documentacion.
- Opciones de despliegue: ComfyUI (origen declarado del archivo), y cualquier runtime que cargue safetensors compatible con el VAE de Wan 2.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VAE de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este VAE ni de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepraAI/wan21-vae | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (mirror) |
| VAE original de Wan 2.1 (Comfy-Org repackaged) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de VAE para video | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es un espejo sin documentacion tecnica propia; no incluye model card con detalles de arquitectura, entrenamiento o uso.
- La model card esta en turco y se limita a describir el proposito del espejo y los hashes.
- No se proporcionan idiomas soportados ni pipeline en los metadatos de Hugging Face.
- Al ser una copia de un componente de un modelo mayor, su uso esta ligado a la compatibilidad con el pipeline de Wan 2.1; no es util de forma aislada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda consultar la licencia original del proyecto Wan 2.1 para condiciones adicionales del modelo completo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto, ya que no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/wan21-vae
- Origen del archivo (Comfy-Org/Wan_2.1_ComfyUI_repackaged): https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/blob/d6258323e18f14c60d37899da97ca555f3118259/split_files/vae/wan_2.1_vae.safetensors
