# abbuibuibui/Aqua-Lora

## Resumen

Aqua (KonoSuba) — Illustrious SDXL Character LoRA es un adaptador LoRA de personaje para modelos de difusión Stable Diffusion XL, concretamente entrenado sobre el checkpoint waiIllustriousSDXL v17. Lo desarrolla el usuario abbuibuibui y reproduce la identidad visual del personaje Aqua, de la serie *KonoSuba: God's Blessing on This Wonderful World!*, mediante tokens de activación específicos para identidad y para cada variante de vestuario.

El repositorio contiene ocho checkpoints únicos distribuidos en dos rondas de entrenamiento con reanudación, además de una segunda estirpe de LoRA para el modelo MOSS-Image alojada en el subdirectorio `moss/`. El autor recomienda el checkpoint R2E6 (`aqua_rE5S846-000006.safetensors`) a fuerza 0.8 como configuración por defecto, tras una evaluación comparativa de 120 imágenes generadas en 10 escenas fijas y 4 intensidades.

Es relevante para quien necesite generar ilustraciones consistentes de este personaje en pipelines de SDXL con estirpe Illustrious o NoobAI, ya que documenta de forma inusualmente detallada el proceso de selección de epoch, los ajustes de muestreo y las trampas conocidas (por ejemplo, el vestido blanco que tiende a virar a verde menta en los checkpoints tempranos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / Illustrious |
| Parametros totales | no disponible (ficheros LoRA individuales; tamano del repo 3.3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagen) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors, sin cuantizacion publicada) |
| Idiomas soportados | en, zh (etiquetas de prompt; el modelo genera imagenes) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango bajo aplicado sobre el modelo base waiIllustriousSDXL v17, un checkpoint de la familia Illustrious derivado de SDXL y orientado a ilustracion anime. El entrenamiento se realizo sobre el dataset público abbuibuibui/Aqua-Dataset, con leyendas que emplean `keep_tokens = 2` para preservar los tokens de activacion al inicio del prompt. No se especifican en la informacion disponible el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni el optimizador.

El autor estructura el entrenamiento en dos rondas con reanudacion, generando ocho checkpoints unicos que no son duplicados SHA-256 entre si. La seleccion final se hizo mediante evaluacion comparativa: primero un cribado a fuerza 0.8 sobre retrato frontal, cuerpo completo con vestuario estandar y cuerpo completo con vestido blanco; despues una segunda ronda con 10 escenas fijas y 4 intensidades (0.4, 0.6, 0.8 y 1.0), totalizando 120 imagenes directas. El checkpoint R2E6 resulto el mas consistente en identidad a traves de retrato, vestido estandar, vestido blanco, pose sentada y escena nocturna.

## Capacidades

- Generacion de imagenes de personaje con identidad consistente mediante el token `aqua_konosuba`.
- Control de vestuario mediante tokens dedicados: `aqua_konosuba_standard_outfit`, `aqua_konosuba_white_dress`, `aqua_konosuba_travel_cloak` y `aqua_konosuba_sleepwear`.
- Reproduccion de rasgos caracteristicos: pelo largo azul, ojos azules, bobbles de pelo y lazo grande.
- Integracion en pipelines de difusion via la libreria diffusers.
- Compatibilidad declarada con el modelo base waiIllustriousSDXL v17 y con modelos de la familia Illustrious / NoobAI.
- Ajuste fino de la fuerza del adaptador (0.4 identifica al personaje; 0.8 es el valor recomendado; 1.0 suele recortar el cuello en primeros planos).
- Segunda estirpe de LoRA para MOSS-Image en el subdirectorio `moss/`, con base y prompts propios que no deben mezclarse con la principal.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo de imagen.

## Casos de uso

- Ilustracion de personaje para fan art: usar R2E6 a fuerza 0.8 con el prompt de ejemplo y CFG 4.5 para obtener retratos frontales consistentes de Aqua sin retoque posterior.
- Generacion de hojas de personaje y variantes de vestuario: encadenar los cuatro tokens de outfit sobre la misma semilla para producir un conjunto coherente de looks (estandar, vestido blanco, capa de viaje y pijama).
- Prototipado rapido de escenas para doujinshi o comics: la receta documentada (Euler a, 28 pasos, CLIP skip 2, 832x1216) permite iterar escenas nocturnas y poses sentadas con identidad estable.
- Pruebas de evaluacion de LoRAs: el repositorio incluye matrices comparativas por epoch y fuerza que sirven como referencia metodologica para quien entrene sus propios adaptadores de personaje.
- Integracion en aplicaciones de generacion de imagenes con diffusers: el formato safetensors y la etiqueta de libreria diffusers facilitan su carga en servicios backend.
- Experimentacion con la estirpe MOSS-Image: el subdirectorio `moss/` permite probar el mismo personaje sobre una base distinta, siempre manteniendo prompts y base separados.
- Uso educativo sobre seleccion de checkpoints: la documentacion de las rondas 1 y 3 muestra como descartar epochs por artefactos concretos (vestido que vira a verde menta, pelo sucio en el recorte facial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion del autor es cualitativa y se limita a matrices visuales comparativas por epoch y fuerza (rondas 1 y 3), sin metricas numericas tipo FID, CLIP score o similitud facial.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; al ser un LoRA sobre SDXL, los requisitos son los del modelo base (tipicamente 8-12 GB en fp16 con optimizaciones, mas si se usa Hires o ADetailer).
- GPU recomendadas: no disponible en la informacion; por la naturaleza del base, cabria esperar RTX 3090/4090, A100 o H100 para lotes grandes, sin datos confirmados por el autor.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas segun el base SDXL, aunque no se documenta en la ficha.
- Opciones de despliegue: libreria diffusers (declarada); otras opciones como ComfyUI, Automatic1111 o Forge no se mencionan explicitamente, aunque el formato safetensors es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aqua (KonoSuba) LoRA (este) | waiIllustriousSDXL v17 | no disponible | no aplica | Evaluacion cualitativa del autor; R2E6 recomendado a 0.8 | creativeml-openrail-m | Hugging Face, 189 descargas |
| LoRAs de personaje Illustrious genericos | Illustrious / NoobAI | no disponible | no aplica | no disponible | variable | Hugging Face / Civitai |
| LoRAs de personaje SDXL estandar | SDXL 1.0 | no disponible | no aplica | no disponible | variable | Hugging Face / Civitai |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada; la comparativa se limita a la categoria y la base.

## Limitaciones y advertencias

- Es un derivado fan-made no oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Licencia creativeml-openrail-m: permite uso comercial con restricciones, pero conviene revisar los terminos completos antes de producción, especialmente por la naturaleza derivada del personaje.
- Riesgo de artefactos conocidos: en checkpoints tempranos el vestido blanco vira a verde menta y el pelo se ensucia en el recorte facial; el autor recomienda usar R2E6 para evitarlo.
- A fuerza 1.0 el adaptador suele recortar el cuello en primeros planos; el rango seguro documentado es 0.4-0.8.
- No mezclar la estirpe principal con la de `moss/`: bases y prompts distintos, resultados inconsistentes si se combinan.
- Dependencia estricta del modelo base: funciona con waiIllustriousSDXL v17 o familia Illustrious/NoobAI; sobre otras bases el resultado no esta garantizado.
- Con ADetailer activo en la cara hay que repetir `aqua_konosuba` y los rasgos (pelo azul largo, ojos azules, bobbles) en el prompt facial para mantener la identidad.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta herramientas; cualquier uso conversacional queda fuera de su alcance.
- El prompt negativo del autor excluye explicitamente colores de pelo y ojos ajenos al personaje, lo que condiciona la variabilidad creativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Aqua-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/Aqua-Dataset
- README en chino: ./README_zh.md (dentro del repositorio)
- Registro de evaluacion horizontal: ./evaluation/横向测评记录.md (dentro del repositorio)
- Modelo base waiIllustriousSDXL v17: no disponible como enlace en la informacion proporcionada
- Repositorio de MOSS-Image: no disponible como enlace en la informacion proporcionada
