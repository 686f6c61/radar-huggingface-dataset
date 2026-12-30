# abbuibuibui/MamiNanami-Lora

## Resumen

MamiNanami-Lora es un LoRA de personaje no oficial para Mami Nanami, personaje de *Rent-a-Girlfriend*, entrenado sobre la familia AutismMix Pony de Stable Diffusion XL. Lo publica el usuario abbuibuibui en Hugging Face como derivado hecho por fans, sin vinculacion con los titulares de derechos de la obra original.

El repositorio contiene actualmente solo la variante AutismMix Pony, con los pesos bajo el directorio `autism_pony/`. Se trata de un adaptador de bajo rango (rank 64, alpha 32) pensado para inyectarse en checkpoints Pony/AutismMix y generar imagenes del personaje con un trigger textual (`mami`) mas una descripcion natural del cabello y los ojos. El fichero recomendado es `autism_pony/mami-000006.safetensors` (epoch E6) a peso 1.0.

Su relevancia es acotada: es un LoRA de nicho, con 0 descargas y 0 likes en el momento de la consulta, creado el 29 de diciembre de 2026. Resulta util como ejemplo de flujo de entrenamiento de personajes sobre SDXL (51 imagenes, 7 epochs, 350 pasos de optimizador) y para quien necesite generar ilustraciones consistentes del personaje en modelos de la linea Pony.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion XL, familia AutismMix Pony |
| Parametros totales | No disponible (adaptador LoRA; rank 64, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (compatible con diffusers); fichero E6 de 456.497.348 bytes |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 32 entrenado sobre AutismMix Pony, un checkpoint de la familia SDXL derivada de Pony Diffusion. No modifica la arquitectura base: se carga como adaptador sobre el UNet y el encoder de texto del checkpoint Pony correspondiente. El autor advierte explicitamente de que estos pesos no deben cargarse sobre Illustrious ni sobre MOSS-Image; las variantes WAI/Illustrious y MOSS-Image estan anunciadas como pendientes de publicacion en el directorio raiz y en `moss/` respectivamente.

El entrenamiento se realizo con 51 imagenes fijas, 3 repeticiones, 7 epochs y 350 pasos de optimizador. Las leyendas (captions) son prosa en lenguaje natural y describen la identidad del personaje como "short blonde hair, pink tips, blue eyes". La ropa se describe en el prompt sin token de outfit separado. Se publican checkpoints por epoch de `mami-000001` (E1) a `mami-000006` (E6), mas un `mami.safetensors` sin numerar que corresponde a E7 y que el autor no recomienda. No se documenta uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un LoRA de difusion.

## Capacidades

- Generacion de imagenes de un personaje concreto (Mami Nanami) sobre checkpoints de la linea AutismMix Pony.
- Control de identidad mediante el trigger `mami` combinado con atributos fisicos en el prompt: pelo rubio corto, puntas rosas y ojos azules.
- Consistencia de vestuario mediante descripcion en lenguaje natural (por ejemplo, jersey de rayas o chaqueta marron) sin token dedicado.
- Composicion de escena y encuadre mediante prompts estandar de SDXL/Pony: plano medio, mirando a camara, interior, escena nocturna.
- Uso de etiquetas de calidad propias del ecosistema Pony (`score_9, score_8_up, score_7_up, source_anime`) y prompt negativo especifico publicado por el autor.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de generacion de imagenes.

## Casos de uso

- Ilustracion de fan art consistente: el LoRA permite generar imagenes del personaje con rasgos estables (pelo rubio con puntas rosas, ojos azules) usando el trigger `mami` sobre AutismMix Pony o AutismMix Confetti, evitando la deriva de identidad entre generaciones.
- Creacion de fichas de personaje para proyectos narrativos: generar un conjunto de retratos en distintos planos y vestuarios (jersey de rayas, chaqueta marron, escena nocturna) que sirvan como referencia visual uniforme.
- Prototipado de portadas y banners para contenido de fans: con resolucion 832x1216 y receta Euler a, 24 pasos, CFG 6 y CLIP skip 2 se obtienen resultados directos sin ajuste fino adicional.
- Pruebas comparativas de checkpoints: al ser un adaptador ligero, permite evaluar como se comporta la misma identidad de personaje en distintos derivados de Pony (AutismMix Pony frente a AutismMix Confetti).
- Base para entrenamientos derivados: los datos de receta (51 imagenes, 3 repeticiones, 7 epochs, rank 64/alpha 32, 350 pasos) sirven de referencia reproducible para quien quiera entrenar LoRAs de personaje similares.
- Generacion de variaciones de vestuario y ambientacion: al no existir token de outfit, el prompt en prosa permite explorar atuendos nuevos manteniendo la identidad facial y capilar.
- Integracion en pipelines de diffusers: el repositorio declara `library_name: diffusers`, de modo que el adaptador puede cargarse programaticamente en flujos de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una seleccion de tres imagenes de muestra (E6 a peso 1.0, 832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) y advierte de que no constituyen una matriz de evaluacion completa. Tampoco se publican metricas objetivas de similitud de identidad, FID ni comparativas cuantitativas con otros LoRAs de personaje.

## Requisitos de hardware

- El adaptador E6 ocupa 456.497.348 bytes (aproximadamente 435 MiB) en disco, por lo que el cuello de botella es el checkpoint base SDXL/Pony, no el LoRA.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general de SDXL, la generacion a 832x1216 requiere del orden de 8-12 GB en fp16 sin optimizaciones, aunque este dato no lo aporta el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el autor no indica configuracion de prueba.
- Opciones de despliegue: el repositorio declara compatibilidad con `diffusers`; no se mencionan llama.cpp, Ollama, vLLM ni TGI (no aplicables a un LoRA de difusion).
- Latencia y throughput: no disponibles. Los unicos parametros de inferencia documentados son 24 pasos, sampler Euler a, CFG 6 y CLIP skip 2 a 832x1216.
- Restriccion de compatibilidad: los pesos solo deben cargarse sobre checkpoints de la linea AutismMix Pony; el autor prohibe explicitamente usarlos con Illustrious o MOSS-Image.

## Comparativa con modelos similares

No se dispone de datos de otros LoRAs de personaje comparables en la informacion proporcionada (no hay metricas, tamanos ni recetas de alternativas). La unica comparacion interna posible es entre los propios checkpoints del repositorio:

| Version | Fichero | Recomendado | Notas |
|---|---|---|---|
| E1-E5 | `autism_pony/mami-000001` a `mami-000005` | No | Checkpoints intermedios por epoch |
| E6 | `autism_pony/mami-000006.safetensors` | Si, a peso 1.0 | SHA-256 `1cb1d1c4fbc304dab4ab8eac5aae925c2bac188777b465b9f1847114290f8b3d` |
| E7 | `autism_pony/mami.safetensors` | No | Version sin numerar, desaconsejada por el autor |

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso derivadas de OpenRAIL (prohibicion de usos daninos y obligacion de propagar restricciones en obras derivadas). No es una licencia permisiva tipo Apache o MIT; conviene revisar el texto completo antes de uso comercial.
- Compatibilidad muy restringida: solo linea AutismMix Pony. Cargar los pesos en Illustrious o MOSS-Image produce resultados invalidos segun el autor.
- Cobertura de entrenamiento minima: 51 imagenes y 350 pasos de optimizador, lo que limita la generalizacion a poses, angulos y vestuarios no vistos.
- Riesgo de sobreajuste y de reproduccion de rasgos del dataset de entrenamiento; no se han publicado evaluaciones al respecto.
- El prompt negativo incluye terminos para evitar rasgos de otros personajes (pelo largo castano, ojos marrones, lazo azul, etc.), senal de que el modelo base puede filtrar atributos ajenos al personaje si no se usa la receta completa.
- En prompts con ojos cerrados se debe omitir el color de ojos, segun indica el autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en imagenes el riesgo es de artefactos anatomicos y de deriva de identidad, no cuantificado.
- Estado del repositorio: solo esta publicada la variante AutismMix Pony; las variantes WAI/Illustrious y MOSS-Image estan anunciadas pero no disponibles.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes) y sin pipeline declarado, lo que reduce la trazabilidad de su calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/MamiNanami-Lora
- README en chino (referenciado en la model card): https://huggingface.co/abbuibuibui/MamiNanami-Lora/blob/main/README_zh.md
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
