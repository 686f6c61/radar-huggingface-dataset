# AI-KSK/qwen21-controlnet-turbo-fix-316

## Resumen

AI-KSK/qwen21-controlnet-turbo-fix-316 es un repositorio de Hugging Face publicado por el usuario AI-KSK que no contiene un modelo de IA propiamente dicho, sino un paquete de cuatro exportaciones JSON de flujos de trabajo (workflows) para ComfyUI orientadas a Qwen Image 2.1. Los ficheros cubren cuatro propositos: una rejilla de parametros Depth con ControlNet Union, un grafo de ControlNet Union con Mask para repintado local, una comparativa Turbo frente al muestreo original de 25 pasos, y una comparativa de Detail-Fix. El repositorio no incluye pesos, imagenes de entrada ni resultados verificados.

El paquete se distribuye como material de referencia para usuarios que ya dispongan de los modelos base de Qwen Image 2.1 y de los nodos personalizados de ComfyUI correspondientes. Segun la model card, los JSON son byte-identicos a los originales y a los alojados en Civitai, y no se ha realizado ninguna prueba nueva de inferencia, GPU, tiempos, calidad, compatibilidad ni licencia.

El tamano del repositorio es de 0.0 GB, lo que confirma que no contiene checkpoints ni tensores. Su relevancia es limitada: sirve como ejemplo de configuracion de grafos ControlNet Union y Turbo en ComfyUI, no como modelo desplegable. No dispone de pipeline declarado, licencia, idiomas ni metricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; los workflows referencian Qwen Image 2.1, un modelo de difusion texto-a-imagen) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los workflows referencian variantes int8, fp8_scaled y bf16 de componentes auxiliares) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica: el repositorio solo contiene ficheros JSON de workflow y portadas PNG |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo. Los cuatro workflows referencian los siguientes assets de Qwen Image 2.1: `Qwen-Image_2.1.safetensors` (modelo principal de difusion), `qwen_image_2.1_bf16.safetensors` y `qwen_image_2.1_vae_bf16.safetensors` (VAE), `qwen3vl_8b_int8_convrot.safetensors` y `qwen3vl_8b_fp8_scaled.safetensors` (encoder de texto basado en Qwen3-VL de 8B), `Qwen-Image-2.1-Fun-Controlnet-Union-ComfyUI.safetensors` (ControlNet Union) y `qwen_image_2.1_turbo_lora_avg_rank_178_bf16.safetensors` (LoRA Turbo de rango 178). Tambien se referencia `depth_anything_v2_vitb.pth` como extractor de profundidad.

El workflow 01 define una rejilla posicional de 75 recetas Union mas una linea base, con ejes START {0, 0.25, 0.5}, END {0.6, 0.7, 0.8, 0.9, 1} y WEIGHT {0.2, 0.4, 0.6, 0.8, 1}, y 76 samplers/decoders con 78 previews. El workflow 02 separa ocho rutas estructurales (Canny, Depth, HED, Lineart, MLSD, Pose, Scribble, Grayscale) de una ruta Mask independiente, no nueve controles apilados. El workflow 03 empareja once ejemplos base (25 pasos, CFG 3.5) con once ramas Turbo (LoRA strength 1, CFG 1, nueve entradas sigma). El workflow 04 compara variantes Detail-Fix 1.0 y 2.0. No hay innovaciones de arquitectura propias: el valor esta en la orquestacion de nodos.

## Capacidades

- Generacion de imagen texto-a-imagen mediante Qwen Image 2.1 (el modelo subyacente, no el repositorio).
- Control estructural con ControlNet Union: profundidad, Canny, HED, Lineart, MLSD, Pose, Scribble y escala de grises.
- Repintado local (inpainting) mediante la ruta Mask del workflow 02, con composicion posterior al decodificado sobre la fuente redimensionada.
- Generacion acelerada con LoRA Turbo: 8 pasos frente a los 25 del muestreo base, segun la configuracion descrita.
- Correccion de detalle con las variantes Detail-Fix 1.0 y 2.0, orientadas a reducir artefactos de alta frecuencia.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio en el repositorio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Exploracion de hiperparametros de ControlNet Union Depth: usar el workflow 01 para barrer 75 combinaciones de START, END y WEIGHT sobre una misma imagen de entrada y decidir que intervalo de pasos conserva mejor la estructura.
- Segmentacion y repintado selectivo: emplear el workflow 02 para sustituir regiones concretas de una imagen guiandose por mascara, util en retoque de producto o edicion fotografica controlada.
- Comparativa de velocidad frente a calidad: usar el workflow 03 para medir con criterio propio si la LoRA Turbo de 8 pasos es aceptable frente a los 25 pasos base en un caso concreto antes de adoptarla en produccion.
- Reduccion de artefactos en imagenes generadas: aplicar el workflow 04 sobre salidas existentes para evaluar si las variantes Detail-Fix eliminan el aspecto artificial y los falsos detalles de alta frecuencia.
- Plantilla de referencia para integracion en ComfyUI: servir de base para construir pipelines propios de ControlNet Union y Turbo, ya que los JSON son byte-identicos a los publicados en Civitai.
- Documentacion de configuraciones: usar los grafos como registro reproducible de ajustes de nodos (por ejemplo, los arrays reales de Depth/MLSD/Pose con valores 0.8/0/0.8 frente a los titulos que indican 0.4/0.25/0.8).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluye ninguna prueba nueva de inferencia, GPU, tiempos, calidad ni compatibilidad, y que las portadas son material promocional no verificado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende de los assets referenciados (modelo principal Qwen Image 2.1, encoder Qwen3-VL 8B, VAE y ControlNet Union), no del repositorio.
- GPU recomendadas: no disponible. La model card no aporta mediciones de GPU ni de latencia.
- Ajuste en GPU de consumo: no disponible. Los workflows mencionan resoluciones de 1024 y 2048 como valores por defecto, pero no se confirma viabilidad en hardware concreto.
- Opciones de despliegue: ComfyUI, con nodos personalizados de ControlNet Union y samplers avanzados. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a un paquete de workflows de difusion.
- Latencia y throughput: no disponible. El workflow 03 menciona 25 pasos base frente a 8 pasos Turbo como configuracion, no como medida de tiempo.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino una coleccion de workflows, por lo que no existe una categoria de modelos comparables directa. Como referencia, los componentes que referencia pertenecen a la familia Qwen Image 2.1, pero no se dispone de datos de parametros, contexto, rendimiento ni licencia de dichos componentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni imagenes de entrada: sin los assets de Qwen Image 2.1 y los nodos personalizados de ComfyUI, los JSON no son ejecutables.
- Licencia no declarada: no se puede confirmar el uso comercial de los workflows ni de los assets referenciados.
- Sin pruebas verificadas: la model card afirma que no hay inferencia, GPU, tiempos, calidad, compatibilidad ni licencia testeados; las portadas son promocionales.
- Discrepancias internas documentadas: en el workflow 02, los titulos indican valores 0.4/0.25/0.8 para Depth/MLSD/Pose mientras que los arrays reales contienen 0.8/0/0.8.
- Los dos exports Turbo (290 y 291 nodos) no son byte-identicos y no deben empalmarse por numero de nodo; el fichero 05 anade un SaveImage conectado solo al decodificador 106 del quinto par.
- El workflow 03 no incluye nodo de guardado, y el 05 solo guarda una de las veintidos salidas.
- El workflow 02 no demuestra una ruta convencional de latente enmascarado codificado desde la fuente ni garantia de preservacion de pixeles.
- Riesgo de alucinacion y sesgos: no aplica al repositorio; depende del modelo subyacente Qwen Image 2.1, sobre el que no se aporta informacion.
- Los workflows no constituyen un benchmark de una sola variable: el procesamiento del modelo, la guia y el muestreo difieren entre ramas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/qwen21-controlnet-turbo-fix-316
- Entrada en Civitai 2998097 (mencionada en la model card, sin URL completa en la informacion disponible): no disponible como enlace directo
- Papers, blogs, repositorios o demos adicionales: no disponibles en la informacion proporcionada
