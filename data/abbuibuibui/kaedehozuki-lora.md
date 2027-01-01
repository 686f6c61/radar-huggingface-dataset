# abbuibuibui/KaedeHozuki-Lora

## Resumen
KaedeHozuki-Lora es un LoRA de personaje no oficial para Kaede Hozuki, personaje de la serie *Onii-chan wa Oshimai!*, entrenado sobre el modelo base AutismMix Pony (familia SDXL). Lo publica el usuario abbuibuibui en Hugging Face y su objetivo es permitir la generacion consistente de dicho personaje en flujos de generacion de imagenes con Diffusers y ecosistemas compatibles con SDXL/Pony.

El repositorio contiene unicamente la linea AutismMix Pony, con los pesos en la carpeta `autism_pony/`. Se trata de un adaptador de bajo rango (rank 64, alpha 32) de aproximadamente 456 MB por checkpoint, con siete checkpoints disponibles (E1 a E6 numerados y E7 sin numerar). La version recomendada por el autor es E6 con fuerza 1.0.

Su relevancia es acotada: es un recurso de nicho para creadores que generan fan art del personaje con modelos derivados de SDXL. No es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de estilo/personaje con dos idiomas declarados en metadatos (ingles y chino) que afectan a la documentacion, no a la generacion (los prompts de SDXL se escriben en ingles).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, linea AutismMix Pony; red UNet/CLIP congelada + modulos LoRA |
| Parametros totales | No disponible (adaptador LoRA; rank 64 / alpha 32 segun la model card). Checkpoint recomendado: 456.494.876 bytes (~456 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion; no hay ventana de contexto de texto). Receta de inferencia: 832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2 |
| Tipos de cuantizacion | No disponible (pesos en precision original del adaptador; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh (metadatos de idioma de la model card; los prompts de SDXL se usan en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (`autism_pony/kaede-000001.safetensors` a `kaede-000006.safetensors`, y `kaede.safetensors`) |

## Arquitectura y entrenamiento
Es un LoRA de personaje para modelos de difusion de la familia SDXL, concretamente entrenado sobre AutismMix Pony. El autor indica que los pesos incluidos pertenecen solo a esa linea y advierte de que no deben cargarse sobre Illustrious ni MOSS. El adaptador se entrena con rank 64 y alpha 32, y el repositorio ocupa 3,2 GB en total, repartidos entre los distintos checkpoints y las imagenes de muestra.

El entrenamiento se realizo con 60 imagenes fijas, 2 repeticiones por imagen, 7 epocas y 322 pasos de optimizador. Las captions son prosa en lenguaje natural, sin token de trigger para la ropa: la vestimenta se describe directamente en el prompt. La identidad del personaje se fija mediante la descripcion "bright pink twintails, cyan streaks, pink eyes", y el token de activacion es `kaede`. Los prompts negativos listan una serie de rasgos de otros personajes para evitar contaminacion de identidad. Las imagenes de muestra se renderizaron sobre AutismMix Confetti, no sobre AutismMix Pony, lo que conviene tener en cuenta al reproducir resultados.

## Capacidades
- Generacion de imagenes de personaje: produce representaciones consistentes de Kaede Hozuki (coletas dobles rosa chillón, mechas cian, ojos rosados) condicionadas por prompts de texto.
- Control por descripcion natural: permite especificar ropa, pose, fondo e iluminacion en el prompt, sin triggers separados para vestuario.
- Integracion en pipelines de difusion: compatible con `diffusers`, y en la practica con cualquier interfaz o runtime que cargue LoRA sobre SDXL/Pony (ComfyUI, A1111/Forge, etc., aunque la model card solo declara `diffusers`).
- Ajuste de intensidad: al ser un LoRA, la fuerza de aplicacion (recomendada 1.0) permite modular cuanto peso tiene el personaje respecto al modelo base.
- Soporte multilingue: los metadatos declaran en y zh; los prompts efectivos se redactan en ingles.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: es exclusivamente generativo de imagen.
- No hay modo de pensamiento ni etiquetas think.

## Casos de uso
- Generacion de fan art del personaje: con el prompt de trigger (`kaede, bright pink twintails, cyan streaks, pink eyes`) y la receta recomendada, se obtienen imagenes del personaje en escenas arbitrarias descritas en texto.
- Series ilustradas de un mismo personaje: la consistencia de identidad que aporta el LoRA permite generar un conjunto de imagenes (por ejemplo, distintas poses y fondos) manteniendo los mismos rasgos, util para comics cortos o ilustraciones de blog.
- Creacion de avatares y material promocional para comunidades de fans: generar retratos a 832x1216 con CFG 6 y 24 pasos ofrece un equilibrio razonable entre calidad y coste para lotes pequenos.
- Variaciones de vestuario controladas por prompt: al no existir token de outfit, cambiar la ropa es cuestion de editar la descripcion en el prompt, lo que simplifica la generacion de una misma escena con distintos atuendos.
- Prototipado de portadas o ilustraciones para proyectos derivados no oficiales: el LoRA se puede aplicar sobre distintas versiones de AutismMix para explorar estilos manteniendo la identidad del personaje.
- Investigacion sobre adaptadores de bajo rango: el repositorio documenta checkpoints E1-E7 con el mismo entrenamiento, lo que permite estudiar la evolucion del sobreajuste por epoca comparando resultados entre versiones.
- Uso como ejemplo de control de contaminacion: el prompt negativo detallado (rasgos de otros personajes) sirve como plantilla para mitigar mezclas de identidad en LoRA de personaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluacion humana) ni una matriz de evaluacion completa; unicamente muestra una imagen seleccionada de E6 a fuerza 1.0 generada en AutismMix Confetti.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como dato publicado. Como referencia practica para SDXL con un LoRA de ~456 MB, el pico de memoria tipico se situa en torno a 8-12 GB en fp16 segun resolucion, batch y runtime; este dato es una estimacion tecnica general, no una cifra publicada en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Por la naturaleza del modelo (SDXL), funcionaria en GPUs de 12 GB o mas.
- Cabe en GPU de consumo: previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; no confirmado por el autor.
- Opciones de despliegue: `diffusers` (libreria declarada), y de forma indirecta cualquier runtime que cargue LoRA sobre SDXL, como ComfyUI o A1111/Forge. No se documenta vLLM, llama.cpp ni Ollama (no aplican a modelos de difusion).
- Latencia y throughput: no disponible. La unica referencia de coste es la receta de 24 pasos con sampler Euler a, CFG 6.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KaedeHozuki-Lora (este) | LoRA SDXL sobre AutismMix Pony | Adaptador; checkpoint de ~456 MB, rank 64/alpha 32 | No aplica | Sin benchmarks publicados | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| Modelo base AutismMix Pony | Checkpoint SDXL completo | No disponible | No aplica | No disponible en la informacion | No disponible | No disponible en la informacion |
| AutismMix Confetti | Checkpoint SDXL (base de las muestras) | No disponible | No aplica | No disponible en la informacion | No disponible | No disponible en la informacion |
| Otros LoRA de personaje para SDXL/Pony | Adaptadores de bajo rango | No disponible | No aplica | No disponible en la informacion | Varía (frecuente CreativeML OpenRAIL-M) | Amplia proliferacion en Hugging Face |

No hay datos comparativos de rendimiento en la informacion disponible; la comparacion se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias
- Uso exclusivo sobre la linea AutismMix Pony: el autor advierte explicitamente de no cargar estos pesos sobre Illustrious ni MOSS. Los ficheros de esas lineas llegaran al directorio raiz y a `moss/` mas adelante.
- Checkpoints no equivalentes: `autism_pony/kaede.safetensors` (sin numerar) es E7 y no es la version recomendada; el unico recomendado es E6 (`kaede-000006.safetensors`). Usar E7 por defecto puede degradar resultados.
- Entrenamiento reducido: 60 imagenes, 7 epocas y 322 pasos de optimizador; con un dataset tan pequeno el sobreajuste y la rigidez de poses o encuadres son riesgos reales.
- Muestras no generadas con el modelo base de entrenamiento: las imagenes de muestra se renderizaron en AutismMix Confetti, por lo que los resultados sobre AutismMix Pony pueden diferir.
- Sin matriz de evaluacion: solo hay una imagen de muestra seleccionada; no hay evidencia sistematica de calidad ni de fidelidad al personaje.
- Sin outfit trigger: si el prompt no describe la ropa, la vestimenta queda a merced del modelo base y del sesgo del dataset.
- Riesgo de mezcla de identidades: el prompt negativo del autor lista rasgos de otros personajes, lo que sugiere que el LoRA puede contaminarse con rasgos ajenos si no se usa un negativo cuidado.
- Idioma: los prompts utiles se escriben en ingles; los metadatos zh se refieren a la documentacion traducida, no a un soporte multilingue real en la generacion.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso documentadas (prohibiciones sobre usos daninos y obligaciones de redistribucion de la licencia). No es una licencia permisiva tipo Apache/MIT; antes de un uso comercial conviene revisar tambien la licencia del modelo base y los derechos del personaje.
- Naturaleza de obra derivada no oficial: la model card indica que los derechos del personaje y de la obra original pertenecen a sus titulares; no es un producto oficial y su uso puede tener implicaciones de derechos de autor.
- Proyecto abandonado o de muy bajo uso: 0 descargas y 0 likes en el momento de la consulta; no hay senal de mantenimiento activo.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero si en el de artefactos visuales propios de SDXL (anatomia incorrecta, manos deformes, texto ilegible).

## Enlaces
- Hugging Face: https://huggingface.co/abbuibuibui/KaedeHozuki-Lora
- README en chino (referenciado en la model card): ./README_zh.md
- Carpeta de pesos recomendada (referenciada): ./autism_pony/
- Imagen de muestra E6 (referenciada): ./showcase_autism_pony/11_outdoor.png
- No se han proporcionado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
