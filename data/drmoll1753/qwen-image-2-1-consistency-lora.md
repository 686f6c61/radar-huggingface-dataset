# Drmoll1753/Qwen-Image-2.1-Consistency-LoRA

## Resumen

Qwen-Image-2.1-Consistency-LoRA es un adaptador LoRA de rango 32 desarrollado por el usuario Drmoll1753 (conocido en la comunidad como ausboss) para el modelo base Qwen/Qwen-Image-2.1, un modelo de edicion de imagenes de Qwen. El LoRA resuelve un problema concreto de Qwen Image 2.1: cuando se pide una edicion estilistica (por ejemplo, convertir una foto en acuarela, comic o anime), el modelo base tiende a reencuadrar o desplazar ligeramente la imagen resultante, de modo que los rasgos no coinciden con la original. Este adaptador fuerza a que la edicion se realice sobre el marco de la imagen original, manteniendo la alineacion pixel a pixel.

El adaptador se distribuye en formato safetensors con el formato de claves de ComfyUI (`diffusion_model.transformer_blocks.*`) y contiene 384 tensores que cargan sobre los pesos oficiales de Comfy-Org de Qwen Image 2.1. El repositorio ocupa 0,3 GB e incluye dos checkpoints (paso 1500 y paso 2000) y dos flujos de trabajo de ComfyUI. La licencia declarada es `qwen-research-license`, heredada del modelo base.

Es relevante porque aborda una limitacion practica muy comun en pipelines de edicion de imagen con modelos de difusion: la deriva geometrica entre la imagen de entrada y la de salida, que rompe flujos de trabajo de retoque, edicion localizada o consistencia entre frames.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen/Qwen-Image-2.1; rango 32; 384 tensores en formato de claves de ComfyUI (`diffusion_model.transformer_blocks.*`) |
| Parametros totales | no disponible (tamano del repo: 0,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el LoRA se usa con los pesos del modelo base; el autor menciona el modelo Comfy-Org INT8 de Qwen Image 2.1 en sus pruebas) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research-license (declarada como `other` en Hugging Face) |
| Formato de pesos | safetensors (`qwen-image-2.1-consistency.safetensors`, `qwen-image-2.1-consistency-2000.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con ai-toolkit sobre pares de edicion de Qwen Image 2.1. No es un modelo independiente: se carga como adaptador sobre el modelo base Qwen/Qwen-Image-2.1 y modifica las capas del transformer de difusion. El autor indica que entrenó el adaptador con un conjunto de pares de edicion para reforzar la consistencia de pixeles, y que el dataset pudo haber provocado sobreajuste en ciertos tipos de edicion (concretamente, que ignore movimientos como nuevas poses o cabezas giradas).

Se publican dos checkpoints: el paso 1500, recomendado como punto de partida porque conserva el aspecto propio de Qwen, y el paso 2000, que ofrece la alineacion mas estricta pero produce pinturas algo mas palidas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un LoRA de difusion). El autor menciona que planea una version v2 con un dataset revisado.

## Capacidades

- Edicion de imagen a imagen (pipeline `image-to-image`) sobre Qwen Image 2.1, manteniendo la alineacion geometrica con la imagen original.
- Restilizacion (acuarela, comic, anime) sin deriva de encuadre ni desplazamiento de rasgos.
- Edicion local (recolorear, eliminar objetos) con menor repintado de zonas no solicitadas.
- No requiere palabra de activacion (trigger word): se carga el LoRA y se escribe la instruccion de edicion como de costumbre.
- Integracion con ComfyUI mediante LoraLoaderModelOnly, Text Encode Qwen Image 2.1, KSampler (25 pasos, CFG 1, euler/simple, denoise 1) y VAE Decode.
- Compatibilidad con los flujos de trabajo publicados en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues (no aplicables a un adaptador de edicion de imagen).

## Casos de uso

- Restilizacion con fidelidad geometrica: convertir fotos en acuarela, comic o anime sin que el resultado se estire ni se desplace; el LoRA reduce el desplazamiento de esquinas de 24,3 px (mediana) a 1,6 px en el checkpoint 1500 y a 0,9 px en el 2000.
- Edicion localizada en fotografia de producto: recolorear o eliminar un objeto (por ejemplo, una mochila o una chaqueta) sin repintar el resto de la escena; el LoRA baja los pixeles alterados fuera del objeto del 12,8 % al 7,5 % y sube el PSNR de 27,7 dB a 31,6 dB.
- Retoque de retratos: cambiar el color de una prenda o eliminar un accesorio manteniendo la alineacion del rostro y el cabello, gracias a que el adaptador evita el repintado de zonas no solicitadas.
- Flujos de trabajo en ComfyUI: incorporar el LoRA a grafos de edicion existentes con LoraLoaderModelOnly (fuerza 1.0) y el nodo Text Encode Qwen Image 2.1 con `resolution` 0.
- Ediciones que requieren movimiento: el autor recomienda desactivar el LoRA y usar el flujo `qwen-image-2.1-edit-realign.json` con un nodo Realign to Source para realinear la edicion con la imagen original.
- Consistencia entre frames o variaciones: generar variantes estilisticas de una misma imagen manteniendo la posicion de los rasgos, util para storyboards o comparativas de estilo.
- Evaluacion comparativa de modelos de edicion: el adaptador sirve para medir deriva geometrica y repintado en pruebas controladas con el mismo prompt y semilla.

## Benchmarks y rendimiento

El autor publica metricas propias sobre ediciones no incluidas en el entrenamiento (held-out), comparando Qwen 2.1 sin LoRA frente a los checkpoints 1500 y 2000.

| Metrica (ediciones held-out) | Sin LoRA | Paso 1500 | Paso 2000 |
|---|---|---|---|
| Restilizaciones (36): esquina peor desplazada, mediana | 24,3 px | 1,6 px | 0,9 px |
| Restilizaciones: esquina peor desplazada, peor caso | 61,1 px | 12,9 px | 3,5 px |
| Restilizaciones con menos de 3 px de desviacion | 3 % | 75 % | 97 % |
| Restilizaciones (15): distancia de color frente a Qwen sin LoRA (menor = mismo aspecto) | 7,0 | 6,3 | 10,9 |
| Reiluminaciones y ediciones locales (12): esquina peor desplazada, mediana | 0,7 px | 0,1 px | 0,1 px |
| Ediciones de recoloreado y eliminacion (18): pixeles alterados fuera del objeto (dE > 5) | 12,8 % | 7,5 % | 7,5 % |
| Ediciones de recoloreado y eliminacion (18): PSNR frente al original | 27,7 dB | 31,6 dB | 31,7 dB |

Nota del autor: dos semillas de Qwen sin LoRA difieren entre si en 7,0 de distancia de color, por lo que el paso 1500 conserva el aspecto de Qwen base; el paso 2000 alinea mas pero deriva el estilo. Como referencia, codificar y decodificar una imagen solo con el VAE de Qwen 2.1 cambia aproximadamente el 2 % de los pixeles (37 dB), que es el suelo teorico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el LoRA; depende del modelo base Qwen Image 2.1 y de su cuantizacion. El autor menciona el modelo Comfy-Org INT8 de Qwen Image 2.1 en sus pruebas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujo principal documentado), con LoraLoaderModelOnly, Text Encode Qwen Image 2.1, KSampler y VAE Decode; el autor publica nodos propios (ComfyUI-AusBoss 2.3.0 o superior) aunque indica que se pueden sustituir por otros nodos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores LoRA de consistencia ni de modelos de edicion comparables con metricas equiparables.

## Limitaciones y advertencias

- Sobreajuste en tipos de edicion: el autor advierte de que el dataset pudo sobreajustar el LoRA y que este ignora movimientos como nuevas poses o cabezas giradas; para esas ediciones recomienda desactivar el LoRA y usar el flujo con Realign to Source.
- Deriva de estilo en el paso 2000: alinea mejor pero produce pinturas mas palidas (papel mas blanco, menos color en tinta y gouache).
- Fuerza del LoRA: con fuerzas inferiores a 1.0 puede reaparecer parte de la deriva; se recomienda 1.0.
- Tamano de latente: si se muestrea un latente de otro tamano, Qwen hace zoom por la relacion de tamanos y ningun LoRA puede corregirlo.
- Licencia: `qwen-research-license`, heredada del modelo base; conviene revisar las restricciones de uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para este adaptador.
- Estado del proyecto: el autor anuncia una posible v2; el adaptador tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Idiomas: no disponible (no aplica a un adaptador de edicion de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/Drmoll1753/Qwen-Image-2.1-Consistency-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Flujo de edicion con LoRA: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA/resolve/main/workflows/qwen-image-2.1-edit-consistency.json?download=true
- Flujo de edicion con Realign to Source: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA/resolve/main/workflows/qwen-image-2.1-edit-realign.json?download=true
- Nodos de ComfyUI del autor: https://github.com/ausboss/ComfyUI-AusBoss
- Civitai: https://civitai.com/models/2969143/qwen-image-21-consistency-lora-edits-that-dont-move
- Video de demostracion (Turbo): https://youtu.be/ZX7RrPFGL_4?t=178
- Video comparativo (Qwen Image 2.1, FLUX 3 Klein y FIBO 2): https://youtu.be/GociGWQQDSs
