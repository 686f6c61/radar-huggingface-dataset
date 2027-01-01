# abbuibuibui/MomijiHozuki-Lora

## Resumen

MomijiHozuki-Lora es un LoRA de personaje no oficial para SDXL, entrenado sobre la linea AutismMix Pony, que representa a Momiji Hozuki del anime *Onii-chan wa Oshimai!*. Lo publica el usuario abbuibuibui en Hugging Face y su funcion es inyectar la identidad visual del personaje (pelo corto marron, cintas azules, ojos rojos) en checkpoints de la familia Pony/SDXL sin reentrenar el modelo base.

Es un adaptador de bajo rango (rank 64, alpha 32) entrenado con 60 imagenes fijas y 7 epocas sobre AutismMix Pony, con 308 pasos de optimizador. Su relevancia es acotada: se trata de un recurso de nicho para generacion de imagenes de personaje, no de un modelo de lenguaje, y el repositorio solo contiene por ahora los pesos de la linea AutismMix Pony.

El repositorio ocupa 3.2 GB e incluye checkpoints intermedios (E1 a E7). El autor recomienda explicitamente el checkpoint E6 (`autism_pony/momiji-000006.safetensors`) con fuerza 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony, U-Net de difusion) |
| Parametros totales | no disponible (adaptador LoRA; rank 64, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos safetensors de precision completa del adaptador) |
| Idiomas soportados | en, zh (etiquetas de la model card; aplica a prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje para modelos de difusion SDXL de la familia Pony, que se aplica como adaptador sobre la U-Net del modelo base. El entrenamiento se realizo sobre AutismMix Pony con 60 imagenes fijas (stills), 2 repeticiones, 7 epocas, rank 64 y alpha 32, lo que suma 308 pasos de optimizador. Las imagenes de muestra se generaron con AutismMix Confetti.

Las leyendas de entrenamiento son prosa en lenguaje natural, y la identidad del personaje se describe con los atributos "short brown hair, blue hair ribbons, red eyes". No existe un token de vestuario separado: la ropa se describe en el prompt. El autor indica que los archivos de las lineas WAI/Illustrious y MOSS-Image se anadiran mas adelante en la raiz y en `moss/`, respectivamente, y advierte de que los pesos actuales no deben cargarse en Illustrious ni en MOSS.

## Capacidades

- Generacion de imagenes de personaje: reproduce la identidad de Momiji Hozuki (pelo corto marron, cintas azules, ojos rojos) sobre checkpoints Pony/SDXL.
- Control de pose y escena mediante prompt en lenguaje natural (por ejemplo, "sitting indoors, school uniform, looking at viewer").
- Soporte de prompt negativo detallado para evitar confusion con otros personajes (se listan rasgos como "twintails", "pink hair tips", "golden eyes").
- Receta de muestreo documentada: 832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2.
- Prompts con ojos cerrados: se omite el color de ojos en el prompt.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto: es un adaptador de difusion.

## Casos de uso

- Generacion de fan art del personaje: aplicar el LoRA sobre AutismMix Pony con el trigger `momiji` y los atributos de identidad para obtener ilustraciones consistentes del personaje en distintas poses y escenarios.
- Ilustracion de uniforme escolar: usar la receta recomendada (E6 a 1.0) con prompts de "school uniform" para producir imagenes de referencia del personaje en su entorno cotidiano.
- Creacion de hojas de personaje: variar prompts de pose ("looking aside", "sitting") manteniendo la identidad para generar un conjunto de referencias visuales coherentes.
- Prototipado de escenas para proyectos de fan: combinar el LoRA con prompts de escenario (interiores, exteriores) para bocetos rapidos antes de un render mas cuidado.
- Pruebas de compatibilidad de checkpoints Pony: evaluar como se comporta el adaptador sobre distintos derivados de la familia Pony (el autor lo valido sobre AutismMix Pony y mostro resultados en AutismMix Confetti).
- Educacion y demostracion tecnica: ejemplo practico de entrenamiento de LoRA de personaje con un dataset pequeno (60 imagenes) y receta reproducible para talleres de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta tres imagenes de muestra de E6 a fuerza 1.0 y no presenta una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; al ser un LoRA sobre SDXL, los requisitos son los del checkpoint base SDXL/Pony (tipicamente 8-12 GB en fp16 segun resolucion y optimizaciones).
- GPU recomendadas: no indicadas por el autor; por la naturaleza del modelo base, GPU consumer de gama alta (por ejemplo, RTX 3090/4090) o GPU de datacenter (A100, H100) son adecuadas.
- Cabe en GPU consumer: si, sujeto a los requisitos del checkpoint SDXL base, que no se detallan en la informacion disponible.
- Opciones de despliegue: `diffusers` (libreria declarada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponibles.
- Tamano del archivo recomendado (E6): 456.496.396 bytes; SHA-256 `eb814a53073f4cf1ccf1d14234a66f5307698b51eb4a0ad89933a6c2c58ade9b`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos actuales son solo de la linea AutismMix Pony; el autor advierte de que no deben cargarse en Illustrious ni en MOSS.
- Checkpoint recomendado: usar E6 (`autism_pony/momiji-000006.safetensors`) a fuerza 1.0; el archivo sin numerar `autism_pony/momiji.safetensors` corresponde a E7 y no es el recomendado.
- Dataset pequeno: 60 imagenes fijas y 7 epocas; el riesgo de sobreajuste a las poses y escenas del dataset es plausible, aunque no se documenta.
- Sin matriz de evaluacion: solo hay tres imagenes de muestra, por lo que la generalizacion a otras poses, angulos o estilos no esta verificada.
- Derechos de propiedad intelectual: es un derivado no oficial hecho por fans; los derechos del personaje y de la obra original permanecen en sus titulares.
- Licencia: CreativeML OpenRAIL-M impone restricciones de uso (incluidas clausulas de uso responsable); revisar los terminos antes de un uso comercial.
- Sin datos de sesgo ni de alucinacion: no aplica en el sentido de modelos de lenguaje, pero no hay informacion sobre sesgos visuales del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/MomijiHozuki-Lora
- README en chino citado en la model card: `./README_zh.md` (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
