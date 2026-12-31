# MATLOWAI/MOSS-Image-SFT-DeBand

## Resumen

MOSS-Image-SFT-DeBand es un conjunto de LoRAs correctivas publicadas por MATLOWAI para el modelo de difusion texto-a-imagen OpenMOSS-Team/MOSS-Image-SFT. Su proposito es eliminar las bandas verticales de color tenues y regularmente espaciadas que el modelo SFT original dibuja en superficies lisas como cielos, niebla, fondos y paredes.

El repositorio no contiene un modelo completo, sino adaptadores LoRA de diferencia exacta de pesos que revierten parcialmente ciertas capas del transformer de SFT hacia los pesos del modelo Base. La correccion principal cubre las cinco ultimas capas (37-41), una correccion extra cubre las capas 32-36, y se anaden workflows preconfigurados para ComfyUI con presets de 10 a 25 pasos, ademas de variantes Turbo de 4 a 8 pasos.

Es relevante porque ataca un artefacto de generacion muy visible en produccion grafica (degradados y cielos) sin necesidad de reentrenar el modelo ni de nodos personalizados, y porque el autor publica el analisis completo, las herramientas de medicion y una comparativa interactiva con otras soluciones de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de diferencia de pesos) sobre un transformer de difusion texto-a-imagen; el modelo base es MOSS-Image-SFT |
| Parametros totales | no disponible (el repo ocupa 18.5 GB e incluye varios adaptadores y workflows) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en los LoRA principales; existe un repo hermano con modelos int8 fusionados de 5.4 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusion-single-file); workflows en JSON para ComfyUI |

## Arquitectura y entrenamiento

Cada LoRA es una diferencia exacta de pesos que convierte determinadas capas del transformer del modelo SFT de vuelta a los pesos del modelo Base. La correccion principal afecta a las ultimas cinco capas (37-41), la correccion extra a las capas 32-36, y el resto de la red queda intacta. No se indica en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; el metodo de obtencion de los adaptadores es analitico (diferencia de pesos entre SFT y Base), no un entrenamiento supervisado con datos nuevos.

Se publican tres adaptadores: `moss_image_sft_banding_fix_L37-41_bf16.safetensors`, `moss_image_sft_banding_fix_L32-36_extra_bf16.safetensors` y un `deband_strong` experimental en `loras/moss_image_sft_deband_strong_full_bf16.safetensors`. El autor documenta el proceso de identificacion de capas en ANALYSIS.md y el estudio completo en RESEARCH.md, incluyendo lo que no funciono. Los presets combinan la correccion con LoRAs de velocidad de la comunidad; los presets Turbo (4-8 pasos) requieren dos nodos personalizados y funcionan mejor cerca de 1 megapixel.

## Capacidades

- Generacion de imagenes texto-a-imagen sobre el modelo base MOSS-Image-SFT en ComfyUI.
- Eliminacion de bandas verticales de color en cielos, niebla, degradados, fondos y paredes.
- Control de intensidad mediante el peso del LoRA (1.0 estandar; 1.2 para la maxima limpieza con DeBand Strong).
- Aplicacion en dos niveles: Quality (fix principal), Quality+ (ambos fixes) y DeBand Strong (limpieza maxima, experimental).
- Presets de generacion con distintos compromisos de pasos y calidad: Quality (25 pasos), Balanced (14 pasos), Fast y Fast alt (10 pasos), y Turbo (4-8 pasos).
- Integracion con LoraLoaderModelOnly en el workflow de MOSS-Image, sin nodos personalizados para los presets estandar.
- Soporte de resoluciones de 768x1024 y 1024x1024 e imagenes anchas de 1536 px o mas (donde las bandas son mas frecuentes).
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, tool calling ni agentes.

## Casos de uso

- Ilustracion comercial con cielos y degradados: aplicar el LoRA principal a 1.0 sobre el workflow SFT para eliminar bandas en cielos amplios que son habituales en imagenes de 1536 px o mas.
- Fondos y paredes lisas en fotografia de producto: usar el preset Quality+ (ambos fixes) para limpiar superficies planas en imagenes como bodegones o botellas, donde las bandas son mas visibles.
- Generacion rapida en produccion: usar los presets Fast o Fast alt de 10 pasos cuando se necesita volumen de imagenes con una limpieza aceptable.
- Iteracion en tiempo real: emplear los presets Turbo de 4-8 pasos a 1024x1024 para exploracion de prompts, sabiendo que en tamanos mayores aparecen artefactos de tiling.
- Igualar referencias de modelos alternativos: aplicar DeBand Strong a 1.0 o 1.2 cuando se requiere la maxima limpieza de bandas (por ejemplo, para comparar o migrar desde MOSS-Image Base).
- Despliegue sin LoRAs en entornos gestionados: usar el repo MOSS-Image-SFT-DeBand-int8 con los modelos int8 de 5.4 GB que ya llevan la correccion y el preset Fast fusionados.
- Evaluacion comparativa de soluciones: usar la pagina interactiva de comparacion (matlowai.github.io/MOSS-DeBand) o la version local en `web/` para decidir entre el fix del autor, Destripe LoRA de nynxz y DeBand Strong.
- Investigacion sobre artefactos de difusion: reutilizar las herramientas de medicion en `research/` para cuantificar banding con una puntuacion donde 1.0 significa imagen limpia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, etc.) en la informacion disponible, ya que no aplica a un modelo de difusion. El autor aporta metricas especificas de banding: una puntuacion de bandas (aproximadamente 1.0 equivale a limpio) y una medida de fidelidad respecto a la imagen de SFT sin modificar, evaluadas sobre cinco prompts de prueba a 768x1024 con semilla 11, incluyendo el caso mas dificil (cielo de fiordo) donde solo Quality+ limpia por completo el cielo.

| Metrica | Resultado disponible |
|---|---|
| Puntuacion de banding | ~1.0 = limpio (escala del autor); valores por preset en images/presets_* |
| Fidelidad a SFT | Disminuye en el orden: nynxz Destripe > fix principal > Quality+ > DeBand Strong |
| Cielo de fiordo (caso mas dificil) | Solo Quality+ lo limpia por completo |
| Pasos por preset | 25 (Quality / Quality+), 14 (Balanced), 10 (Fast / Fast alt), 4-8 (Turbo) |

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base en esta informacion; el repo pesa 18.5 GB e incluye varios adaptadores e imagenes de ejemplo.
- Los LoRA son de bf16 y se cargan junto al modelo base MOSS-Image-SFT (`moss_image_sft_bf16.safetensors` de Comfy-Org/MOSS-Image), por lo que la VRAM dominante la determina el modelo base, no el adaptador.
- Existe una alternativa int8 fusionada (MOSS-Image-SFT-DeBand-int8) con modelos de 5.4 GB que reduce los requisitos de memoria y elimina la necesidad de cargar LoRAs o nodos personalizados.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: ComfyUI (workflows JSON incluidos, con LoraLoaderModelOnly), y modelos int8 de archivo unico via diffusion-single-file. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles; el coste en pasos varia entre 4-8 (Turbo), 10 (Fast), 14 (Balanced) y 25 (Quality).

## Comparativa con modelos similares

| Solucion | Naturaleza | Compromiso | Notas |
|---|---|---|---|
| nynxz Destripe LoRA | LoRA comunitario construido sobre esta investigacion | Cambio minimo, imagen casi identica a SFT | Recomendado como arreglo mas suave |
| Fix principal L37-41 | LoRA de este repo | Limpieza moderada, buena fidelidad | Uso estandar a 1.0 |
| Quality+ (L37-41 + L32-36) | Dos LoRA este repo | Mayor limpieza, ligero alejamiento de SFT | Unico que limpia por completo el cielo de fiordo |
| DeBand Strong | LoRA experimental este repo | Limpieza maxima salvo Base, mayor deriva en rostros y detalle fino | Ajustado al sampler del repo (CFG 3 + SLG + TSR); no apilar con los otros fixes |
| MOSS-Image-SFT-DeBand-int8 | Modelo fusionado int8 (5.4 GB) | Fix y preset Fast integrados | Sin LoRAs ni nodos personalizados |
| MOSS-Image Base (OpenMOSS-Team) | Modelo base | Maxima limpieza de bandas segun el autor | Distinto comportamiento general respecto a SFT |

## Limitaciones y advertencias

- El repo contiene adaptadores LoRA, no un modelo autosuficiente: requiere el modelo base OpenMOSS-Team/MOSS-Image-SFT y, en ComfyUI, los ficheros de Comfy-Org/MOSS-Image.
- DeBand Strong es experimental: mueve mas los rostros y el detalle fino, y esta ajustado al sampler concreto del repo (CFG 3 + SLG + TSR); si se cambia de sampler el resultado puede degradarse.
- DeBand Strong no debe apilarse con los fixes L37-41 y L32-36.
- Los presets Turbo (4-8 pasos) requieren dos nodos personalizados y producen tiling en resoluciones superiores a aproximadamente 1 megapixel.
- Las bandas persisten con mas frecuencia en cielos y degradados suaves y en imagenes anchas de 1536 px o mas: puede ser necesario el preset Quality+.
- La fidelidad a la imagen original de SFT se reduce a medida que aumenta la fuerza de la limpieza; no existe un ajuste sin compromiso.
- No hay informacion sobre sesgos, idiomas o alucinacion multimodal; las limitaciones propias del modelo de difusion base no se documentan en este repo.
- Licencia Apache 2.0: permite uso comercial sin restricciones declaradas, pero conviene verificar las condiciones del modelo base y de los LoRAs de velocidad de la comunidad incluidos en los presets, que tienen sus propias licencias.
- No se dispone de requisitos de hardware, VRAM ni rendimiento medidos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand
- Version int8 fusionada: https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand-int8
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base empaquetado para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Destripe LoRA de nynxz: https://huggingface.co/nynxz/MOSS-Image
- Comparativa interactiva: https://matlowai.github.io/MOSS-DeBand/
- Estudio completo: RESEARCH.md (en el repositorio)
- Analisis de capas: ANALYSIS.md (en el repositorio)
- Herramientas de medicion: research/README.md (en el repositorio)
- Workflows: workflows/moss_banding_fix_presets.json y workflows/moss_banding_fix_presets_rapid_moss.json
