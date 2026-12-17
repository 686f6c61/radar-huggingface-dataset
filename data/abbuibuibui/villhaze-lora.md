# abbuibuibui/Villhaze-Lora

## Resumen

Villhaze-Lora es un LoRA de personaje no oficial para Villhaze, protagonista de *The Vexations of a Shut-In Vampire Princess*, entrenado sobre la base MOSS-Image y publicado por el usuario abbuibuibui en Hugging Face. No es un modelo de lenguaje, sino un adaptador de difusion para generacion de imagenes que se carga con la libreria diffusers y modifica un modelo base MOSS-Image para reproducir el diseno del personaje.

El repositorio contiene unicamente la rama MOSS-Image (pesos bajo `moss/`), con diez checkpoints (E1-E10) de los que el autor recomienda el E9 a peso 1.0. El adaptador tiene rango 32 con alpha 1, aplicado solo al bloque DiT con el codificador de texto congelado, y se entreno con 96 imagenes fijas durante 10 epocas.

Su relevancia es acotada: es un derivado hecho por un aficionado, con 0 descargas y 0 likes en el momento de la consulta, pensado para generar imagenes del personaje en el ecosistema MOSS-Image, no para tareas de texto, codigo o agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MOSS-Image (DiT), rango 32 / alpha 1, solo DiT, text encoder congelado |
| Parametros totales | No disponible (adaptador LoRA; el archivo E9 pesa 149.094.168 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el entrenamiento y la demo usan bf16 (VAE en fp32) |
| Idiomas soportados | Ingles (en) y chino (zh) para las etiquetas de prompt |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (archivos `moss/villhaze-000001.safetensors` a `villhaze-000009.safetensors` y `moss/villhaze.safetensors` como E10) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 1 insertado exclusivamente en las capas del bloque DiT del modelo base MOSS-Image, manteniendo el codificador de texto congelado. El entrenamiento partio de MOSS-Image Base en bf16 y se realizo sobre 96 imagenes fijas con 3 repeticiones, 10 epocas y aproximadamente 720 pasos estimados, usando AdamW con tasa constante de 1e-4, bf16, VAE en fp32, batch 4 y gradient checkpointing. Las leyendas de entrenamiento son frases en lenguaje natural, no etiquetas tipo tag.

El autor indica que las imagenes de muestra se generaron con MOSS Cat Tower v2 en bf16, usando Euler, 50 pasos, CFG 3, shift 5, SLG con saltos incondicionales en 22/24/26 y lienzo de 1088x1456. El checkpoint recomendado es E9 a peso 1.0, con hash SHA-256 `0b0941c476524163dbb62e0eb211c31c71d21952d798f9956d507a120943d0ba`. El archivo sin numerar corresponde a E10 y no es el recomendado.

## Capacidades

- Generacion de imagenes del personaje Villhaze en estilo anime sobre el modelo base MOSS-Image.
- Reproduccion consistente de rasgos concretos: pelo azul claro a la altura de la barbilla con flequillo y mechones laterales rizados, ojos verdes, expresion serena, uniforme de doncella oscuro con cuello blanco, cinta de cabeza blanca con flor y lazo oscuro con cruz dorada.
- Control de expresiones y poses mediante lenguaje natural (las muestras incluyen expresiones serias, ojos cerrados, sonrisa, etc.).
- Prompt bilingue en ingles y chino.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso: es un adaptador de difusion.
- No incluye capacidades de agente ni modo de pensamiento.

## Casos de uso

- Ilustracion de fan art del personaje: usar el prompt con el prefijo `villhaze.` seguido de una descripcion en lenguaje natural, como en las muestras del autor, para generar ilustraciones coherentes del personaje sobre MOSS-Image Base o MOSS Cat Tower v2.
- Generacion de variaciones de vestuario y pose: el LoRA responde a descripciones textuales, por lo que permite pedir escenas como uniforme de doncella, traje de bano o ropa de estar en casa manteniendo los rasgos faciales.
- Prototipado de personajes para proyectos de narrativa visual: util para explorar disenos de portada, fichas de personaje o ilustraciones de capitulos de una obra derivada.
- Creacion de material para comunidades de fans: imagenes de promocion o avatares con una estetica consistente del personaje.
- Pruebas de integracion en pipelines diffusers: sirve como ejemplo de LoRA de rango 32 sobre DiT para experimentar con pesos, CFG, shift y SLG en MOSS-Image.
- Comparacion de checkpoints: los diez archivos E1-E10 permiten estudiar como evoluciona el ajuste del personaje a lo largo del entrenamiento, aunque el autor solo valida E9.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta cinco imagenes de muestra (E9 a peso 1.0, sin retoque) y aclara explicitamente que son una seleccion, no una matriz de evaluacion completa.

## Requisitos de hardware

- El adaptador E9 ocupa 149.094.168 bytes (unos 142 MiB), por lo que su almacenamiento es minimo; el coste real de inferencia depende del modelo base MOSS-Image, no del LoRA.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base MOSS-Image en bf16 y del tamano de lienzo (la demo usa 1088x1456).
- GPU recomendadas: no disponible; el autor reporta entrenamiento e inferencia en bf16, lo que sugiere GPU con soporte bf16 (Ampere o superior), pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria diffusers (el repositorio declara `library_name: diffusers`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Villhaze-Lora (abbuibuibui) | LoRA de personaje | MOSS-Image | No disponible (rango 32) | No aplica | CreativeML OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| LoRA de personaje para SDXL / Illustrious / Pony | LoRA de personaje | SDXL y derivados | No disponible | No aplica | Variable (habitualmente OpenRAIL-M) | Amplia en Hugging Face y Civitai |
| MOSS-Image Base | Modelo base de difusion | — | No disponible | No aplica | No disponible | Ecosistema MOSS-Image |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada. La diferencia clave es la compatibilidad: este LoRA solo funciona sobre MOSS-Image y no debe cargarse en SDXL Illustrious ni en Pony.

## Limitaciones y advertencias

- Solo es compatible con la rama MOSS-Image; el autor advierte explicitamente de que no se cargue en SDXL Illustrious ni en Pony.
- Es un derivado hecho por un aficionado, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- El archivo `moss/villhaze.safetensors` (E10) no es el recomendado; usar E9 a peso 1.0.
- No usar `score_9`, `masterpiece` ni cadenas de tags de SDXL; el prompt debe empezar por `villhaze.` y describir la escena en una frase.
- No apilar un LoRA de estilo adicional.
- La evaluacion es muy limitada: cinco imagenes de muestra, sin matriz de evaluacion ni benchmarks.
- Riesgo de sobreajuste o deriva estilistica no cuantificado; con 96 imagenes y 10 epocas el autor no reporta metricas.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con las restricciones de uso de la propia licencia, pero el personaje subyacente sigue protegido por derechos de autor, por lo que el uso comercial de imagenes del personaje puede requerir autorizacion adicional.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni mantenimiento garantizado.
- Fecha de creacion y actualizacion registradas como 2026-12-17; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Villhaze-Lora
- README en chino (referenciado en la model card): ./README_zh.md dentro del repositorio
- Directorio de pesos: `moss/` dentro del repositorio
- Directorio de muestras: `showcase_moss/` dentro del repositorio
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
