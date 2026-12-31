# beatapi/flux2-klein-4b-reference-depth-lora

## Resumen

FLUX.2 Klein 4B Reference Depth LoRA es un adaptador de bajo rango (LoRA) de 88 MB pensado para el modelo base black-forest-labs/FLUX.2-klein-base-4B, un modelo de difusion de 4.000 millones de parametros. Lo publica el usuario beatapi en Hugging Face y su funcion es combinar una imagen de referencia de material o producto con un mapa de profundidad en escala de grises para generar imagenes con control espacial preciso. El caso de uso principal es la fotografia de producto de lujo, el estaging de packaging de comercio electronico y los mockups 3D sobre GPUs de consumo.

Tecnicamente es un LoRA de rango 32 con 160 tensores en BF16, empaquetado en safetensors con verificacion SHA-256, y se acompania de un flujo de trabajo de ComfyUI de 30 nodos (workflow_comfyui.json). El adaptador no es un modelo autonomo: requiere el modelo base FLUX.2 Klein 4B y una tuberia image-to-image de diffusers. Su relevancia actual radica en que reduce el coste de control espacial a un adaptador de menos de 100 MB, ejecutable en hardware de consumo, frente a alternativas tipo ControlNet de mayor tamano.

La licencia es Apache-2.0 y los pesos derivan del trabajo original de thedeoxen (refcontrol-FLUX.2-klein-4B-reference-depth-lora), reempaquetado por BeatAPI. No se han publicado datos de benchmarks ni de evaluacion cuantitativa en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 32) sobre modelo de difusion FLUX.2 Klein 4B; 160 tensores |
| Parametros totales | 4.000 millones en el modelo base; el adaptador pesa 88,15 MB (rango 32) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se distribuyen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), archivo flux2_klein_4b_refcontrol_depth.safetensors |
| Tamano del repositorio | 0,1 GB |
| Biblioteca | diffusers |
| Pipeline | image-to-image |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Palabra de activacion | refcontrol |
| Fuerza recomendada del LoRA | 0,85 a 1,0 |
| Pasos y guia recomendados | 50 pasos y guia 4,0 (base 4B); 4 pasos y guia 1,0 (destilado 4B) |
| Verificacion | SHA-256 con prefijo 65ec4c71fa75 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 160 tensores en precision BF16, disenado para inyectarse en las capas de atencion del modelo base black-forest-labs/FLUX.2-klein-base-4B. El mecanismo de control combina dos senales: una imagen de referencia que aporta la materialidad y el aspecto de los objetos, y un mapa de profundidad en escala de grises que impone la geometria de la escena. El autor lo denomina RefControl depth y lo situa en la misma familia funcional que ControlNet, pero con un coste de almacenamiento muy inferior (88 MB frente a los cientos de MB o gigabytes de un ControlNet completo). La palabra de activacion es refcontrol y debe incluirse en el prompt junto con la descripcion de materiales e iluminacion.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de pasos, la composicion del dataset ni si se emplearon tecnicas de ajuste por preferencias. El autor indica que los pesos son un reempaquetado verificado con SHA-256 del trabajo original de thedeoxen (refcontrol-FLUX.2-klein-4B-reference-depth-lora), por lo que los detalles de entrenamiento corresponden a ese repositorio de origen, no documentado en la informacion disponible.

## Capacidades

- Generacion de imagenes condicionada por mapa de profundidad: impone la geometria de la escena a partir de un grayscale depth map.
- Control por imagen de referencia: transfiere materialidad, acabados y aspecto de un objeto de referencia al resultado.
- Estaging de producto y fotografia comercial: el autor documenta prompts especificos para perfumeria de lujo, cosmeticos minimalistas y sustituicion de materiales en interiores.
- Tuberia image-to-image sobre FLUX.2 Klein 4B mediante diffusers.
- Compatibilidad con ComfyUI: incluye un flujo de trabajo de subgrafo de 30 nodos (workflow_comfyui.json) listo para arrastrar en la interfaz.
- Funcionamiento en dos regimenes: 50 pasos y guia 4,0 con el modelo base 4B, o 4 pasos y guia 1,0 con la variante destilada 4B.
- No dispone de capacidades de vision por comprension, audio, tool calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen, no un modelo de lenguaje.

## Casos de uso

- Fotografia de producto de lujo: se introduce una referencia del material (por ejemplo, vidrio ambar o laton cepillado) junto con un mapa de profundidad de la composicion, y el LoRA ubica el producto en pedestales y superficies con la iluminacion descrita en el prompt. El control de profundidad asegura que los bordes del objeto respeten la geometria prevista.
- Estaging de packaging de comercio electronico: con un mapa de profundidad de la escena de exposicion y una referencia del envase, se generan variantes de bodegon para fichas de producto sin rehacer el montaje fisico.
- Mockups 3D y visualizacion de interiores: el LoRA permite sustituir materiales (por ejemplo, marmol Carrara o roble carbonizado) manteniendo la perspectiva y la profundidad del render original.
- Prototipado rapido en ComfyUI: el flujo de 30 nodos incluido permite a disenadores iterar sobre composiciones espaciales en una GPU de consumo, cambiando la referencia de material sin reentrenar.
- Generacion de variantes de catalogo: a partir de un mapa de profundidad fijo y distintas referencias de material, se producen series coherentes de imagenes para un mismo producto o linea.
- Previsualizacion en pipelines de diseno automatizados: integrable en un pipeline image-to-image de diffusers para generar borradores de alta fidelidad antes de pasar a render final o a un servicio de API en la nube.
- Escenas editoriales de still life: con prompts documentados por el autor (botellas con cuentagotas sobre bloques de travertino, iluminacion difusa), util para equipos de marketing que necesitan imagenes consistentes con una direccion de arte fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 88,15 MB en BF16, por lo que la carga adicional de memoria es despreciable frente al modelo base.
- La VRAM necesaria depende casi por completo de FLUX.2 Klein 4B: no se han publicado cifras exactas en la informacion disponible, pero un modelo de difusion de 4.000 millones de parametros en BF16 requiere tipicamente del orden de 8 a 16 GB para inferencia image-to-image, en funcion de la resolucion y del uso de optimizaciones.
- GPU de consumo: el autor lo presenta explicitamente como apto para GPU de consumo; no se enumeran modelos concretos (RTX 4090, RTX 3090, etc.) en la informacion disponible.
- GPU de datacenter: A100, H100 y equivalentes son compatibles por arquitectura, aunque no se documenta ningun requisito especifico.
- Despliegue local: ComfyUI es la via documentada (carpeta ComfyUI/models/loras/ y carga de workflow_comfyui.json). Tambien es utilizable con diffusers por su etiqueta de biblioteca.
- Despliegue en la nube: el autor enlaza a una API REST comercial (BeatAPI FLUX 3.1 Image API y Seedream 5.5 API) para quienes no dispongan de GPU local, con resolucion de 1K y relaciones de aspecto configurables.
- Latencia y throughput: no disponibles. El unico dato de coste computacional es el regimen recomendado de 4 pasos con la variante destilada o 50 pasos con la base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Control espacial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2 Klein 4B Reference Depth LoRA (este) | LoRA sobre difusion | 88,15 MB de adaptador; base 4B | Mapa de profundidad y referencia de material | Apache-2.0 | Hugging Face (beatapi) |
| thedeoxen/refcontrol-FLUX.2-klein-4B-reference-depth-lora | LoRA original | No disponible | Mapa de profundidad y referencia de material | No disponible | Hugging Face |
| ControlNet clasico para modelos de difusion | Red auxiliar completa | Cientos de MB a gigabytes | Profundidad, bordes, pose, etc. | Variable segun modelo | Hugging Face |
| FLUX.2-klein-base-4B sin adaptador | Modelo de difusion base | 4.000 millones | Ninguno | No disponible en la informacion | Hugging Face (black-forest-labs) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base black-forest-labs/FLUX.2-klein-base-4B y una tuberia image-to-image de diffusers o ComfyUI, el adaptador no produce resultados.
- No hay evaluacion cuantitativa publicada: no existen benchmarks ni metricas objetivas que respalden la calidad del control de profundidad frente a ControlNet u otras alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-31; no hay evidencia de uso comunitario ni de mantenimiento.
- La model card incluye enlaces promocionales a servicios de API de pago de BeatAPI; conviene separar esa oferta comercial de las capacidades reales del adaptador.
- El autor indica que los pesos son un reempaquetado del trabajo de thedeoxen; la licencia del trabajo original no aparece documentada en la informacion disponible, lo que puede afectar a la trazabilidad de las condiciones de uso.
- El adaptador esta orientado a fotografia de producto y escenas de interior; no hay informacion sobre su comportamiento en otras categorias (personas, ilustracion, texto en imagen).
- No se documenta el soporte multilingue de los prompts ni si el modelo base maneja texto en castellano con la misma calidad que en ingles; todos los ejemplos de prompt del autor estan en ingles.
- Riesgo de artefactos en zonas sin informacion de profundidad o con mapas de profundidad de baja calidad; no se documentan umbrales ni recomendaciones de preprocesado.
- El uso comercial esta amparado por Apache-2.0 en lo que respecta al adaptador, pero el modelo base tiene sus propias condiciones que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/flux2-klein-4b-reference-depth-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Repositorio original citado: https://huggingface.co/thedeoxen/refcontrol-FLUX.2-klein-4B-reference-depth-lora
- API de imagenes de BeatAPI (FLUX 3.1): https://beatapi.io/flux-3-1-image-api
- API de imagenes de BeatAPI (Seedream 5.5): https://beatapi.io/seedream-5-5-api
- Panel de claves de API de BeatAPI: https://beatapi.io/dashboard/apikeys
