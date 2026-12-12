# abbuibuibui/Darkness-Lora

## Resumen

Darkness-Lora es un LoRA de personaje para modelos de difusion SDXL, concretamente entrenado sobre el checkpoint comunitario waiIllustriousSDXL v17 (familia Illustrious/NoobAI). Representa a Darkness (Lalatina Dustiness Ford), personaje de la serie de anime y novela ligera *KonoSuba: God's Blessing on This Wonderful World!*. Lo publica el usuario abbuibuibui como derivado no oficial, con fines creativos y sin vinculacion con los titulares de derechos de la franquicia.

El repositorio contiene siete checkpoints formales de epoca (E1-E7) del LoRA principal, mas una segunda variante alojada en el subdirectorio `moss/` orientada a MOSS-Image, que constituye una linea de entrenamiento distinta y no debe mezclarse con la principal ni en modelo base ni en prompts. El autor recomienda E6 (`darkness_rE6S1017-000006.safetensors`) a fuerza 0.8 como configuracion por defecto, tras una evaluacion comparativa de 120 imagenes generadas en 10 escenas fijas y 4 intensidades.

El interes practico del modelo reside en su enfoque metodologico: publicacion de todas las epocas formales con hash SHA-256, dataset y captions abiertos, y una evaluacion horizontal documentada con rejillas comparativas. Es un ejemplo de LoRA de personaje con control de calidad reproducible, mas que un modelo generativo autonomo: requiere un checkpoint SDXL compatible como base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusion latente SDXL; base waiIllustriousSDXL v17 |
| Parametros totales | no disponible (depende del rango y modulos adaptados; no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion recomendada 832x1216) |
| Tipos de cuantizacion | no disponible; pesos en safetensors de precision nativa (fp16/bf16 segun base) |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre un UNet de SDXL. El checkpoint base, waiIllustriousSDXL v17, pertenece a la familia Illustrious, derivada de SDXL y orientada a estetica anime con un tokenizador y text encoder compatibles con prompts en ingles y chino. El LoRA inyecta matrices de bajo rango en las capas de atencion del UNet para especializar la generacion hacia el personaje y sus variantes de vestuario.

El entrenamiento se realizo sobre el dataset abierto `abbuibuibui/Darkness-Dataset`, con captions que emplean `keep_tokens = 2` y un esquema de tokens de disparo separando identidad (`darkness_konosuba`) y cinco atuendos distintos (armadura de paladin, vestido blanco, casual oscuro, top negro con falda naranja y uniforme de doncella). Se publican siete epocas formales; los restos de reanudaciones interrumpidas y los guardados intermedios por paso o estado no se distribuyen. El autor documento una evaluacion en dos rondas: criba de las siete epocas a fuerza 0.8 en tres escenas fijas, y segunda ronda de 120 imagenes (E5, E6 y E7 x fuerzas 0.4, 0.6, 0.8 y 1.0 en 10 escenas). No se declaran el numero de imagenes de entrenamiento, el numero de pasos ni la tasa de aprendizaje.

## Capacidades

- Generacion de retratos y figuras completas del personaje Darkness con identidad consistente mediante el token `darkness_konosuba` (cabello rubio, ojos azules, ahoge, pinzas rojas en X).
- Control de vestuario mediante tokens dedicados: armadura de paladin, vestido blanco, casual oscuro, top negro con falda naranja y uniforme de doncella.
- Composicion en multiples planos: retrato frontal, tres cuartos, perfil, cuerpo completo y escenas nocturnas en calle.
- Integracion con pipelines SDXL estandar (ComfyUI, Automatic1111, diffusers) y con tecnicas auxiliares como Hires fix y ADetailer.
- Soporte de prompts negativos detallados para suprimir rasgos de otros personajes (colores de pelo y ojos ajenos).
- Capacidad bilingue de prompting (ingles y chino) heredada del modelo base.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo de generacion de imagen.

## Casos de uso

- Ilustracion de fan art de KonoSuba: el LoRA reproduce la identidad del personaje con el token de disparo a fuerza 0.8, lo que permite generar ilustraciones consistentes sin describir rasgos fisicos en cada prompt.
- Creacion de fichas de personaje para proyectos de rol o narrativa visual: combinando los tokens de vestuario se obtienen variaciones de atuendo del mismo personaje manteniendo la identidad, util para guiones ilustrados o novelas visuales.
- Prototipado rapido de escenas para animacion o comic: la resolucion recomendada de 832x1216 y la receta fija (Euler a, 28 pasos, CFG 4.5, CLIP skip 2) permiten generar bocetos coherentes en serie con semillas fijas.
- Generacion de material para comunidades de fans: el modelo esta pensado para publicacion en galerias y redes, con la advertencia de que es un derivado no oficial.
- Evaluacion y docencia sobre entrenamiento de LoRA: el repositorio publica siete epocas, dataset, captions y rejillas comparativas, lo que lo convierte en un caso de estudio reproducible de barrido de hiperparametros (fuerza 0.4-1.0) y seleccion de checkpoint.
- Integracion en pipelines de generacion por lotes: al ser un safetensors compatible con diffusers, puede cargarse en scripts de generacion automatizada para producir variaciones controladas por token de vestuario y semilla.
- Pruebas de transferencia entre checkpoints: al declarar compatibilidad con la familia Illustrious/NoobAI, sirve para verificar como se comporta un mismo LoRA sobre distintas bases SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud de identidad) en la informacion disponible. El autor aporta una evaluacion cualitativa comparativa entre epocas y fuerzas:

| Candidato | Resultado observado | Decision |
|---|---|---|
| E5 | Cercano a E6; vestido blanco ligeramente mas seguro a fuerza 1.0 | Alternativa |
| E6 | Identidad mas consistente en retrato, armadura, vestido blanco, sentado y escena nocturna a 0.8 | Recomendado por defecto a 0.8 |
| E7 | Muy similar a E6; mayor filtracion de armadura en vestido blanco a 1.0 | Alternativa (epoca final) |

La evaluacion se baso en 120 imagenes directas (10 escenas x 4 fuerzas x 3 candidatos) sin retoque, con rejillas publicadas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA anade una sobrecarga minima sobre el checkpoint base SDXL. Con SDXL en fp16 se requieren aproximadamente 8-10 GB de VRAM para generar a 832x1216; con cuantizacion del base a fp8 o mediante tecnicas de offload puede reducirse por debajo de 8 GB.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A100 o H100 para generacion rapida y lotes; RTX 3060 de 12 GB o RTX 4070 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando SDXL en fp16 con atencion eficiente, o con 6 GB aplicando cuantizacion y offload.
- Opciones de despliegue: diffusers (libreria declarada), ComfyUI, Automatic1111/Forge, InvokeAI y cualquier frontend compatible con LoRA SDXL en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend. La receta recomendada es Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832x1216.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darkness-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 | 832x1216 recomendado | creativeml-openrail-m | Hugging Face, 131 descargas |
| LoRA de personaje generico en Illustrious | LoRA de personaje | Illustrious/NoobAI | variable | variable segun autor | Civitai y Hugging Face |
| Checkpoint SDXL base | Modelo completo | SDXL | 1024x1024 nativo | openrail++ | Hugging Face, amplia difusion |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros LoRA de personaje en la informacion proporcionada. La comparacion se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Es un derivado no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares; el autor lo declara como fan-made.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso responsable; conviene revisar las clausulas de uso prohibido antes de explotacion comercial.
- Riesgo de filtracion entre atuendos: a fuerza 1.0 los prompts de vestido blanco tienden a incorporar elementos de armadura; el autor recomienda 0.8.
- Fuerza baja (0.4) produce resultados suaves con menor fidelidad de identidad.
- Dependencia estricta del modelo base: solo funciona correctamente sobre waiIllustriousSDXL v17 o familia Illustrious/NoobAI; otros checkpoints SDXL pueden degradar la identidad.
- El subdirectorio `moss/` contiene una linea de entrenamiento distinta (MOSS-Image); mezclar bases o prompts entre ambas produce resultados incorrectos.
- No hay datos publicados sobre sesgos del dataset de entrenamiento, numero de imagenes ni composicion demografica.
- Riesgo de sobreajuste a las escenas del set de entrenamiento (retrato, armadura, vestido blanco, calle nocturna); escenas no representadas pueden generar menor coherencia.
- No se declaran metricas objetivas de calidad ni evaluaciones independientes; la seleccion de E6 se basa en evaluacion cualitativa del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Darkness-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/Darkness-Dataset
- Documentacion en chino del repositorio: https://huggingface.co/abbuibuibui/Darkness-Lora/blob/main/README_zh.md
- Registro de evaluacion horizontal (chino): https://huggingface.co/abbuibuibui/Darkness-Lora/blob/main/evaluation/横向测评记录.md
- Modelo base waiIllustriousSDXL v17: no disponible como enlace directo en la informacion proporcionada
