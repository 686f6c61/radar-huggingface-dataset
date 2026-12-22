# LukiLenkiewicz/ring-sae-vangogh

## Resumen

`ring-sae-vangogh` es un sparse autoencoder (SAE) entrenado sobre las activaciones internas del bloque `up_blocks.1.attentions.2` de Stable Diffusion v1.4, publicado por el usuario LukiLenkiewicz como artefacto asociado al artículo *One RING to Unlearn Them All: Concept Erasure from the Consensus of Unlearned Models* (arXiv:2612.00112). No es un modelo generativo en si mismo, sino un componente de interpretabilidad y edicion de conceptos: descompone las activaciones del UNet en 20.480 caracteristicas dispersas que pueden escalarse o anularse para borrar un concepto concreto (en este caso, el estilo Van Gogh) sin reentrenar el modelo de difusion.

El SAE emplea una arquitectura BatchTopK con k = 32 y factor de expansion 16, y se entreno sobre activaciones en bruto del modelo base en los pasos de denoising 25 a 49 de una trayectoria de 50, con un conjunto de 10.400 prompts (200 contenidos en 52 variantes). El metodo RING identifico 337 caracteristicas y las escalo por un factor de -46 en esos pasos, lo que produce el borrado de estilo descrito en la Tabla 4 del articulo.

Su relevancia es doble: por un lado, ejemplifica una tecnica de concept erasure basada en consenso entre modelos desaprendidos, relevante para cumplimiento y filtrado de contenido en pipelines de difusion; por otro, el repositorio ocupa solo 0,2 GB y se carga con la libreria `ring`, lo que lo hace facil de reproducir en una GPU de consumo. El modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (BatchTopK) sobre activaciones de UNet de difusion |
| Parametros totales | no disponible (20.480 caracteristicas, k = 32, expansion 16) |
| Parametros activos | no disponible (no es MoE; k = 32 caracteristicas activas por token) |
| Longitud de contexto | no aplica (SAE sobre activaciones; pasos de denoising 25-49 de 50) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | no disponible (carga via `Sae.load_from_disk` de la libreria `ring`; directorio `up_blocks.1.attentions.2`) |

## Arquitectura y entrenamiento

El artefacto es un sparse autoencoder de tipo BatchTopK con k = 32 y un factor de expansion de 16, entrenado sobre las activaciones en bruto del bloque `up_blocks.1.attentions.2` de Stable Diffusion v1.4. El diccionario resultante tiene 20.480 caracteristicas, que actuan como direcciones interpretables en el espacio de activaciones del UNet. El entrenamiento se realizo sobre activaciones recogidas en los pasos de denoising 25 a 49 (de un total de 50) para 10.400 prompts compuestos por 200 contenidos en 52 variantes cada uno.

El uso previsto dentro del metodo RING es el de un mecanismo de edicion: 337 de las 20.480 caracteristicas se escalan por un factor de -46 durante los pasos 25 a 49, lo que provoca la supresion del estilo Van Gogh en las imagenes generadas. El conjunto exacto de caracteristicas esta en `features/sd14_vangogh/` del repositorio de codigo. No se dispone de informacion sobre funcion de perdida adicional, regularizacion, numero de pasos de entrenamiento ni tamano de batch.

## Capacidades

- Descomposicion dispersa de activaciones del bloque `up_blocks.1.attentions.2` de SD v1.4 en 20.480 caracteristicas interpretables.
- Edicion selectiva de conceptos: escalado de 337 caracteristicas por -46 para borrar el estilo Van Gogh en los pasos 25-49.
- Integracion con la libreria `ring` mediante `Sae.load_from_disk` y descarga con `snapshot_download` de `huggingface_hub`.
- Carga directa en GPU (`device="cuda"`).
- No es un modelo de generacion de texto, no soporta tool calling, no es multimodal en el sentido de entrada/salida de texto y no tiene capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtrado de estilo en pipelines de generacion de imagenes: aplicar el escalado de -46 sobre las 337 caracteristicas identificadas durante los pasos 25-49 de SD v1.4 para evitar la reproduccion del estilo Van Gogh en produccion sin reentrenar el UNet.
- Investigacion en interpretabilidad mecanicista: analizar las 20.480 caracteristicas del diccionario para localizar direcciones asociadas a estilos artisticos concretos y estudiar su superposicion.
- Cumplimiento y moderacion de contenido: usar el SAE como base para construir mecanismos de concept erasure reproducibles, dado que el articulo RING propone un esquema de consenso entre modelos desaprendidos.
- Reproduccion de resultados academicos: replicar la Tabla 4 del articulo arXiv:2612.00112 cargando el SAE con la libreria `ring` y el conjunto de caracteristicas de `features/sd14_vangogh/`.
- Desarrollo de metodos de edicion de modelos de difusion: servir como punto de partida para entrenar SAEs analogos sobre otros bloques (`up_blocks.*.attentions.*`) o sobre otros conceptos.
- Auditoria de modelos base: inspeccionar que caracteristicas se activan en los pasos 25-49 para diagnosticar sesgos o estilos no deseados en SD v1.4.
- Prototipado en GPU de consumo: el repositorio ocupa 0,2 GB y el SAE se carga en memoria de GPU, lo que permite experimentar en equipos con RTX 4090 o similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB en disco y el SAE se carga con `device="cuda"`, por lo que el consumo de VRAM del SAE es reducido, pero la inferencia requiere ademas cargar Stable Diffusion v1.4 completo (aproximadamente 4-5 GB en fp16, dato no confirmado en la informacion proporcionada).
- GPU recomendadas: no disponible; el codigo de ejemplo usa `device="cuda"` sin especificar modelo de GPU.
- GPU de consumo: el tamano del repositorio (0,2 GB) sugiere que el SAE cabe en cualquier GPU consumer, pero no hay datos oficiales de compatibilidad.
- Opciones de despliegue: libreria `ring` (`ring.sae.sae.Sae.load_from_disk`), descarga via `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Contexto / ambito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LukiLenkiewicz/ring-sae-vangogh | SAE BatchTopK sobre SD v1.4 (estilo Van Gogh) | 0,2 GB | 20.480 caracteristicas, k = 32, pasos 25-49 | creativeml-openrail-m | Hugging Face, 0 descargas |
| grrrml/ring-sae | SAE sobre SD v1.4 (concepto de desnudez) | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| SD v1.4 (CompVis/stable-diffusion-v1-4) | Modelo de difusion base | no disponible | UNet + VAE + text encoder | creativeml-openrail-m | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere Stable Diffusion v1.4 y la libreria `ring` para funcionar.
- El borrado de estilo se ha validado solo para el concepto Van Gogh en el bloque `up_blocks.1.attentions.2` y en los pasos 25-49; no hay garantia de que generalice a otros estilos, bloques o pasos.
- El factor de escalado -46 y las 337 caracteristicas son especificos de este SAE; reutilizarlos fuera de ese contexto puede degradar la calidad de las imagenes.
- La licencia CreativeML Open RAIL-M impone restricciones de uso (uso comercial permitido con condiciones de uso responsable y prohibicion de usos daninos descritos en la licencia); es obligatorio revisar sus terminos antes de desplegar.
- No hay informacion sobre sesgos, tasa de alucinacion ni evaluacion cualitativa en la model card.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria ni soporte.
- No se especifican requisitos de version de la libreria `ring`, CUDA ni dependencias, lo que puede complicar la reproducibilidad.
- El articulo asociado (arXiv:2612.00112) no ha sido verificado en esta ficha; los resultados citados provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/LukiLenkiewicz/ring-sae-vangogh
- Articulo: https://arxiv.org/abs/2612.00112
- Codigo: https://github.com/genwro-ai/ring
- SAE de desnudez relacionado: https://huggingface.co/grrrml/ring-sae
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-4
