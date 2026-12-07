# MobiusDevelopment/MOSS-Image-Uncensored-Q8_0

## Resumen

MOSS-Image Uncensored Q8_0 es un paquete de cuantizacion en formato GGUF para el modelo de generacion de imagenes MOSS-Image-SFT, publicado por el usuario MobiusDevelopment. Se construye a partir de los pesos bf16 oficiales de Comfy-Org/MOSS-Image (que a su vez derivan de OpenMOSS-Team/MOSS-Image-SFT), a los que se fusiona a escala 0.8 una LoRA de contenido adulto desarrollada por axiomofmind. El resultado se empaqueta como un unico bundle Q8_0 orientado al motor stable-diffusion.cpp.

El modelo es un sistema text-to-image de dos componentes: un difusor de aproximadamente 5.080 millones de parametros (segun los safetensors del repo base) y un modelo de lenguaje Qwen3.5-9B que actua como encoder de texto, junto con el VAE flux2-vae. El paquete completo ocupa unos 15,5 GB en el repositorio y aproximadamente 16 GB en disco al desplegarse, aunque el cargador de sd.cpp procesa las partes de una en una, de modo que una GPU de 12 GB de VRAM puede ejecutarlo.

La relevancia de esta publicacion es acotada: no introduce arquitectura ni entrenamiento nuevos, sino una receta de merge y cuantizacion para eliminar los filtros de contenido del modelo base. Su interes practico reside en la reproducibilidad del pipeline (hashes de commit documentados para cada componente) y en la disponibilidad de un formato GGUF que evita depender de ComfyUI o de frameworks Python pesados. La licencia declarada es Apache 2.0, heredada del modelo base, la LoRA y Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion text-to-image (MOSS-Image-SFT) con encoder de texto LLM Qwen3.5-9B y VAE flux2-vae |
| Parametros totales | 5.082.308.624 (componente de difusion, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico publicado en este repo) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (diffusion model, LLM y VAE); safetensors en el modelo base |
| Tamano del repo | 15,5 GB |
| Componentes del bundle | MOSS-Image-Uncensored-Q8_0.gguf, Qwen3.5-9B-Q8_0.gguf, vae/flux2-vae.safetensors, tokenizer/tokenizer.json |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT (via Comfy-Org/MOSS-Image) |
| LoRA fusionada | axiomofmind/Moss-image-nsfw-uncensored-lora a escala 0.8 |
| Motor de inferencia | stable-diffusion.cpp (sd-cli) |

## Arquitectura y entrenamiento

El componente generativo es el difusor de MOSS-Image-SFT, un modelo de difusion para sintesis de imagenes a partir de texto. La codificacion del prompt la realiza Qwen3.5-9B, un transformer decoder de 9.000 millones de parametros que se incluye sin modificar en el bundle (commit 3885219b). La decodificacion latente a pixeles corre a cargo del VAE flux2-vae. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o preferencias en el modelo base.

La unica intervencion de entrenamiento documentada es el merge de la LoRA de axiomofmind sobre los pesos bf16 del difusor a escala 0.8, seguido de la conversion a Q8_0 con stable-diffusion.cpp. El tokenizer se toma de la LoRA y se declara identico al de OpenMOSS-Team/MOSS-Image-SFT. No se documentan innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa ni modos de razonamiento); el interes tecnico esta en el empaquetado y en la fidelidad de los hashes de origen.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) a resoluciones de 1024x1024 en la configuracion de ejemplo.
- Generacion de fotografia adulta explicita cuando el prompt comienza con el token `moss_xvstyle`, segun indica el autor.
- Control de la generacion mediante steps (30 en el ejemplo) y cfg-scale (3.0 en el ejemplo).
- Ejecucion sin Python: el bundle esta pensado para el binario sd-cli de stable-diffusion.cpp.
- Carga por partes que permite ejecucion en GPUs de 12 GB de VRAM.
- No se documentan capacidades de edicion de imagen, inpainting, control por pose, tool calling ni agentes.

## Casos de uso

- Generacion de imagenes de referencia para proyectos creativos: el bundle permite producir ilustraciones a 1024x1024 con un unico comando sd-cli, sin montar un stack de ComfyUI ni dependencias Python, lo que simplifica la integracion en scripts de build.
- Prototipado rapido en estaciones de trabajo con GPU de consumo: al cargar las partes de una en una, una tarjeta de 12 GB basta para iterar sobre prompts y ajustes de cfg-scale sin adquirir hardware de datacenter.
- Investigacion sobre eliminacion de filtros en modelos de difusion: el repo documenta hashes de commit del modelo base, la LoRA y el tokenizer, lo que permite reproducir el merge y estudiar el efecto de la escala 0.8 sobre el comportamiento del modelo.
- Creacion de contenido editorial para adultos: el token `moss_xvstyle` activa la generacion de fotografia explicita, orientada a productores de contenido que operan bajo las restricciones legales indicadas por el autor.
- Evaluacion comparativa de cuantizaciones: al existir el modelo base en bf16 y esta variante en Q8_0, sirve para medir la perdida de calidad de la cuantizacion de 8 bits en un difusor de 5.000 millones de parametros.
- Despliegue en entornos aislados o sin conexion: el paquete GGUF es autocontenido (difusor, LLM, VAE y tokenizer), lo que facilita su distribucion a maquinas sin acceso a Hugging Face ni a registros de contenedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, evaluaciones humanas) ni comparaciones cuantitativas con el modelo base sin la LoRA.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB de espacio en disco para el bundle completo; la VRAM necesaria es menor porque sd.cpp carga un componente cada vez. El autor afirma que una GPU de 12 GB es suficiente.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). No se especifican modelos concretos probados.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 12 GB.
- Opciones de despliegue: stable-diffusion.cpp mediante sd-cli con los flags `--diffusion-model`, `--llm`, `--tokenizer` y `--vae`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a difusion text-to-image.
- Latencia y throughput: no disponibles. Dependen del numero de steps (30 en el ejemplo), la resolucion (1024x1024) y la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| MOSS-Image Uncensored Q8_0 | 5.082 M (difusor) + Qwen3.5-9B | no disponible | GGUF | Apache 2.0 | Text-to-image sin filtros, via sd.cpp |
| OpenMOSS-Team/MOSS-Image-SFT | 5.082 M (difusor) | no disponible | safetensors | Apache 2.0 | Text-to-image base, con filtros |
| Comfy-Org/MOSS-Image | 5.082 M (difusor) | no disponible | safetensors | Apache 2.0 | Empaquetado para ComfyUI del modelo base |
| axiomofmind/Moss-image-nsfw-uncensored-lora | no disponible (LoRA) | no disponible | safetensors | no disponible | Adaptador de contenido adulto para MOSS-Image |

La comparativa se limita a la propia familia MOSS-Image porque la informacion disponible no incluye datos de otros modelos text-to-image (Flux, SDXL, etc.) que permitan una comparacion rigurosa de parametros y rendimiento.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para generar material explicito y lleva la etiqueta not-for-all-adult-audiences. El autor exige uso exclusivo por adultos y prohibe representar a menores y a personas reales sin su consentimiento.
- Riesgo legal: la generacion de imagenes de personas reales sin consentimiento puede infringir derechos de imagen y normativa aplicable; la licencia Apache 2.0 no cubre esas responsabilidades.
- Alucinacion visual: como todo modelo de difusion, puede producir anatomia incorrecta, texto ilegible en la imagen y artefactos, especialmente con prompts complejos.
- Perdida por cuantizacion: la conversion a Q8_0 y el merge de la LoRA a escala 0.8 pueden degradar la fidelidad al prompt respecto al modelo base en bf16; no se han publicado metricas que lo cuantifiquen.
- Idiomas: no se documenta soporte multilingue; los ejemplos de uso estan en ingles y el tokenizer se declara identico al del modelo base.
- Sin validacion de la comunidad: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evaluaciones independientes de calidad ni de seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el cumplimiento de las normas sobre contenido adulto y derechos de imagen recae en el usuario.
- Dependencia de stable-diffusion.cpp: el bundle esta atado a las flags y al formato de sd-cli; cambios en el motor pueden requerir reconvertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusDevelopment/MOSS-Image-Uncensored-Q8_0
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Pesos bf16 de origen: https://huggingface.co/Comfy-Org/MOSS-Image
- LoRA de contenido adulto: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
- Encoder de texto: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Motor de inferencia: https://github.com/leejet/stable-diffusion.cpp
