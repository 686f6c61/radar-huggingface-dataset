# abbuibuibui/TsutsujiHiga-Lora

## Resumen

TsutsujiHiga-Lora es una LoRA de personaje no oficial para modelos de difusion basados en SDXL, entrenada especificamente sobre la linea AutismMix Pony para representar a Tsutsuji Higa, personaje de la obra *Hibi wa Sugiredo Meshi Umashi*. La publica el usuario abbuibuibui en Hugging Face y esta pensada para usarse con la libreria diffusers, concretamente con checkpoints derivados de Pony (AutismMix Pony para entrenamiento y AutismMix Confetti para las imagenes de muestra). El repositorio ocupa 3,2 GB y contiene varios checkpoints intermedios numerados.

Se trata de un adaptador de bajo rango (rank 64, alpha 32) entrenado sobre 62 imagenes fijas con 2 repeticiones y 7 epocas, aproximadamente 217 pasos de optimizacion. La version recomendada por el autor es E6 (`autism_pony/tsutsuji_higa-000006.safetensors`) a fuerza 1.0. El autor advierte explicitamente que este repositorio solo contiene la variante AutismMix Pony; no debe cargarse sobre Illustrious ni MOSS.

Su relevancia es limitada y de nicho: es un recurso de generacion de imagenes para fans del personaje, no un modelo de lenguaje ni un modelo generalista. El valor practico reside en la reproducibilidad (hash SHA-256 publicado para E6 y receta de inferencia documentada) y en las limitaciones explicitas sobre compatibilidad de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / Pony (AutismMix Pony); rango 64, alpha 32 |
| Parametros totales | no disponible (solo se indica que el fichero E6 pesa 456.517.340 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes, no de texto; resolucion de muestra 832x1216) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de la LoRA, sin cuantizaciones publicadas) |
| Idiomas soportados | en, zh (etiquetas de prompt en ingles; se incluye README en chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (diffusers); ficheros `autism_pony/tsutsuji_higa-000001.safetensors` a `tsutsuji_higa-000006.safetensors` y `autism_pony/tsutsuji_higa.safetensors` |

## Arquitectura y entrenamiento

La LoRA se aplica sobre modelos SDXL de la familia Pony, especificamente AutismMix Pony. El entrenamiento se realizo con 62 imagenes fijas, repeticiones 2, 7 epocas y un total aproximado de 217 pasos de optimizacion, con rango 64 y alpha 32. Las leyendas (captions) son prosa en lenguaje natural, sin token especifico de vestuario: la ropa se describe directamente en el prompt. El autor documenta que la apariencia verificada del personaje es pelo largo gris plateado, ojos morados y ahoge.

La receta de inferencia publicada usa `832x1216`, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2, con la cadena de trigger `score_9, score_8_up, score_7_up, source_anime, 1girl, solo, tsutsuji_higa, long silver-grey hair, purple eyes, ahoge, ...`. Se incluye un prompt negativo con tokens de la familia Pony forzando la exclusion de estilos no deseados (por ejemplo `source_pony`, `source_furry`, `monochrome`, y rasgos de otros personajes). Para prompts con ojos cerrados se omite el color de ojos. No se documentan tecnicas adicionales como LoRA stacking, decodificacion especulativa ni tecnicas de atencion lineal, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de imagenes de personaje femenino anime consistente: Tsutsuji Higa, con pelo largo gris plateado, ojos morados y ahoge como rasgos verificados.
- Control de encuadre y pose mediante prompt: close-up, looking at viewer, looking down, upper jacket, entre otros ejemplos de la muestra.
- Descripcion de vestuario en lenguaje natural (por ejemplo `dark jacket`), sin token de ropa dedicado.
- Consistencia entre generaciones gracias al token de trigger `tsutsuji_higa`.
- Integracion en pipelines de diffusers como LoRA sobre checkpoints Pony.
- Sujecion a registro estilistico anime/SDXL mediante prefijos de score y prompt negativo documentados.
- No dispone de tool calling, razonamiento multietapa, capacidades de texto, vision, audio ni modo think, al no ser un modelo de lenguaje.

## Casos de uso

- Ilustracion de fan art del personaje: cargar la LoRA E6 a fuerza 1.0 sobre AutismMix Pony o AutismMix Confetti y usar la receta publicada para obtener retratos de close-up que reproducen las facciones verificadas. Adecuado porque el autor documenta la apariencia y el esquema de prompt exactos.
- Generacion de hojas de personaje: variar prompts para obtener vistas de pecho (`upper jacket`), cabeza inclinada (`looking down`) y miradas frontales con ojos cerrados, manteniendo coherencia facial mediante el trigger token.
- Prototipado de escenas narrativas: combinar la LoRA con prompts de interior (`indoor`) y vestuario (`dark jacket`) para bocetos de escenas de la obra de origen, con coste bajo al no requerir reentrenamiento.
- Integracion en pipelines de diffusers: los ficheros safetensors pueden cargarse con `pipe.load_lora_weights` sobre un pipeline SDXL Pony, lo que facilita automatizar lotes de imagen en scripts Python.
- Reproduccion controlada con hash: el hash SHA-256 de E6 permite verificar la integridad del fichero en produccion o en un flujo de CI de arte digital.
- Documentacion bilingue para usuarios chinos: el repositorio incluye `README_zh.md`, util para equipos que documenten prompts y resultados en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras; el fichero de la LoRA E6 pesa 456.517.340 bytes, y el requisito dominante es el del checkpoint SDXL base sobre el que se aplica (no cuantificado en la ficha).
- GPU recomendadas: no especificadas. Un checkpoint SDXL completo suele requerir GPUs de gama alta (por ejemplo A100, H100) o consumer GPU recientes con VRAM suficiente, pero el autor no da recomendaciones concretas.
- Cabe en consumer GPU: dato no disponible en la informacion; depende del checkpoint base Pony y de la precision usada.
- Opciones de despliegue: diffusers (libreria declarada); otras opciones como ComfyUI, A1111, vLLM, llama.cpp, Ollama o TGI no se mencionan en la model card.
- Latencia y throughput estimados: no disponible. La receta de muestra usa 24 pasos Euler a a 832x1216, pero no se publican tiempos.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, salvo la referencia al ecosistema Pony/AutismMix como checkpoint base y la mencion de futuras variantes WAI/Illustrious y MOSS del mismo autor, que aun no estan en el repositorio.

## Limitaciones y advertencias

- Ficheros solo compatibles con la linea AutismMix Pony; el autor advierte que no deben cargarse sobre Illustrious ni sobre MOSS.
- El fichero `autism_pony/tsutsuji_higa.safetensors` (E7) no es el recomendado; el autor indica usar E6.
- Es una obra derivada hecha por fans, no un producto oficial; los derechos del personaje y de la obra de origen pertenecen a sus titulares.
- Licencia creativeml-openrail-m: impone restricciones de uso, incluida la clasificacion de contenido y obligaciones de atribucion; conviene revisar los terminos antes de uso comercial.
- Muestra limitada: las imagenes publicadas son una seleccion de E6, no una matriz completa de evaluacion, por lo que no hay evidencia sistematica de robustez en poses o iluminaciones no muestreadas.
- Riesgo de deriva de color y de estilos no deseados si se omite el prompt negativo y los prefijos de score documentados.
- Sin datos de sesgo, alucinacion (no aplica a generacion de imagen) ni evaluacion comparativa publicada.
- La ficha del repositorio declara `pipeline: no disponible`, por lo que la integracion automatica en algunos entornos puede requerir configuracion manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/TsutsujiHiga-Lora
- README en chino: https://huggingface.co/abbuibuibui/TsutsujiHiga-Lora/blob/main/README_zh.md
- Fichero recomendado (E6): https://huggingface.co/abbuibuibui/TsutsujiHiga-Lora/blob/main/autism_pony/tsutsuji_higa-000006.safetensors
- Otras fuentes (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
