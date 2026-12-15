# mobilint/maxvit_rmlp_base_rw_224_sw_in12k_ft_in1k

## Resumen

`mobilint/maxvit_rmlp_base_rw_224_sw_in12k_ft_in1k` es un clasificador de imagenes basado en la arquitectura MaxViT (MaxViT-RMLP-Base, variante con Relative Moving Window y configuracion "rw") exportado en formato MXQv7 por la compania Mobilint para su plataforma de aceleracion Aries-RB. El modelo original procede del repositorio `timm` (pytorch-image-models) de Hugging Face, donde la variante `maxvit_rmlp_base_rw_224.sw_in12k_ft_in1k` fue entrenada en ImageNet-12k y afinada en ImageNet-1k a resolucion 224x224.

El modelo resuelve el problema clasico de clasificacion de imagenes en 1.000 clases, pero su interes practico radica en que ha sido recompilado y verificado para ejecutarse sobre el hardware de inferencia de Mobilint (Aries-RB), con modos de ejecucion `single`, `multi`, `global4` y `global8`. Segun la release check 1.5.1 publicada por el autor, alcanza un 86,698 % de top-1 accuracy sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,78 % respecto al modelo de referencia.

La ficha corresponde a un artefacto de despliegue (pesos compilados en MXQv7, 183.863.791 bytes) mas que a un modelo de proposito general: no es un modelo de lenguaje y no tiene capacidades de generacion de texto, razonamiento ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (MaxViT-RMLP-Base, Relative Moving Window Transformer) |
| Parametros totales | no disponible (la model card no declara el recuento; la variante Base de MaxViT en timm se situa en el orden de ~119 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 224x224) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye como MXQv7 compilado para Aries-RB |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (checkpoint); codigo timm Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), 183.863.791 bytes; SHA-256 `eb188da0cdb3a7a611cee86399b47dcfb7f93e0bea506dcdc3799d76bdd0d60b` |

## Arquitectura y entrenamiento

MaxViT combina atencion global y convoluciones locales en bloques jerarquicos con ventanas multi-eje (block attention y grid attention), lo que le permite capturar dependencias de largo alcance manteniendo coste computacional lineal respecto a la resolucion. La variante "rmlp" incorpora Relative Position MLP en los bloques de atencion, y el sufijo "rw" indica la configuracion de ventanas relativas. La entrada es de 224x224 píxeles y la salida es una distribucion sobre las 1.000 clases de ImageNet-1k.

Segun la model card, el entrenamiento se realizo en dos fases: preentrenamiento en ImageNet-12k (el sufijo `in12k`) y afinado posterior en ImageNet-1k (sufijo `ft_in1k`). No se detallan el numero de tokens, la composicion exacta del dataset, ni si hubo tecnicas de regularizacion especificas como RandAugment, Mixup o CutMix. El modelo no es de lenguaje, por lo que no hay RLHF, DPO ni decodificacion especulativa. La innovacion relevante desde el punto de vista del despliegue es la compilacion a MXQv7 para Aries-RB con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y la verificacion de retencion de precision (99,78 % de top-1 respecto al modelo de referencia).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales de alto nivel (utilizable como backbone congelado o afinable).
- Inferencia compilada para el acelerador Aries-RB de Mobilint en cuatro modos de ejecucion.
- No soporta generacion de texto, codigo, matematicas, vision-lenguaje, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificacion automatica de imagenes en pipelines de vision por computador: el modelo devuelve una etiqueta ImageNet-1k y su probabilidad, util como primer filtro en sistemas de moderacion de contenido o etiquetado masivo.
- Backbone para transfer learning en tareas downstream: al estar en formato timm/MaxViT, puede servir como extractor de caracteristicas congelado y afinarse con una cabeza ligera para clasificacion de dominio especifico (defectos industriales, especies, productos).
- Despliegue en hardware Aries-RB: la compilacion MXQv7 con modos `single`, `multi`, `global4` y `global8` permite integrar el modelo en dispositivos de borde con aceleracion dedicada de Mobilint, sin depender de GPU convencional.
- Evaluacion comparativa de cuantizacion y compilacion: la release check 1.5.1 con top-1 de 86,698 % y retencion del 99,78 % permite medir el impacto de la compilacion frente al checkpoint original de timm.
- Sistemas de recuperacion y triaje visual: combinado con un indice vectorial, las representaciones del modelo pueden usarse para busqueda por similitud de imagenes en catalogos.
- Prototipado rapido en investigacion: al estar bajo Apache-2.0 y proceder de timm, es facil de reproducir y comparar con otras variantes de MaxViT y con ViT, ConvNeXt o Swin en experimentos controlados.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la release check 1.5.1 del autor:

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k (validacion) | Top-1 accuracy | 0,86698 | 50.000 muestras (`imagenet/val/all-50000`) |
| Retencion frente al modelo de referencia | Top-1 accuracy retention | 99,7767 % | — |

No se han publicado resultados de benchmarks adicionales (por ejemplo, ImageNet-ReaL, ImageNet-V2, robustness frente a corrupciones) en la informacion disponible. Tampoco se proporcionan comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa 183.863.791 bytes (~175 MiB), lo que sugiere un modelo compacto, pero no se especifica el pico de memoria durante la ejecucion.
- GPU recomendadas: no disponible. El modelo esta compilado para el acelerador Aries-RB de Mobilint; no se documenta su ejecucion sobre GPU NVIDIA o AMD.
- Cabe en GPU consumer: no disponible; al no distribuirse pesos en safetensors/GGUF para GPU convencional, no se puede confirmar compatibilidad con RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (libreria `mobilint`) con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/maxvit_rmlp_base_rw_224_sw_in12k_ft_in1k` | no disponible (~119 M en la variante Base de timm, no confirmado) | 224x224 | Top-1 86,698 % en ImageNet-1k (release check 1.5.1) | Apache-2.0 | MXQv7 para Aries-RB |
| `timm/maxvit_rmlp_base_rw_224.sw_in12k_ft_in1k` | no disponible en la informacion | 224x224 | no disponible en la informacion | Apache-2.0 | timm / PyTorch |
| Otras variantes MaxViT de timm (tiny, small, base, large) | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 | timm / PyTorch |
| ViT-Base / ConvNeXt-Base / Swin-Base | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 (mayoria) | timm / PyTorch |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; solo se confirma que el modelo es una recompilacion del checkpoint `timm/maxvit_rmlp_base_rw_224.sw_in12k_ft_in1k` para Aries-RB.

## Limitaciones y advertencias

- Es un clasificador de imagenes de 1.000 clases; no genera texto ni mantiene conversaciones. No debe evaluarse como modelo de lenguaje.
- Sesgos conocidos: no se documentan en la model card. Al entrenarse en ImageNet-12k/1k, hereda los sesgos de esas bases de datos (clases desbalanceadas, sesgos geograficos y culturales en las etiquetas).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; si aplica el riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica contexto textual; la resolucion de entrada esta fijada en 224x224 y no se documenta soporte para otras resoluciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia. La model card indica que la licencia del upstream sigue siendo aplicable y que la publicacion no concede derechos adicionales. No se registraron terminos especificos del dataset de entrenamiento.
- Caveat de produccion: el artefacto esta compilado para Aries-RB; no es portable a GPU generica sin volver al checkpoint original de timm. La verificacion se limita a top-1 en ImageNet-1k con 50.000 muestras; no hay datos de latencia, throughput ni robustez.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion reciente y sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxvit_rmlp_base_rw_224_sw_in12k_ft_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/maxvit_rmlp_base_rw_224.sw_in12k_ft_in1k
- README upstream (commit referenciado): https://huggingface.co/timm/maxvit_rmlp_base_rw_224.sw_in12k_ft_in1k/blob/6db7cc16f182751bbbeeba238e8078b256727711/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_rmlp_base_rw_224_sw_in12k_ft_in1k
