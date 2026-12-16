# mobilint/DeiT_Base_Distilled_Patch16_384

## Resumen

DeiT_Base_Distilled_Patch16_384 es una version cuantizada y compilada del modelo de clasificacion de imagenes DeiT-Base destilado con parches de 16x16 y resolucion de entrada 384x384, originalmente publicado en la libreria `timm` de Hugging Face bajo el identificador `timm/deit_base_distilled_patch16_384.fb_in1k`. La ficha corresponde a la variante distribuida por mobilint, orientada a su runtime propietario y a sus aceleradores de inferencia, con pesos en formato MXQv7 y un tamano de repositorio de aproximadamente 0,1 GB.

El modelo resuelve la tarea de clasificacion de imagenes a nivel de ImageNet (1000 clases) y esta pensado para despliegues de vision por computador en entornos donde se requiere baja latencia y compatibilidad con el toolchain de mobilint. La relevancia de esta publicacion radica en que ofrece una version cuantizada con metricas de retencion verificadas y modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`), lo que facilita su integracion en pipelines de inferencia en produccion.

Al tratarse de un modelo de vision, no dispone de capacidades de generacion de texto ni de contexto conversacional; su ambito es exclusivamente la clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Base destilado, patch 16, resolucion 384) |
| Parametros totales | no disponible (el modelo base DeiT-Base ronda los 86 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | MXQv7 (formato propietario de mobilint); modos de ejecucion `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (tamano 95 479 336 bytes; SHA-256 `9f8bfff74977316098b01fc5b5d75f367a790245770296ec78de95353c6fef14`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeiT (Data-efficient image Transformer) en su variante Base con destilacion, con parches de 16x16 y resolucion de entrada de 384x384. DeiT introduce un token de destilacion adicional que se entrena con la supervision de un modelo profesor (tipicamente un RegNet o similar en la familia timm), lo que permite alcanzar precision competitiva con menos datos y sin preentrenamiento a gran escala como el de ViT original. La variante `fb_in1k` indica que el modelo base fue entrenado sobre ImageNet-1k.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO (no aplicables a un modelo de vision). La innovacion tecnica destacable de esta ficha concreta es la cuantizacion en formato MXQv7 y la compilacion con el toolchain de mobilint (hash `2ce0bc8a4676`), que permite ejecutar el modelo en modos `single`, `multi`, `global4` y `global8` sobre aceleradores compatibles.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet.
- Inferencia en resolucion 384x384 con parches de 16x16.
- Ejecucion en cuatro modos de compilacion (`single`, `multi`, `global4`, `global8`) segun el esquema de paralelismo o agregacion del runtime.
- Compatibilidad con el runtime y toolchain de mobilint (release check 1.5.1).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de vision generativa ni de audio; es un clasificador puro.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1000 categorias con una precision top-1 de 0,85054 sobre ImageNet, adecuado para sistemas de moderacion de contenido o etiquetado automatico.
- Filtrado y organizacion de bibliotecas de imagenes: integrado en un pipeline de ingestion, permite categorizar automaticamente fotos y activos visuales por clase.
- Control de calidad en lineas de fabricacion: con entrada 384x384 y baja latencia, puede clasificar defectos o tipos de producto en inspeccion visual.
- Clasificacion en dispositivos edge con aceleradores mobilint: el formato MXQv7 y los modos de ejecucion permiten desplegar el modelo en hardware compatible con el runtime de mobilint.
- Sistemas de recuperacion visual: como extractor de etiquetas previo a un motor de busqueda o recomendacion de imagenes.
- Clasificacion de imagenes medicas o cientificas (con ajuste fino previo): el modelo base puede servir como punto de partida para transfer learning en dominios especificos.
- Benchmarking de runtime: util para validar el rendimiento y la retencion de precision de la cuantizacion MXQv7 frente al modelo original en FP32.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ImageNet (50 000 muestras, val) | Top-1 accuracy | 0,85054 |
| ImageNet (retencion frente al modelo base) | Retencion top-1 | 99,569 % |

Los datos provienen del release check 1.5.1, run `20261205T091501Z-ef2aa658`, toolchain `2ce0bc8a4676`. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo MXQv7 ocupa aproximadamente 95,5 MB, por lo que la huella de memoria es muy reducida (del orden de cientos de MB incluyendo activaciones a 384x384).
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta orientado a aceleradores compatibles con el runtime de mobilint (familia aries-rb).
- Cabe en GPU consumer: si, dado el tamano reducido del modelo cuantizado, es viable en GPU consumer con suficiente memoria para la resolucion 384x384.
- Opciones de despliegue: runtime y toolchain de mobilint (formato MXQv7); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de vision en este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeiT_Base_Distilled_Patch16_384 (mobilint, MXQv7) | no disponible (base ~86 M) | 384x384 | Top-1 ImageNet 0,85054 | apache-2.0 | Hugging Face (mobilint) |
| timm/deit_base_distilled_patch16_384.fb_in1k (modelo base) | ~86 M | 384x384 | no disponible en la informacion | apache-2.0 | Hugging Face (timm) |
| Otros clasificadores ViT-Base de la familia timm | ~86 M | 224x224 o 384x384 | no disponible en la informacion | apache-2.0 | Hugging Face (timm) |

La comparativa se limita a la familia DeiT/timm porque la informacion proporcionada no incluye datos de modelos alternativos concretos.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y representacion de dicho dataset; no se detallan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); la resolucion de entrada esta fijada en 384x384 con parches de 16x16.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin restricciones copyleft; no obstante, el formato MXQv7 y el runtime de mobilint pueden tener condiciones propias no detalladas en la informacion proporcionada.
- Caveat para produccion: el modelo depende del toolchain y runtime de mobilint; la portabilidad a otros entornos de inferencia no esta garantizada en la informacion disponible.
- La retencion de precision tras cuantizacion es del 99,569 % en top-1, lo que implica una ligera perdida frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT_Base_Distilled_Patch16_384
- Modelo base: https://huggingface.co/timm/deit_base_distilled_patch16_384.fb_in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta de archivo del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT_Base_Distilled_Patch16_384
