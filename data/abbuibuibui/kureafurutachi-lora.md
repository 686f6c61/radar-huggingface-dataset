# abbuibuibui/KureaFurutachi-Lora

## Resumen

KureaFurutachi-Lora es un LoRA de personaje no oficial para Kurea Furutachi, personaje de la obra *Hibi wa Sugiredo Meshi Umashi*, entrenado sobre la base AutismMix Pony (una variante de SDXL orientada a estilo anime). Lo publica el usuario abbuibuibui en Hugging Face bajo licencia CreativeML OpenRAIL-M. No es un modelo de lenguaje: es un adaptador de difusion que se carga junto a un checkpoint SDXL/Pony para generar imagenes del personaje.

El repositorio contiene actualmente solo la linea AutismMix Pony, con los pesos en la carpeta `autism_pony/`. El autor indica que los archivos WAI/Illustrious iran en la raiz mas adelante y los de MOSS-Image en `moss/`, y advierte de no cargar estos pesos sobre Illustrious ni MOSS. El archivo recomendado es `autism_pony/kurea_furutachi-000006.safetensors` (epoca E6), con un peso de 456.521.628 bytes.

Su relevancia es acotada: se trata de un LoRA de fan art con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni evaluacion publicada. Resulta util unicamente para quien quiera reproducir el personaje con fidelidad dentro del ecosistema Pony/SDXL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony); red de difusion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion) |
| Tipos de cuantizacion | no disponible; pesos en punto flotante safetensors |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

Datos adicionales del repositorio: tamano total 3,2 GB, creado el 2026-12-23, actualizado el mismo dia. Rank 64, alpha 32 segun la model card.

## Arquitectura y entrenamiento

Es un LoRA (Low-Rank Adaptation) de rango 64 y alpha 32 aplicado sobre un checkpoint SDXL de la familia Pony, en concreto AutismMix Pony. No se especifica en la informacion disponible la arquitectura interna del checkpoint base mas alla de su naturaleza SDXL, ni el numero de parametros del adaptador.

El entrenamiento se realizo con 58 imagenes fijas (stills), repeticiones 2, 7 epocas y aproximadamente 203 pasos de optimizador. Las leyendas (captions) estan redactadas en prosa en lenguaje natural, sin token de activacion separado para la ropa: la vestimenta se describe directamente en el prompt. El trigger del personaje es `kurea_furutachi`, acompanado de los rasgos verificados "auburn twin tails, blue eyes, yellow x hairclips". Las imagenes de muestra se generaron sobre AutismMix Confetti con 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generacion de imagenes de un personaje concreto (Kurea Furutachi) sobre checkpoints SDXL de la linea Pony.
- Control de rasgos fisicos mediante prompt: coletas castano rojizo, ojos azules, pinzas amarillas en forma de X.
- Descripcion de vestimenta en el prompt sin token de outfit dedicado.
- Soporte de prompt negativo con tokens especificos de Pony (`score_9, score_8_up, score_7_up, source_anime`).
- Capacidad de escenas variadas segun las muestras: primer plano, mirada lateral, senderismo.
- No es un modelo de lenguaje: no tiene generacion de texto, razonamiento, codigo, tool calling, agentes ni modo thinking.
- No dispone de capacidades de vision, audio ni multilingues en el sentido de un LLM; las etiquetas en/zh se refieren a la documentacion del repositorio.

## Casos de uso

- Ilustracion de fan art del personaje: cargando el LoRA E6 a fuerza 1.0 sobre AutismMix Pony o Confetti se obtienen retratos coherentes con el diseno verificado, usando el trigger `kurea_furutachi` y los descriptores de pelo y ojos.
- Generacion de escenas narrativas: el LoRA permite situar al personaje en contextos como senderismo o interiores, cambiando la vestimenta en el prompt sin perder la identidad facial.
- Creacion de material promocional o merchandising no oficial: util para proyectos de comunidad que necesiten imagenes consistentes del personaje en formato vertical 832x1216.
- Prototipado de personajes en pipelines de difusion: sirve como ejemplo de LoRA de rango 64 con captions en prosa natural, replicable para otros personajes.
- Integracion en flujos de trabajo con diffusers: al estar en formato safetensors y libreria diffusers, se puede cargar mediante `load_lora_weights` en scripts de Python o en interfaces como Automatic1111/ComfyUI con el nodo LoRA correspondiente.
- Estudio comparativo de estilos Pony: permite evaluar como un LoRA de personaje interactua con distintos checkpoints de la familia (AutismMix Pony frente a Confetti) manteniendo el mismo prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imagenes de muestra seleccionadas de la epoca E6, que el propio autor aclara que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un LoRA sobre SDXL, el requisito lo marca el checkpoint base; un SDXL en fp16 suele requerir del orden de 8-10 GB de VRAM, pero este dato no figura en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; depende del checkpoint SDXL base sobre el que se aplique el LoRA.
- Opciones de despliegue: diffusers (libreria declarada); tambien es compatible con interfaces que cargan LoRA safetensors sobre SDXL, aunque no se mencionan explicitamente en la model card.
- Latencia y throughput: no disponible.
- Tamano del adaptador: 456.521.628 bytes para el archivo E6 recomendado; el repositorio completo ocupa 3,2 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Los pesos actuales solo funcionan con la linea AutismMix Pony; el autor advierte explicitamente de no cargarlos sobre Illustrious ni MOSS.
- El archivo sin numerar `autism_pony/kurea_furutachi.safetensors` corresponde a E7 y no es el recomendado; el archivo aconsejado es E6 (`kurea_furutachi-000006.safetensors`).
- Las leyendas estan en prosa natural y no hay token de vestimenta: si no se describe la ropa en el prompt, el resultado puede ser impredecible.
- En prompts con ojos cerrados se omite el color de ojos, segun indica la model card.
- Es una obra derivada hecha por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Licencia CreativeML OpenRAIL-M: incluye restricciones de uso aceptable y obligaciones de atribucion; conviene revisar sus terminos antes de uso comercial.
- Sin benchmarks ni evaluacion publicada; con 0 descargas y 0 likes, no hay evidencia de comunidad que valide la calidad.
- Riesgo de sobreajuste o deriva de estilo no evaluado: el entrenamiento se hizo con solo 58 imagenes y 7 epocas.
- El repositorio esta en evolucion (se anuncian futuras carpetas para WAI/Illustrious y MOSS-Image), por lo que la estructura de archivos puede cambiar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/KureaFurutachi-Lora
- Documentacion en chino del autor: ./README_zh.md (relativa al repositorio)
- Carpeta de pesos AutismMix Pony: `autism_pony/` dentro del repositorio
- Carpeta de muestras: `showcase_autism_pony/` dentro del repositorio
