# abbuibuibui/Iris-Lora

## Resumen

Iris-Lora es un LoRA de personaje no oficial para Iris, el personaje de *KonoSuba: God's Blessing on This Wonderful World!*, publicado por el usuario abbuibuibui en Hugging Face. No es un modelo de lenguaje, sino un adaptador de difusion para generacion de imagenes que se monta sobre modelos base de la familia Illustrious SDXL (en concreto waiIllustriousSDXL v17) y, en una segunda rama del mismo repositorio, sobre MOSS-Image. El repositorio contiene dos linajes de pesos claramente separados que no deben mezclarse: los archivos de la raiz corresponden al LoRA original WAI/Illustrious y la carpeta `moss/` contiene un LoRA entrenado sobre MOSS-Image.

El objetivo del modelo es reproducir de forma consistente la identidad visual del personaje (pelo rubio, ojos azules, coletas o trenza y adorno de uvas en el pelo) y su unico conjunto de ropa entrenado, un vestido real con escote dorado. Se distribuyen siete epocas formales etiquetadas E1-E7 para la rama Illustrious, con E6 (`iris_rE5S745-000006.safetensors`) como opcion recomendada a fuerza 0.8, y nueve epocas E1-E9 mas un archivo sin numerar asimilable a E10 para la rama MOSS, con E9 (`moss/iris-000009.safetensors`) recomendada a fuerza 1.0.

Es relevante ahora porque el ecosistema Illustrious concentra una parte importante de la generacion anime en SDXL, y los LoRA de personaje con evaluacion publicada de epocas y fuerzas son utiles para quien quiera integrar el personaje en pipelines de difusion con resultados reproducibles. El repositorio pesa 3,1 GB y acumula 244 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet y text encoders de un modelo de difusion SDXL / Illustrious; segunda rama sobre MOSS-Image |
| Parametros totales | no disponible (adaptador LoRA con rango 32 y alpha 16 en la rama Illustrious) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible; pesos en bf16 durante el entrenamiento |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m (pesos); personaje sujeto a derechos de sus titulares; uso fan no comercial |
| Formato de pesos | safetensors |
| Modelo base | waiIllustriousSDXL-v17 (rama raiz); MOSS-Image Base / MOSS Cat Tower v2 (rama `moss/`) |
| Tamano del repositorio | 3,1 GB |

## Arquitectura y entrenamiento

La rama principal es un LoRA de difusion para SDXL/Illustrious con dimension 32 y alpha 16, aplicado tanto al UNet como a los text encoders. El entrenamiento se realizo con AdamW8bit, learning rate de 1e-4 para el UNet y 5e-5 para los text encoders, precision bf16 y buckets de 1024. El dataset consta de 40 imagenes fijas con captions del tipo `iris_konosuba, iris_konosuba_royal_dress, ...`, `keep_tokens=2` y repeticiones 4. Se planificaron siete epocas; un reanudamiento del entrenamiento produjo las epocas formales E5-E7 bajo el prefijo `iris_rE5S745`.

La rama `moss/` es un linaje distinto entrenado sobre MOSS-Image Base en bf16, con imagenes de muestra renderizadas sobre MOSS Cat Tower v2. Sus pesos van de `iris-000001` a `iris-000009` (E1-E9) y un `moss/iris.safetensors` sin numerar que corresponde a E10. El archivo E9 ocupa 148.760.384 bytes. No hay innovaciones de decodificacion ni atencion: es un adaptador de estilo/personaje convencional, y su valor tecnico esta en la evaluacion comparativa publicada de epocas y fuerzas.

## Capacidades

- Generacion de imagenes de personaje anime con identidad consistente mediante el token `iris_konosuba`.
- Reproduccion del atuendo entrenado mediante el token `iris_konosuba_royal_dress` (unico conjunto de ropa del dataset, 40/40 imagenes).
- Control de fuerza del adaptador: 0.8 recomendado en la rama Illustrious y 1.0 en la rama MOSS.
- Compatibilidad con prompts en ingles y chino.
- Estilos de encuadre variados segun la evaluacion publicada: retrato frontal, tres cuartos, perfil, cuerpo entero, sentada, fondo simple y escena compleja nocturna.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio; su unica funcion es la sintesis de imagen condicionada por texto.

## Casos de uso

- Ilustracion de fan art de KonoSuba: el LoRA mantiene la identidad de Iris (pelo rubio, ojos azules, adorno de uvas) a fuerza 0.8, lo que permite generar variaciones de encuadre sin perder el parecido.
- Creacion de hojas de personaje: combinando los encuadres de retrato, tres cuartos y perfil documentados en la evaluacion, se pueden producir vistas coherentes para fichas de referencia.
- Escenas narrativas con fondo complejo: la evaluacion incluye una escena nocturna compleja, de modo que el adaptador tolera prompts de entorno elaborados sin degradar el personaje.
- Integracion en pipelines de difusion con `diffusers`: al ser un LoRA en safetensors con `library_name: diffusers`, se puede cargar y descargar dinamicamente en servicios de generacion bajo demanda.
- Pruebas de vestuario alternativo: aunque el unico atuendo entrenado es el vestido real, se pueden forzar otras prendas con prompts explicitos, asumiendo que el vestido tiende a filtrarse si no se indica lo contrario.
- Prototipado de personajes para proyectos derivados no comerciales: la licencia OpenRAIL-M permite uso fan, util para maquetas y pruebas de concepto antes de encargar arte definitivo.
- Evaluacion comparativa de epocas: el repositorio publica una matriz de 10 escenas por fuerzas 0.4/0.6/0.8/1.0, util para estudiar el efecto de la fuerza del LoRA en la fidelidad del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye evaluaciones cualitativas (rondas 1 y 3 con imagenes de retrato, tres cuartos, perfil, cuerpo entero, sentada, fondo simple, escena compleja, sin atuendo y sin trigger), pero no metricas numericas como FID, CLIP score o similitud facial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al montarse sobre SDXL/Illustrious, el consumo depende del modelo base y del sampler, no del LoRA, que anade una sobrecarga minima.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base SDXL/Illustrious requiere GPUs con memoria suficiente para difusion a 1024 px, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; depende del modelo base y de la cuantizacion empleada, no del adaptador.
- Opciones de despliegue: `diffusers` (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. Los parametros de muestreo documentados son Euler a, 28 pasos, CFG 4.5, CLIP skip 2 y lienzo 832x1216 para la rama Illustrious, y Euler, 50 pasos, CFG 3, shift 5 y SLG skip 22/24/26 sobre lienzo 1088x1456 para la rama MOSS.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Iris-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 / MOSS-Image | rango 32, alpha 16 (rama Illustrious) | no aplica | creativeml-openrail-m | Hugging Face y ModelScope |
| LoRA de personaje generico para Illustrious | LoRA de personaje | Illustrious SDXL | no disponible | no aplica | variable | Hugging Face |
| LoRA de personaje para Pony Diffusion | LoRA de personaje | Pony Diffusion | no disponible | no aplica | variable | Hugging Face |
| LoRA de estilo para SDXL | LoRA de estilo | SDXL | no disponible | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada; la comparacion se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Solo existe un token de atuendo (`iris_konosuba_royal_dress`); cualquier otra ropa requiere prompts explicitos y el vestido real tiende a filtrarse si no se especifica.
- Las dos ramas del repositorio no son intercambiables: cargar los pesos de `moss/` sobre WAI Illustrious o reutilizar la receta de prompt de WAI en MOSS produce resultados incorrectos.
- En la rama MOSS no deben usarse `score_9`, `masterpiece` ni la cadena de tags de WAI, ni apilar un LoRA de estilo.
- Riesgo de sobreajuste al unico atuendo y a las 40 imagenes del dataset, con posible perdida de diversidad en poses o expresiones no cubiertas.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso; el personaje sigue siendo propiedad de sus titulares y la model card indica uso fan no comercial.
- No hay resultados de benchmarks cuantitativos que permitan estimar fidelidad o calidad de forma objetiva.
- El modelo esta pensado para la familia Illustrious/MOSS; su comportamiento en otras bases SDXL no esta documentado.
- Riesgo de alucinacion visual en el sentido de generar detalles del personaje o del vestido no presentes en el dataset, especialmente a fuerzas altas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Iris-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/Iris-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/Iris-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/Iris-Dataset
- Notas de evaluacion: `evaluation/横向测评记录.md` dentro del repositorio
- README en chino: `README_zh.md` dentro del repositorio
