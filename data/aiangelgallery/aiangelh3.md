# AiAngelGallery/AiAngelH3

## Resumen

AiAngelH3 es un modelo de difusion para generacion de video imagen-a-video (image-to-video) obtenido por la fusion de pesos de dos checkpoints derivados de MiniMax H3. Lo publica el usuario AiAngelGallery en Hugging Face y esta pensado para generar clips realistas en primera persona (POV) que mantienen una cara de referencia. No es un modelo entrenado desde cero, sino un merge offline por tensor de dos derivados de H3: un 40% de H3 Eros Max beta5 TURBO-hybrid int8 (de TenStrip) y un 60% de RedCraft H3 A2A-RED beta1 (de AiMetatron).

El modelo se distribuye como un unico archivo safetensors de aproximadamente 21 GB en int8, listo para cargarse en el nodo Load Diffusion Model de ComfyUI. La relevancia actual es acotada: se trata de un modelo de nicho, con cero descargas registradas en el momento de la consulta, orientado a contenido para adultos y sujeto a la licencia comunitaria de MiniMax H3, que excluye explicitamente su uso en la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos.

La informacion disponible sobre arquitectura interna, numero de parametros y datos de entrenamiento es muy limitada: la model card solo describe el proceso de fusion, los ajustes recomendados y las restricciones de licencia. Los datos que faltan se indican como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para video, derivado de MiniMax H3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion de video) |
| Tipos de cuantizacion | int8 tensorwise + convrot (ambas fuentes del merge); requiere VAE de video en fp16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (con restricciones adicionales heredadas de los componentes) |
| Formato de pesos | safetensors (`AiAngelH3-v1-int8.safetensors`, 20.970.427.336 bytes) |

## Arquitectura y entrenamiento

AiAngelH3 es un merge de pesos, no un modelo entrenado. La model card indica que se combinaron dos checkpoints derivados de MiniMax H3 con una ponderacion del 40% para H3 Eros Max beta5 TURBO-hybrid int8 (TenStrip) y del 60% para RedCraft H3 A2A-RED beta1 (AiMetatron). Ambos origenes estan cuantizados en int8 tensorwise con convrot, por lo que la fusion se realizo offline tensor a tensor. El resultado es un unico archivo de difusion compatible con ComfyUI.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna de MiniMax H3 (tipo de backbone, atencion, etc.). La unica innovacion tecnica descrita es la propia estrategia de merge por tensor sobre pesos cuantizados en int8, que permite combinar dos derivados sin reentrenar. El modelo requiere el text encoder estandar de H3 (`qwen3vl_32b_minimax_h3_nvfp4_awq`), el VAE de video en fp16 y el VAE de audio de Comfy-Org/MiniMax-H3.

## Capacidades

- Generacion de video a partir de imagen (image-to-video): produce clips a partir de una o varias imagenes de referencia y una descripcion textual de la escena.
- Preservacion de identidad facial: con dos fotogramas limpios de la cara como `<Picture 1>` y `<Picture 2>` y una descripcion de escena, la model card indica que se obtiene la mayor similitud con la cara de referencia.
- Generacion de audio: el pipeline requiere un VAE de audio, lo que sugiere salida de video con pista de audio asociada.
- Estilo POV realista: el merge esta ajustado para clips en primera persona con apariencia realista.
- Compatibilidad con LoRAs: soporta LoRAs de concepto cargadas con LoraLoaderModelOnly (se re-alojan dos: Mystic XXX V4 a escala 0.4 y HMCumshot V2 a escala 0.9, con trigger word `hmcumshot3`).
- Contenido para adultos: el modelo puede generar contenido sexual; la model card lo restringe a mayores de 18 anos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking, ya que no es un modelo de lenguaje.

## Casos de uso

- Generacion de clips POV con identidad consistente: usar dos fotogramas de referencia de una cara y una descripcion de escena para producir un clip de 5 s que mantenga el parecido facial; es el caso para el que el merge fue ajustado.
- Prototipado de video para ComfyUI: cargar el archivo en `models/diffusion_models/` y encadenarlo con el text encoder y los VAE de H3 para experimentar con image-to-video dentro de un flujo ComfyUI existente.
- Iteracion rapida con 8 pasos: gracias a la configuracion recomendada (euler, simple, 8 pasos) y al delta turbo-hybrid heredado de la mitad Eros, permite generar borradores de clips con pocos pasos antes de refinarlos.
- Exploracion de estilos mediante LoRAs: combinar el modelo con las LoRAs de concepto re-alojadas (Mystic XXX a 0.4, HMCumshot a 0.9) para variar la estetica sin reentrenar.
- Despliegue en GPU alquilada: la plantilla AI Angel ComfyPod de RunPod arranca ComfyUI con H3 listo y puede descargar el modelo al iniciar, util para pruebas puntuales sin infraestructura propia.
- Investigacion sobre merges de modelos de difusion: sirve como caso de estudio de fusion por tensor sobre pesos int8 tensorwise con convrot y de como se comporta la combinacion de dos derivados con deltas distintos (turbo-hybrid y A2A-RED).
- Evaluacion comparativa de derivados de H3: permite comparar cualitativamente el resultado del merge frente a cada uno de los checkpoints de origen en tareas de image-to-video con referencia facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de rendimiento aportada es de latencia: en una RTX PRO 6000, aproximadamente 95 s para un clip de 5 s a 576×1024.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa unos 21 GB en int8, por lo que se necesita margen adicional para el text encoder, los VAE y las activaciones.
- GPU recomendadas: RTX PRO 6000 (medicion oficial de ~95 s por clip de 5 s a 576×1024). GPUs de gama alta con suficiente VRAM para alojar pesos int8 mas encoder y VAE.
- Cabe en GPU de consumo: no confirmado. Un archivo de 21 GB en int8 excede la VRAM de la mayoria de GPUs de consumo; no se documenta una variante GGUF ni cuantizaciones menores.
- Opciones de despliegue: ComfyUI (nodo Load Diffusion Model, libreria `comfyui`), con el text encoder `qwen3vl_32b_minimax_h3_nvfp4_awq`, VAE de video fp16 y VAE de audio de Comfy-Org/MiniMax-H3. Plantilla AI Angel ComfyPod en RunPod.
- Latencia y throughput: ~95 s por clip de 5 s a 576×1024 en RTX PRO 6000 con la configuracion recomendada (euler, simple, 8 pasos). No se documenta throughput para otras GPUs.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AiAngelH3 | Merge de difusion video (image-to-video) | no disponible | no aplica | MiniMax H3 Community License + restricciones de componentes | Hugging Face, 0 descargas |
| H3 Eros Max beta5 TURBO-hybrid int8 (TenStrip) | Derivado de MiniMax H3 | no disponible | no aplica | permisos del autor (venta de imagenes generadas y uso solo en el generador de Civitai) | Civitai |
| RedCraft H3 A2A-RED beta1 (AiMetatron) | Derivado de MiniMax H3 | no disponible | no aplica | no disponible | Civitai |
| MiniMax H3 (base) | Modelo de difusion video | no disponible | no aplica | MiniMax H3 Community License Agreement | Hugging Face (MiniMaxAI/MiniMax-H3) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion territorial grave: la licencia de MiniMax H3 no cubre la Union Europea, el Reino Unido, Corea del Sur ni Estados Unidos. No se debe descargar ni usar el modelo en esos territorios.
- Etiquetado obligatorio: todo lo publicado a partir del modelo debe indicar de forma clara y destacada que es generado por maquina.
- Restricciones de los componentes: H3 Eros Max (40% del merge) solo permite vender imagenes generadas y ejecutarse en el generador de Civitai. Esas condiciones se heredan: no se puede vender el modelo ni merges de el, ni ofrecerlo como servicio de generacion de pago fuera de Civitai. Ejecutarlo localmente o en una GPU alquilada propia si esta permitido.
- Contenido para adultos: el modelo puede producir contenido sexual; es solo para mayores de 18 anos y no debe usarse para representar personas reales sin su consentimiento ni a menores de 18.
- Riesgo de alucinacion y artefactos: no hay datos publicados sobre fidelidad temporal, coherencia entre fotogramas o artefactos; al ser un merge de derivados, el comportamiento puede degradarse respecto a los originales en escenas no previstas.
- Sesgos: no documentados. Al estar orientado a un nicho concreto y entrenado sobre derivados de H3, pueden aparecer sesgos de representacion no evaluados.
- Idiomas: no disponibles; la model card no especifica cobertura linguistica del text encoder asociado.
- Caveat de produccion: el modelo tiene 0 descargas y solo 6 likes en el momento de la consulta, sin evaluaciones independientes publicadas; no se recomienda para produccion sin validacion previa.
- Dependencia de la configuracion: la model card advierte de que apilar una LoRA turbo empeora los resultados, ya que la mitad Eros ya incorpora el delta turbo-hybrid.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiAngelGallery/AiAngelH3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Componentes de ComfyUI para H3 (text encoder y VAE): https://huggingface.co/Comfy-Org/MiniMax-H3
- Pagina del modelo, clips de muestra y resenas: https://civitai.red/models/2940108/aiangelh3
- LoRA Mystic XXX (alcaitiff): https://civitai.com/models/2856467
- LoRA HMCumshot (HearmemanAI): https://civitai.com/models/2857340
- Plantilla AI Angel ComfyPod en RunPod: https://www.thepexcel.com/aiangel-comfypod/
