# abbuibuibui/AbelNordley-Lora

## Resumen

AbelNordley-Lora es un LoRA de personaje para modelos de difusion Stable Diffusion XL (SDXL), entrenado sobre la linea AutismMix Pony, que reproduce al personaje Abel Nordley de la obra *Shiro Seijo to Kuro Bokushi*. Lo publica el usuario abbuibuibui en Hugging Face como derivado no oficial y sin animo de lucro, y su proposito es permitir la generacion consistente de este personaje concreto en flujos de generacion de imagenes basados en diffusers.

El repositorio ocupa 3,2 GB y contiene unicamente pesos de la linea AutismMix Pony bajo el directorio `autism_pony/`; el autor advierte explicitamente de que estos archivos no deben cargarse sobre modelos Illustrious ni MOSS, y que las variantes para esas familias se publicaran mas adelante. El archivo recomendado es `autism_pony/abel_nordley-000006.safetensors` (epoch E6, 456.493.748 bytes, SHA-256 `e58f46b858b416feffb5263527a8e937805f7461ff8a279fafbbb4b14714f32f`), pensado para usarse a fuerza 1.0.

No es un modelo de lenguaje: es un adaptador de difusion de bajo rango (LoRA, rango 64 / alpha 32) orientado a la generacion de imagenes de un personaje de anime con identidad visual fija (pelo rubio, ojos azules), etiquetado para los idiomas ingles y chino y distribuido bajo licencia CreativeML OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, linea AutismMix Pony; rango 64, alpha 32 |
| Parametros totales | no disponible (peso del archivo E6: 456.493.748 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, chino |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (compatible con la libreria diffusers) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje entrenado sobre el modelo base AutismMix Pony (derivado de SDXL orientado a anime). El adaptador tiene rango 64 con alpha 32 y se entreno con 51 imagenes fijas, 3 repeticiones por imagen, 7 epocas y un total de 350 pasos de optimizador. Las leyendas (captions) estan escritas en prosa en lenguaje natural, sin token especifico de vestuario: la ropa debe describirse en el prompt. La identidad del personaje se ancla a las etiquetas de caption "blonde hair" y "blue eyes", y en prompts con ojos cerrados se omite el color de ojos.

El autor publica varias checkpoints por epoca (E1 a E6 con nombres numerados y E7 como archivo sin numerar `abel_nordley.safetensors`) y recomienda usar E6 a fuerza 1.0. Las imagenes de muestra se generaron con AutismMix Confetti a 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se documenta en la informacion disponible ni el dataset completo, ni la metodologia de regularizacion, ni si se aplico ningun proceso de ajuste posterior.

## Capacidades

- Generacion de imagenes de personaje: reproduce a Abel Nordley con identidad visual consistente (pelo rubio, ojos azules) sobre modelos de la linea AutismMix Pony.
- Control de encuadre y pose mediante prompt: el autor muestra ejemplos de plano medio, perfil, mirada hacia otro lado y torso superior con ropa pastoral.
- Descripcion de vestuario por prompt en lenguaje natural (robe negro de pastor, collar con cruz), sin token dedicado de outfit.
- Estilo anime derivado del modelo base Pony (anime source), con capacidad de excluir estilos no deseados mediante prompt negativo (source_pony, source_furry, monochrome).
- Soporte multilingue limitado a ingles y chino en las etiquetas y documentacion; los prompts de muestra estan en ingles.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision ni audio: es un adaptador de difusion, no un modelo de lenguaje.

## Casos de uso

- Generacion de ilustraciones de fan art: el LoRA permite obtener imagenes consistentes de Abel Nordley con prompts cortos que incluyen `abel_nordley, blonde hair, blue eyes`, adecuado para ilustradores que quieren variaciones de pose y encuadre sin reentrenar.
- Creacion de fichas de personaje para proyectos narrativos: con 51 imagenes de referencia y una identidad anclada a pelo y ojos, el adaptador sirve para producir retratos de perfil, plano medio y cuerpo entero coherentes entre si.
- Prototipado de escenas para webcomics o novelas visuales: combinando el token del personaje con prompts de vestuario (robe negro, collar con cruz) se pueden generar bocetos de escena con la indumentaria del personaje.
- Pruebas de comparacion de checkpoints: el repositorio incluye E1 a E7, lo que permite evaluar la evolucion del sobreajuste y elegir la epoca que mejor equilibra fidelidad y flexibilidad (el autor recomienda E6).
- Integracion en pipelines de diffusers: al tratarse de un archivo safetensors compatible con la libreria diffusers y con la familia AutismMix Pony, puede cargarse en flujos programaticos de generacion por lotes.
- Experimentacion academica con LoRA de personajes: el caso documenta un entrenamiento de 350 pasos con rango 64 y 51 imagenes, util como referencia reproducible para estudiar el efecto del rango y las repeticiones en adaptadores de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta tres imagenes de muestra seleccionadas de E6, que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL, la inferencia depende del modelo base AutismMix Pony (tipicamente 8-12 GB en precision mixta con optimizaciones de atencion, aunque el dato no esta confirmado en la documentacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; depende del modelo base SDXL sobre el que se aplique el adaptador.
- Opciones de despliegue: libreria diffusers (indicada en las etiquetas del repositorio); otras opciones como ComfyUI o Automatic1111 no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible; el autor solo indica los parametros de muestreo usados para las imagenes de muestra (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbelNordley-Lora (este modelo) | LoRA de personaje sobre SDXL / AutismMix Pony | rango 64, alpha 32; archivo E6 de 456 MB | no aplica | CreativeML OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| Alternativas de LoRA de personaje para SDXL | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos base SDXL / Pony | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el autor advierte de que los pesos actuales son solo de la linea AutismMix Pony y no deben cargarse sobre Illustrious ni MOSS; las variantes para esas familias aun no estan publicadas.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso (uso responsable, prohibicion de fines discriminatorios o ilegales) y conviene revisar sus condiciones antes de un uso comercial.
- Obra derivada no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares; el repositorio es un derivado hecho por fans, lo que limita su explotacion comercial.
- Riesgo de sobreajuste y de fuga de estilo: con 51 imagenes y 7 epocas existen 7 checkpoints, y el autor solo recomienda E6, lo que sugiere que otras epocas pueden degradar calidad o flexibilidad.
- Dependencia del modelo base: la calidad final depende de AutismMix Pony (y de AutismMix Confetti para las muestras), no solo del LoRA.
- Cobertura de idiomas limitada a ingles y chino en etiquetas y documentacion; los prompts de muestra estan en ingles.
- Sin datos de evaluacion: no hay benchmarks ni matriz de evaluacion completa, solo tres imagenes seleccionadas.
- Sin soporte de texto, codigo, razonamiento, tool calling ni agentes: es un adaptador de difusion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/AbelNordley-Lora
- README en chino (referenciado en la model card): ./README_zh.md (ruta interna del repositorio)
- Repositorio de pesos: directorio `autism_pony/` dentro del repositorio de Hugging Face
- Imagenes de muestra: directorio `showcase_autism_pony/` dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
