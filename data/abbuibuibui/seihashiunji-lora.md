# abbuibuibui/SeihaShiunji-Lora

## Resumen

SeihaShiunji-Lora es un LoRA de personaje no oficial para Seiha Shiunji, personaje de la serie *The Shiunji Family Children*, desarrollado por el usuario abbuibuibui y publicado en Hugging Face. El adaptador esta entrenado sobre la base AutismMix Pony, un modelo SDXL orientado a estetica anime, y se distribuye en la libreria `diffusers` con pesos en formato `safetensors`. El repositorio ocupa 3,2 GB e incluye varias versiones del adaptador (E1 a E7), con la E6 (`autism_pony/seiha-000006.safetensors`, 456.497.860 bytes) marcada como recomendada para uso a fuerza 1.0.

El modelo resuelve un problema muy concreto: generar imagenes consistentes del personaje en pipelines de difusion basados en SDXL/Pony, evitando la deriva de identidad entre generaciones. El caption de identidad entrenado es "long light blue hair, blue eyes", y las prendas se describen en lenguaje natural en el prompt, sin token de indumentaria separado.

Es relevante ahora porque demuestra el flujo habitual de社区 de LoRAs de personaje sobre checkpoints Pony, con recetas de inferencia documentadas (Euler a, 24 pasos, CFG 6, CLIP skip 2, 832x1216) y pesos bajo licencia CreativeML OpenRAIL-M. Es un derivado hecho por fans, no un producto oficial, y el propio autor advierte de que los archivos actuales no deben cargarse sobre Illustrious ni MOSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (base AutismMix Pony); red de difusion |
| Parametros totales | no disponible (rango del adaptador: rank 64 / alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | en, zh (en prompts y documentacion; el modelo genera imagenes) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) aplicado sobre un checkpoint SDXL de la familia Pony, concretamente AutismMix Pony. El LoRA modifica las capas de atencion del UNet y del codificador de texto con un rango de 64 y alpha 32, lo que reduce el numero de parametros entrenables frente a un finetune completo y permite cargarlo junto al modelo base sin duplicar pesos. El repositorio almacena las versiones intermedias E1 a E6 bajo `autism_pony/` y una version sin numerar `seiha.safetensors` que corresponde a E7 y que el autor no recomienda.

El entrenamiento se realizo con 52 imagenes fijas (stills), 3 repeticiones por imagen, 7 epocas y 364 pasos de optimizador. Las caption se redactaron en prosa en lenguaje natural, sin token de trigger de ropa; el unico trigger de identidad es `seiha`, acompanado de la descripcion "long light blue hair, blue eyes". Las imagenes de muestra se generaron sobre AutismMix Confetti, no sobre el propio AutismMix Pony, con Euler a, 24 pasos, CFG 6, CLIP skip 2 y resolucion 832x1216. No consta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un LoRA de difusion de caracter artistico.

## Capacidades

- Generacion de imagenes de personaje consistente (Seiha Shiunji) en pipelines SDXL con base Pony/AutismMix.
- Control de atributos fisicos fijos mediante caption: pelo largo azul claro y ojos azules.
- Control de vestuario y escena por prompt en lenguaje natural (bata de laboratorio, uniforme escolar, interior, etc.).
- Soporte de prompt negativo detallado para suprimir estilos no deseados (`source_pony`, `source_furry`, monocromo) y evitar mezcla de personajes.
- Compatibilidad con la libreria `diffusers` y los formatos safetensors de Pony.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.
- Documentacion bilingue: README en ingles y `README_zh.md` en chino.

## Casos de uso

- Ilustracion de fan art de personaje: cargar `autism_pony/seiha-000006.safetensors` a fuerza 1.0 sobre AutismMix Pony y generar variaciones de pose, expresion y vestuario manteniendo la identidad del personaje.
- Produccion de fichas de personaje consistentes: usar la misma receta (Euler a, 24 pasos, CFG 6, CLIP skip 2, 832x1216) para obtener un conjunto de imagenes con coherencia visual entre ellas.
- Fondos y escenas para narrativa visual: combinar el LoRA con prompts de escena (interior, bata de laboratorio, uniforme) para acompanar relatos o comic amateur.
- Prototipado de diseno de indumentaria sobre un personaje fijo: al no existir token de ropa, se puede iterar la descripcion de vestuario en el prompt sin reentrenar.
- Integracion en pipelines de generacion por lotes con `diffusers`: automatizar la produccion de variantes cambiando prompts y semillas sobre el mismo adaptador.
- Base para finetunes derivados de la comunidad: reutilizar la estructura de captions en prosa y la particion `autism_pony/` como plantilla para nuevos personajes de la misma linea.
- Comprobacion de licencia en entornos creativos: al estar bajo CreativeML OpenRAIL-M, encaja en proyectos que ya usan checkpoints SDXL con esa licencia, siempre respetando las restricciones del titular de derechos del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador E6 pesa 456.497.860 bytes (aproximadamente 435 MiB), por lo que la carga adicional en VRAM es minima; el grueso del consumo lo marca el checkpoint base SDXL/Pony.
- Se recomienda una GPU con al menos 8 GB de VRAM para SDXL en precision fp16 con optimizaciones; 12-16 GB dan margen para resoluciones 832x1216 y lotes pequenos; 24 GB (RTX 4090, A5000) permiten mayor comodidad y batching.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070/4080 y RTX 4090 son opciones habituales para SDXL con LoRA; en tarjetas de 8 GB puede requerir offload o cuantizacion del modelo base.
- Opciones de despliegue: `diffusers` (formato nativo del repo), Automatic1111/Forge o ComfyUI para SDXL si se convierte o se carga el safetensors, y despliegue en servidor con pipelines de difusion. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que son herramientas de modelos de lenguaje y no aplican a un modelo de difusion.
- Latencia y throughput: no se han publicado mediciones. La receta de inferencia documentada usa 24 pasos con Euler a, CFG 6 y CLIP skip 2 a 832x1216.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SeihaShiunji-Lora (E6) | LoRA de personaje | AutismMix Pony (SDXL) | no disponible (rank 64 / alpha 32) | no aplica | sin benchmarks; muestra cualitativa a 832x1216 | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| LoRAs de personaje de la comunidad Pony | LoRA de personaje | Pony / AutismMix | variables | no aplica | variables | frecuentemente CreativeML OpenRAIL-M | Hugging Face y Civitai |
| Checkpoint base AutismMix Pony | Checkpoint SDXL | SDXL | no disponible en esta ficha | no aplica | sin datos en esta ficha | segun su propia model card | Hugging Face y Civitai |
| Finetune completo SDXL del personaje | Checkpoint | SDXL | orden de miles de millones | no aplica | no disponible | segun autor | escaso en modelos de personaje |

No se dispone de datos comparativos de benchmarks entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los pesos actuales corresponden solo a la linea AutismMix Pony y no deben cargarse sobre Illustrious ni MOSS, segun advierte el autor.
- La version sin numerar `autism_pony/seiha.safetensors` es E7 y no es la recomendada; el archivo recomendado es E6 (`seiha-000006.safetensors`) a fuerza 1.0.
- Entrenamiento con solo 52 imagenes: puede mostrar sobreajuste a poses, encuadres o vestuarios presentes en el dataset.
- No hay token de ropa; si no se describe el vestuario en el prompt, el modelo puede caer en combinaciones no deseadas.
- Los prompts con ojos cerrados omiten el color de ojos; forzar el color en el prompt puede generar incoherencias.
- Riesgo de mezcla con otros personajes si no se usa el prompt negativo documentado; el propio autor incluye terminos para excluir rasgos de otros personajes.
- No se han publicado evaluaciones cuantitativas (benchmarks, FID, similitud facial u otras metricas), solo una muestra seleccionada de E6.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso; conviene revisar sus condiciones antes de uso comercial y verificar aparte los derechos del personaje.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad ni retroalimentacion sobre fallos.
- El campo `pipeline` figura como no disponible, lo que puede complicar la carga automatica en algunas herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/SeihaShiunji-Lora
- README en chino: https://huggingface.co/abbuibuibui/SeihaShiunji-Lora/blob/main/README_zh.md
- Pesos recomendados (E6): https://huggingface.co/abbuibuibui/SeihaShiunji-Lora/blob/main/autism_pony/seiha-000006.safetensors
- Carpeta de pesos Pony: https://huggingface.co/abbuibuibui/SeihaShiunji-Lora/tree/main/autism_pony
- Carpeta de muestras: https://huggingface.co/abbuibuibui/SeihaShiunji-Lora/tree/main/showcase_autism_pony
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
