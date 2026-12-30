# Chanolp/Krea2-Candid-Amateur-XXX

## Resumen
Krea2 Candid Amateur XXX es un ajuste fino (checkpoint) del modelo de difusion texto-a-imagen Krea 2 Turbo, desarrollado por el usuario Chanolp y distribuido en Hugging Face. El modelo esta especializado en fotografia realista de estilo aficionado y candid, con enfasis en cuerpos naturales, variedad de complexiones y anatomia correcta en escenas de pareja o grupo. La version actual es la v1.1, que incorpora un LoRA propio de poses fusionado al 0.8 para mejorar posturas y posiciones corporales respecto a las versiones anteriores.

El pipeline es text-to-image y se distribuye en formatos safetensors (bf16 y fp8) y GGUF cuantizado (Q8_0, Q5_1/Q5_0 y Q4_0), lo que permite desplegarlo en tarjetas graficas de consumo desde 8 GB de VRAM. La inferencia se realiza en ComfyUI con 8 pasos de muestreo, CFG 1 y sampler euler/simple, empleando Qwen3-VL-4B como codificador de texto y qwen_image_vae como VAE.

Es relevante porque combina un modelo base Turbo de alta calidad con cuantizaciones GGUF optimizadas para VRAM reducida, aunque su uso esta restringido por la licencia comunitaria de Krea 2 y por su contenido para adultos (NSFW).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion, base krea/Krea-2-Turbo) |
| Parametros totales | no disponible (el repo pesa 157.2 GB por incluir multiples variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp8, GGUF Q8_0, GGUF Q5_1/Q5_0, GGUF Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
Modelo de difusion texto-a-imagen basado en Krea 2 Turbo, del que hereda la arquitectura (no detallada en la informacion disponible). El ajuste fino incorpora, en la version v1.1, un LoRA de poses propio fusionado al 0.8, mejorando posiciones corporales y escenas de pareja o grupo respecto a versiones anteriores. No se publican datos sobre volumen de entrenamiento, composicion del dataset ni uso de tecnicas de RLHF/DPO.

La inferencia se configura con 8 pasos, CFG 1 y scheduler euler/simple, lo que indica un modelo destilado de tipo Turbo. Con CFG 1 el prompt negativo se ignora, por lo que todo el contenido debe describirse en el prompt positivo. El codificador de texto es Qwen3-VL-4B (tipo krea2) y el VAE es qwen_image_vae.

## Capacidades
- Generacion de imagenes fotorrealistas texto-a-imagen en estilos candid y amateur.
- Retratos y figuras humanas con variedad de complexiones (delgada, curvilinea, mayor) y aspecto amateur realista.
- Escenas de pareja, trio y grupo con poses anatomicamente correctas.
- Contenido tanto SFW como NSFW (etiquetado not-for-all-audiences).
- Respuesta a descripciones detalladas de lugar, luz y encuadre fotografico.
- Soporte de cuantizacion GGUF para VRAM reducida.
- No se mencionan capacidades de tool calling, agentes, vision por entrada ni audio.

## Casos de uso
- Generacion de imagenes fotorrealistas en ComfyUI: usar 8 pasos, CFG 1 y resolutions de 1024x1280 o 1024x1536 para retratos de estilo fotografia cotidiana.
- Creacion de contenido artistico para adultos con consentimiento y cumplimiento legal, usando las variantes NSFW para figuras de personas ficticias adultas.
- Prototipado de escenas de pareja o grupo para guiones o storyboards que requieran poses especificas, gracias a la mejora de anatomia y poses de la v1.1.
- Despliegue en equipos con 8 GB de VRAM usando la cuantizacion Q4_0 (~7.7 GB) con el nodo Unet Loader (GGUF) de molbal/ComfyUI-GGUF.
- Despliegue en equipos con 16-24 GB de VRAM usando la variante fp8 (~13 GB) para calidad casi identica a bf16.
- Uso en Mac o entornos con menos VRAM mediante Q8_0 GGUF (~14 GB) para calidad cercana a bf16.
- Investigacion sobre ajuste fino y fusion de LoRA en modelos de difusion Turbo, al estar disponibles v1 y v1.1 en el mismo repo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- bf16 (~26 GB): 24-32 GB de VRAM o superior (A100, H100, RTX 3090/4090 con 24 GB justo en el limite).
- fp8 (~13 GB): 16-24 GB de VRAM (RTX 4080/4090, A10, L4 de 24 GB).
- GGUF Q8_0 (~14 GB): Mac o equipos con menos VRAM.
- GGUF Q5_1/Q5_0 (~9-10 GB): 10-12 GB de VRAM.
- GGUF Q4_0 (~7.7 GB): cabe en GPU de 8 GB de VRAM (RTX 3060 Ti/3070/4060).
- Despliegue: ComfyUI; las variantes GGUF requieren molbal/ComfyUI-GGUF (el city96 original no carga Krea 2).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de otros modelos comparables del mismo tamano o tarea.

## Limitaciones y advertencias
- Contenido para adultos (NSFW): el modelo genera material not-for-all-audiences; no debe usarse para personas reales sin consentimiento, menores ni contenido ilegal.
- La licencia krea-2-community-license restringe el uso comercial; es necesario revisar LICENSE y NOTICE del repositorio base Krea 2.
- Con CFG 1 el prompt negativo se ignora, por lo que el control de exclusiones es limitado y depende del prompt positivo.
- Riesgo de alucinacion e inconsistencias anatomicas, aunque el autor reporta mejoras en manos y extremidades respecto a versiones previas.
- Idiomas y sesgos no documentados (no disponible).
- El recuento de parametros no esta verificado y no debe inferirse tamano ni VRAM a partir de el.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa reportada.
- El codificador de texto puede ser estandar o abliterated; el impacto de la variante no esta documentado.

## Enlaces
- Hugging Face: https://huggingface.co/Chanolp/Krea2-Candid-Amateur-XXX
- Modelo base: krea/Krea-2-Turbo
- ComfyUI-GGUF (soporte Krea 2): https://github.com/molbal/ComfyUI-GGUF
- Licencia: LICENSE (repositorio del modelo) y NOTICE (modelo base Krea 2)
