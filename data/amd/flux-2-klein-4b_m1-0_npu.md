# amd/FLUX.2-klein-4B_m1.0_npu

## Resumen

FLUX.2-klein-4B_m1.0_npu es una version optimizada para NPU de Ryzen AI del modelo de generacion de imagenes FLUX.2 klein, con 4.000 millones de parametros, publicado por AMD en Hugging Face. Se distribuye en formato ONNX y safetensors, con cuantizacion especifica para acelerar la inferencia en las unidades de procesamiento neuronal (NPU) integradas en los procesadores AMD Ryzen AI.

El modelo cubre las tareas de text-to-image e image-to-image, y esta etiquetado como parte de la familia FLUX, lo que lo situa en la linea de modelos de difusion para sintesis de imagen de alta calidad. Su relevancia actual radica en que permite ejecutar generacion de imagenes localmente en hardware de consumo con NPU, sin depender de GPUs dedicadas ni de servicios en la nube.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 34,5 GB, un tamano coherente con un modelo de difusion de 4B en precision completa junto con sus variantes ONNX cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagen (familia FLUX); detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Cuantizacion para ONNX/Ryzen AI (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia FLUX y su naturaleza de modelo de difusion para text-to-image e image-to-image. El sufijo "klein" y el tamano de 4B indican una variante compacta orientada a eficiencia, y la etiqueta "m1.0_npu" senala que esta version concreta ha sido adaptada y cuantizada por AMD para ejecutarse sobre NPU de Ryzen AI mediante el runtime ONNX.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de esta variante mas alla de la optimizacion para NPU.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion y transformacion de imagenes existentes (image-to-image).
- Ejecucion local sobre NPU de procesadores AMD Ryzen AI mediante ONNX.
- Soporte de cuantizacion para reducir el consumo de memoria y acelerar la inferencia.
- Prompts en ingles (unico idioma declarado).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento, al tratarse de un modelo de imagen.

## Casos de uso

- Prototipado creativo local en portatiles Ryzen AI: generar borradores visuales y variaciones de diseno sin conexion a la nube, aprovechando la NPU para no saturar la CPU ni requerir GPU dedicada.
- Edicion de imagenes en aplicaciones de escritorio: usar image-to-image para retoques, cambios de estilo o variaciones sobre una imagen base integrados en herramientas nativas.
- Generacion de assets para desarrollo de videojuegos y prototipos: crear sprites, fondos o conceptos rapidos en equipos de desarrollo con hardware AMD.
- Automatizacion de contenido visual para marketing: producir variaciones de imagenes de producto o banners en lote dentro de un flujo local.
- Privacidad en generacion de imagenes: al ejecutarse en local sobre NPU, permite procesar imagenes sensibles sin enviarlas a servicios externos.
- Investigacion en eficiencia de inferencia: servir como referencia para medir rendimiento de modelos de difusion cuantizados en NPU frente a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; un modelo de difusion de 4B en cuantizacion ONNX para NPU suele requerir del orden de varios GB de memoria, pero no se confirma en la informacion.
- Hardware objetivo: procesadores AMD Ryzen AI con NPU (la etiqueta RyzenAI y el sufijo npu indican que esta variante esta pensada para esa plataforma).
- GPU dedicadas: no es el objetivo de esta variante; no se documenta compatibilidad especifica con A100, H100 o RTX 4090.
- Despliegue: runtime ONNX con soporte Ryzen AI; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de esta forma).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Notas |
|---|---|---|---|---|
| FLUX.2-klein-4B_m1.0_npu (este) | 4B | Difusion, ONNX/NPU | Apache 2.0 | Optimizado para Ryzen AI, acceso restringido |
| FLUX.2 klein (variante base) | 4B | Difusion | No disponible en esta ficha | Version no adaptada a NPU; datos no disponibles |
| Otros modelos de difusion 4B | No disponible | Difusion | No disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.
- Solo ingles: los prompts deben formularse en ingles; no se declara soporte multilingue.
- Sesgos: no se documentan sesgos conocidos, pero los modelos de difusion suelen heredar sesgos de sus datos de entrenamiento (no confirmado en esta ficha).
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir contenido incoherente o no fiel al prompt.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de acceso del repositorio gated.
- Especificidad de hardware: la variante esta orientada a NPU Ryzen AI; su uso fuera de esa plataforma no esta documentado.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan evaluar calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/amd/FLUX.2-klein-4B_m1.0_npu
