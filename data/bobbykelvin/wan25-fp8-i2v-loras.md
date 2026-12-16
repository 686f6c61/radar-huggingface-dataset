# Bobbykelvin/wan25-fp8-i2v-loras

## Resumen

Repositorio de adaptadores LoRA en precision FP8 para el sistema de generacion image-to-video WAN 2.5, publicado por el usuario Bobbykelvin en Hugging Face. El objetivo declarado es anadir control especializado sobre el modelo base: movimiento de camara, iluminacion, control de movimiento, mejora de calidad y estilos artisticos, todo ello mediante adaptadores de bajo rango que se cargan sobre el pipeline de `diffusers`.

El punto relevante es que, en el momento de la consulta, el repositorio esta vacio de pesos: la propia model card indica "Repository structure prepared, model files pending" y describe una estructura de directorios esperada con ficheros `safetensors` de entre 50 y 200 MB cada uno, con un total estimado de 0,5 a 2 GB. No hay descargas ni likes, y la ficha tecnica no aporta datos de entrenamiento, dataset, rango de LoRA ni resultados de evaluacion.

Se trata, por tanto, de un contenedor de adaptadores en fase de preparacion, no de un modelo utilizable en produccion. La ficha documenta lo que el autor declara y marca explicitamente como no disponible todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre el modelo base WAN 2.5 image-to-video; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptadores estimados en 50-200 MB por fichero segun la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (formato de 8 bits, `torch.float8_e4m3fn` en los ejemplos de la model card) |
| Idiomas soportados | No disponible |
| Licencia | other (sin terminos concretos especificados en la informacion disponible) |
| Formato de pesos | SafeTensors (ficheros pendientes de publicacion) |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA, no un modelo completo. Segun la model card, se aplican sobre el modelo base WAN 2.5 de generacion de video a partir de imagen y se organizan en cuatro familias: `camera` (pan, zoom, orbit), `lighting` (cinematic, natural, dramatic), `quality` (detail, coherence) y `style` (anime, realistic). El rango de los adaptadores se describe como "tipicamente 8-64", sin concretar el valor usado en cada fichero.

No se proporciona informacion sobre el proceso de entrenamiento: ni dataset, ni numero de pasos, ni resolucion de entrenamiento, ni hiperparametros, ni si se partio de un checkpoint concreto de WAN 2.5. Tampoco hay datos sobre el modelo base (parametros, arquitectura interna del difusor, mecanismo de atencion o variante temporal). La unica innovacion tecnica declarada es el uso de FP8 para reducir aproximadamente un 50 % el consumo de memoria frente a FP16 y acelerar la inferencia con perdida de calidad minima, afirmacion que no viene acompanada de mediciones.

## Capacidades

- Generacion de video a partir de una imagen estatica (pipeline `image-to-video`), heredada del modelo base WAN 2.5.
- Control de camara: pan, zoom y orbit, mediante adaptadores LoRA especificos.
- Control de iluminacion: efectos cinematograficos, naturales y dramaticos.
- Mejora de calidad: preservacion de detalle y coherencia temporal.
- Estilos artisticos: anime y realista.
- Combinacion de varios adaptadores simultaneamente con pesos independientes (`set_adapters` con `adapter_weights`).
- Ajuste dinamico de pesos por tramos de fotogramas, segun el ejemplo de la model card.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingueismo.

## Casos de uso

- Postproduccion de video publicitario: aplicar `camera_pan` o `camera_orbit` sobre una imagen de producto para generar un plano animado con movimiento de camara controlado, sin rodaje adicional.
- Creacion de fondos animados para web y redes: combinar `lighting_cinematic` y `quality_detail` sobre una ilustracion fija para obtener un clip de 120 fotogramas a 720x1280 con iluminacion coherente.
- Prototipado de storyboards: usar `style_anime` o `style_realistic` para explorar rapidamente variantes esteticas de una misma escena antes de producir el material definitivo.
- Animacion de retratos y personajes: aplicar adaptadores de control de movimiento para dotar de movimiento natural a una imagen fija en piezas de duracion corta.
- Generacion de clips para videojuegos o experiencias interactivas: producir transiciones de camara reutilizables a partir de capturas o renders estaticos.
- Experimentacion en investigacion sobre adaptadores de difusion: el repositorio sirve como referencia de organizacion de LoRAs FP8 por categoria y de carga multiple en `diffusers`, aunque los pesos no esten publicados.
- Integracion en pipelines de generacion automatizada: los ejemplos de la model card muestran carga desde rutas locales con `DiffusionPipeline.from_pretrained(..., variant="fp8")` y escritura a MP4 con `imageio`, lo que encaja en un flujo por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad visual, coherencia temporal, FVD, CLIP score ni comparaciones cuantitativas con otros adaptadores.

## Requisitos de hardware

- VRAM minima declarada: 12 GB para el modelo base WAN 2.5 mas uno o dos LoRAs.
- VRAM recomendada: 16-24 GB para cargar varios LoRAs simultaneamente.
- Memoria de sistema: 16 GB (minimo) y 32 GB (recomendado).
- Espacio en disco: 2 GB para la coleccion de LoRAs; 5 GB recomendados para experimentacion y cache.
- GPU minimas citadas: NVIDIA RTX 3060 de 12 GB o equivalente.
- GPU recomendadas citadas: NVIDIA RTX 4070 Ti o RTX 4080 o equivalentes.
- Consumo incremental por adaptador: 200-400 MB de VRAM con un LoRA, 400-800 MB con dos y 600-1200 MB con tres o mas.
- No se mencionan A100, H100 ni otras GPU de centro de datos, ni latencia o throughput estimados.
- Opciones de despliegue: la model card solo documenta `diffusers` con `torch.float8_e4m3fn` y `variant="fp8"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un pipeline de difusion de video.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores LoRA para WAN 2.5 ni de modelos image-to-video comparables, y no hay metricas con las que establecer una comparacion.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio contiene solo la estructura de directorios prevista, con la nota "model files pending". No es utilizable tal como esta.
- La licencia es "other" sin terminos concretos en la informacion disponible; antes de cualquier uso comercial es imprescindible consultar las condiciones del modelo base WAN 2.5 y del propio repositorio.
- No hay informacion sobre sesgos, riesgos de alucinacion visual, artefactos temporales ni comportamiento en dominios concretos.
- El rango de los LoRA no esta especificado por fichero ("tipicamente 8-64"), lo que impide estimar su capacidad real.
- Las cifras de ahorro de memoria (aproximadamente 50 % frente a FP16) y de "perdida de calidad minima" son afirmaciones del autor sin mediciones que las respalden.
- Los ejemplos de codigo usan rutas locales de Windows (`E:/huggingface/...`) en lugar de identificadores del Hub, por lo que no son ejecutables directamente.
- El ajuste dinamico de pesos por tramos de fotogramas del ejemplo genera cada bloque por separado y concatena los fotogramas, lo que puede introducir discontinuidades en las uniones; no hay validacion publicada de ese procedimiento.
- No se declaran idiomas soportados ni capacidad multilingue, algo relevante si los prompts se redactan en castellano.
- El repositorio tiene 0 descargas y 0 likes, sin historial de uso que permita inferir calidad o estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bobbykelvin/wan25-fp8-i2v-loras
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios de codigo ni demos.
