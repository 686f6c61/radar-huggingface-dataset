# NathanCarter/krea2-passionate-kissing-boosted

## Resumen

krea2-passionate-kissing-boosted es un LoRA (Low-Rank Adaptation) para el modelo base krea2, publicado por el usuario NathanCarter en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un adaptador de bajo rango destinado a modificar el comportamiento generativo del modelo base krea2 en una direccion concreta: la representacion de besos apasionados y besos con lengua (french kiss). El repositorio ocupa 0,5 GB y contiene pesos en formato safetensors.

El adaptador deriva de un LoRA original de martinffm publicado en Civitai (modelo 2826454, version 3188847), denominado "Passionately Kissing | French Kiss V1". NathanCarter redistribuye ese LoRA sin modificar en el archivo V1.safetensors y anade una copia "boosted" (passionate_kissing_x2.safetensors) en la que todos los tensores lora_B / lora_up se multiplican por un factor de 2, pensada para plataformas que solo aceptan intensidades de LoRA entre 0 y 1.

La relevancia es limitada y muy especifica: se trata de un adaptador de nicho para generacion de imagen, sin descargas ni likes en el momento de la consulta, con licencia "other" y sin documentacion tecnica sobre datos de entrenamiento, arquitectura del modelo base ni evaluaciones. La ficha refleja esa escasez de informacion de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA compuesto por pares de tensores lora_A / lora_down y lora_B / lora_up, segun la convencion estandar de PEFT y de los ecosistemas de difusion. La copia boosted multiplica exclusivamente los tensores lora_B / lora_up por un factor de 2, dejando el resto de tensores intactos; el efecto practico es que una intensidad s aplicada sobre la copia boosted equivale a 2 x s sobre el original. El archivo V1.safetensors se distribuye sin cambios respecto al original de martinffm (sha256 64d35341...).

No hay informacion sobre el modelo base krea2 (arquitectura, numero de parametros, datos de entrenamiento, proceso de ajuste) ni sobre el dataset, el numero de pasos, el learning rate u otras hiperparametros usados para entrenar el LoRA original. Tampoco se documenta si hubo regularizacion, captions de entrenamiento o tecnicas de aumento de datos. Toda esa informacion debe considerarse no disponible.

## Capacidades

- Modificacion de la generacion de imagen del modelo base krea2 para producir escenas de beso apasionado y beso con lengua.
- Activacion mediante los triggers textuales "passionately kissing" (contacto intimo, cuerpos tocandose) y "french kiss" (beso con lengua), segun la model card.
- Control de intensidad mediante la fuerza del LoRA; en la copia boosted, la fuerza s equivale a 2 x s sobre el original.
- Compatible con plataformas que solo permiten intensidades de LoRA en el rango (0, 1], gracias a la version boosted.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues; el artefacto es un adaptador de imagen.

## Casos de uso

- Generacion de ilustracion romantica: usar el trigger "passionately kissing" junto con una descripcion de personajes y escena para obtener composiciones de pareja en contacto intimo, aprovechando que el LoRA fue entrenado especificamente para ese concepto.
- Storytelling visual y comic: integrar el adaptador en un pipeline de generacion por lotes para producir viñetas coherentes de una escena romantica, ajustando la fuerza del LoRA segun la intensidad deseada.
- Pruebas de concepto en plataformas con limite de fuerza: emplear passionate_kissing_x2.safetensors cuando la interfaz solo acepta valores entre 0 y 1, consiguiendo el equivalente a una fuerza doble sobre el original.
- Prototipado de contenido para guiones audiovisuales: generar keyframes de referencia de besos para previsualizar escenas antes de rodaje o animacion, con el trigger "french kiss" para el gesto con lengua.
- Investigacion sobre control de conceptos en difusion: comparar V1.safetensors y la version x2 para estudiar como escala la fuerza del LoRA con el factor aplicado a lora_B, manteniendo el resto de tensores fijos.
- Curaduria de datasets sinteticos: producir imagenes etiquetadas de besos para entrenar o evaluar clasificadores de contenido, usando el trigger y variando la fuerza del adaptador para cubrir un rango de intensidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base krea2, cuyos requisitos no se documentan. El repositorio del adaptador ocupa 0,5 GB en disco.
- GPU recomendadas: no disponible para el adaptador; la eleccion depende del base krea2.
- Compatibilidad con GPU de consumo: no disponible; no puede determinarse sin conocer el modelo base.
- Opciones de despliegue: el formato safetensors es compatible con los runners habituales de difusion que cargan LoRA (por ejemplo, los basados en las librerias de difusion de referencia y las interfaces graficas que aceptan safetensors). No se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-passionate-kissing-boosted (NathanCarter) | LoRA sobre krea2 | no disponible | no disponible | other | Hugging Face, 0 descargas |
| Passionately Kissing \| French Kiss V1 (martinffm, Civitai 2826454 / 3188847) | LoRA original sobre krea2 | no disponible | no disponible | no disponible | Civitai |
| Modelo base krea2 | Modelo generativo base | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros adaptadores comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta ligado al modelo base krea2; no funciona con otros modelos sin verificar compatibilidad.
- La licencia es "other", sin texto de licencia incluido en la informacion disponible; es imprescindible revisar los terminos del autor original (martinffm) y del modelo base antes de cualquier uso comercial.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de calidad o seguridad.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si de artefactos visuales: el LoRA puede producir anatomia incorrecta, fusion de cuerpos o composiciones no deseadas, especialmente a fuerzas altas.
- La version boosted duplica el efecto sobre lora_B; fuerzas cercanas a 1 pueden saturar el resultado y degradar la imagen, por lo que conviene validar el rango util.
- El contenido generado es intimo y puede requerir filtros de seguridad y cumplimiento de las politicas de la plataforma de despliegue.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- No se documentan idiomas soportados; los triggers estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-passionate-kissing-boosted
- Modelo original en Civitai: https://civitai.com/models/2826454 (version 3188847)
