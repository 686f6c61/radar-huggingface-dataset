# abbuibuibui/Iz-Lora

## Resumen

Iz-Lora es un LoRA de personaje no oficial para redes generativas de imagen SDXL, concretamente entrenado sobre el modelo base AutismMix Pony, que representa a Iz, el personaje de la serie anime *BOFURI: I Don't Want to Get Hurt, so I'll Max Out My Defense*. Lo publica el usuario abbuibuibui en Hugging Face y su función es permitir que un pipeline de `diffusers` genere imagenes consistentes del personaje con el estilo de linaje Pony, sin necesidad de reentrenar el modelo base. El repositorio ocupa 3,2 GB y contiene unicamente los pesos de la rama AutismMix Pony dentro de la carpeta `autism_pony/`, con varios checkpoints E1 a E7. Es relevante para desarrolladores que construyen generadores de imagenes de personajes concretos, porque ilustra el flujo completo: captions en lenguaje natural, rank 64 / alpha 32, 51 imagenes fijas, 7 epochs y receta de inferencia documentada. No es un modelo de lenguaje ni un modelo de vision de proposito general, sino un adaptador de estilo y personaje para difusion latente.

El autor advierte explicitamente que el LoRA solo esta entrenado para AutismMix Pony y no debe cargarse sobre Illustrious o MOSS; los ficheros de esas lineas se publicaran mas adelante en el directorio raiz y en `moss/`. La ficha refleja, por tanto, un adaptador de nicho, de autor individual, sin descargas ni likes en el momento de la consulta, pero con documentacion tecnica detallada de la receta de entrenamiento y de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre SDXL, linaje AutismMix Pony |
| Parametros totales | No disponible (el fichero recomendado `iz-000006.safetensors` ocupa 456.494.012 bytes; parametros concretos no publicados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precision completa del LoRA; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, zh (captions y documentacion del autor; los prompts de imagen son en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con `diffusers`); repo de 3,2 GB |
| Libreria | diffusers |
| Rank / alpha del LoRA | 64 / 32 |
| Checkpoints publicados | `iz-000001` a `iz-000006` (E1–E6) y `iz.safetensors` (E7); recomendado E6 |
| Tag de activacion | `iz` (junto con la descripcion canonica del personaje) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango (rank 64, alpha 32) aplicado a las capas de atencion del modelo SDXL base AutismMix Pony. El autor no detalla en la model card que modulos exactos se adaptan ni el factor de escala resultante, y los parametros totales no se publican. El checkout recomendado es `autism_pony/iz-000006.safetensors` (checkpoint E6), con SHA-256 `b1f8a8c6b941b9d76259a88e2f04f346f10939485fc1f111302dbc940a0c569a` y tamano de 456.494.012 bytes; el fichero sin numerar `autism_pony/iz.safetensors` corresponde a E7 y el propio autor indica que no es el recomendado.

El entrenamiento se realizo sobre 51 imagenes fijas del personaje, con repetition de 3 y 7 epochs, lo que arroja 343 pasos de optimizador. Las captions son prosa en lenguaje natural, y el autor aclara que la ropa se describe en el prompt y no existe un token separado de outfit; los prompts con ojos cerrados omiten el color de ojos. La identidad de caption es "long light blue hair, goggles on head, blue eyes". No se mencionan en la informacion disponible datos de RLHF, DPO, dataset adicional ni tecnica de regularizacion.

## Capacidades

- Generacion de imagenes del personaje Iz (BOFURI) con consistencia facial, cabello largo azul claro, gafas/visor en la cabeza y ojos azules.
- Activacion del personaje mediante el token `iz` combinado con tags de calidad Pony: `score_9, score_8_up, score_7_up, source_anime`.
- Control de vestuario en lenguaje natural (p. ej. `brown coat`) sin token de outfit dedicado.
- Inferencia documentada a 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.
- Soporte de prompts negativos especificos para descartar otros personajes del anime (por ejemplo `short red hair, red and white hat, long black hair`).
- Integracion con `diffusers` y con flujos SDXL habituales (ComfyUI, A1111, Forge, siempre que se cargue sobre AutismMix Pony).
- No ofrece vision general, tool calling, agentes, razonamiento multietapa ni capacidades multimodales ajenas a la generacion de imagenes.

## Casos de uso

- Generacion de fan art consistente de Iz: el LoRA, usado con el prompt documentado y a 1.0 de peso, permite obtener retratos del personaje en poses y encuadres nuevos manteniendo el color de pelo, ojos y visor.
- Produccion de ilustraciones para proyectos de aficion: con un modelo base AutismMix Pony/Confetti ya instalado, los artistas pueden integrar el LoRA como adaptador y generar hojas de personaje o escenas sin reentrenar.
- Generacion de ropa alternativa: como las captions son prosa y no hay token de outfit, se puede escribir el vestuario en el prompt (por ejemplo `brown coat` o `armor night`, como en las demos del autor) para variar el atuendo manteniendo la identidad.
- Investigacion sobre LoRA de personaje con dataset pequeno: la ficha expone dataset de 51 imagenes, 7 epochs y 343 pasos, lo que sirve como referencia reproducible para estudiar la relacion entre dataset minimo y consistencia.
- Comparacion de checkpoints intermedios: el repositorio publica E1 a E7, lo que permite evaluar como evoluciona la fidelidad del personaje entre checkpoints y elegir el mejor punto de saturacion.
- Automatizacion de pipelines de `diffusers` para catalogos de fan art: el LoRA se puede cargar con `load_lora_weights` en un script de SDXL para generar lotes nocturnos de imagenes (por ejemplo la demo `10_armor_night.png`) sin intervencion manual.
- Demo con prompts negativos especificos para evitar confusion con otros personajes de BOFURI: el prompt negativo documentado lista rasgos de personajes como Maple (cabello rojo corto, sombrero rojo y blanco, lazo en el pelo) que se pueden excluir explicitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta tres imagenes de muestra (retrato, parte superior del abrigo y armadura nocturna) generadas con E6 a 1.0, 832x1216, 24 pasos, Euler a, CFG 6 y CLIP skip 2, y aclara expresamente que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no la publica el autor. Como LoRA sobre SDXL a 832x1216, en la practica el requisito lo marca el modelo base AutismMix Pony, no el adaptador, que solo suma 456.494.012 bytes de pesos.
- GPU recomendadas: no hay recomendaciones en la informacion disponible. Por el tamano del fichero y la resolucion de salida, el adaptador no anade carga significativa sobre el pipeline SDXL.
- Cabe en GPU de consumo: el LoRA pesa ~456 MB en fp32/safetensors, pero el pipeline SDXL completo requiere mucha mas VRAM (no confirmado por el autor); no se puede garantizar compatibilidad en GPU de consumo sin especificar el modelo base.
- Opciones de despliegue: `diffusers` es la libreria declarada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un LoRA de difusion). El autor indica que los pesos solo van en `autism_pony/` y no deben cargarse sobre Illustrious ni MOSS.
- Latencia y throughput: no disponibles; el autor no publica tiempos de generacion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no hay resultados de benchmarks, parametros, ni nombre de otros LoRA de personaje con los que contrastar).

| Modelo | Base | Parametros / rank reportado | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Iz-Lora (abbuibuibui) | SDXL AutismMix Pony | rank 64, alpha 32; total no disponible | no aplica | sin benchmarks | creativeml-openrail-m | HF, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo compatible con la linea AutismMix Pony; el autor advierte de que no debe cargarse sobre Illustrious ni MOSS.
- Es una obra derivada de aficionado, no un producto oficial; los derechos del personaje y de la obra original siguen en manos de sus titulares.
- Licencia CreativeML OpenRAIL-M: aplica las restricciones de uso de la licencia (incluida la clausula de uso responsable) y no permite usos prohibidos por la misma; conviene revisarla antes de distribuir imagenes generadas.
- Riesgo de deriva de identidad fuera del prompt canonico (`long light blue hair, goggles on head, blue eyes`); el autor documenta prompts negativos especificos de otros personajes para mitigarlo.
- El checkpoint recomendado es E6, no el fichero sin numerar (`iz.safetensors`, que es E7); usar el equivocado puede empeorar la fidelidad.
- Dataset muy pequeno (51 imagenes, 7 epochs) con captions en prosa sin token de outfit: la generalizacion a poses extremas, otros estilos o ropas no documentadas puede ser limitada.
- No se han publicado evaluaciones cuantitativas ni matriz de evaluacion; tres imagenes de muestra no permiten estimar fiabilidad en produccion.
- Solo documentado en ingles (y README en chino); no hay garantia sobre prompts en otros idiomas.
- Sin descargas ni likes en el momento de la ficha: el repositorio no tiene validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abbuibuibui/Iz-Lora
- README en chino: ./README_zh.md (referenciado en la model card del repositorio)
- Carpeta de pesos recomendada: `autism_pony/iz-000006.safetensors` (E6)
- Demos citadas en la model card: `./showcase_autism_pony/01_face_calm.png`, `./showcase_autism_pony/04_upper_coat.png`, `./showcase_autism_pony/10_armor_night.png`
- No se han encontrado papers, blogs, repositorios adicionales ni demos publicos en la informacion proporcionada.
