# NathanCarter/krea2-muscle-slider-boosted

## Resumen

krea2-muscle-slider-boosted es un adaptador LoRA publicado por NathanCarter para el modelo base krea2. No es un modelo de lenguaje ni un modelo generativo completo: es una modificacion de pesos de un slider de estilo orientado a representar musculatura y condicion fisica en las imagenes generadas. El autor lo describe como una copia del fichero "Krea 2 - Muscle Slider.safetensors" de kermitfrog1202, redistribuido en Civitai con los identificadores 2762414 y 3108954.

La modificacion es puramente aritmetica: todos los tensores `lora_B` del adaptador original se multiplican por 20, mientras que los tensores `lora_A` y el resto permanecen intactos. El objetivo declarado es sortear las plataformas que limitan la fuerza de un LoRA a 1, de modo que aplicar una fuerza `s` sobre este fichero equivale a aplicar `20 * s` sobre el original. El rango de fuerza del autor original va de 0 a 14.

La relevancia es limitada y muy especifica: sirve a quien necesite intensidades de slider superiores a las que permite la interfaz de su herramienta de inferencia, a costa de perder granularidad fina de control. No hay informacion sobre arquitectura del modelo base, contexto, idiomas ni benchmarks, por lo que esta ficha se limita a los datos verificables del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible (tamano del repo: 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | safetensors (fichero `muscle_slider_krea2_x20.safetensors`) |

## Arquitectura y entrenamiento

El fichero es un adaptador LoRA, es decir, un conjunto de matrices de baja descomposicion (`lora_A` y `lora_B`) que se suman a las proyecciones del modelo base krea2. No se ha entrenado ningun modelo nuevo: el autor parte del slider de kermitfrog1202 (SHA256 8107cb766ca93409...) y aplica un escalado fijo de 20 sobre cada tensor `lora_B`. Al no modificarse `lora_A`, el producto efectivo de ambas matrices queda multiplicado por 20, lo que amplifica linealmente la direccion de edicion aprendida por el slider original.

No hay informacion sobre el dataset de entrenamiento del slider original, el numero de pasos, el rango del LoRA, las capas afectadas ni si se uso regularizacion. Tampoco se documenta el proceso de validacion del escalado ni posibles artefactos introducidos por la amplificacion. La unica innovacion tecnica es el propio truco de escalado, pensado para herramientas con limite de fuerza a 1.

## Capacidades

- Aplicacion de un efecto de musculatura y condicion fisica sobre generaciones del modelo base krea2.
- Control de intensidad del efecto mediante la fuerza del LoRA, con equivalencia `s` en este fichero = `20 * s` en el original.
- Compatibilidad con cualquier plataforma que cargue LoRA en formato safetensors para krea2.
- No es un modelo de texto: no genera lenguaje, no razona, no hace tool calling ni soporta agentes.
- No tiene capacidades multilingues ni modo thinking, vision o audio propias.
- No se documentan capacidades adicionales mas alla del efecto de estilo.

## Casos de uso

- Generacion de personajes fitness en produccion: aplicar el LoRA con fuerza entre 0,05 y 0,7 para obtener el rango 1-14 del original, util cuando la herramienta de inferencia no permite fuerzas superiores a 1.
- Pruebas de estilizado en pipelines de imagen: usar el fichero como sustituto directo del original dividiendo la fuerza deseada entre 20, sin tocar el resto del flujo.
- Ajuste fino de intensidad en interfaces con slider limitado: permite alcanzar intensidades altas del efecto sin cambiar de herramienta.
- Comparacion A/B de sliders: al ser una copia escalada, facilita verificar si una diferencia visual se debe a la fuerza o al adaptador.
- Prototipado rapido en entornos con restricciones de UI: evita reescribir configuraciones cuando el frontend capa la fuerza del LoRA.
- Reproduccion de ajustes de la comunidad: permite replicar valores de fuerza publicados para el original (0-14) en plataformas con limite 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base krea2, no del adaptador (0,1 GB en disco).
- GPU recomendadas: no disponible para el base; el adaptador en si no anade requisitos significativos de memoria.
- Compatibilidad con GPU de consumo: no disponible; condicionada por el modelo base.
- Opciones de despliegue: cualquier runtime que cargue LoRA safetensors sobre krea2 (interfaces graficas de difusion, ComfyUI, etc.); no se documentan integraciones concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| krea2-muscle-slider-boosted (este) | LoRA escalado x20 | no disponible | no disponible | other | Copia del slider original con `lora_B` x20 |
| Krea 2 - Muscle Slider (kermitfrog1202, Civitai 2762414 / 3108954) | LoRA original | no disponible | no disponible | no disponible | Rango de fuerza 0-14; referencia del escalado |
| Modelo base krea2 | modelo generativo | no disponible | no disponible | no disponible | Base sobre la que se aplica el adaptador |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Multiplicar `lora_B` por 20 amplifica tambien posibles artefactos del slider original: saturacion, deformaciones anatomicas o perdida de coherencia en fuerzas altas.
- La granularidad de control se reduce: un incremento de 0,01 en este fichero equivale a 0,2 en el original.
- El rango valido practico queda limitado a fuerzas bajas (0,7 como maximo para reproducir el rango 0-14); valores superiores no estan validados por el autor original.
- Licencia "other" sin terminos detallados: no se aclara el uso comercial, la redistribucion ni la atribucion requerida; conviene contactar con el autor antes de usarlo en produccion.
- Es una copia de un tercero (kermitfrog1202): los derechos del slider original pueden imponer restricciones adicionales.
- No hay informacion sobre sesgos, idiomas ni alucinacion porque no es un modelo de lenguaje.
- Repositorio sin descargas ni likes en el momento de la consulta: sin validacion de la comunidad.
- El autor no documenta pruebas de calidad ni comparaciones visuales del escalado.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-muscle-slider-boosted
- Civitai del slider original: https://civitai.com/models/2762414
- Civitai del slider original (variante): https://civitai.com/models/3108954
