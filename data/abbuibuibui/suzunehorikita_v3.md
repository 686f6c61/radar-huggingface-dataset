# abbuibuibui/suzunehorikita_v3

## Resumen

Suzune Horikita v3 es un LoRA de personaje de caracter no oficial, creado por el usuario abbuibuibui, que reproduce la apariencia de Suzune Horikita, personaje de la serie *Classroom of the Elite*. El repositorio contiene en realidad tres linajes de LoRA distintos para tres modelos base diferentes: el linaje principal en la raiz para WAI-Illustrious-SDXL-v170 (familia SDXL/Illustrious), un segundo linaje en `autism_pony/` para AutismMix Pony y un tercero en `moss/` para MOSS-Image. No se trata de un modelo de lenguaje, sino de un adaptador de difusion para generacion de imagenes de tipo anime.

El linaje principal se distribuye en tres checkpoints (E3, E4 y E6), de los cuales E4 se recomienda como punto de partida por su estabilidad de identidad y adaptabilidad a prompts. El autor documento una evaluacion comparativa de 120 salidas directas (3 checkpoints x 4 intensidades de LoRA x 10 escenarios fijos) para justificar la seleccion. El modelo se publica bajo licencia MIT, con un dataset asociado en `abbuibuibui/suzunehorikita_dataset`, y el repositorio ocupa 5,4 GB.

Es relevante para desarrolladores e investigadores que trabajan en generacion de imagenes con SDXL y necesitan un LoRA de personaje con documentacion de evaluacion reproducible, control de aislamiento del trigger y pesos separados por familia base para evitar mezclas incompatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion SDXL (linaje principal: WAI-Illustrious-SDXL-v170); linajes adicionales sobre AutismMix Pony y MOSS-Image |
| Parametros totales | no disponible (pesos LoRA; el archivo E6 de AutismMix Pony ocupa 456.526.020 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors; la cuantizacion depende del runtime de difusion) |
| Idiomas soportados | no disponible (los prompts se interpretan en el modelo base; el autor documenta README en ingles y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria kohya-ss) |

## Arquitectura y entrenamiento

El modelo es un LoRA (Low-Rank Adaptation) entrenado con la libreria kohya-ss sobre el modelo base WAI-Illustrious-SDXL-v170, un checkpoint de la familia SDXL orientado a ilustracion anime. El repositorio agrupa tres linajes entrenados sobre bases distintas: WAI/Illustrious en la raiz, AutismMix Pony en `autism_pony/` y MOSS-Image en `moss/`. El autor advierte explicitamente de no mezclar los modelos base, prompts ni negativos entre linajes.

El entrenamiento se realizo sobre el dataset `abbuibuibui/suzunehorikita_dataset`. No se dispone de informacion sobre numero de imagenes, resolucion de entrenamiento, hiperparametros, rango del LoRA ni pasos. El proceso de seleccion de checkpoint consistio en evaluar E3, E4 y E6 bajo condiciones identicas a intensidades 0.4, 0.6, 0.8 y 1.0 en diez escenarios fijos, comparando consistencia de identidad (pelo negro, ojos rosa-purpura, trenza lateral, accesorio blanco), estabilidad de perfil, proporcion de cuerpo completo, respuesta a vestuario, integracion en escena y aislamiento del trigger. No se documenta uso de RLHF ni tecnicas de alineacion, algo ajeno a este tipo de adaptador.

## Capacidades

- Generacion de imagenes de personaje anime con identidad consistente de Suzune Horikita mediante el trigger `suzune_horikita`.
- Reproduccion de rasgos concretos: pelo negro largo, flequillo, ojos rosa-purpura (en el linaje AutismMix Pony se documentan ojos marron rojizo), trenza lateral fina y accesorio o cinta blanca.
- Control de intensidad del LoRA mediante el peso en el prompt (recomendado 0.6; 0.8 para mayor fijacion de cara y pelo; valores altos reducen flexibilidad de vestuario y composicion).
- Respuesta a vestuario: uniforme escolar, ropa casual, camiseta de gimnasio, sudadera, chaleco, etc., segun el linaje.
- Generalizacion de escena: retratos, vista de tres cuartos, perfil, cuerpo completo, poses sentadas, fondos complejos.
- Aislamiento del trigger: sin el trigger, el modelo no fuerza la aparicion del personaje, segun la matriz de control documentada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de un LLM; es un adaptador de difusion.

## Casos de uso

- Ilustracion de fan art con identidad consistente: usar el trigger `suzune_horikita` con peso 0.6 sobre WAI-Illustrious-SDXL-v170 para generar retratos y escenas del personaje manteniendo rasgos estables entre imagenes.
- Creacion de hojas de personaje y material de referencia: generar vistas frontales, de tres cuartos y de perfil del mismo personaje para usar como guia en proyectos de comic o animacion no comercial.
- Generacion de variantes de vestuario: el LoRA responde a prompts de uniforme escolar, ropa casual o deportiva, util para explorar disenos de indumentaria sobre una identidad fija.
- Escenas narrativas con fondo complejo: el checkpoint E4 mantiene la identidad cuando se combinan pose, entorno y personaje en una misma imagen, segun la evaluacion del autor.
- Integracion en pipelines de generacion por lotes: al ser un LoRA safetensors compatible con kohya-ss y runtimes SDXL, puede cargarse en flujos automatizados de inferencia para producir conjuntos de imagenes con el trigger controlado.
- Comparacion de linajes para investigacion: el repositorio ofrece tres linajes (WAI/Illustrious, AutismMix Pony, MOSS-Image) que permiten estudiar como cambia la fidelidad del personaje segun el modelo base.
- Control de contaminacion en generaciones generales: la matriz sin trigger permite verificar que el LoRA no impone el personaje en prompts ajenos, util en entornos donde se mezclan adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor documenta una evaluacion cualitativa con 120 salidas directas (E3/E4/E6 x pesos 0.4/0.6/0.8/1.0 x 10 escenarios) y matrices comparativas publicadas en la carpeta `evaluation/`. El resumen de esa evaluacion es el siguiente:

| Candidato | Resultado observado | Decision |
|---|---|---|
| E3 | Usable, pero cara y vestuario varian mas entre escenas. | Alternativa. |
| E4 | Identidad mas consistente en retrato, perfil, cuerpo completo, pose sentada y fondo complejo. | Recomendado. |
| E6 | Sin mejora clara sobre E4; menos consistente en algunos perfiles y cuerpo completo limpio. | Alternativa. |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base SDXL y del runtime. Como referencia general de la familia SDXL, la inferencia en fp16 suele requerir del orden de 8-12 GB de VRAM, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El modelo base es SDXL, por lo que se espera compatibilidad con GPU consumer de gama alta y GPU de datacenter, sin datos concretos del autor.
- Cabe en GPU consumer: no confirmado en la documentacion; depende del modelo base y de la cuantizacion del runtime.
- Opciones de despliegue: el repo declara la libreria `kohya-ss`; no se documentan runtimes concretos como vLLM, llama.cpp u Ollama (no aplicables a difusion). Para SDXL serian habituales ComfyUI, Automatic1111 o diffusers, pero no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio contiene tres linajes del mismo personaje sobre bases distintas, que pueden compararse entre si:

| Linaje | Modelo base | Ubicacion | Checkpoints | Notas |
|---|---|---|---|---|
| Principal | WAI-Illustrious-SDXL-v170 | raiz | E3, E4, E6 | E4 recomendado; evaluacion de 120 salidas |
| AutismMix Pony | AutismMix Pony (muestras con AutismMix Confetti) | `autism_pony/` | E1-E6 y E7 sin numerar | Showcase con E6 a 1.0; ojos marron rojizo |
| MOSS-Image | MOSS-Image | `moss/` | no disponible | Tercer linaje; no mezclar con los otros |

## Limitaciones y advertencias

- Es un LoRA de personaje, no un modelo de estilo general; su uso fuera del personaje o del trigger puede degradar la generacion.
- Los resultados varian con otros modelos base, samplers, prompts y resoluciones distintos de WAI Illustrious SDXL v170.
- No mezclar los tres linajes: los pesos de `autism_pony/` y `moss/` no son compatibles con el modelo base del linaje principal ni entre si.
- Riesgo de sobreajuste a intensidades altas: el autor indica que pesos superiores a 0.8 pueden reducir la flexibilidad de vestuario y composicion.
- Es un trabajo de fan no oficial; los derechos del personaje pertenecen a sus titulares, aunque la licencia del repositorio es MIT.
- No hay informacion sobre sesgos, composicion del dataset ni calidad de las imagenes de entrenamiento.
- No se documentan parametros de entrenamiento ni metricas cuantitativas, lo que limita la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- La model card esta truncada en la informacion disponible (se corta en la seccion de AutismMix Pony), por lo que faltan detalles del linaje MOSS-Image.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abbuibuibui/suzunehorikita_v3
- Dataset asociado: https://huggingface.co/datasets/abbuibuibui/suzunehorikita_dataset
- README en chino (referenciado en la model card): ./README_zh.md (ruta relativa dentro del repositorio)
- Carpeta de evaluacion (matrices comparativas): ./evaluation/ (ruta relativa dentro del repositorio)
- Carpeta de showcase: ./showcase/ (ruta relativa dentro del repositorio)
