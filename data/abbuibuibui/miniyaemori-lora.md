# abbuibuibui/MiniYaemori-Lora

## Resumen
MiniYaemori-Lora es un LoRA de personaje no oficial para Mini Yaemori, personaje de la serie Rent-a-Girlfriend, entrenado sobre la base AutismMix Pony (SDXL). Lo publica el usuario abbuibuibui en Hugging Face y se distribuye como archivos safetensors para la librería diffusers, con un tamano de repositorio de 3,2 GB. El modelo resuelve una tarea concreta: generar imagenes consistentes del personaje en distintos contextos, con una receta de prompt y una identidad de caption fijada (pelo largo negro, mechones azules, ojos rosas).

Es relevante ahora por su enfoque de versionado por epocas (E1-E7) y por la separacion explicita de linajes de modelo base: el autor advierte de que los pesos actuales son solo para AutismMix Pony y no deben cargarse sobre Illustrious o MOSS. Este detalle indica una maduracion practica del flujo de trabajo de LoRAs de personaje, donde el nombre del archivo y el epoca importan para la reproducibilidad.

Se trata de un modelo muy pequeno en parametros activos (LoRA de rango 64/alhpa 32) pensado para inferencia en SDXL, con zero descargas y cero likes en el momento de la consulta, lo que lo situa como un lanzamiento reciente y de nicho.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony) |
| Parametros totales | no disponible (LoRA con rango 64, alpha 32; archivo E6 de 456 494 772 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de difusion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision nativa) |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento
El modelo es un LoRA de personaje anadido a un SDXL derivado de la familia AutismMix Pony, no un modelo de difusion completo. Los pesos se organizan en la carpeta `autism_pony/`, con archivos numerados `mini-000001` a `mini-000006` (epocas E1-E6) y un `mini.safetensors` sin numerar que corresponde a E7. El autor recomienda explicitamente el archivo E6 (`autism_pony/mini-000006.safetensors`), con SHA-256 `5a527b08795badf76d0a667358b22cd6a2cc0bb16f48cb0b52f10dfb76e47f84`.

Los datos de entrenamiento indicados son 40 imagenes fijas, con repeticiones 3, 7 epocas, rango 64, alpha 32 y 280 pasos de optimizador. Las captions estan redactadas en lenguaje natural (prosa) y no hay token de activacion separado para la ropa: la indumentaria se describe en el propio prompt. La identidad de caption es pelo largo negro, mechones azules y ojos rosas; en prompts con ojos cerrados se omite el color de ojos. El prompt de activacion recomendado es: `score_9, score_8_up, score_7_up, source_anime, 1girl, solo, mini, long black hair, blue streaks, pink eyes, standing indoors, blue shirt, black skirt, looking at viewer`, con un negativo orientado a excluir los estilos source_pony/source_furry y rasgos de otros personajes.

## Capacidades
- Generacion de imagenes de personaje consistentes bajo SDXL en la linea AutismMix Pony.
- Reproduccion de la identidad del personaje: pelo largo negro con mechones azules y ojos rosas.
- Control de ropa y pose mediante descripcion en lenguaje natural en el prompt.
- Compatibilidad con prompts negativos, score tags de Pony y parametros de muestreo recomendados (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Separacion de linajes declarada: pesos actuales solo para AutismMix Pony; se anuncia soporte futuro para WAI/Illustrious en la raiz y MOSS-Image en `moss/`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision (no aplica a un LoRA de difusion).

## Casos de uso
- Generacion de arte de personaje para proyectos de fan: el LoRA permite producir ilustraciones consistentes de Mini Yaemori con la receta de prompt y los parametros recomendados, adecuado porque fija la identidad visual con un unico token de activacion (`mini`).
- Bots y avatares de comunidades: generar retratos o avatares en distintos estados de animo o vestimenta editando solo la parte de descripcion de ropa del prompt, dado que no hay token de outfit separado.
- Contenido para redes sociales o merchandising de fan: renderizar escenas con `832x1216` y el muestreador recomendado para obtener salidas repetibles, aprovechando el versionado por epocas para fijar un estilo estable.
- Integracion en pipelines de diffusers: al distribuirse en safetensors y libreria diffusers, puede cargarse desde scripts de Python o APIs de generacion de imagen en produccion.
- Estudio comparativo de tecnicas de LoRA de personaje: el repositorio documenta epocas, rango, alpha y numero de pasos, lo que permite investigar el efecto del numero de epocas en la fidelidad del personaje con un dataset pequeno de 40 imagenes.
- Control de calidad de prompts negativos: el negativo publicado permite probar y medir la supresion de rasgos indeseados (pelo marron, ojos azules, multiples personajes) en un entorno controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; al ser un LoRA sobre SDXL, la inferencia depende del modelo base SDXL cargado y de la configuracion de precision y resolucion (`832x1216` recomendado).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; no se especifica en la model card.
- Opciones de despliegue: diffusers (libreria declarada), con el LoRA E6 cargado sobre AutismMix Pony; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput: no disponibles; solo se indican parametros de muestreo (Euler a, 24 pasos, CFG 6, CLIP skip 2) sin tiempos medidos.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada; no disponible.

## Limitaciones y advertencias
- Es un producto derivado hecho por un fan; los derechos del personaje y de la obra original siguen siendo de sus titulares.
- Los pesos actuales solo son validos para AutismMix Pony; el autor advierte de no cargarlos en Illustrious ni en MOSS.
- El archivo `autism_pony/mini.safetensors` (E7) no es el recomendado; usar E6 (`mini-000006.safetensors`).
- Las dos imagenes de muestra son una seleccion de E6, no una matriz completa de evaluacion; existe riesgo de sobreajuste con solo 40 imagenes de entrenamiento.
- La licencia creativeml-openrail-m impone restricciones de uso comercial y de redistribucion segun sus terminos; conviene revisarla antes de producir contenido comercial.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada, aunque en modelos de difusion de personaje es habitual la deriva de rasgos con prompts no contemplados.
- Idiomas: la model card etiqueta en y zh, pero la interaccion con el modelo es via prompt en texto; no se documenta calidad multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de calidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/MiniYaemori-Lora
- README en chino (enlazado en la model card): ./README_zh.md (ruta relativa dentro del repositorio)
