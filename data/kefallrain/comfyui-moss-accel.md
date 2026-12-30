# kefallrain/comfyui-moss-accel

## Resumen

`comfyui-moss-accel` es un paquete de nodos, flujos de trabajo y adaptadores LoRA para ComfyUI que acelera la generacion de imagenes con el modelo MOSS-Image, desarrollado por OpenMOSS y disponible como modelo base `OpenMOSS-Team/MOSS-Image-Base`. El autor del repositorio es kefallrain y el proposito principal es reducir de forma drastica el coste de muestreo: pasa de 100 NFE (50 pasos con CFG activado) a 17 NFE mediante una combinacion de destilacion de pasos, eliminacion del clasificador libre de guia y una LoRA guia de rango 32 entrenada sobre el modelo base.

La relevancia practica del paquete es la mejora de latencia medida y reproducible: en una RTX 5080 con pesos INT8, los 50 pasos originales tardan 16,4 s (mediana del nodo de muestreo, 1,0-1,4 megapixeles), frente a 2,9 s con 17 NFE + Guide LoRA y 4,0 s con 24 NFE. El repositorio incluye instalador automatico para Windows y Linux, comprobacion de integridad SHA-256, y flujos listos para arrastrar al lienzo de ComfyUI, lo que lo convierte en una pieza de infraestructura de inferencia mas que en un modelo independiente.

El repositorio pesa 6,8 GB y la instalacion completa descarga alrededor de 15,6 GB repartidos entre el difusor INT8, el codificador de texto Qwen3.5 de 9B en INT8, el VAE de Flux 2 y la LoRA guia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA y flujos para el modelo de difusion MOSS-Image-Base) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (difusor y codificador de texto `int8_convrot`) |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`diffusion-single-file`); LoRA en safetensors (`moss_base_guide_r32.safetensors`) |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |
| Relacion con el base | Adaptador (LoRA guia de rango 32) |
| Libreria | diffusion-single-file |
| Tarea | text-to-image |
| Tamano del repo | 6,8 GB |
| Descargas registradas | 1223 |

Artefactos necesarios para la instalacion manual:

| Archivo | Carpeta destino | Tamano |
|---|---|---:|
| `moss_image_base_int8_convrot.safetensors` | `ComfyUI/models/diffusion_models` | 5,41 GB |
| `qwen3.5_9b_int8_convrot.safetensors` | `ComfyUI/models/text_encoders` | 9,75 GB |
| `flux2-vae_small.safetensors` | `ComfyUI/models/vae` | 0,25 GB |
| `moss_base_guide_r32.safetensors` | `ComfyUI/models/loras` | 0,15 GB |

## Arquitectura y entrenamiento

El componente diferencial es una LoRA guia (`moss_base_guide_r32`) de rango 32 entrenada como adaptador sobre `OpenMOSS-Team/MOSS-Image-Base`. Su funcion es incorporar en los pesos el efecto del clasificador libre de guia (CFG), de modo que la red pueda aproximar la trayectoria de muestreo sin necesidad de evaluar dos veces el modelo por paso. Con CFG mayor que 1, cada paso convencional cuesta dos pasadas (prompt positivo y prompt negativo); al absorber ese efecto en los pesos, la mayoria de los pasos requiere una sola pasada, y 13 pasos de muestreo se traducen en 17 NFE.

La canalizacion se apoya en tres piezas cuantizadas en INT8 con formato `convrot`: el difusor MOSS-Image-Base, un codificador de texto Qwen3.5 de 9B y un VAE derivado de Flux 2 (`flux2-vae_small`). No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la informacion disponible. Los dos articulos referenciados en las etiquetas del repositorio (arXiv:2503.07274 y arXiv:2609.38154) no se han podido verificar en detalle con la informacion proporcionada.

El flujo `MOSSQuantLoRADelivery` permite cargar LoRA de estilo adicionales sin alterar los pesos INT8 previamente fusionados, lo que resuelve el problema habitual de degradacion al apilar adaptadores sobre pesos cuantizados.

## Capacidades

- Generacion de imagenes texto-a-imagen con el modelo MOSS-Image-Base en ComfyUI.
- Muestreo acelerado: 17 NFE (2,9 s), 24 NFE (4,0 s) y `tcfg_20` con 33 NFE (9,65 s a 896x1600) frente a los 100 NFE del flujo original.
- Render de texto y rotulacion fiable: el flujo de 17 NFE + Guide LoRA se presenta como el de mejor detalle y letras mas consistentes entre los flujos rapidos.
- Composición y control: el flujo `tcfg_20` esta pensado para LoRA de estilo fuertes o como referencia comparativa.
- Encadenamiento de LoRA de estilo mediante `LoraLoaderModelOnly` despues de la LoRA guia.
- Instalacion automatizada con instalador en Python, soporte de `--dry-run`, `--yes`, `--workflow` y `--models`, reanudacion de descargas y verificacion SHA-256.
- Compatibilidad con flujos para la API de prompts (archivos `.api.json`).
- Soporte multilenguaje: prompts en ingles y chino.
- No dispone de: generacion de video, audio, tool calling, capacidades de agente ni modo de razonamiento (es un adaptador de difusion, no un LLM).

## Casos de uso

- Prototipado rapido de imagenes en estudio: con 2,9 s por imagen a 1,0-1,4 megapixeles en RTX 5080, un disenador puede iterar decenas de variaciones en pocos minutos, y la LoRA guia mantiene el detalle del flujo de 50 pasos.
- Generacion de carteles y rotulacion publicitaria: el flujo de 17 NFE + Guide LoRA es el mas fiable en renderizado de letras, lo que lo hace adecuado para portadas, banners y piezas con texto en ingles o chino.
- Produccion de ilustraciones a mayor resolucion: con `tcfg_20` a 896x1600 (9,65 s) se obtiene mayor fidelidad de estilo con LoRA de estilo apiladas, util para assets de comic, fondos y material editorial.
- Automatizacion de pipelines de contenido mediante la API de ComfyUI: los archivos `.api.json` permiten lanzar generaciones desde sistemas externos, integrando el flujo de 17 o 24 NFE en un backplane de creacion de contenido bajo demanda.
- Catalogos de e-commerce y fondos de producto: el detalle de la LoRA guia a baja latencia permite generar fondos y escenas para fichas de producto en lote, reduciendo el coste por imagen frente al muestreo de 50 pasos.
- Investigacion en destilacion de difusion: el paquete es una implementacion reproducible de un metodo de absorcion de CFG en pesos, util para comparar estrategias de aceleracion (17 NFE con guia frente a 17/24 NFE sin guia frente a `tcfg_20`).
- Despliegue asistido por agentes: el repositorio incluye `AGENT_SETUP.md` y un prompt pensado para que un agente de codigo (Claude Code, Codex y similares) instale y valide el flujo `moss_base_guide_17nfe` en una maquina, util para equipos que estandarizan entornos de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, MMLU/HumanEval/GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo es de latencia, medido por el autor en el nodo de muestreo (sin contar codificador de texto ni VAE), con el modelo en INT8, ComfyUI 0.46 y una RTX 5080:

| Flujo | NFE | Tiempo de muestreo (mediana) | Notas |
|---|---:|---:|---|
| 17 NFE + Guide LoRA | 17 | 2,9 s | Mejor detalle y letras fiables entre los rapidos |
| 17 NFE (sin LoRA) | 17 | 2,9 s | Permite prompt negativo propio |
| 24 NFE (sin LoRA) | 24 | 4,0 s | Mas detalle que 17 NFE |
| `tcfg_20` | 33 | 9,65 s | Medido a 896x1600 |
| 50 pasos originales | 100 | 16,4 s (28,32 s a 896x1600) | Referencia base |

Con dos LoRA de estilo apiladas sobre 17 NFE + Guide LoRA, la mediana se mantiene en 2,9 s en el mismo equipo, segun la model card.

## Requisitos de hardware

- GPU NVIDIA con soporte CUDA; el autor indica explicitamente que se necesita una GPU NVIDIA.
- ComfyUI 0.46.0 o superior.
- Espacio libre en disco: aproximadamente 20 GB (la instalacion descarga 15,6 GB en cuatro archivos; el repo pesa 6,8 GB).
- Medidas de referencia en RTX 5080 con pesos INT8: 2,9 s por imagen a 1,0-1,4 megapixeles en 17 NFE.
- Cabe en GPU de consumo en tanto en cuanto se use una NVIDIA con memoria suficiente para el difusor INT8 (5,41 GB), el codificador de texto Qwen3.5 9B INT8 (9,75 GB), el VAE (0,25 GB) y la LoRA (0,15 GB); la cifra exacta de VRAM no esta publicada y depende de si los componentes se cargan y descargan de forma secuencial.
- Opciones de despliegue soportadas: ComfyUI (nodos y flujos), API de prompts de ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia estimada de extremo a extremo no disponible (el autor solo publica la mediana del nodo de muestreo, sin codificador de texto ni VAE).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `comfyui-moss-accel` (adaptador sobre MOSS-Image-Base) | No disponible (LoRA r32 + pesos base en INT8) | No disponible | 2,9 s por imagen a 17 NFE (RTX 5080) | Apache 2.0 | Hugging Face, GitHub, ModelScope, Civitai |
| MOSS-Image-Base original (OpenMOSS-Team) | No disponible | No disponible | 16,4 s a 50 pasos / 100 NFE (misma GPU) | No disponible | Hugging Face |
| Otros aceleradores de difusion cuantizados compatibles con ComfyUI | No disponible | No disponible | No disponible | Licencias varias | Hugging Face |

No se han podido identificar en la informacion proporcionada alternativas directamente comparables con datos verificables de parametros, contexto y rendimiento; el único punto de comparacion solido es el modelo base MOSS-Image-Base frente a su version acelerada.

## Limitaciones y advertencias

- Solo se han documentado prompts en ingles y chino; el comportamiento con castellano u otros idiomas no esta verificado.
- Los tiempos publicados corresponden a una RTX 5080 con ComfyUI 0.46 y pesos INT8; en GPUs menos potentes la mejora relativa se mantiene, pero los valores absolutos seran mayores.
- La LoRA guia absorbe el efecto de CFG, lo que en la practica reduce el margen para controlar la composicion mediante prompt negativo; para ese caso el autor ofrece el flujo de 17 NFE sin LoRA.
- La cuantizacion INT8 introduce una perdida de calidad frente a pesos en mayor precision que no se cuantifica en la model card.
- Riesgo de alucinacion visual y artefactos propios de la difusion a bajo NFE: los flujos de 17 NFE estan pensados para maximizar velocidad, y el autor recomienda `tcfg_20` cuando se necesitan LoRA de estilo agresivas.
- La licencia del repositorio es Apache 2.0, pero no se explicita la licencia del modelo base MOSS-Image-Base ni las condiciones de uso comercial de este; conviene revisar la ficha del modelo base antes de un uso en produccion.
- El instalador descarga contenido desde GitHub y Hugging Face; en entornos corporativos habra que revisar los binarios y configurar `HF_ENDPOINT` si se usa un espejo.
- El repositorio esta vinculado a dos articulos en arXiv; uno de los identificadores (2609.38154) corresponde a una fecha posterior a la actual, por lo que no ha podido verificarse su contenido.
- No se documentan sesgos ni evaluaciones de seguridad del modelo generativo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kefallrain/comfyui-moss-accel
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Codigo fuente en GitHub: https://github.com/lepetitprince716-prog/comfyui-moss-accel
- Guia de instalacion para agentes: https://github.com/lepetitprince716-prog/comfyui-moss-accel/blob/main/AGENT_SETUP.md
- Inventario de archivos con tamano y SHA-256: https://github.com/lepetitprince716-prog/comfyui-moss-accel/blob/main/models.json
- Instalador Windows: https://github.com/lepetitprince716-prog/comfyui-moss-accel/releases/latest/download/moss_image_setup.zip
- Instalador Python: https://raw.githubusercontent.com/lepetitprince716-prog/comfyui-moss-accel/main/install.py
- Comparativas a resolucion completa: https://lepetitprince716-prog.github.io/comfyui-moss-accel/
- Espejo en ModelScope: https://modelscope.cn/models/mypr1nce/comfyui-moss-accel
- Ficha en Civitai: https://civitai.com/models/3072907
- Pesos en Hugging Face (organizacion Comfy-Org): https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/diffusion_models/moss_image_base_int8_convrot.safetensors
- Articulos referenciados: https://arxiv.org/abs/2503.07274 y https://arxiv.org/abs/2609.38154
