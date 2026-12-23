# anyMODE/MOSS-Image-AmaFloat

## Resumen

MOSS-Image-AmaFloat es un repositorio de checkpoints de difusion para generacion de imagenes a partir de texto (text-to-image) que empaqueta los modelos MOSS-Image-Base y MOSS-Image-SFT de OpenMOSS-Team en el formato comprimido sin perdidas AmaFloat. El autor del repositorio es anyMODE, y el trabajo se limita a la compresion de pesos y su empaquetado para los nodos de ComfyUI, sin reentrenamiento ni modificacion numerica de los tensores.

La relevancia practica es directa: cada checkpoint BF16 original ocupa 10,16 GB y la version AmaFloat ocupa 7,00 GB, una reduccion del 31,18% en disco y en transferencia de red, manteniendo identicos los patrones de bits. AmaFloat codifica los pesos con compresion Huffman y los decodifica en tiempo de ejecucion, de modo que la salida generada es identica a la del checkpoint BF16 de referencia en los flujos probados.

El repositorio esta publicado bajo licencia Apache 2.0, la misma de los modelos originales, y su uso requiere el paquete y los nodos de AmaFloat para ComfyUI, ya que ni el cargador estandar de difusion ni Diffusers pueden leer directamente la representacion comprimida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para text-to-image (checkpoints derivados de MOSS-Image; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion sin perdidas AmaFloat sobre pesos BF16 (no es cuantizacion con perdida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf.safetensors` (representacion safetensors propia de AmaFloat con compresion Huffman) |
| Tamano en disco | 7,00 GB por checkpoint (original BF16: 10,16 GB) |
| Modelos incluidos | `moss_image_base_bf16.amaf.safetensors` y `moss_image_sft_bf16.amaf.safetensors` |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base y OpenMOSS-Team/MOSS-Image-SFT |
| Libreria | amafloat |
| Tamano del repo | 14,0 GB |

## Arquitectura y entrenamiento

Los checkpoints subyacentes son modelos de difusion de MOSS-Image, en sus variantes Base y SFT, desarrolladas por OpenMOSS-Team. La informacion disponible no detalla la arquitectura interna (tipo de bloque, mecanismo de atencion, parametros de la red) ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si se aplicaron tecnicas de ajuste por preferencias. Para esos datos hay que remitirse a las model cards originales de MOSS-Image-Base y MOSS-Image-SFT.

La innovacion tecnica de este repositorio es exclusivamente de empaquetado: AmaFloat aplica compresion Huffman a los pesos BF16 y los decodifica en tiempo de ejecucion, preservando el patron de bits original. En el checkpoint Base se verificaron los 379 tensores originales; en el SFT se verificaron 378 tensores retenidos con coincidencia bit a bit, ya que el cargador nativo de ComfyUI omitia el tensor `rope.bands` no utilizado. La generacion de imagenes con SFT, con y sin LoRA, se probo en una RTX 5070 Ti y produjo salida identica a nivel de pixel respecto a la referencia BF16 en los flujos evaluados.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image) usando los checkpoints MOSS-Image Base y SFT.
- Integracion con flujos de ComfyUI mediante el nodo AmaFloat Load Compressed Model (`AmaFloatLoader`).
- Compatibilidad con LoRA: el fork de AmaFloat incluido en el proyecto anade soporte de LoRA y streaming automatico desde el host.
- Carga con presupuesto de memoria configurable (`budget_mb`) y streaming desde memoria del host (`host_streaming = auto`).
- Decodificacion sin perdidas: los pesos se reconstruyen con el mismo patron de bits que el BF16 original.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso, propias de modelos de lenguaje, en la informacion disponible.

## Casos de uso

- Flujos de generacion de imagenes en ComfyUI con memoria limitada: el checkpoint AmaFloat reduce el peso en disco y en transferencia un 31,18% respecto al BF16, lo que facilita cargar el modelo en equipos con VRAM ajustada usando `budget_mb` y streaming desde el host.
- Despliegue en entornos con almacenamiento o ancho de banda restringidos: descargar 7,00 GB en lugar de 10,16 GB por checkpoint reduce el tiempo de aprovisionamiento en nodos remotos o contenedores efimeros.
- Reproduccion exacta de resultados: al ser una compresion sin perdidas, los flujos que ya funcionan con el BF16 de referencia producen imagenes identicas a nivel de pixel, lo que permite sustituir el checkpoint sin recalibrar prompts ni seeds.
- Ajuste fino con LoRA sobre MOSS-Image-SFT: el nodo AmaFloat admite el cargador estandar de LoRA de ComfyUI despues de la carga comprimida, de modo que se pueden aplicar adaptadores sobre el checkpoint SFT sin duplicar el peso en disco.
- Archivado y versionado de checkpoints: mantener en un repositorio las variantes Base y SFT comprimidas ocupa 14,0 GB frente a los 20,32 GB de los BF16 originales, con verificacion bit a bit documentada.
- Pruebas de evaluacion comparativa de calidad de imagen: usar el checkpoint SFT comprimido como referencia reproducible en bancos de pruebas, dado que la salida coincide con la del BF16 en los flujos probados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la reduccion de tamano: 10,16 GB a 7,00 GB por checkpoint (31,18%) y la verificacion bit a bit de 379 tensores en Base y 378 en SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint comprimido ocupa 7,00 GB en disco; el requisito de VRAM depende del presupuesto configurado en `budget_mb` y del streaming desde el host.
- GPU recomendadas: no se especifican modelos concretos; la unica GPU mencionada es una RTX 5070 Ti, usada para probar la generacion con SFT, con y sin LoRA.
- Cabe en GPU de consumo: si, segun la prueba documentada en una RTX 5070 Ti; no hay datos para otras GPU de consumo.
- Opciones de despliegue: ComfyUI con el paquete y los nodos de AmaFloat (`AmaFloatLoader`). Ni el cargador estandar de difusion de ComfyUI ni Diffusers pueden leer directamente la representacion comprimida.
- Latencia y throughput: no disponibles. El coste de decodificacion Huffman en tiempo de ejecucion no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|
| MOSS-Image-Base / SFT (BF16 original) | safetensors BF16 | 10,16 GB por checkpoint | Apache 2.0 | Referencia sin comprimir; compatible con cargadores estandar y Diffusers |
| MOSS-Image-AmaFloat (este repositorio) | `.amaf.safetensors` | 7,00 GB por checkpoint | Apache 2.0 | Compresion sin perdidas; requiere nodos AmaFloat en ComfyUI |
| Otros modelos text-to-image de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo contiene pesos del modelo de difusion: hay que usar el text encoder y el VAE habituales de MOSS en el flujo de ComfyUI.
- Incompatibilidad de carga: el cargador estandar de difusion de ComfyUI y Diffusers no pueden leer la representacion comprimida de AmaFloat; es obligatorio instalar el paquete y los nodos de AmaFloat.
- Dependencia de un fork concreto: el soporte de LoRA y el streaming desde el host se documentan en el fork de GavChap/AmaFloat, no necesariamente en el repositorio original de AmaFloat.
- El checkpoint SFT omite el tensor `rope.bands` que el cargador nativo de ComfyUI no utilizaba; hay que tenerlo en cuenta si se intenta cargar fuera de ese flujo.
- Sesgos, riesgo de alucinacion visual y limitaciones de idioma: no disponibles en la informacion proporcionada; deben consultarse en las model cards de MOSS-Image-Base y MOSS-Image-SFT.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar las condiciones de la licencia original de los modelos base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anyMODE/MOSS-Image-AmaFloat
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Proyecto AmaFloat: https://github.com/AmaLS367/AmaFloat
- Nodos de ComfyUI para AmaFloat (fork con soporte de LoRA y streaming): https://github.com/GavChap/AmaFloat/tree/master/comfyui
