# AIgazouForest/Hoshimori-Lite-MOSS-Image

## Resumen

Hoshimori (星守) Lite es un LoRA de prueba gratuito para el modelo base MOSS-Image, desarrollado por AIgazouForest dentro del proyecto Elf Kingdom Aimoria (エルフ王国アイモリア). Su proposito es generar personajes con orejas de elfo estables y un rostro elfo de aspecto suave, mediante la palabra de activacion `cuty-elf`. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango (LoRA) que se aplica sobre MOSS-Image, un modelo de difusion para generacion de imagenes.

El repositorio contiene un unico archivo de pesos, `MI_cuty_elf_lite.safetensors`, de 145.157.288 bytes (aproximadamente 0,2 GB), con hash SHA-256 publicado. El LoRA se distribuye bajo una licencia propia (`elf-kingdom-aimoria-lora-terms`) y la edicion Lite se presenta como un checkpoint inicial de prueba; la version completa, de pago, se ofrece en BOOTH con flujo de trabajo recomendado, guia bilingue y soporte de instalacion.

Su relevancia actual es limitada pero concreta: cubre un nicho de generacion de personajes elfos para un modelo base especifico (MOSS-Image), con instrucciones de intensidad recomendada (0.8 en modelo / 0.6 en CLIP) y ejemplos publicados. No hay datos de descargas ni de valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MOSS-Image |
| Parametros totales | no disponible (peso del adaptador: 145.157.288 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la model card esta en ingles y japones) |
| Licencia | elf-kingdom-aimoria-lora-terms (licencia propia, `license: other`) |
| Formato de pesos | safetensors (`MI_cuty_elf_lite.safetensors`) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Modelo base | MOSS-Image |
| Palabra de activacion | `cuty-elf` |
| Intensidad recomendada | 0.8 (modelo) / 0.6 (CLIP) |
| SHA-256 del archivo | f6a4e4741abf06bece75b17b167b84de0233757bb53164d8f38e63c6e4b92185 |
| Tamano del repo | 0,2 GB |
| Fecha de creacion | 2026-12-22 |
| Fecha de actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base MOSS-Image para adaptar su comportamiento sin reentrenar los pesos originales. La model card no detalla la arquitectura interna de MOSS-Image ni la configuracion del adaptador (rango, modulos objetivo, alpha), por lo que esos datos deben considerarse no disponibles.

Tampoco se publican el numero de imagenes de entrenamiento, la composicion del dataset, el metodo de captions ni si se emplearon tecnicas como regularizacion o ajuste de hiperparametros. La unica informacion tecnica relevante es que el adaptador se aplica con intensidades diferenciadas para el modelo y para el codificador CLIP (0.8 y 0.6 respectivamente), lo que sugiere un entrenamiento que afecta tanto a las capas de atencion del UNet/DiT como al text encoder. La edicion Lite es un checkpoint temprano; la version completa anade mayor fidelidad de parecido y estabilidad en rostros frontales.

## Capacidades

- Generacion de imagenes de personajes con orejas de elfo y rostro elfo de aspecto suave, activada mediante la palabra `cuty-elf`.
- Aplicacion como adaptador sobre MOSS-Image, por lo que hereda las capacidades del modelo base (no detalladas en la informacion disponible).
- Ajuste fino de la intensidad del efecto mediante los pesos de modelo (0.8) y CLIP (0.6).
- Ejemplos publicados en seis escenarios: retrato informal, vestimenta formal, escena urbana, nieve, noche y biblioteca.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Ilustracion de personajes para ficcion y juegos: el LoRA permite generar retratos elfos consistentes aplicando la palabra `cuty-elf` sobre MOSS-Image, con orejas estables y rostro suave, adecuado para bocetos de personajes y variaciones de vestuario.
- Creacion de avatares y retratos para comunidades de rol: con la intensidad recomendada (0.8/0.6) se obtienen rostros elfos frontales utilizables como avatar, aunque la version Lite tiene menor estabilidad frontal que la completa.
- Escenas ambientadas en fantasia: los ejemplos publicados (nieve, noche, biblioteca, ciudad) muestran que el adaptador funciona en composiciones de cuerpo entero y fondos variados, util para ilustraciones de escenas.
- Prototipado rapido de conceptos visuales: al ser un archivo de 145 MB, se puede cargar y probar en flujos de trabajo de difusion sin coste, lo que sirve para evaluar si la estetica encaja antes de adquirir la version completa.
- Integracion en pipelines de generacion por lotes: el safetensors se puede cargar en herramientas de difusion compatibles con LoRA para producir variaciones masivas de un personaje elfo con prompts controlados.
- Evaluacion comparativa de adaptadores: util como referencia para comparar la estabilidad de orejas y rostro frente a otros LoRAs de tematica elfa sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas con otros LoRAs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base MOSS-Image, que no se especifica. El adaptador en si ocupa unos 145 MB en disco y una cantidad similar en memoria al cargarse.
- GPU recomendadas: no disponibles; vienen determinadas por MOSS-Image, no por el LoRA.
- Cabe en GPU de consumo: el adaptador es ligero, pero la viabilidad depende del modelo base, cuyos requisitos no se detallan.
- Opciones de despliegue: herramientas de difusion que soporten LoRA en formato safetensors sobre MOSS-Image (no se enumeran en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros LoRAs comparables en la informacion proporcionada (parametros, contexto, rendimiento, licencia). La unica comparacion interna es entre la edicion Lite y la version completa de Hoshimori: la completa ofrece mayor fidelidad de parecido y estabilidad frontal, e incluye flujo de trabajo recomendado, guia bilingue y soporte de instalacion, mientras que la Lite es un checkpoint inicial gratuito.

| Modelo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hoshimori Lite | MOSS-Image | 145 MB (adaptador) | elf-kingdom-aimoria-lora-terms | Gratuito en Hugging Face y Civitai |
| Hoshimori (completa) | MOSS-Image | no disponible | elf-kingdom-aimoria-lora-terms | De pago en BOOTH |
| Otros LoRAs elfos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La edicion Lite es un checkpoint temprano: la propia model card advierte de menor fidelidad de parecido y menor estabilidad en rostros frontales que la version completa.
- Licencia propia (`elf-kingdom-aimoria-lora-terms`): es obligatorio leer `LICENSE.md` antes del uso; las condiciones de uso comercial no se detallan en la informacion disponible.
- Dependencia estricta del modelo base MOSS-Image: el adaptador no funciona con otras arquitecturas de difusion.
- No se documentan sesgos conocidos, riesgo de alucinacion (no aplica a un modelo de imagenes) ni limitaciones de idioma.
- No hay datos de descargas, valoraciones ni soporte de la comunidad, lo que reduce la evidencia sobre su robustez en produccion.
- El repositorio no incluye flujo de trabajo, guia de instalacion ni parametros de muestreo recomendados (solo la intensidad del LoRA), a diferencia de la version completa.

## Enlaces

- Hugging Face: https://huggingface.co/AIgazouForest/Hoshimori-Lite-MOSS-Image
- Version completa en BOOTH: https://aigazouforest.booth.pm/items/9324159
- Prueba gratuita en Civitai: https://civitai.com/models/3076826
- Licencia: LICENSE.md (referenciado en la model card, no se incluye URL directa en la informacion disponible)
