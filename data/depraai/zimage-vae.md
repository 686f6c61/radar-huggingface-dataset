# DepraAI/zimage-vae

## Resumen

DepraAI/zimage-vae es un repositorio espejo (mirror) del autoencoder variacional (VAE) utilizado por el modelo de generacion de imagenes Z-Image Turbo, distribuido originalmente por Comfy-Org en el repositorio Comfy-Org/z_image_turbo. El unico archivo incluido es `ae.safetensors`, de 335.304.388 bytes (aproximadamente 0,3 GB), que corresponde al VAE tipo FLUX autoencoder empleado para codificar y decodificar imagenes en el espacio latente del pipeline de difusion.

El repositorio no contiene pesos de un modelo de lenguaje ni de un modelo de difusion completo, sino exclusivamente el componente VAE. Su proposito es servir como copia exacta (mismos SHA256 que el original) para que la aplicacion BekAI pueda descargar el archivo. No se trata de un modelo entrenado por DepraAI, sino de una redistribucion con licencia Apache 2.0.

La relevancia de este repositorio es limitada fuera del ecosistema BekAI/Comfy-Org: resulta util unicamente para quien necesite el VAE de Z-Image Turbo desde este espejo concreto. No hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) del pipeline Z-Image Turbo, tipo FLUX ae; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`ae.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del VAE mas alla de identificarlo como el componente `ae.safetensors` del pipeline Z-Image Turbo, equivalente al VAE de tipo FLUX autoencoder. Un VAE en este contexto transforma imagenes RGB a representaciones latentes comprimidas y viceversa, y se usa junto al modelo de difusion para generar imagenes en el espacio latente.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion o cualquier innovacion tecnica del entrenamiento. El repositorio es una copia byte a byte del original: el SHA256 del archivo (`afc8e28272cd15db3919bacdb6918ce9c1ed22e96cb12c4d5ed0fba823529e38`) coincide con el del archivo en Comfy-Org/z_image_turbo.

## Capacidades

- Codificacion de imagenes RGB a latentes y decodificacion de latentes a imagenes, como componente del pipeline de generacion Z-Image Turbo.
- No es un modelo de lenguaje: no genera texto, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No dispone de modo de razonamiento (thinking), vision de alto nivel ni audio; su funcion es exclusivamente el autoencoder de imagenes.

## Casos de uso

- Generacion de imagenes con Z-Image Turbo: el archivo `ae.safetensors` se carga como VAE del pipeline para decodificar los latentes producidos por el modelo de difusion y obtener la imagen final.
- Reconstruccion de imagenes en flujos de img2img: el VAE codifica la imagen de entrada al espacio latente para aplicar ruido controlado y regenerarla.
- Integracion en ComfyUI: el archivo puede colocarse en el directorio de VAE de ComfyUI para usarse en nodos de carga de VAE dentro de grafos de generacion.
- Despliegue en la aplicacion BekAI: el repositorio existe precisamente para que BekAI descargue el VAE desde un espejo con licencia Apache 2.0.
- Verificacion de integridad en pipelines de CI: el SHA256 publicado permite comprobar que el archivo descargado es identico al original antes de usarlo en produccion.
- Archivado y replicacion: util como copia de respaldo del VAE original de Comfy-Org/z_image_turbo en entornos con acceso restringido a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo pesa 0,3 GB, por lo que el VAE cabe holgadamente en cualquier GPU consumer moderna junto al resto del pipeline.
- GPU recomendadas: no disponibles; al ser un componente auxiliar, los requisitos vienen determinados por el modelo de difusion Z-Image Turbo con el que se use.
- Cabe en GPU consumer: si, dado el tamano del archivo (aproximadamente 0,3 GB en disco).
- Opciones de despliegue: carga como VAE en ComfyUI, en pipelines de difusion basados en safetensors (por ejemplo, diffusers) o en la aplicacion BekAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del archivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| DepraAI/zimage-vae | VAE (espejo de Z-Image Turbo) | 0,3 GB | apache-2.0 | Hugging Face (mirror) |
| Comfy-Org/z_image_turbo (ae.safetensors) | VAE original de Z-Image Turbo | 0,3 GB | apache-2.0 | Hugging Face (origen) |
| FLUX.1 VAE (ae.safetensors) | VAE tipo FLUX autoencoder | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para comparar estos componentes mas alla del tamano y la licencia.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones; cualquier problema del VAE original afecta igualmente a esta copia.
- No contiene el modelo de difusion ni el text encoder: no puede generar imagenes por si solo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto porque no es un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda consultar los terminos del proyecto Z-Image Turbo original para el uso conjunto del pipeline.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026-12-18; no hay evidencia de mantenimiento activo.
- Etiquetas `bekai` y `mirror` indican que su proposito es la distribucion para BekAI, no el desarrollo de un modelo nuevo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/zimage-vae
- Origen del archivo (Comfy-Org/z_image_turbo): https://huggingface.co/Comfy-Org/z_image_turbo/blob/6fc90a3b1b653e935a0d175e260736de25b84df5/split_files/vae/ae.safetensors
- Repositorio original: https://huggingface.co/Comfy-Org/z_image_turbo
