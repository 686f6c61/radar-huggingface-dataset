# abbuibuibui/AmagamiAsahi-Lora

## Resumen

AmagamiAsahi-Lora es un LoRA de personaje entrenado sobre el modelo base AutismMix Pony (una variante de Stable Diffusion XL orientada a la generacion de imagenes en estilo anime). Lo publica el usuario abbuibuibui en Hugging Face y reproduce el aspecto de Amagami Asahi, personaje de *Tying the Knot with an Amagami Sister*. El objetivo es que un modelo de difusion SDXL/Pony genere ilustraciones fieles al personaje mediante un token disparador especifico (`asahi_amagami`) combinado con descriptores de apariencia.

El repositorio contiene unicamente los pesos de la linea AutismMix Pony, ubicados en la carpeta `autism_pony/`. Se han publicado seis checkpoints numerados (E1 a E6) mas un archivo sin numerar que corresponde a E7. El autor recomienda explicitamente el checkpoint E6 (`asahi_amagami-000006.safetensors`, 456 MB) a escala 1.0. El tamano total del repositorio es de 3,2 GB.

Es relevante para desarrolladores e investigadores que trabajen con pipelines de difusion en `diffusers` o Automatic1111/ComfyUI y necessiten integrar personajes con identidad visual consistente en flujos de generacion de imagenes. La licencia es CreativeML OpenRAIL-M, con las restricciones habituales de uso asociadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Stable Diffusion XL, linea AutismMix Pony |
| Parametros totales | No disponible (LoRA de rango 64 / alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion) |
| Tipos de cuantizacion | No disponible; pesos en precision original de LoRA (safetensors) |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (`autism_pony/asahi_amagami-000006.safetensors`, 456.543.116 bytes; SHA-256 `5d85eeb6af233ee399f94c07c61aaf567aa779b77c18da3f18ea40249d6c945e`) |

## Arquitectura y entrenamiento

El modelo es un LoRA de bajo rango (rank 64, alpha 32) sobre AutismMix Pony, un fine-tuning de Stable Diffusion XL especializado en anime. No se ha entrenado una red neuronal nueva: se han ajustado adaptadores de bajo rango sobre los bloques de atencion del UNet del modelo base, lo que permite cargar los pesos como un modulo adicional en pipelines de `diffusers`.

El entrenamiento se realizo con 65 imagenes fijas (stills), 2 repeticiones por imagen, 7 epocas y 343 pasos de optimizador. Las captions son prosa en lenguaje natural; no existe token de outfit separado, de modo que la ropa se describe en el prompt. El disparador de identidad es `asahi_amagami` combinado con los descriptores `short pale-blue bob, red ribbon, blue eyes`. Los prompts negativos recomendados excluyen rasgos de otros personajes o de estilos no deseados (`source_pony, source_furry, monochrome, greyscale, 1boy, short white hair, purple eyes, long black hair, green eyes`, entre otros).

Receta recomendada de generacion: `832×1216`, sampler Euler a, 24 pasos, CFG 6, CLIP skip 2. La mayoria de imagenes de muestra se generaron en AutismMix Confetti. El autor advierte explicitamente de no cargar estos pesos sobre modelos Illustrious o MOSS-Image: solo son compatibles con la linea AutismMix Pony.

## Capacidades

- Generacion de imagenes de personaje fiel a Amagami Asahi en estilo anime (SDXL/Pony).
- Control de atributos visuales mediante prompt: color de pelo y ojos, expresion, peinado, ropa y pose.
- Soporte de multiples expresiones faciales (por ejemplo, sonrisa con ojos cerrados, donde se omite el color de ojos).
- Generacion de variaciones de vestuario descritas en lenguaje natural (kimono blanco, sudadera con capucha, atuendo de carrera).
- Compatible con flujos de `diffusers`, Automatic1111 y ComfyUI como LoRA estandar.
- Etiquetas de idioma en y zh en la model card, aunque los prompts recomendados estan redactados en ingles.
- No incluye capacidad de generacion de texto, vision, tool calling ni razonamiento: es exclusivamente un adaptador de difusion.

## Casos de uso

- **Generacion de fan art del personaje**: invocar `asahi_amagami` con los descriptores de apariencia para obtener ilustraciones consistentes sin re-entrenar. El LoRA concentra la identidad visual en el token disparador.
- **Creacion de material promocional o assets para proyectos derivados**: renderizar poses y expresiones concretas (`closed smile`, `hoodie`, `white kimono`) en resolucion 832x1216 para fichas de personaje o galerias.
- **Pipelines de generacion por lotes con `diffusers`**: cargar el safetensors como `PeftModel`/LoRA sobre AutismMix Pony y automatizar variaciones de prompt manteniendo la identidad del personaje.
- **Prototipado de escenas narrativas o comics**: combinar el LoRA con ControlNet o IP-Adapter para mantener la coherencia del personaje entre paneles o planos.
- **Estudio de tecnicas de LoRA de personaje con dataset pequeno**: el entrenamiento (65 imagenes, rank 64, 343 pasos) sirve como referencia reproducible para experimentos de ajuste fino con pocos datos.
- **Integracion en interfaces tipo ComfyUI o Automatic1111**: seleccionar el checkpoint E6 a escala 1.0 y aplicar la receta de sampler indicada para resultados reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el LoRA en si ocupa 456 MB en disco y se suma en memoria al modelo base AutismMix Pony (SDXL); la VRAM total depende del base (tipicamente 8-12 GB en fp16 con offload, o mas sin optimizaciones).
- **GPU recomendadas**: RTX 3090/4090 (24 GB) para inferencia comoda en fp16 a resoluciones 832x1216; A100 o H100 para lotes grandes o pipelines de investigacion.
- **GPU consumer**: cabe en GPUs de 8-12 GB con `enable_model_cpu_offload` o VAE tiling; en 16 GB o mas se puede ejecutar sin offload.
- **Opciones de despliegue**: `diffusers` (carga directa de safetensors como LoRA), Automatic1111 WebUI, ComfyUI; el formato safetensors no es compatible con llama.cpp ni Ollama (no son motores de difusion).
- **Latencia y throughput**: no disponibles; el autor reporta la receta de generacion (Euler a, 24 pasos, CFG 6) para las imagenes de muestra, sin tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|
| AmagamiAsahi-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | No disponible (LoRA rank 64) | No aplica | creativeml-openrail-m | Disponible en HF |
| LoRA de personajes Pony SDXL (genericos) | LoRA de personaje | SDXL/Pony | Variable | No aplica | Variable (openrail en su mayoria) | Disponible |
| LoRA de personajes Illustrious | LoRA de personaje | Illustrious XL | Variable | No aplica | Variable | Disponible |

No hay datos publicados de rendimiento comparado en la informacion disponible. La tabla solo compara categoria, base y licencia.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el autor indica expresamente que estos pesos solo funcionan sobre la linea AutismMix Pony. Cargarlos sobre Illustrious o MOSS-Image produce resultados erroneos.
- **Checkpoints no recomendados**: E1-E5 y el archivo sin numerar (E7) no son los recomendados; el autor indica usar E6 a escala 1.0.
- **Dataset pequeno**: 65 imagenes fijas (2 repeticiones, 7 epocas). La generalizacion a poses o atuendos fuera de la distribucion de entrenamiento puede degradar la similitud facial.
- **Riesgo de alucinacion visual**: como LoRA de difusion, puede mezclar rasgos del personaje con otros prompts o estilos, especialmente con prompts negativos insuficientes.
- **Sesgos**: sesgos inherentes al modelo base SDXL/Pony y a la seleccion de 65 imagenes de entrenamiento; no se documenta analisis de sesgo.
- **Licencia**: CreativeML OpenRAIL-M permite uso comercial con las restricciones de uso de la licencia; es un derivado no oficial, los derechos del personaje y de la obra original pertenecen a sus titulares.
- **Sin herramientas de evaluacion**: no se han publicado metricas objetivas de similitud facial ni benchmarks cuantitativos.
- **Idioma**: la model card se presenta en ingles y hay una version en chino; los tokens de prompt recomendados son en ingles, por lo que prompts en otros idiomas pueden degradar la fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/AmagamiAsahi-Lora
- Model card en chino referenciada en el README: `./README_zh.md` (relativa al repositorio)
- Showcase de imagenes: `./showcase_autism_pony/` (relativa al repositorio)
