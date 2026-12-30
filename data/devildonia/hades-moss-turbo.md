# DeVilDoNia/HaDeS-MOSS-Turbo

## Resumen

HaDeS-MOSS-Turbo es una colección de LoRAs de destilación para la familia de modelos de difusión text-to-image MOSS-Image, desarrollada por el usuario DeVilDoNia. Su propósito es reducir el coste de muestreo de MOSS-Image: frente a la configuración estándar de 25 pasos con CFG 2.5, estos LoRA permiten generar imágenes en 4 u 8 pasos con CFG 1 o 2, manteniendo la fidelidad visual respecto al modelo base.

El repositorio agrupa múltiples variantes (Faithful, Fast, 8-steps v1.0/v2.0, SFT v1.0, v0.6, Diverse v0.6, v0.7), cada una entrenada para un modelo base concreto (MOSS-Image Base o MOSS-Image SFT) y con ajustes de inferencia específicos. Los ficheros DMD ocupan unos 3,5 MB (rango 2, capas 24–41) y los Faithful/Fast unos 31,9 MB (rango 18, mismas capas), lo que los hace extremadamente ligeros frente a LoRAs convencionales.

Su relevancia actual radica en que permiten desplegar MOSS-Image en ComfyUI con tiempos de generación muy reducidos y sin necesidad de reentrenar el modelo completo, incorporando además ajustes específicos para mitigar sesgos de apariencia detectados en turbos anteriores y para mejorar el renderizado de texto y layouts.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de destilación (DMD/PCM) sobre modelo de difusión text-to-image MOSS-Image |
| Parámetros totales | No disponible (LoRA de rango 2 o rango 18 según variante) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el modelo base se distribuye en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file, librería `diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de bajo rango aplicados sobre las capas 24–41 del transformer de difusión de MOSS-Image. Las variantes DMD emplean rango 2 (≈3,5 MB por fichero) y las variantes Faithful y Fast emplean rango 18 (≈31,9 MB). La destilación se realiza con técnicas DMD y PCM para reducir el número de pasos de muestreo necesarios, partiendo de la configuración original de 25 pasos con CFG 2.5.

Según la model card, todos los LoRA se entrenaron desde cero en una única RTX 5090 y sin dataset de imágenes propio, lo que indica un enfoque de destilación guiada por el propio modelo base (auto-destilación). La versión v2.0 se entrenó con el doble de prompts que v1.0, y la variante v1.0 se diseñó explícitamente para corregir el sesgo de apariencia de turbos anteriores (reducción aproximada a la mitad de rostros de Asia Oriental en prompts neutros). Existen variantes específicas para MOSS-Image Base y para MOSS-Image SFT, con recetas de entrenamiento adaptadas a cada uno.

## Capacidades

- Generación de imágenes text-to-image acelerada: 4 u 8 pasos en lugar de 25.
- Soporte de prompt negativo en la variante Faithful (CFG 2), con comportamiento equivalente al modelo base.
- Renderizado de texto dentro de la imagen: la variante v0.6 reporta 6/6 en layout JSON y 3/3 en póster de tres líneas en 16:9.
- Control de composición y layout mediante prompts estructurados (JSON de layout).
- Variante Diverse orientada a preservar la diversidad de caras, poses y objetos en prompts abiertos.
- Compatible con ComfyUI mediante nodos estándar (`LoraLoaderModelOnly` + `KSampler`) o mediante el nodo `MOSS Turbo LoRA` de HaDeS MOSS Suite.
- No dispone de capacidades de tool calling, agentes, visión ni audio: es un adaptador puramente generativo de imagen.

## Casos de uso

- Prototipado rápido en ComfyUI: usar `LoraLoaderModelOnly` con la variante Fast v0.1 (4 pasos, CFG 1) permite iterar sobre prompts en segundos en una RTX 5090, útil para exploración creativa antes de pasar a 25 pasos.
- Generación de pósters y carteles con texto: la variante v0.6 mantiene 6/6 en layout JSON y 3/3 en pósters de tres líneas, adecuada para mockups publicitarios con tipografía controlada.
- Producción de ilustraciones con fidelidad al modelo base: Faithful v0.1 a 8 pasos y CFG 2 reproduce la imagen de Base a 25 pasos para la misma semilla, útil cuando se necesita consistencia con un pipeline existente.
- Generación de retratos y personajes diversos: la variante Diverse v0.6 preserva la dispersión de caras y poses del modelo SFT, apropiada para aplicaciones donde el sesgo de apariencia es crítico.
- Pipelines de generación por lotes en servidores con GPU: al reducir pasos de 25 a 4–8 se multiplica el throughput por 3–6 veces, lo que permite servir más peticiones por GPU en entornos de staging o demos.
- Integración en flujos de diseño asistido: los LoRA pueden encadenarse a otros adaptadores en ComfyUI para estilos concretos, aplicando la aceleración como capa final antes del KSampler.
- Evaluación comparativa de modelos de difusión: los scripts y tablas en `tools/RESULTS.md` del repositorio HaDeS MOSS Suite permiten reproducir las comparativas frente a akhaliq y lodestones.

## Benchmarks y rendimiento

La model card incluye mediciones cualitativas y cuantitativas parciales (conteos por ojo, no benchmarks estándar). Se recogen a continuación los datos disponibles:

| Prueba | akhaliq 4-step v2.0 | Turbo v0.6 | Turbo Diverse v0.6 |
|---|---|---|---|
| Cartel con letrero y tres líneas (6 semillas) | 12 / 12 | 12 / 12 | 12 / 12 |
| Layout JSON, cadenas correctas (6 semillas) | 5 / 6 | 6 / 6 | 5 / 6 |
| Rostros de Asia Oriental en prompt neutro (v2.0 vs v1.0) | no disponible | 10–12 de 48 (v2.0) frente a 19–22 (v1.0) | no disponible |
| Color (croma Lab) a 8 pasos frente a SFT 25 pasos, 1024 px | no disponible | 1,09× | 1,02× |
| Comparativa ciega v0.7 frente a akhaliq 4-step | 5 | 18 (victorias v0.7) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, FID, CLIPScore) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base MOSS-Image, no del LoRA (los LoRA añaden apenas 3,5–31,9 MB). No se especifica VRAM exacta del modelo base en la información disponible.
- GPU recomendadas: el autor entrenó todos los LoRA en una RTX 5090; para inferencia se recomienda al menos una GPU con capacidad suficiente para MOSS-Image en bf16 (no disponible el detalle exacto).
- Cabe en GPU de consumo: sí, según el autor, que entrenó en RTX 5090; no se confirma compatibilidad con GPUs de gama inferior.
- Opciones de despliegue: ComfyUI (nodos estándar `LoraLoaderModelOnly` + `KSampler`, o nodo `MOSS Turbo LoRA` de HaDeS MOSS Suite), y presumiblemente cualquier runtime que cargue safetensors de difusión (Diffusers, no confirmado). No se menciona vLLM, llama.cpp ni Ollama (no aplican a difusión).
- Latencia y throughput: no se publican cifras exactas, pero la reducción de 25 a 4–8 pasos implica una aceleración aproximada de 3–6× en el número de evaluaciones del modelo (con CFG 1 cada paso evalúa una vez; con CFG 2, dos veces).

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaDeS-MOSS-Turbo (Faithful/Fast) | LoRA destilado | 4–8 | 31,9 MB | Apache 2.0 | Hugging Face (DeVilDoNia) |
| akhaliq 4-step v2.0 LoRA | LoRA destilado | 4 | 1,2 GB (rango 128, todas las capas) | no disponible | Hugging Face |
| lodestones Base / Kromoss 8-step LoRA | LoRA destilado | 8 | no disponible | no disponible | Hugging Face |
| Turbo v0.6 / Diverse v0.6 | LoRA destilado | 4 | ≈3,5 MB (DMD) | Apache 2.0 | Hugging Face (DeVilDoNia) |

En las pruebas del autor, Turbo v0.6 iguala a akhaliq en renderizado de texto (12/12) y lo supera en layout JSON (6/6 frente a 5/6), con un tamaño de fichero unas 340 veces menor. La variante v0.7 superó a akhaliq en comparativa ciega 18 a 5 y empató con lodestones hasta 1024 px. No hay datos comparativos frente a otros modelos de difusión (SDXL, FLUX) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: la model card documenta sesgo de apariencia en turbos anteriores (exceso de rostros de Asia Oriental en prompts neutros), parcialmente mitigado en v1.0 y v2.0; la variante Diverse preserva la diversidad del modelo SFT.
- Riesgo de alucinación: inherente a los modelos de difusión; no se documenta una evaluación específica.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de prompt máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia de los modelos base MOSS-Image (OpenMOSS-Team) antes de producción, ya que el LoRA no modifica sus términos.
- Caveat de producción: a 1024 px o más, las variantes Turbo y Turbo Diverse a 4 pasos muestran entre un 6 % y un 14 % menos de color (croma Lab) que SFT a 25 pasos; se recomienda subir a 8 pasos en esos casos.
- Requiere emparejamiento estricto: cada LoRA está entrenado para un modelo base concreto (Base o SFT) y unos ajustes determinados (steps, CFG, shift); usar la combinación incorrecta degrada la calidad.
- No se han publicado evaluaciones formales con métricas estándar (FID, CLIPScore), solo conteos manuales y comparativas ciegas del autor.
- El tamaño del repositorio (0,1 GB) sugiere que no incluye los modelos base; es necesario descargar MOSS-Image por separado desde Comfy-Org/MOSS-Image.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Turbo
- Repositorio de resultados y scripts: https://github.com/Devildonia/HaDeS-MOSS-Suite/blob/main/tools/RESULTS.md
- Modelo base MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Pesos ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Paper de referencia DMD (arXiv:2405.18407): https://arxiv.org/abs/2405.18407
