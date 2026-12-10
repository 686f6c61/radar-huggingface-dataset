# 9dooooo/LightPollutionRemoval

## Resumen

LightPollutionRemoval es un conjunto de pesos LoRA y modulos de acondicionamiento espacial para eliminar la contaminacion luminica en fotografias nocturnas de paisajes urbanos. Lo desarrolla el autor 9dooooo sobre el modelo base black-forest-labs/FLUX.1-Kontext-dev, un transformer de difusion con flow matching orientado a edicion de imagen (image-to-image). El problema que aborda es la perdida de contraste y la dominante naranja/amarilla que las luces artificiales de la ciudad introducen en las capturas nocturnas, dificultando tareas posteriores de vision por computador o simplemente la calidad estetica de la imagen.

El paquete publicado no es un modelo completo, sino un adaptador: un LoRA de rango 512 para el transformer de FLUX.1-Kontext, junto con dos modulos propios (un predictor convolucional de campos de contaminacion y un actualizador de 57 capas) que modelan explicitamente las fuentes de luz y el campo de contaminacion. Se distribuye bajo licencia MIT, aunque el modelo base impone su propia licencia no comercial, lo que condiciona el uso en produccion. El repositorio ocupa 2,5 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia actual es doble: por un lado, ataca un dominio muy especifico (restauracion nocturna urbana) con un enfoque fisico de campos de luz en lugar de una simple traduccion imagen-imagen; por otro, ejemplifica el patron de publicar adaptadores ligeros sobre modelos de difusion grandes, lo que abarata el entrenamiento pero hereda las restricciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 512) sobre transformer de difusion FLUX.1-Kontext con flow matching; modulos auxiliares convolucionales (pollution_net) y actualizador de 57 capas (pollution_processor) |
| Parametros totales | no disponible (pesos LoRA de 2,23 GiB; pollution_net 380 KiB; pollution_processor 93,5 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | cuantizacion 4-bit soportada en inferencia (flag --quantize-4bit); el LoRA se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible (modelo de imagen; no se documentan idiomas) |
| Licencia | MIT para los pesos y el codigo de inferencia; el modelo base FLUX.1-Kontext-dev se rige por la FLUX.1-dev Non-Commercial License |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors, pollution_net.safetensors, pollution_processor.safetensors) y config.json |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas. La primera es un LoRA de rango 512 inyectado en el transformer de FLUX.1-Kontext, que adapta el modelo de difusion base (flow matching) a la tarea de restauracion nocturna. La segunda es pollution_net, un predictor convolucional que estima campos de fuente de luz y de contaminacion a partir de la imagen de entrada. La tercera es pollution_processor, un actualizador de 57 capas que, segun la model card, aplica esos campos de forma consciente de la contaminacion (pollution-aware) durante el proceso. El pipeline es image-to-image y se apoya en la condicion espacial aportada por estos dos modulos auxiliares.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (no aplica de forma directa en un modelo de difusion). La innovacion tecnica destacable es el modelado explicito de los campos de luz y contaminacion en lugar de una traduccion imagen-imagen puramente aprendida, lo que en principio permite preservar mejor las fuentes de luz reales mientras se atenua el halo difuso. Los detalles completos estan en el paper arXiv:2604.09145 y en el repositorio de codigo asociado.

## Capacidades

- Restauracion de fotografias nocturnas de paisajes urbanos: elimina o atenua la contaminacion luminica y recupera contraste y color.
- Edicion image-to-image condicionada por la imagen de entrada, heredada de FLUX.1-Kontext.
- Prediccion y visualizacion de campos de fuente de luz y de contaminacion (segun el repositorio de codigo).
- Inferencia por lotes sobre directorios de imagenes (soporte documentado en el repositorio).
- Cuantizacion 4-bit para reducir requisitos de memoria en inferencia.
- Fusion local opcional del LoRA (local LoRA merging) segun el repositorio.
- No se documentan capacidades de tool calling, agentes, texto, audio ni vision general; es un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion de fotografia nocturna urbana: el modelo toma una captura con dominante naranja y devuelve una version con el cielo y las sombras mas neutros, usando el campo de contaminacion para separar fuentes reales de halos.
- Preprocesado para vision por computador nocturna: mejorar contraste y color antes de tareas de deteccion o segmentacion en entornos urbanos, donde la contaminacion luminica degrada los descriptores.
- Archivo y patrimonio fotografico: recuperar imagenes nocturnas de ciudades antiguas o mal expuestas para catalogos y publicaciones.
- Postproduccion en estudios de fotografia: integrar el modelo en un pipeline de retoque por lotes para normalizar series nocturnas antes del etalonaje.
- Investigacion en restauracion de imagen: servir de referencia reproducible (paper, codigo y pesos) para comparar enfoques de eliminacion de contaminacion luminica.
- Generacion de pares sinteticos de entrenamiento: usar el modelo en sentido inverso o como referencia para construir datasets de imagen contaminada/limpia en dominios nocturnos.
- Demos y prototipos: al ser un adaptador ligero sobre FLUX.1-Kontext, permite montar una demo de restauracion con cuantizacion 4-bit en hardware de gama alta consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ofrece la flag --quantize-4bit, lo que sugiere que sin cuantizar el modelo base FLUX.1-Kontext exige bastante memoria y que la cuantizacion 4-bit es la via recomendada para reducirla.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base (FLUX.1-Kontext) se situa en la gama de GPUs de datacenter o consumer de gama alta, pero no se confirma.
- Cabe en GPU consumer: no confirmado; la existencia de cuantizacion 4-bit apunta a que se busca hacerlo viable en ese rango, sin datos concretos.
- Opciones de despliegue: script infer.py del repositorio (con soporte de inferencia por lotes, visualizacion de campos y fusion local del LoRA); integracion via diffusers (library_name: diffusers).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightPollutionRemoval (9dooooo) | LoRA + modulos sobre FLUX.1-Kontext | LoRA rango 512 (2,23 GiB) | no aplica | MIT (pesos) / no comercial (base) | Hugging Face, 0 descargas |
| FLUX.1-Kontext-dev (base) | Transformer de difusion image-to-image | no disponible | no aplica | FLUX.1-dev Non-Commercial | Hugging Face, ampliamente usado |
| Alternativas especificas de eliminacion de contaminacion luminica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia dual: los pesos y el codigo son MIT, pero el modelo base FLUX.1-Kontext-dev esta bajo licencia no comercial; el uso comercial del conjunto queda condicionado por esa restriccion.
- Es un adaptador, no un modelo autonomo: requiere descargar y ejecutar FLUX.1-Kontext-dev, con su coste de memoria y computo.
- Dominio muy restringido: entrenado para paisajes urbanos nocturnos; su comportamiento fuera de ese dominio (interiores, retratos, escenas diurnas) no esta documentado.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede inventar detalles o alterar elementos de la escena al reconstruir zonas oscuras.
- Sesgos: no se documentan sesgos demograficos o geograficos; al depender de un dataset de ciudades, podria generalizar peor en entornos con tipos de iluminacion distintos.
- Sin datos de benchmarks ni evaluacion cuantitativa publicada en la informacion disponible.
- Repositorio sin traccion (0 descargas, 0 likes) y creado recientemente; madurez y soporte no verificables.
- Idiomas y contexto de texto no aplican; no debe usarse como modelo de lenguaje.
- La licencia MIT de los pesos no exime de cumplir la licencia del modelo base en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/9dooooo/LightPollutionRemoval
- Paper: https://arxiv.org/abs/2604.09145
- Codigo: https://github.com/SenVy-WH/LightPollutionRemoval
- Pagina del proyecto: https://senvy-wh.github.io/LightPollutionRemoval/
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev
- Licencia del modelo base: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev/blob/main/LICENSE.md
