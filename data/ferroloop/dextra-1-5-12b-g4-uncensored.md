# FerroLoop/Dextra-1.5-12B-G4-Uncensored

## Resumen

Dextra-1.5-12B-G4-Uncensored es un modelo de vision-lenguaje (VLM) de 12.000 millones de parametros publicado por FerroLoop el 18 de diciembre de 2026 y actualizado el 27 de diciembre del mismo ano. Se distribuye en formato `gemma4_unified` sobre `safetensors`, con una arquitectura derivada de la familia Gemma 4 de Google: el linaje declarado pasa por `google/gemma-4-12B-it`, una abliteracion intermedia de `trohrbaugh` (`gemma-4-12b-it-heretic`) y el ajuste propio `FerroLoop/Dextra-1-12B-G4-Uncensored`. El modelo esta orientado a tareas de vision "pura" con grounding de interfaz grafica (GUI-grounding), computer-use y seguimiento de trayectorias de cursor.

La relevancia del modelo esta en su nicho: combina un VLM base de 12B con un proceso de abliteracion y fine-tuning destinado a eliminar rechazos, y lo especializa en tareas de agentes que operan sobre pantallas (prediccion de coordenadas, zoom foveal y trayectorias de cursor), un caso de uso que la mayoria de VLMs genericos no cubre con precision. El identificador `G4` y la etiqueta `gemma4_unified` apuntan a que usa la integracion de Gemma 4 en `transformers` en lugar de una arquitectura personalizada.

Se trata de un modelo de publicacion muy reciente y de baja adopcion (25 descargas, 0 likes en el momento de la consulta), con acceso restringido en el Hub: es necesario aceptar las condiciones antes de descargarlo. La informacion publica disponible es limitada, por lo que buena parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (vision-lenguaje, derivada de Gemma 4 12B) |
| Parametros totales | 11.959.730.224 (11.96B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`gemma4_unified`) |

## Arquitectura y entrenamiento

El modelo es un VLM de pipeline `image-text-to-text` construido sobre el checkpoint `google/gemma-4-12B-it` (12B) y la integracion `gemma4_unified` de `transformers`. La cadena declarada en los metadatos es: base `google/gemma-4-12B-it` -> abliteracion/ajuste intermedio `trohrbaugh/gemma-4-12b-it-heretic` -> `FerroLoop/Dextra-1-12B-G4-Uncensored` -> `FerroLoop/Dextra-1.5-12B-G4-Uncensored`. El sufijo `G4` indica la variante Gemma 4 y el sufijo `Uncensored` refleja el proceso de abliteracion aplicado a los pesos para reducir la tendencia al rechazo de peticiones.

Las etiquetas del Hub indican especializacion en `gui-grounding`, `computer-use`, `pure-vision`, `cursor-trajectory` y `foveal-zoom`, es decir, finetuning orientado a agentes visuales que interpretan capturas de pantalla y generan acciones o coordenadas. No se ha publicado informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF/DPO o tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles sobre entradas multimodales (imagen + texto).
- Comprension de imagenes y grounding visual: localizacion de elementos en capturas de pantalla, con especial foco en interfaces graficas.
- `computer-use`: interpretacion de pantallas y generacion de acciones para agentes que operan sobre GUI.
- `foveal-zoom`: capacidad etiquetada para ampliacion foveal, es decir, localizacion y zoom sobre regiones detectadas de la imagen.
- `cursor-trajectory`: modelado de trayectorias de cursor, util en tareas de automatizacion de interfaz.
- Salida conversacional multturno.
- No consta soporte de tool calling, function calling ni modo `thinking` (etiquetas think).

## Casos de uso

- Automatizacion de escritorio (computer-use): el modelo recibe capturas de pantalla y devuelve coordenadas o acciones sobre elementos de la GUI, lo que permite construir agentes RPA sobre aplicaciones legacy sin API.
- Testing visual de interfaces: dado un par (captura, descripcion), el modelo puede localizar el elemento descrito por un test de UI y verificar si aparece en la pantalla esperada.
- Asistentes on-device con vision: atender consultas que requieren leer una imagen, un formulario o un documento escaneado en ingles, aprovechando el tamano 12B para despliegue local con cuantizacion.
- Automatizacion de trayectorias de puntero: en tareas de accesibilidad o simulacion, el modelo predice recorridos de cursor sobre una interfaz, reutilizable para generar demos o datasets de comportamiento.
- Investigacion sobre alineacion y abliteracion: el linaje heretic/uncensored lo hace util para estudiar diferencias de comportamiento entre un VLM base y su version abliterada, comparando tasas de rechazo en tareas de vision.
- Generacion de descripciones y anotaciones para capturas de pantalla: etiquetado de conjuntos de datos de UI con descripciones en ingles.
- Prototipado rapido de agentes multimodales: alternativa a VLMs de 7B-12B comerciales para pruebas internas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en `safetensors` ocupan aproximadamente 24 GB (FP16/BF16), por lo que la inferencia completa necesita >= 24 GB de VRAM mas overhead de vision y KV cache.
- GPU recomendadas: una A100 40GB, H100 80GB o L40S despues de cuantizar; en consumer, una RTX 3090/4090 de 24 GB puede ajustar con cuantizacion, y una RTX 5090 (32 GB) con mayor holgura.
- Cabe en consumer GPU solo con cuantizacion (no constan cuantizaciones GGUF o AWQ publicadas en el Hub).
- Opciones de despliegue: `transformers` con soporte `gemma4_unified` segun los metadatos; vLLM, llama.cpp o Ollama dependen de que se publiquen conversiones compatibles, no disponibles por el momento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dextra-1.5-12B-G4-Uncensored | 11.96B | No disponible | GUI-grounding / computer-use, abliterado | Apache-2.0 | Gated en Hub |
| `google/gemma-4-12B-it` | 12B | No disponible | VLM generalista, instrucciones | Gemma Terms (no confirmado en esta ficha) | Hub publico |
| `FerroLoop/Dextra-1-12B-G4-Uncensored` (modelo base) | 12B | No disponible | Version anterior, computer-use | Apache-2.0 | Hub |
| `trohrbaugh/gemma-4-12b-it-heretic` | 12B | No disponible | VLM abliterado sin especializacion GUI | No disponible | Hub |

Los datos de rendimiento comparativo no estan disponibles. Las diferencias declaradas son de especializacion (GUI/computer-use) y linaje, no de metricas publicadas.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); el uso en castellano no esta garantizado.
- Riesgo de alucinacion en coordenadas y localizacion de elementos: los modelos de grounding visual son especialmente propensos a inventar posiciones cuando el elemento no aparece en la imagen.
- La abliteracion elimina filtros de seguridad: el modelo puede generar contenido inadecuado o instrucciones peligrosas, especialmente en contextos de control de interfaz.
- La especializacion en computer-use implica riesgo de automatizacion erronea; utilice siempre sandboxes y confirmacion humana en acciones destructivas.
- Tamano del repo: 24 GB en `safetensors`; la inferencia en consumer requiere cuantizacion, y no existen conversiones oficiales publicadas.
- Acceso restringido en el Hub (gated): es necesario aceptar los terminos antes de descargar, y la descarga automatizada requiere un token con permisos.
- Licencia Apache-2.0 declarada, aunque el modelo base procede de Gemma 4, por lo que conviene revisar los terminos de Google aplicables al checkpoint original.
- Informacion tecnica del repositorio muy escasa: no constan contexto, tokenizer, plantilla de chat ni datos de benchmarks.
- Modelo de reciente creacion y baja adopcion (25 descargas): sin validacion de la comunidad, no recomendable para produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored
- Modelo base: https://huggingface.co/FerroLoop/Dextra-1-12B-G4-Uncensored
- Checkpoint intermedio heretic: https://huggingface.co/trohrbaugh/gemma-4-12b-it-heretic
- Base original: https://huggingface.co/google/gemma-4-12B-it
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
