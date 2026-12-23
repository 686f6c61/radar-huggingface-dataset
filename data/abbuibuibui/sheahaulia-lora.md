# abbuibuibui/SheaHaulia-Lora

## Resumen

Shea Haulia (Arifureta) es un LoRA de personaje no oficial para modelos de difusion de la arquitectura SDXL, entrenado especificamente sobre la linea AutismMix Pony. Lo publica el usuario abbuibuibui en Hugging Face como derivado de fans del personaje Shea Haulia de la serie *Arifureta: From Commonplace to World's Strongest*. Su proposito es fijar la identidad visual del personaje (pelo largo azul claro, ojos azules, orejas de conejo) en la generacion de imagenes con modelos Pony.

El repositorio contiene en la actualidad unicamente los pesos de la variante AutismMix Pony, ubicados bajo el directorio `autism_pony/`. El autor advierte de que los archivos no deben cargarse sobre modelos Illustrious ni MOSS, y que las variantes para esas lineas se publicaran mas adelante en la raiz y en `moss/`. El archivo recomendado es `autism_pony/shea_haulia-000006.safetensors` (epoch 6), con un peso de 456.512.332 bytes.

Es relevante para desarrolladores y creadores que trabajen con LoRAs de personaje en el ecosistema SDXL/Pony, ya que documenta de forma inusualmente precisa el proceso de entrenamiento (61 imagenes, 2 repeticiones, 7 epochs, rank 64, alpha 32, unos 214 pasos de optimizador) y la receta de inferencia verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (variante AutismMix Pony) |
| Parametros totales | no disponible (LoRA con rank 64 y alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) aplicado sobre un modelo base SDXL de la familia Pony, en concreto AutismMix Pony. El adaptador se entrena con rank 64 y alpha 32, lo que define la dimension de las matrices de bajo rango inyectadas en las capas de atencion del modelo base. El dataset de entrenamiento consta de 61 imagenes fijas, con 2 repeticiones por imagen, durante 7 epochs, lo que suma aproximadamente 214 pasos de optimizador. Las captions son prosa en lenguaje natural; el autor indica que la ropa se describe en el prompt y que no existe un token separado para el vestuario.

La receta de inferencia verificada por el autor usa 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. El trigger del personaje es `shea_haulia`, acompanado de descriptores como `long light blue hair, blue eyes, rabbit ears`. El prompt positivo recomendado incluye prefijos de calidad Pony (`score_9, score_8_up, score_7_up, source_anime`) y el negativo excluye `source_pony`, `source_furry`, `monochrome`, `greyscale` y rasgos de otros personajes para evitar contaminacion de identidad. El autor senala que las imagenes de muestra se renderizaron sobre AutismMix Confetti.

## Capacidades

- Generacion de imagenes de personaje: reproduce la identidad visual de Shea Haulia (pelo largo azul claro, ojos azules, orejas de conejo) en distintos encuadres (primer plano, perfil, sonrisa cerrada, hablando).
- Control de expresion y pose mediante prompt: el autor documenta variaciones de cara calmada, perfil, sonrisa con ojos cerrados y boca abierta.
- Escenarios de fondo: las muestras incluyen cielo azul, bosque e interior de vehiculo, lo que indica cierta capacidad de composicion con entorno.
- Descripcion de vestuario por prompt en lenguaje natural (sin token de outfit dedicado).
- Compatibilidad con el ecosistema diffusers y con flujos SDXL/Pony (ComfyUI, Automatic1111, Forge, etc., segun el formato safetensors).
- Soporte de prompts en ingles y documentacion en chino; no se documentan capacidades multilingues adicionales.
- No es un modelo de texto: no tiene tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Ilustracion de fan art de Arifureta: el LoRA fija la identidad del personaje con un trigger corto (`shea_haulia`) y descriptores canonicos, lo que permite generar variaciones coherentes sin reentrenar.
- Creacion de fichas de personaje para proyectos de narrativa visual: generar retratos en distintos angulos (primer plano, perfil) con la receta verificada (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) para mantener consistencia entre ilustraciones.
- Prototipado de escenas para comics o novelas ligeras: combinar el trigger con prompts de entorno (bosque, interior de vehiculo, cielo) para bocetar escenas antes de un encargo profesional.
- Generacion de avatares y banners para comunidades de fans: el LoRA produce primeros planos consistentes con la paleta de pelo y ojos del personaje, adecuados para iconos de perfil.
- Integracion en pipelines de generacion por lotes con diffusers: al ser un safetensors compatible con diffusers, puede cargarse mediante `load_lora_weights` en scripts de Python para producir lotes con semillas y prompts controlados.
- Experimentacion con tecnicas de LoRA de personaje: el repositorio documenta rank, alpha, epochs y pasos, lo que lo convierte en una referencia util para estudiar el efecto del numero de epochs (E1-E7) en la fidelidad del personaje.
- Evaluacion comparativa de checkpoints Pony: las muestras del autor (E6 frente a otros epochs) permiten comparar visualmente el efecto del sobreentrenamiento en LoRAs de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta 7 imagenes de muestra seleccionadas de E6, que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL, los requisitos son los del modelo base (tipicamente 8-12 GB en fp16 para SDXL a 832x1216, y menos con optimizaciones como fp8 o xformers).
- GPU recomendadas: no especificadas por el autor; por el modelo base SDXL, son adecuadas RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, siempre que el modelo base SDXL quepa; el LoRA en si ocupa unos 456 MB en el archivo recomendado.
- Opciones de despliegue: diffusers (libreria declarada en el repo), ComfyUI, Automatic1111/Forge y otros frontends que carguen safetensors SDXL/Pony.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shea Haulia LoRA (este) | LoRA de personaje | AutismMix Pony (SDXL) | rank 64 / alpha 32 | no aplica | creativeml-openrail-m | Hugging Face, 0 descargas |
| LoRAs de personaje Pony genericos | LoRA de personaje | Pony Diffusion V6 XL | variable | no aplica | variable (a menudo CreativeML OpenRAIL-M) | Civitai / Hugging Face |
| LoRAs de personaje SDXL estandar | LoRA de personaje | SDXL 1.0 | variable | no aplica | CreativeML OpenRAIL-M | Civitai / Hugging Face |

No se dispone de datos de benchmarks ni de comparativas cuantitativas publicadas para este LoRA frente a alternativas concretas.

## Limitaciones y advertencias

- Compatibilidad restringida: el autor advierte explicitamente de que los pesos actuales son solo para la linea AutismMix Pony y no deben cargarse sobre Illustrious ni MOSS.
- Archivo recomendado: usar `autism_pony/shea_haulia-000006.safetensors` (E6); el archivo sin numerar `autism_pony/shea_haulia.safetensors` corresponde a E7 y no es el recomendado.
- Riesgo de deriva de identidad: al ser un LoRA de personaje con 61 imagenes, puede perder fidelidad en poses o expresiones no cubiertas por el dataset; el autor recomienda prompts negativos especificos para evitar rasgos de otros personajes.
- Sesgos: no documentados por el autor; al ser un derivado de fans sobre un modelo Pony, hereda los sesgos del modelo base.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos daninos y obligaciones de atribucion); el autor indica que es un derivado no oficial y que los derechos del personaje y la obra original permanecen en sus titulares.
- Uso comercial: la licencia OpenRAIL-M permite uso comercial con condiciones, pero el caracter de fan-made y los derechos de propiedad intelectual del personaje pueden limitar su explotacion comercial; conviene revisar la licencia y la situacion de derechos antes de usarlo en productos.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; las variantes para WAI/Illustrious y MOSS aun no estan publicadas.
- Documentacion: la model card esta en ingles con una version en chino; no hay ficha tecnica adicional ni evaluacion cuantitativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/SheaHaulia-Lora
- README en chino: ./README_zh.md (referenciado en la model card, dentro del repositorio)
- Directorio de pesos recomendado: `autism_pony/shea_haulia-000006.safetensors` (dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
