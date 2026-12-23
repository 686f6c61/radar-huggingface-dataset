# abbuibuibui/Myu-Lora

## Resumen

Myu-Lora es un LoRA de personaje no oficial para Myu, personaje de la serie *Arifureta: From Commonplace to World's Strongest*, desarrollado por el usuario abbuibuibui. Se trata de un adaptador de bajo rango entrenado sobre el modelo base AutismMix Pony (una variante de SDXL orientada a estilos anime), no de un modelo de lenguaje ni de un modelo completo: su funcion es incorporar la apariencia concreta del personaje a un pipeline de generacion de imagenes con diffusers.

El repositorio contiene unicamente la linea AutismMix Pony, con los pesos bajo el directorio `autism_pony/`. El autor indica que los archivos de WAI/Illustrious y MOSS-Image se anadiran mas adelante en otros directorios, y advierte explicitamente de que estos pesos no deben cargarse sobre Illustrious ni MOSS. El archivo recomendado es `autism_pony/myu-000006.safetensors` (epoca E6) a fuerza 1.0, con un tamano de 456 MB.

Es relevante ahora porque ejemplifica el flujo habitual de personalizacion de modelos de difusion mediante LoRA: un adaptador pequeno (rango 64, alfa 32) que se aplica sobre un checkpoint SDXL/Pony existente sin necesidad de reentrenar el modelo base, y que se distribuye con receta de prompt, prompts negativos y ejemplos de salida verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea Pony / AutismMix Pony) |
| Parametros totales | no disponible (adaptador LoRA, rango 64 / alfa 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (`autism_pony/myu-000006.safetensors`, 456508540 bytes) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alfa 32 entrenado sobre AutismMix Pony, un checkpoint de la familia SDXL con estetica Pony. El entrenamiento se realizo con 61 imagenes fijas (stills), 2 repeticiones por imagen y 7 epocas, lo que equivale a aproximadamente 214 pasos de optimizador. Las leyendas (captions) se redactaron en prosa en lenguaje natural, sin token de activacion especifico para la ropa: la vestimenta se describe directamente en el prompt.

El repositorio incluye varias epocas exportadas: `myu-000001` a `myu-000006` corresponden a E1-E6, y el archivo sin numerar `autism_pony/myu.safetensors` corresponde a E7, que el autor marca como no recomendado. La version recomendada es E6 a fuerza 1.0, con hash SHA-256 `104538ec5b9b3cea23c7f9271fbcd37a91a7ce00a5d1a82a2d1140383acb4329`. La receta de generacion documentada es 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generacion de imagenes de personaje: reproduce la apariencia verificada de Myu (pelo largo azul claro, ojos verdes, orejas con aleta) en distintos encuadres y escenas.
- Control de encuadre y pose mediante prompt: close-up, perfil, mirando hacia otro lado, mirando hacia arriba, escena nocturna, escena de mar.
- Control de vestuario por descripcion textual: el autor confirma que no existe token de ropa separado; se describe en el prompt (por ejemplo, vestido blanco).
- Compatibilidad con el ecosistema diffusers y con checkpoints de la linea Pony/AutismMix.
- Soporte de prompts negativos especificos para evitar rasgos de otros personajes (pelo blanco corto, parche negro, cuernos de dragon, orejas de conejo, etc.).
- Capacidades multilingues limitadas a la documentacion (ingles y chino); el prompt de generacion se documenta en ingles.

## Casos de uso

- Ilustracion de fan art consistente: aplicar el LoRA a fuerza 1.0 sobre AutismMix Pony permite generar imagenes del personaje con rasgos estables (color de pelo, ojos y orejas) sin necesidad de describir cada detalle en el prompt.
- Generacion de variaciones de escena: con la receta documentada (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) se pueden producir escenas de playa, nocturnas o interiores manteniendo la identidad del personaje.
- Prototipado de personajes para proyectos derivados: el LoRA sirve como base para explorar disenos de vestuario y encuadres antes de encargar arte final.
- Integracion en pipelines de diffusers: al ser un adaptador safetensors cargable con la libreria diffusers, se puede incorporar en scripts de generacion por lotes o en servicios de generacion de imagenes.
- Comparacion de epocas: el repositorio incluye E1-E7, lo que permite evaluar el sobreajuste y elegir la epoca con mejor equilibrio entre fidelidad y flexibilidad (el autor recomienda E6).
- Documentacion de referencia para entrenamiento de LoRA de personaje: el repositorio detalla numero de imagenes, repeticiones, epocas, rango y pasos, lo que lo convierte en un ejemplo reproducible de configuracion de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta 8 imagenes de muestra seleccionadas de E6, que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un LoRA sobre SDXL, los requisitos son los del checkpoint base AutismMix Pony; el adaptador anade solo 456 MB de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del checkpoint base SDXL sobre el que se aplique.
- Opciones de despliegue: diffusers (libreria declarada en el repositorio). No se documentan otras opciones como ComfyUI, A1111 o llama.cpp (este ultimo no aplica a modelos de difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los pesos actuales solo son validos para la linea AutismMix Pony; el autor advierte de que no deben cargarse sobre Illustrious ni MOSS.
- El archivo `autism_pony/myu.safetensors` (E7) no es el recomendado; usar E6 a fuerza 1.0.
- Las 8 imagenes de muestra son una seleccion, no una evaluacion exhaustiva; el comportamiento en otros estilos o encuadres no esta verificado.
- Riesgo de aparicion de rasgos de otros personajes si no se usa el prompt negativo documentado.
- No existe token de activacion para la ropa; si no se describe la vestimenta en el prompt, el resultado puede ser inconsistente.
- Licencia creativeml-openrail-m: incluye restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de uso en produccion.
- Es un derivado no oficial hecho por fans; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- Idiomas documentados limitados a ingles y chino.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Myu-Lora
- README en chino (referenciado en la model card): ./README_zh.md (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
