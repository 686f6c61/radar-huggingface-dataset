# AI-KSK/ksk-video-184-comfyui-workflows

## Resumen

AI-KSK/ksk-video-184-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de documentación que acompaña a un episodio de vídeo sobre flujos de trabajo de ComfyUI para edición de imágenes. El autor, AI-KSK, publica aquí el desglose escrito de tres grafos de ComfyUI orientados a la edición de imágenes simples y duales sobre el modelo FireRed Image Edit 1.0, combinado con un acelerador Lightning de 8 pasos. El repositorio no redistribuye los pesos de los modelos: solo incluye el README con la descripción de los grafos, los valores de los nodos y una comparación visual de cinco pruebas.

El contenido es relevante para desarrolladores que trabajan con pipelines de edición de imágenes en ComfyUI y quieren entender cómo configurar FireRed Image Edit 1.0 con el acelerador Qwen-Image-Lightning para reducir pasos de muestreo. Se describen tres variantes: un grafo "anti-drift" que preserva las regiones no editadas mediante un latente de referencia, un grafo "divergente" que permite cambios mayores a costa de la similitud facial, y un grafo de doble imagen que el propio autor considera inferior a Qwen 2511.

El repositorio tiene un tamaño de 0.0 GB, sin descargas ni likes registrados, y fue creado el 9 de noviembre de 2026 y actualizado el 10 de diciembre de 2026. La licencia es "other" y el idioma declarado es inglés. No se trata de un modelo entrenado ni de un checkpoint, sino de material de acompañamiento para un tutorial en vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentación, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8_e4m3fn (FireRed), fp8_scaled (Qwen 2.5 VL 7B), bf16 (Lightning LoRA) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (referenciados, no redistribuidos) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni información sobre el entrenamiento de FireRed Image Edit 1.0. Lo que documenta es la configuración de inferencia en ComfyUI: tres grafos de 29, 28 y 28 nodos respectivamente, con un sampler configurado a 8 pasos, CFG 1, euler, simple y denoise 1. El latente vacío se fija en 928x1664 y el escalador frontal queda activo a 1.0 mientras los escaladores de 3.0 se dejan en bypass.

La innovación técnica descrita es el uso del acelerador Qwen-Image-Lightning-8steps-V2.0 en bf16, con fuerza de LoRA 1.0 en los grafos de imagen simple y 0.66 en el de doble imagen. El grafo anti-drift emplea un latente de referencia para mantener estables las zonas no enmascaradas, mientras que el divergente relaja esa restricción para permitir ediciones más agresivas. No se aportan datos sobre el dataset de entrenamiento de FireRed ni sobre procesos de RLHF o DPO.

## Capacidades

- Edición de imágenes por enmascaramiento de regiones concretas sobre FireRed Image Edit 1.0.
- Edición de imagen simple con preservación de zonas no editadas (grafo anti-drift).
- Edición de imagen simple con cambios divergentes de mayor magnitud (grafo divergente).
- Edición de doble imagen, aunque el autor recomienda Qwen 2511 para este caso por mejor similitud facial.
- Integración con el acelerador Lightning de 8 pasos para reducir el coste de muestreo.
- Carga de texto e imagen mediante CLIPLoader con tipo qwen_image y el modelo qwen_2.5_vl_7b_fp8_scaled.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un pipeline de edición de imágenes, no un LLM.

## Casos de uso

- Edición quirúrgica de retratos: el grafo anti-drift permite modificar una región concreta (por ejemplo, el cabello o una prenda) manteniendo intacto el resto del rostro gracias al latente de referencia.
- Retoque de producto en catálogo: con el grafo anti-drift se cambia el fondo o un detalle del producto sin alterar la forma ni la iluminación originales.
- Pruebas de concepto de edición generativa: el grafo divergente sirve para explorar cambios de mayor alcance cuando la edición conservadora se queda corta.
- Evaluación comparativa de aceleradores: el repositorio documenta cómo integrar Qwen-Image-Lightning-8steps-V2.0 en un pipeline de ComfyUI con 8 pasos y CFG 1 para medir su impacto en calidad y latencia.
- Replicación de tutoriales: los enlaces a RunningHub, Civitai y ModelScope permiten descargar los JSON de los flujos y reproducir el episodio paso a paso.
- Formación y documentación interna: el README sirve como referencia de valores de nodos (29/28/28 nodos, latente 928x1664, LoRA 1.0/1.0/0.66) para equipos que montan sus propios grafos en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que su veredicto de cinco pruebas es visual, no medido con métricas, y que todas las pruebas usaron el acelerador Lightning, lo que puede introducir inestabilidad adicional.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende de FireRed Image Edit 1.0 en fp8_e4m3fn, Qwen 2.5 VL 7B en fp8_scaled y el VAE de Qwen-Image.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el uso de fp8 y bf16 sugiere que se necesita al menos una GPU con soporte para esos formatos.
- Opciones de despliegue: ComfyUI con los nodos descritos; los flujos también están publicados en RunningHub, Civitai y ModelScope.
- Latencia y throughput: no disponible; el sampler está fijado a 8 pasos, CFG 1, euler y simple, lo que reduce el coste frente a configuraciones de más pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FireRed Image Edit 1.0 (objeto de este repo) | Edición de imágenes | no disponible | Cercano a Qwen 2511 según el autor | no disponible | Pesos referenciados, no redistribuidos |
| Qwen 2511 | Edición de imágenes | no disponible | Ganador en la comparación multi-imagen del autor | no disponible | no disponible en este repo |
| Qwen-Image-Lightning-8steps-V2.0 | Acelerador LoRA | no aplica | Reduce a 8 pasos con CFG 1 | no disponible | Referenciado en el README |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni JSON de flujos: solo el README con la descripción y los valores de los nodos.
- El autor reconoce que FireRed está cerca de Qwen 2511, no un nivel por encima.
- La comparación multi-imagen la ganó Qwen 2511, y el propio autor recomienda ese modelo para edición de doble imagen.
- Todas las pruebas usaron el acelerador Lightning, que puede añadir inestabilidad a los resultados.
- Solo se compararon ediciones de imagen simple; la brecha en multi-imagen podría deberse a la implementación en ComfyUI.
- El veredicto de cinco pruebas es visual, sin benchmarks cuantitativos.
- El README incluye enlaces de afiliado (RunningHub con código de invitación y 88API) que pueden beneficiar económicamente al autor.
- Licencia "other": no se especifican términos de uso comercial para los pesos de FireRed ni para los flujos.
- Idioma declarado únicamente inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-184-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=luvedSu-t_I
- Vídeo en Bilibili: https://www.bilibili.com/video/BV1R3ZBBrEik
- Grafo anti-drift en RunningHub: https://www.runninghub.ai/post/2072999237144846336?inviteCode=rh-v1111
- Grafo divergente en RunningHub: https://www.runninghub.ai/post/2072999238264725504?inviteCode=rh-v1111
- Grafo de doble imagen en RunningHub: https://www.runninghub.ai/post/2072999237602025472?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-184-comfyui-workflows
- Flujo anti-drift en Civitai: https://civitai.com/models/3066139
- Flujo de doble imagen en Civitai: https://civitai.com/models/3066140
- Flujo divergente en Civitai: https://civitai.com/models/3066141
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
