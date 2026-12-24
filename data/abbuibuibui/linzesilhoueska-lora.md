# abbuibuibui/LinzeSilhoueska-Lora

## Resumen

Linze Silhoueska LoRA es un adaptador de bajo rango (LoRA) para modelos de difusion de imagenes basados en SDXL, concretamente entrenado sobre el refinamiento AutismMix Pony. Lo desarrolla el usuario abbuibuibui como derivado no oficial del personaje Linze Silhoueska de la serie *In Another World With My Smartphone*.

El modelo resuelve un problema acotado: incorporar de forma fiable la identidad visual del personaje (pelo plateado corto, ojos verdes y diadema morada) a un pipeline de generacion de imagenes mediante `diffusers`, sin necesidad de reentrenar el modelo base. Es relevante ahora principalmente para quienes construyen flujos de ilustracion anime con la estirpe Pony de SDXL y necesitan un token de personaje controlable.

El repositorio ocupa 3,2 GB y contiene unicamente los pesos de la estirpe AutismMix Pony en la carpeta `autism_pony/`. No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento ni codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, estirpe AutismMix Pony |
| Parametros totales | No disponible (rank 64 / alpha 32; fichero recomendado de 456.510.908 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 32 acoplado a un modelo base SDXL de la linea AutismMix Pony. El entrenamiento se realizo sobre 64 imagenes fijas (stills), con 2 repeticiones por imagen, durante 7 epocas, lo que arrojo 322 pasos de optimizacion. Las leyendas de entrenamiento son prosa en lenguaje natural: la ropa se describe en el prompt y no existe un token de vestuario independiente. Los prompts con ojos cerrados omiten el color de ojos.

El repositorio incluye puntos de control numerados `linze_silhoueska-000001` a `linze_silhoueska-000006`, correspondientes a las epocas E1 a E6, mas un fichero sin numerar `autism_pony/linze_silhoueska.safetensors` que corresponde a E7 y no es el recomendado. El fichero recomendado es E6 (`autism_pony/linze_silhoueska-000006.safetensors`) con fuerza 1.0 y SHA-256 `edbf52f0b3491fc80c36e5735c587080308c44bb4783faa4b38b6ac085173571`. La receta verificada de muestreo es 832x1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2. El token disparador es `linze_silhoueska`, acompanado de los descriptores `short silver hair, green eyes, purple headband`.

## Capacidades

- Generacion de imagenes de personaje anime con identidad visual consistente, condicionada por el token `linze_silhoueska`.
- Control de atributos mediante prompt en lenguaje natural (pelo, ojos, diadema, ropa, encuadre, iluminacion).
- Prompt negativo especifico para evitar deriva a otros estilos o personajes (`source_pony, source_furry, monochrome, greyscale, 1boy, male, multiple girls, long silver hair, blonde hair, heterochromia...`).
- Soporte de prompts bilingues en ingles y chino segun los idiomas declarados.
- Compatibilidad con la libreria `diffusers` y con la estirpe AutismMix Pony (los showcases se renderizaron en AutismMix Confetti).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de difusion puramente visual.

## Casos de uso

- Ilustracion de fan art del personaje: cargar el adaptador en un pipeline SDXL de la estirpe Pony con el token disparador y generar retratos con la receta E6 a 1.0 (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2). Es adecuado porque el entrenamiento se hizo especificamente sobre captions descriptivas en prosa.
- Generacion de variantes de vestuario: al no existir token de vestuario, basta con describir la prenda en el prompt para obtener cambios, lo que permite bajar la priors del entrenamiento hacia escenas nuevas.
- Creacion de hojas de personaje para produccion derivada (fan comics, novelas visuales): la fijacion de color de pelo, ojos y diadema mediante descriptores reduce la deriva entre generaciones.
- Integracion en pipelines de `diffusers` para lotes automatizados: el formato safetensors y la estructura de pesos LoRA permiten cargar y descargar el adaptador en memoria sin duplicar el modelo base.
- Prototipado de historias ilustradas con prompts en ingles o chino: los dos idiomas declarados cubren los flujos de trabajo de los autores de la comunidad.
- Evaluacion comparativa de epocas: al publicarse E1 a E7, es posible replicar la comparacion de puntos de control para elegir la que mejor fidelidad aporta antes de fijar E6 en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica dos imagenes seleccionadas como showcase de E6 (rostro tranquilo y capa morada) y aclara explicitamente que no constituyen una matriz de evaluacion completa. Tampoco se publican metricas objetivas como FID, CLIP score o similitud de personaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador pesa 456.510.908 bytes (unos 457 MB), pero la carga exige el modelo base SDXL subyacente; el pico de memoria dependera de ese base y de la resolucion de generacion (832x1216 en los showcases).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se especifica que quepa o no en tarjetas de consumo.
- Opciones de despliegue: `diffusers` (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponible; solo se documenta la configuracion de 24 pasos en Euler a, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linze Silhoueska LoRA (abbuibuibui) | LoRA de personaje | AutismMix Pony (SDXL) | 832x1216 en showcases | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| AutismMix Confetti | Checkpoint base | SDXL Pony | no disponible | no disponible | Referenciado en la model card como base de render |
| Otros LoRA de personaje de la estirpe Pony | LoRA de personaje | SDXL Pony | no disponible | variable | no disponible |

No se dispone de datos de benchmarks ni de pesos, tamaños o licencias verificables de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene la estirpe AutismMix Pony: no cargar estos ficheros en Illustrious ni en MOSS, segun advierte el autor.
- El fichero sin numerar `autism_pony/linze_silhoueska.safetensors` corresponde a E7 y no es el recomendado; usar E6 a 1.0.
- Entrenamiento con solo 64 imagenes fijas: la generalizacion a poses, angulos o vestuarios muy alejados del conjunto de datos puede degradarse.
- Riesgo de deriva hacia otros estilos o personajes si se omite el prompt negativo recomendado.
- Es un derivado no oficial hecho por fans; los derechos del personaje y de la obra original permanecen en sus titulares, lo que limita el uso comercial.
- Licencia CreativeML OpenRAIL-M: incluye restricciones de uso derivadas de la propia licencia; conviene revisarlas antes de cualquier despliegue productivo.
- No se publican benchmarks ni tiempos de inferencia, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado en la metadata de Hugging Face: el soporte de la comunidad y la trazabilidad de uso son minimos.
- La evaluacion publicada se limita a dos imagenes showcase, lo que no permite estimar la tasa de fallos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/LinzeSilhoueska-Lora
- Documentacion en chino referenciada en la model card: ./README_zh.md (relativa al repositorio)
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Paper de LoRA (referencia tecnica): https://arxiv.org/abs/2106.09685
- Paper de SDXL (referencia tecnica): https://arxiv.org/abs/2307.01952
