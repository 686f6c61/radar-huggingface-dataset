# abbuibuibui/AsahiOhka-Lora

## Resumen

AsahiOhka-Lora es un LoRA de personaje no oficial para Asahi Ohka, personaje de la serie *Onii-chan wa Oshimai!*, entrenado sobre el modelo base AutismMix Pony (una linea derivada de SDXL orientada a estilo Pony). Lo publica el usuario `abbuibuibui` en Hugging Face bajo licencia CreativeML OpenRAIL-M. El repositorio ocupa 3,2 GB y actualmente solo contiene pesos de la linea AutismMix Pony, ubicados en la carpeta `autism_pony/`, con la advertencia explicita de no cargarlos sobre Illustrious ni MOSS-Image.

La utilidad practica del modelo es la generacion de imagenes de este personaje con prompts de identidad concretos (pelo castano claro, coleta lateral, ojos verdes). Se trata de un LoRA de rango 64, entrenado durante 7 epocas sobre 60 imagenes fijas con 2 repeticiones, lo que da 308 pasos de optimizador. Incluye etiquetas en ingles y chino, y el autor proporciona recetas de prompt positivo y negativo, asi como la version recomendada (epoch E6, peso 1.0).

Es relevante ahora como ejemplo de publicacion comunitaria de LoRA de personaje sobre SDXL: el repositorio documenta el linaje del modelo base, las huellas SHA-256 del archivo recomendado y los parametros de generacion usados en las imagenes de muestra, algo poco habitual en este tipo de derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony) |
| Parametros totales | no disponible (LoRA con rango 64 y alpha 32) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusion texto-imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el archivo recomendado pesa 456496708 bytes) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre AutismMix Pony, un checkpoint SDXL ajustado con la estetica de Pony Diffusion. La red LoRA tiene rango 64 y alpha 32, y se aplica sobre los modulos de atencion y proyeccion del UNet. El repositorio emplea `diffusers` como libreria declarada y contiene los pesos en la carpeta `autism_pony/`, con archivos numerados `asahi_oka-000001` a `asahi_oka-000006` (epochs E1 a E6) y un `asahi_oka.safetensors` sin numerar que corresponde a E7 y no es el recomendado.

El entrenamiento se realizo con 60 imagenes fijas, 2 repeticiones, 7 epochs y 308 pasos de optimizador. Las leyendas se escribieron en prosa de lenguaje natural, sin token especifico para la ropa: la descripcion de prendas debe hacerse en el prompt. La identidad del personaje se asocia a los rasgos "light brown hair, side ponytail, green eyes". El autor recomienda cargar el archivo E6 a peso 1.0. Las imagenes de muestra se generaron con AutismMix Confetti a 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se documentan datos adicionales sobre composicion del dataset, RLHF o tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de imagenes fotorrealizadasy de estilo anime de un unico personaje concreto (Asahi Ohka) condicionada por prompt textual.
- Control de apariencia mediante descriptores de identidad: pelo castano claro, coleta lateral y ojos verdes.
- Variacion de vestuario mediante prompt (uniforme escolar, sudadera con capucha de rana, bata de laboratorio, entre otros ejemplos de la galeria).
- Variacion de encuadre y pose (plano medio, mirada hacia un lado, vista de frente) y de fondo (interior, etc.).
- Cambio de expresion y omision de color de ojos cuando se ocultan los ojos en el prompt.
- Soporte de prompts negativos para excluir estilos indeseados (source_pony, source_furry, monochrome, etc.) y atributos de otros personajes.
- Compatibilidad con la libreria diffusers y con los formatos de pesos safetensors.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad de entrada.

## Casos de uso

- Generacion de arte de fan aficionado de Asahi Ohka: el LoRA reproduce la identidad del personaje con un prompt corto (`asahi_oka, light brown hair, side ponytail, green eyes`) sobre AutismMix Pony o Confetti, lo que permite obtener ilustraciones coherentes sin ajuste adicional.
- Produccion de visuales para ficcion y dojinshi: con prompts de vestuario libre (uniforme, sudadera, bata) y encuadres variados se pueden ilustrar escenas de una historia manteniendo consistencia de personaje entre paginas.
- Creacion de hojas de personaje: ejecutar el LoRA con varias expresiones y poses a 832x1216 para generar una galeria de referencia del personaje, como las cuatro imagenes seleccionadas por el autor.
- Prototipado de ilustraciones para merchandising personal: usar el LoRA para explorar variantes de vestuario y pose antes de encargar arte definitivo, con la ventaja de que los pesos estan documentados y verificables por SHA-256.
- Integracion en pipelines de diffusers en Python: el formato safetensors y la libreria `diffusers` permiten cargar el adaptador junto con el base AutismMix Pony y automatizar lotes de imagenes con semillas y prompts fijos.
- Evaluacion comparativa de LoRA sobre SDXL: el repositorio ofrece una linea de 7 checkpoints por epoch (E1-E7) con el recomendado identificado, util para estudiar sobreajuste y estabilidad de adaptadores de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta los parametros de generacion de las imagenes de muestra (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) y los metadatos de entrenamiento (60 imagenes, 2 repeticiones, 7 epochs, rango 64, alpha 32, 308 pasos). No hay tablas comparativas ni metricas cuantitativas de fidelidad o calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica. Al ser un LoRA sobre SDXL, se requiere cargar el checkpoint base AutismMix Pony (del orden de 6-7 GB en precision fp16) mas el adaptador; no hay mediciones oficiales en la ficha.
- El adaptador recomendado pesa 456 MB, por lo que el coste adicional de memoria del LoRA es reducido.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para SDXL en general se suelen usar GPUs NVIDIA con 8-24 GB de VRAM, aunque este dato no consta en la ficha del modelo.
- Cabe en GPU de consumo: no confirmado por el autor; no se documenta.
- Opciones de despliegue: libreria `diffusers` (declarada en la model card). No se documentan vLLM, llama.cpp, Ollama, TGI ni otros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. En la ficha no hay referencias a otros LoRA de personaje ni a otros checkpoints de la misma linea mas alla de AutismMix Pony y AutismMix Confetti, que son los modelos base, no alternativas.

## Limitaciones y advertencias

- Los pesos incluidos solo corresponden a la linea AutismMix Pony; el autor advierte explicitamente de no cargarlos sobre Illustrious ni MOSS-Image. Los archivos para esas lineas se publicaran mas adelante.
- El archivo `autism_pony/asahi_oka.safetensors` (E7 sin numerar) no es el recomendado; la version recomendada es E6 con peso 1.0.
- No hay token especifico para la ropa: el vestuario debe describirse en el prompt.
- Riesgo de sobreajuste plausible con 60 imagenes y 7 epochs, no evaluado por el autor; el repositorio no incluye una matriz completa de evaluacion.
- Licencia CreativeML OpenRAIL-M con restricciones de uso: incluye prohibiciones sobre usos ilicitos o daninos y requisitos de atribucion; conviene revisar el texto completo antes de uso comercial.
- El modelo es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra pertenecen a sus titulares.
- Riesgo de alucinacion no aplicable en el sentido de generacion textual, pero si en fidelidad visual: el LoRA puede producir atributos incorrectos del personaje fuera del rango de prompts documentado.
- Idiomas declarados en y zh; el soporte de prompts en otros idiomas no esta garantizado por la ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad ni de resultados reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/AsahiOhka-Lora
- README en chino referenciado en la model card: `README_zh.md` en el mismo repositorio
- Modelo base AutismMix Pony: no disponible (sin enlace directo en la informacion proporcionada)
- Modelo AutismMix Confetti (usado para las imagenes de muestra): no disponible (sin enlace directo en la informacion proporcionada)
