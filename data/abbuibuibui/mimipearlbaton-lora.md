# abbuibuibui/MimiPearlbaton-Lora

## Resumen

MimiPearlbaton-Lora es un LoRA de personaje para el modelo Mimi Pearlbaton de la serie *Re:Zero − Starting Life in Another World*, entrenado sobre la base waiIllustriousSDXL v17. Lo publica el usuario abbuibuibui como derivado no oficial y fan-made, con licencia CreativeML OpenRAIL-M. El repositorio contiene dos linajes distintos de pesos: los archivos de la raíz son el LoRA original para WAI/Illustrious, mientras que la carpeta `moss/` alberga un LoRA entrenado sobre MOSS-Image Base, que no es SDXL y no debe cargarse sobre WAI Illustrious ni reutilizar la misma receta de prompt.

El modelo resuelve un problema muy concreto: la generacion consistente del personaje Mimi Pearlbaton (pelo naranja, orejas animales, ojos verdes, pelo corto) en imagenes de estilo anime mediante Stable Diffusion XL. Se distribuyen siete epocas formales etiquetadas E1–E7, con E6 (`mimi_pearlbaton-000006.safetensors`) como opcion recomendada por defecto a fuerza 0.8. El dataset de entrenamiento es publico y consta de 53 imagenes fijas con un unico conjunto de ropa.

La relevancia actual es la de un recurso de nicho para la comunidad de generacion de imagenes anime: no es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de bajo rango (LoRA) pensado para integrarse en pipelines de diffusers. El repositorio ocupa 3.1 GB e incluye tanto los pesos como material de evaluacion visual y un segundo linaje experimental para MOSS-Image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linaje WAI/Illustrious); segundo linaje LoRA sobre MOSS-Image Base |
| Parametros totales | no disponible (adaptador de bajo rango, dim 32 / alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible; pesos en bf16 durante entrenamiento |
| Idiomas soportados | en, zh |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors |
| Modelo base | waiIllustriousSDXL-v17 (raiz); MOSS-Image Base (carpeta `moss/`) |
| Tamano del repositorio | 3.1 GB |
| Dimension LoRA / alpha | 32 / 16 |
| Resolucion de entrenamiento | buckets 1024 |
| Optimizador | AdamW8bit |

## Arquitectura y entrenamiento

El linaje principal es un LoRA de dimension 32 y alpha 16 aplicado sobre el text encoder y el UNet de waiIllustriousSDXL v17, un modelo SDXL afinado para estilo anime. El entrenamiento uso 53 imagenes fijas con un unico conjunto de ropa, con captions que comienzan por `mimi_pearlbaton, mimi_white_outfit, …`, `keep_tokens=2` y repeticiones 3. Se empleo AdamW8bit, precision bf16 y buckets de 1024, con un total de 7 epocas y 1113 pasos. Se publican siete epocas formales E1–E7, con E6 como recomendada.

El segundo linaje, en la carpeta `moss/`, se entrena sobre MOSS-Image Base y se evalua sobre MOSS Cat Tower v2. Sus pesos van de E1 a E9 numerados, mas un archivo sin numerar que corresponde a E10 y que no es el recomendado. La recomendacion para este linaje es E9 a fuerza 1.0. La receta de prompt es distinta: comienza con `mimi_pearlbaton.` seguido de una descripcion en prosa, sin usar `score_9`, `masterpiece` ni la cadena de tags de WAI, y sin apilar un LoRA de estilo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, al no tratarse de un modelo autorregresivo.

## Capacidades

- Generacion de imagenes de personaje: reproduce la identidad visual de Mimi Pearlbaton (pelo naranja, orejas animales, ojos verdes, pelo corto) mediante el token de activacion `mimi_pearlbaton`.
- Control de vestuario: el token `mimi_white_outfit` activa el unico conjunto de ropa entrenado (53 de 53 imagenes).
- Estilo anime: hereda el sesgo estetico de waiIllustriousSDXL v17, orientado a ilustracion anime.
- Composicion de escena: soporta retratos, cuerpo completo, planos de tres cuartos, perfil, poses sentadas y fondos simples o complejos.
- Integracion en pipelines de difusion: se carga como LoRA en diffusers y se compone con el modelo base correspondiente.
- Dos linajes independientes: uno para la familia Illustrious/SDXL y otro para MOSS-Image, con recetas de prompt incompatibles entre si.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; no es un modelo de lenguaje.

## Casos de uso

- Ilustracion de fan art: generar imagenes consistentes del personaje para publicaciones, foros o comunidades de *Re:Zero*, usando E6 a fuerza 0.8 sobre waiIllustriousSDXL v17 con la receta de tags documentada.
- Creacion de fichas de personaje: producir retratos frontales, de tres cuartos y de perfil con la misma identidad visual para documentacion o wikis, aprovechando la evaluacion horizontal publicada por el autor.
- Prototipado de escenas narrativas: componer escenas con fondos simples o complejos (por ejemplo, exterior nocturno) para bocetos de comic o storyboards, ajustando la fuerza del LoRA entre 0.4 y 1.0 segun la matriz de evaluacion.
- Pruebas de integracion en diffusers: validar pipelines de carga de LoRA SDXL en entornos de investigacion, comparando las siete epocas publicadas y sus hashes SHA-256.
- Experimentacion con MOSS-Image: evaluar el segundo linaje (E9 a fuerza 1.0) en flujos basados en descripciones en prosa, sin tags de estilo, para estudiar diferencias entre recetas de prompt.
- Docencia y demostracion: ilustrar el funcionamiento de un LoRA de personaje con dataset pequeno (53 imagenes) y su efecto sobre identidad y vestuario en distintos pesos.
- Generacion de variantes controladas: usar el token de vestuario para mantener coherencia de atuendo en series de imagenes, dado que el entrenamiento cubre un unico conjunto de ropa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye evaluaciones visuales cualitativas (rondas 1 y 3, matriz de 9 escenas por pesos 0.4/0.6/0.8/1.0) y hashes SHA-256 de los archivos recomendados, pero no metricas numericas como FID, CLIP score o similitud de personaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un LoRA sobre SDXL, la inferencia depende del modelo base. En la practica, SDXL en bf16 requiere del orden de 8–10 GB de VRAM para resoluciones de 832×1216, aunque el dato no lo proporciona el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; depende enteramente del modelo base waiIllustriousSDXL v17 o de MOSS-Image Base.
- Opciones de despliegue: diffusers (libreria declarada), con carga del LoRA sobre el modelo base correspondiente. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponible. Los ajustes de muestreo documentados son Euler a, 28 pasos, CFG 4.5, CLIP skip 2 para el linaje WAI, y Euler, 50 pasos, CFG 3, shift 5, SLG skip 22/24/26 para el linaje MOSS.

## Comparativa con modelos similares

No se han proporcionado datos de otros LoRA de personaje comparables en la informacion disponible. La comparacion se limita a los dos linajes del propio repositorio:

| Aspecto | Linaje WAI/Illustrious | Linaje MOSS-Image |
|---|---|---|
| Modelo base | waiIllustriousSDXL v17 | MOSS-Image Base |
| Epocas publicadas | E1–E7 | E1–E10 |
| Archivo recomendado | E6 (`mimi_pearlbaton-000006.safetensors`) | E9 (`moss/mimi_pearlbaton-000009.safetensors`) |
| Fuerza recomendada | 0.8 | 1.0 |
| Receta de prompt | tags estilo anime, `mimi_pearlbaton`, `mimi_white_outfit` | prosa iniciada por `mimi_pearlbaton.` |
| Muestreo documentado | Euler a, 28 pasos, CFG 4.5, CLIP skip 2 | Euler, 50 pasos, CFG 3, shift 5, SLG skip 22/24/26 |
| Compatibilidad | familia Illustrious/SDXL | no cargar sobre WAI Illustrious |

## Limitaciones y advertencias

- Un unico conjunto de ropa: el token `mimi_white_outfit` cubre solo el atuendo entrenado; no hay ropa alternativa en este set.
- Dataset muy pequeno: 53 imagenes, lo que limita la diversidad de poses, expresiones y contextos.
- Dos linajes incompatibles: cargar los pesos de `moss/` sobre WAI Illustrious o reutilizar la receta de tags WAI produce resultados incorrectos.
- Riesgo de sobreajuste al estilo del modelo base: la estetica depende de waiIllustriousSDXL v17 o de MOSS Cat Tower v2.
- Licencia: CreativeML OpenRAIL-M para los pesos, con uso fan no comercial; los derechos del personaje pertenecen a sus titulares originales.
- Sin benchmarks cuantitativos: la seleccion de la epoca recomendada se basa en evaluacion visual subjetiva del autor.
- Idiomas: solo en y zh en los metadatos; los prompts en otros idiomas no estan documentados.
- Sin garantias de produccion: no se documentan latencias, throughput ni requisitos de VRAM verificados.
- Contenido fan-made no oficial: no esta respaldado por los titulares de la franquicia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/MimiPearlbaton-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/MimiPearlbaton-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/MimiPearlbaton-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/MimiPearlbaton-Dataset
- Notas de evaluacion (referencia interna del repo): `evaluation/横向测评记录.md`
- README en chino (referencia interna del repo): `README_zh.md`
