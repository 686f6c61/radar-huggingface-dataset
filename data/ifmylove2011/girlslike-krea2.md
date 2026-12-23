# ifmylove2011/girlslike-krea2

## Resumen

GirlsLike-Krea2 es un adaptador LoRA/LoKR de tipo text-to-image publicado por el usuario ifmylove2011 sobre el modelo base Krea-2 (en sus variantes Krea-2-Raw y Krea-2-Turbo). Su funcion es incorporar la identidad visual de una coleccion de personas concretas (mayoritariamente figuras publicas femeninas) mediante palabras de activacion, de modo que el modelo base genere retratos reconocibles de esas personas al incluirlas en el prompt. No es un modelo fundacional: es un conjunto de pesos de adaptacion que se carga junto al checkpoint base.

El repositorio tiene 7,3 GB y acumula 56.445 descargas y 197 likes, lo que indica un uso extendido dentro de la comunidad de generacion de imagenes. El autor lo presenta explicitamente como material de prueba de su esquema de entrenamiento (LoKR de rango completo sobre Krea-2 en int8/fp8), con pesos recomendados de 0,8 a 1,5 y degradacion facial por encima de 2,0. La licencia declarada es Apache 2.0.

Su relevancia actual radica en que demuestra un flujo de personalizacion de identidad sobre Krea-2 con recetas reproducibles (8 pasos, sampler euler con beta/beta57, CFG 1, resolucion 960x1280 con Krea-2-Turbo fp8) y en que expone las limitaciones reales del modelo base en comprension del chino y en generacion a baja resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/LoKR de rango completo sobre un modelo de difusion text-to-image (Krea-2); arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; longitud de prompt no disponible) |
| Tipos de cuantizacion | el adaptador se distribuye en el formato propio de diffusers; el modelo base se usa en int8/fp8 segun la model card |
| Idiomas soportados | no disponible; la model card indica mejor adherencia con prompts en ingles y comprension parcial de chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers, pipeline text-to-image) |

## Arquitectura y entrenamiento

El adaptador se entrena como LoKR (Low-Rank Kronecker) de rango completo sobre Krea-2, tanto en la variante Raw como en Turbo, segun indica el autor. El objetivo declarado del esquema es equilibrar generalizacion, detalle y similitud, y funcionar razonablemente incluso con material de entrenamiento de baja calidad. El repositorio ocupa 7,3 GB, coherente con un adaptador de rango completo mas los assets de ejemplo.

Cada identidad se activa mediante una palabra clave: normalmente el nombre real de la persona en chino, y en algunos casos una palabra en ingles que aparece en la marca de agua de las imagenes de ejemplo con el formato "girlslikekrea2 for xxx". No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion text-to-image condicionada por una palabra de activacion que selecciona la identidad entrenada.
- Compatible con dos checkpoints base: Krea-2-Raw y Krea-2-Turbo (el autor recomienda Turbo fp8 con 8 pasos para los ejemplos).
- Control de intensidad del adaptador mediante peso LoRA, con rango operativo recomendado de 0,8 a 1,5.
- Mejor rendimiento en planos medios y cercanos; en planos lejanos la similitud cae.
- Mejor adherencia al prompt en ingles; comprension limitada de conceptos en chino (el autor cita el caso de "peach" representado como manzana).
- No dispone de tool calling, razonamiento multi-paso, modo thinking ni capacidades de audio; es un modelo puramente de imagen.

## Casos de uso

- Prototipado de retratos de personajes publicos para estudios de estilo: cargando el LoRA con peso 1,0 sobre Krea-2-Turbo fp8 a 960x1280 se obtienen imagenes de referencia rapidas en 8 pasos, utiles para validar prompts antes de producir en mayor resolucion.
- Investigacion sobre personalizacion de identidad en modelos de difusion: el repositorio sirve como caso de estudio de LoKR de rango completo y de su comportamiento frente a distintos pesos e intensidades (0,8-1,5 frente a la deformacion a partir de 2,0).
- Generacion de material editorial o de fan art con control de identidad: el uso de palabras de activacion permite alternar entre identidades en un mismo pipeline sin recargar pesos, simplemente cambiando el token en el prompt.
- Evaluacion de la comprension multilingue de Krea-2: comparando prompts en ingles y en chino sobre la misma semilla se puede medir la deriva semantica del modelo base, un dato relevante para equipos que despliegan generacion de imagen en mercados hispanohablantes o asiaticos.
- Integracion en pipelines de diffusers para generacion por lotes: al ser un adaptador estandar de la libreria diffusers, se puede cargar con `load_lora_weights` y combinar con otros adaptadores, aunque el autor advierte que sus ejemplos no usan LoRAs adicionales.
- Creacion de bancos de imagenes de prueba para sistemas de moderacion o de reconocimiento: las salidas permiten generar conjuntos controlados de rostros conocidos para validar detectores de deepfake y politicas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta observaciones cualitativas del autor: similitud aceptable en planos medios y cercanos, degradacion en planos lejanos y a 1 MP, mejora al subir la resolucion, y menor estabilidad en personajes de epocas mas antiguas por la calidad limitada del material de origen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint base Krea-2 en int8/fp8 y de la resolucion (los ejemplos usan 960x1280). El adaptador en si anade una sobrecarga reducida frente al modelo base.
- GPU recomendadas: no especificadas en la documentacion; el autor genera los ejemplos con Krea-2-Turbo fp8, lo que sugiere GPU con soporte de fp8 (serie Hopper o Ada en adelante) o cuantizacion equivalente en tarjetas consumer.
- Encaje en GPU consumer: no confirmado en la informacion disponible; el uso de fp8 y de 8 pasos de muestreo apunta a que es viable en GPU consumer de gama alta con cuantizacion, pero no hay datos verificados.
- Opciones de despliegue: libreria diffusers (pipeline text-to-image), con carga del adaptador sobre Krea-2-Raw o Krea-2-Turbo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. El unico dato operativo es la configuracion de 8 pasos con sampler euler y beta/beta57, CFG 1, que reduce el coste frente a configuraciones de 20-50 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GirlsLike-Krea2 | LoRA/LoKR sobre Krea-2 | no disponible | no aplica | Apache 2.0 | Hugging Face, diffusers |
| Krea-2-Raw / Krea-2-Turbo | Modelo base text-to-image | no disponible | no aplica | no disponible en la informacion | Hugging Face (krea/Krea-2-Raw, krea/Krea-2-Turbo) |
| Adaptadores LoRA de identidad para Flux | LoRA sobre Flux | no disponible | no aplica | variable segun autor | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La unica comparacion cualitativa es la del propio autor, que senala que Krea-2 mejora la comprension del chino respecto a la serie Flux, aunque sigue siendo limitada.

## Limitaciones y advertencias

- Riesgo legal y etico alto: el adaptador reproduce la identidad de personas reales. El autor prohibe explicitamente su uso para suplantacion, engano o fines indebidos; en la Union Europea, la generacion de imagenes de personas identificables sin consentimiento puede infringir el RGPD y la normativa de IA.
- La licencia Apache 2.0 del repositorio no cubre los derechos de imagen de las personas representadas ni necesariamente las condiciones del modelo base; conviene revisar la licencia de Krea-2 antes de cualquier uso comercial.
- Degradacion facial con pesos superiores a 2,0; el rango recomendado es 0,8-1,5.
- Baja fidelidad en planos lejanos y a resolucion de 1 MP; mejora al aumentar la resolucion.
- Menor estabilidad en personajes de epocas antiguas, por la calidad limitada del material de entrenamiento.
- Comprension del chino imperfecta en el modelo base (confusion entre "peach" y manzana), lo que afecta a prompts en ese idioma.
- No hay informacion sobre sesgos demograficos, tasas de alucinacion visual ni evaluaciones de seguridad.
- El autor lo describe como material de prueba de su esquema de entrenamiento, no como un producto validado para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-krea2
- Galeria de abreviaturas de nombres (app.py): https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Space de la galeria: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Fuente de prompts de ejemplo (Civitai): https://civitai.com/models/2231696
