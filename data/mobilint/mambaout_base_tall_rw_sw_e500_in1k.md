# mobilint/mambaout_base_tall_rw_sw_e500_in1k

## Resumen

`mambaout_base_tall_rw_sw_e500_in1k` es un modelo de clasificacion de imagenes derivado de la familia MambaOut, originalmente publicada en la libreria `timm` (PyTorch Image Models) de Hugging Face. El checkpoint ha sido convertido y empaquetado por Mobilint en formato MXQv7 (ONNX/MXQ) dentro de su linea de modelos `aries-rb`, orientada a despliegue en hardware de aceleracion propio.

El modelo resuelve la tarea de clasificacion de imagenes de 1.000 clases (ImageNet-1k) y esta pensado para integracion en pipelines de inferencia en produccion sobre el runtime de Mobilint. Su relevancia radica en que ofrece un checkpoint Apache-2.0 con una precision top-1 verificada de 0,84854 sobre las 50.000 imagenes de validacion de ImageNet, lo que lo situa como una alternativa solida para tareas de vision por computador en entornos industriales.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Es exclusivamente un clasificador de imagenes de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (base_tall, variante rw_sw; familia derivada de Mamba con bloques de atencion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes; las etiquetas son las 1.000 clases de ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/MXQ); tamano del artefacto 93.621.561 bytes (~89,3 MiB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MambaOut, una arquitectura de vision que combina ideas de los modelos de espacio de estados (SSM) con bloques de atencion. La variante `base_tall` indica una configuracion de profundidad y anchura concreta dentro de la familia, y el sufijo `rw_sw` hace referencia a la configuracion de pesos y ventana de atencion empleada en el entrenamiento. El sufijo `e500_in1k` indica 500 epocas de entrenamiento sobre ImageNet-1k.

El entrenamiento se realizo sobre el dataset ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento y 50.000 de validacion). La model card no detalla el numero exacto de tokens ni la composicion del dataset mas alla de la referencia a ImageNet-1k, ni indica si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO (no aplicables a un clasificador de vision).

La innovacion tecnica destacable es el empaquetado en formato MXQv7 por parte de Mobilint, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`, que permiten distintas estrategias de paralelizacion o batching sobre el hardware `aries-rb`. El artefacto incluye un hash SHA-256 verificable y una evaluacion de retencion de precision del 99,87 % respecto al checkpoint original.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes individuales o lotes, segun los modos `single`, `multi`, `global4` y `global8`.
- Ejecucion en el runtime de Mobilint (`aries-rb`) mediante el formato MXQv7.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion automatica de imagenes en entornos industriales: el modelo puede etiquetar imagenes de productos o componentes en una linea de produccion, aprovechando su precision top-1 del 84,85 % en ImageNet-1k para tareas de control de calidad y categorizacion.
- Moderacion de contenido visual: integrado en un pipeline de revision de imagenes, el clasificador puede filtrar categorias no deseadas antes de un analisis mas profundo, gracias a su licencia Apache-2.0 que permite uso comercial sin restricciones.
- Organizacion y etiquetado de bibliotecas de imagenes: el modelo puede clasificar automaticamente grandes volumenes de fotografias en las 1.000 categorias de ImageNet-1k, facilitando la indexacion y busqueda en sistemas de gestion documental.
- Preprocesamiento para pipelines de vision mas complejos: el clasificador puede actuar como etapa previa de filtrado o enrutamiento, enviando cada imagen a un modelo especializado segun su categoria detectada.
- Despliegue en hardware de borde con aceleracion Mobilint: los modos `global4` y `global8` permiten distribuir la inferencia en configuraciones de multiple acelerador, adecuado para aplicaciones de vision en tiempo real en dispositivos `aries-rb`.
- Investigacion en vision por computador: el checkpoint en formato MXQv7 y su evaluacion reproducible (con hashes de anotaciones y listas de muestras) permiten reproducir resultados y comparar con otros modelos de la familia MambaOut.
- Sistemas de vigilancia y analisis de escenas: el modelo puede clasificar fotogramas o imagenes capturadas por camaras para detectar categorias de interes, con la ventaja de un artefacto compacto (~89 MiB) que facilita el despliegue.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto de evaluacion |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,84854 (84,85 %) | 50.000 muestras de validacion |
| ImageNet-1k | Retencion de top-1 respecto al original | 99,87 % | 50.000 muestras de validacion |

Los datos provienen de la release check 1.5.1 de Mobilint (run `20261205T111608Z-fb2c66dc`, toolchain `2ce0bc8a4676`). No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto MXQv7 ocupa 93.621.561 bytes (~89,3 MiB), por lo que la huella en memoria es reducida; el checkpoint original en `timm` corresponde a un modelo `base_tall` de la familia MambaOut, cuyo tamano de parametros no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. El modelo esta empaquetado para el runtime `aries-rb` de Mobilint, por lo que el hardware objetivo son los aceleradores de esa plataforma.
- Compatibilidad con GPU de consumo: no disponible. Al estar en formato MXQv7 y orientado a `aries-rb`, no se indica compatibilidad con GPUs consumer (RTX 4090, etc.) ni con CUDA estandar.
- Opciones de despliegue: runtime de Mobilint (`aries-rb`) con los modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de vision en este formato).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mambaout_base_tall_rw_sw_e500_in1k` (este) | no disponible | no aplica | Top-1 84,85 % en ImageNet-1k | Apache-2.0 | Hugging Face (MXQv7), `timm` (original) |
| `timm/mambaout_base_tall_rw.sw_e500_in1k` | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (`timm`) |
| Otras variantes MambaOut en `timm` | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (`timm`) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas como ViT, ConvNeXt o Swin Transformer.

## Limitaciones y advertencias

- Es un clasificador de imagenes restringido a las 1.000 clases de ImageNet-1k; no puede clasificar categorias fuera de ese conjunto sin reentrenamiento o ajuste fino.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Riesgo de sesgo heredado del dataset ImageNet-1k, que presenta desequilibrios conocidos en ciertas categorias y sesgos de representacion.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion; no se han publicado curvas de calibracion ni estudio de robustez.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que la licencia del codigo `timm` y la del checkpoint son independientes y que la publicacion no concede derechos adicionales.
- El formato MXQv7 y el runtime `aries-rb` son especificos de Mobilint; la portabilidad a otros entornos de inferencia no esta garantizada.
- No se han registrado los terminos del dataset de entrenamiento en el proceso de onboarding, lo que introduce una incertidumbre legal menor sobre el uso de ImageNet-1k.
- El modelo no dispone de documentacion sobre latencia, throughput ni requisitos de hardware en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mambaout_base_tall_rw_sw_e500_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/mambaout_base_tall_rw.sw_e500_in1k/tree/9c7c543430596420d45905ad37b6fba53067c6e6
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_base_tall_rw_sw_e500_in1k
