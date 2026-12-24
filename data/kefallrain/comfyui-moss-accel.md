# kefallrain/comfyui-moss-accel

## Resumen

comfyui-moss-accel es un paquete de nodos y flujos de trabajo para ComfyUI, distribuido como adaptador LoRA, que acelera la generacion de imagenes con MOSS-Image-Base (OpenMOSS-Team). El autor, kefallrain, publica un LoRA de guia de rango 32 (`moss_base_guide_r32.safetensors`) que traslada a los pesos el efecto del guidance (CFG), reduciendo el numero de evaluaciones del modelo (NFE) necesarias por imagen. En lugar de los 50 pasos originales (100 NFE con CFG mayor que 1), el flujo de 13 pasos realiza 17 NFE.

El repo ocupa 6,8 GB e incluye los flujos, el instalador y el LoRA; los pesos principales (modelo de difusion INT8 de 5,41 GB, codificador de texto Qwen3.5 de 9,75 GB y VAE de 0,25 GB) se descargan desde Comfy-Org/MOSS-Image. Sobre una RTX 5080, el tiempo mediano de muestreo pasa de 16,4 s (50 pasos originales, INT8) a 2,9 s con 17 NFE y el LoRA de guia, a 1,0-1,4 megapixeles y sin contar codificador de texto ni VAE.

Es relevante ahora porque las arquitecturas de difusion con codificador de texto de 9B tienen costes de inferencia altos en hardware de consumo, y esta propuesta reduce las pasadas por imagen sin reentrenar el modelo base. No es un modelo de lenguaje: no tiene parametros de generacion de texto, contexto ni cuantizaciones GGUF; las especificaciones se orientan a difusion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA rango 32 sobre modelo de difusion MOSS-Image-Base; codificador de texto Qwen3.5 9B) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (aplica al codificador de texto Qwen3.5 de 9B; no publicado en la ficha) |
| Tipos de cuantizacion | INT8 (pesos `int8_convrot` en los ficheros del modelo base); el LoRA se distribuye en safetensors sin cuantizacion indicada |
| Idiomas soportados | en, zh (etiquetas de la model card; prompts de texto en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA de 0,15 GB); flujos en JSON para ComfyUI |

## Arquitectura y entrenamiento

El objeto publicado es un adaptador LoRA de rango 32 (`moss_base_guide_r32.safetensors`, 0,15 GB) que se carga sobre MOSS-Image-Base, un modelo de difusion de imagenes con codificador de texto Qwen3.5 de 9B en INT8 y VAE `flux2-vae_small`. La finalidad del adaptador es absorber el efecto del guidance (CFG) en los propios pesos: con CFG mayor que 1, un paso normal cuesta dos pasadas (prompt positivo y negativo), de modo que los 50 pasos originales son 100 NFE; con el LoRA de guia, la mayoria de pasos necesitan una sola pasada y 13 pasos equivalen a 17 NFE. El paquete incluye nodos propios (`MOSSQuantLoRADelivery`, que permite anadir LoRA sin alterar los pesos INT8) y flujos preconfigurados.

No se detalla en la informacion disponible el procedimiento de entrenamiento del LoRA (dataset, tokens, pasos de entrenamiento, si uso destilacion o RLHF/DPO). Si se indica que los LoRA de estilo adicionales deben entrenarse sobre MOSS-Image-Base y que, si se combinan con el LoRA de guia, se cargan despues de el con `LoraLoaderModelOnly`.

## Capacidades

- Generacion de imagenes texto-a-imagen con MOSS-Image-Base, con reduccion de NFE (17 y 24 NFE frente a 100 NFE del flujo original).
- Efecto de guidance incorporado en pesos mediante el LoRA de guia, sin negativa explicita en la mayoria de pasos.
- Redaccion de texto en imagen ("lettering") mas fiable que los flujos rapidos sin LoRA, segun el autor.
- Soporte de prompts negativos cuando se usa el flujo de 17 NFE sin LoRA de guia.
- Compatibilidad con LoRA de estilo sobre MOSS-Image-Base (carga detractores baypaseados y en serie con el de guia).
- Adicion de LoRA sobre los pesos INT8 sin recuantizar gracias al nodo `MOSSQuantLoRADelivery`.
- Instalacion asistida por script (`install.py`, `install.bat`) y por agente (`AGENT_SETUP.md`), con reanudacion de descargas y comprobacion de SHA-256.
- Soporte de prompts en ingles y chino.
- Sin capacidades de tool calling, agentes, audio, codigo ni razonamiento multi-paso: no es un LLM.

## Casos de uso

- Prototipado rapido de imagenes en local: permite iterar sobre un prompt en menos de 3 segundos por muestreo en una RTX 5080, lo que facilita probar composicion y estilo antes de lanzar un render final de mayor calidad.
- Produccion de lotes en hardware de consumo: el flujo de 17 NFE con LoRA de guia reduce el coste por imagen un orden de magnitud respecto al flujo de 50 pasos, adecuado para generar bancos de variaciones.
- Integracion en ComfyUI existente: el instalador anade las cuatro dependencias (modelo, codificador, VAE y LoRA) y los flujos en la lista de Workflows, permitiendo reutilizar la instalacion sin configuracion manual.
- Aplicacion de LoRA de estilo sin perder la aceleracion: el flujo de 24 NFE con ranuras LoRA y `MOSSQuantLoRADelivery` permite combinar estilos sobre pesos INT8 manteniendo el esquema de muestreo rapido.
- Generacion de imagenes con texto legible: el flujo de 17 NFE + LoRA de guia se presenta como el mas fiable en "lettering", util para carteles, portadas y mock-ups con texto corto.
- Comparativa de calidad frente al flujo original: el flujo `tcfg_20` (33 NFE, 9,65 s a 896x1600) sirve de referencia para evaluar la perdida de detalle de los modos rapidos antes de fijar uno en produccion.
- Despliegue automatizado en entornos gestionados: los ficheros API JSON permiten lanzar los flujos desde la API de prompts de ComfyUI, util para pipelines por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son tiempos medianos de muestreo del nodo sampler en INT8, a 1,0-1,4 megapixeles, RTX 5080, ComfyUI 0.46, sin contar codificador de texto ni VAE:

| Flujo | NFE | Tiempo mediano |
|---|---|---|
| Original 50 pasos | 100 | 16,4 s |
| Original 50 pasos a 896 x 1600 | 100 | 28,32 s |
| 17 NFE + Guide LoRA | 17 | 2,9 s |
| 17 NFE | 17 | 2,9 s |
| 24 NFE | 24 | 4,0 s |
| `tcfg_20` a 896 x 1600 | 33 | 9,65 s |

Con dos LoRA de estilo cargados, los tiempos medianos son 2,9 s (17 NFE + Guide LoRA), 2,9 s (17 NFE) y 4,0 s (24 NFE). No se proporcionan cifras de calidad subjetiva ni metricas FID/CLIP.

## Requisitos de hardware

- GPU NVIDIA obligatoria segun la model card; no se menciona soporte AMD, Apple o CPU.
- VRAM estimada: no disponible de forma explicita. Los pesos suman 15,56 GB en INT8 (5,41 GB de modelo de difusion, 9,75 GB de codificador de texto, 0,25 GB de VAE, 0,15 GB de LoRA), por lo que se requiere una GPU con holgura por encima de esa cifra.
- GPU recomendada por el autor: RTX 5080 (tiempos publicados). No se publican datos para A100, H100 u otras.
- Espacio en disco: unos 20 GB libres (descarga total de 15,6 GB mas el entorno de ComfyUI).
- Software: ComfyUI 0.46.0 o superior y Python del entorno de ComfyUI.
- Despliegue: ComfyUI (nodos propios, flujos Canvas y API JSON). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: 2,9 s por imagen a 1,0-1,4 megapixeles en el modo de 17 NFE (RTX 5080); el flujo con `MOSSQuantLoRADelivery` no tiene tiempo medido ("slower, not timed here"). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros / peso | NFE o pasos | Contexto o resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| comfyui-moss-accel (LoRA + flujos) | LoRA 0,15 GB; base 15,56 GB en INT8 | 17 / 24 / 33 NFE | 1,0-1,4 Mpx; 896 x 1600 medido | Apache 2.0 | Hugging Face, GitHub, Civitai |
| MOSS-Image-Base (sin aceleracion) | Mismo base | 100 NFE (50 pasos) | Igual | No disponible en la ficha | OpenMOSS-Team/MOSS-Image-Base |
| Comfy-Org/MOSS-Image (pesos empaquetados) | INT8 convrot | Sin flujo rapido propio | Igual | No disponible en la ficha | Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de difusion (por ejemplo, familia Flux o SD) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos del adaptador ni del modelo base en la informacion disponible; al ser texto-a-imagen puede heredar sesgos del dataset de MOSS-Image-Base, no auditado aqui.
- Alucinacion: en difusion el equivalente es la generacion de texto en imagen defectuosa o composiciones incoherentes; el autor solo indica que el flujo de 17 NFE + LoRA tiene el "lettering" mas fiable entre los flujos rapidos, sin garantias.
- Ambiguedad de nomenclatura: la ficha de Hugging Face publica la etiqueta de idiomas como no disponible, mientras que la model card declara en y zh; tratar el soporte multilingue como limitado a esos dos idiomas.
- Licencia: Apache 2.0 para el repositorio del adaptador; no se detalla la licencia del modelo base ni de los pesos de Comfy-Org/MOSS-Image en la ficha, por lo que debe verificarse antes de uso comercial.
- Requisitos estrictos: solo GPU NVIDIA y ComfyUI 0.46.0 o superior; el instalador no sobrescribe ficheros existentes y descarga 15,6 GB, lo que exige ~20 GB libres.
- LoRA de estilo: deben entrenarse sobre MOSS-Image-Base y cargarse despues del LoRA de guia; ignorar el orden puede degradar el resultado.
- Rendimiento no medido: el flujo de 24 NFE con `MOSSQuantLoRADelivery` no tiene tiempos publicados; todos los tiempos son medianas del nodo sampler, sin incluir codificador de texto ni VAE, a 1,0-1,4 Mpx y en una unica GPU, por lo que no son extrapolables a otras tarjetas.
- Sin resultados cuantitativos de calidad: no hay benchmarks de fidelidad, FID ni CLIP que respalden la equivalencia calidad-frente-a-50-pasos; la evaluacion depende de las comparativas visuales enlazadas por el autor.
- Comunidad minima: el repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/comfyui-moss-accel
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Pesos empaquetados de Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Repositorio GitHub: https://github.com/lepetitprince716-prog/comfyui-moss-accel
- Instrucciones para agentes: https://github.com/lepetitprince716-prog/comfyui-moss-accel/blob/main/AGENT_SETUP.md
- Manifiesto de ficheros y SHA-256: https://github.com/lepetitprince716-prog/comfyui-moss-accel/blob/main/models.json
- Instalador: https://raw.githubusercontent.com/lepetitprince716-prog/comfyui-moss-accel/main/install.py
- Paquete para Windows: https://github.com/lepetitprince716-prog/comfyui-moss-accel/releases/latest/download/moss_image_setup.zip
- Comparativas visuales: https://lepetitprince716-prog.github.io/comfyui-moss-accel/
- Civitai: https://civitai.com/models/3072907
- Flujo 17 NFE + Guide LoRA: https://huggingface.co/kefallrain/comfyui-moss-accel/blob/main/workflows/moss_base_guide_17nfe.json
- LoRA de guia: https://huggingface.co/kefallrain/comfyui-moss-accel/resolve/main/loras/moss_base_guide_r32.safetensors
- Referencias citadas en las etiquetas: arXiv:2503.07274 y arXiv:2609.38154 (no descritos en la ficha)
