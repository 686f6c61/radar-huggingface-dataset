# EverWorld/EverWorld-Omni-1.0-ComfyUI

## Resumen

EverWorld-Omni-1.0-ComfyUI es la distribucion en fichero unico (single-file) del modelo de difusion multimodal EverWorld-Omni-1.0, publicada por EverWorld para su uso directo en ComfyUI. El modelo genera video con audio estereo sincronizado a partir de cuatro tipos de entrada distintos: un prompt de texto (T2VA), un primer fotograma (I2VA), un primer y ultimo fotograma (FL2VA) o referencias de imagen, video o audio (REF2VA). Un unico checkpoint sirve para los cuatro flujos de trabajo.

Tecnicamente es un derivado cuantizado de MiniMax-H3: el repo ofrece pesos en INT8 ConvRot, FP8 scaled y BF16, tanto en variante Base (50 pasos) como Turbo (6 pasos). El checkpoint en INT8 o FP8 ocupa unos 31,7 GiB en disco, mientras que la variante BF16 alcanza 61,7 GiB. La inferencia requiere ademas un text encoder Qwen3-VL 32B de la familia H3 y dos VAE (video y audio), componentes que se distribuyen por separado.

Su relevancia ahora es doble: por un lado, empaqueta un modelo de generacion audio-video sincronizado de gran tamano en un formato operativo en ComfyUI sin necesidad de cargar el pipeline completo; por otro, la licencia heredada de MiniMax-H3 restringe el territorio de uso y excluye explicitamente la Union Europea, Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion multimodal (derivado de MiniMax-H3) para generacion conjunta de video y audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot, FP8 scaled, BF16 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (single-file, diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado (base_model_relation: quantized) de EverWorld/EverWorld-Omni-1.0, que a su vez es un Model Derivative de MiniMax-H3 segun la propia model card. La arquitectura subyacente corresponde a la familia H3: un pipeline de difusion que genera simultaneamente fotogramas de video y pista de audio estereo. No se proporcionan en la informacion disponible detalles sobre el numero de parametros, la composicion del dataset de entrenamiento base, ni si hubo etapas de RLHF o DPO.

La innovacion practica de esta publicacion es el empaquetado en un unico fichero safetensors compatible con ComfyUI que unifica cuatro modalidades de arranque en el mismo modelo: texto a video con audio (T2VA), imagen a video con audio (I2VA), primer y ultimo fotograma a video con audio (FL2VA) y referencias a video con audio (REF2VA). Se ofrecen dos regimenes de muestreo: Base con 50 pasos y Turbo con 6 pasos. Se menciona un dataset asociado, EverWorld/EverWorld-Omni-1.0-MultiRef300, del que no se detalla contenido ni tamano. Los tres formatos de cuantizacion disponibles (INT8 ConvRot, FP8 scaled y BF16) tienen el mismo tamano en disco dentro de cada regimen, lo que sugiere que la cuantizacion se aplica sobre el mismo grafo de pesos.

## Capacidades

- Generacion de video con audio estereo sincronizado a partir de texto (T2VA).
- Generacion de video con audio a partir de una imagen inicial (I2VA).
- Generacion de video con audio a partir de primer y ultimo fotograma (FL2VA).
- Generacion de video con audio a partir de referencias de imagen, video o audio (REF2VA).
- Consistencia de personaje, camara y escenario mediante referencias en el modo REF2VA.
- Regimen de pocos pasos (Turbo, 6 pasos) y regimen de mayor calidad (Base, 50 pasos).
- Compatibilidad nativa con ComfyUI mediante plantillas JSON de flujo de trabajo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas.

## Casos de uso

- Prototipado rapido de piezas de video con sonido en ComfyUI: partiendo de un prompt (plantilla T2VA) y el checkpoint Turbo INT8 ConvRot de 6 pasos, se obtiene un video con audio sin montar pipeline aparte, lo que acelera iteraciones creativas.
- Animacion de ilustraciones o fotogramas clave: el modo I2VA convierte una imagen fija en un plano con movimiento y pista de audio, util para previsualizaciones de storyboard.
- Transiciones controladas entre dos imagenes: el modo FL2VA permite generar el movimiento intermedio entre un fotograma inicial y uno final, adecuado para planos de continuidad en produccion audiovisual.
- Consistencia de personaje entre planos: el modo REF2VA acepta referencias de personaje, camara o escenario, lo que sirve para mantener identidad visual a lo largo de varias tomas de una secuencia.
- Generacion de audio sincronizado para video: el modelo produce pista estereo conjuntamente con los fotogramas, evitando tener que alinear por separado un modelo de audio con el video generado.
- Integracion en tuberias de generacion automatizada en local: al ser un fichero safetensors unico cargable en ComfyUI, se puede insertar en flujos de trabajo nodo a nodo con los text encoder y VAE de MiniMax-H3 ya disponibles.
- Evaluacion comparativa de estrategias de cuantizacion: la disponibilidad simultanea de INT8 ConvRot, FP8 scaled y BF16 sobre el mismo checkpoint permite medir impacto de cuantizacion en calidad y velocidad (con los requisitos de VRAM publicados por el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye videos de evaluacion nativa (Base y Turbo) sobre un ejemplo concreto ("Underwater shutter" con referencias de personaje, camara y arrecife), pero advierte explicitamente de que no son mediciones de los ficheros cuantizados de ComfyUI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el autor remite a un documento de VRAM y velocidad (docs/VRAM_BENCHMARK.md) para cifras concretas.
- Tamano en disco de los checkpoints: 31,70 GiB (INT8 ConvRot), 31,67 GiB (FP8 scaled) y 61,73 GiB (BF16), identicos para Base y Turbo. El autor advierte que son tamanos en disco, no picos de VRAM.
- Componentes adicionales: un text encoder Qwen3-VL 32B de H3 (por ejemplo, en variante NVFP4 AWQ) y dos VAE (video INT8 ConvRot o FP16, y audio FP32), que anaden requisitos de memoria.
- GPU recomendadas: no disponible. Por el volumen de pesos y de los componentes auxiliares, el despliegue en GPU de consumo no esta documentado en la informacion disponible.
- Opciones de despliegue: ComfyUI con plantillas JSON (T2VA, I2VA, FL2VA, REF2VA) y ficheros safetensors en ComfyUI/models/diffusion_models/. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles; el autor remite a su benchmark de VRAM y velocidad. Regimen de pasos: 6 para Turbo y 50 para Base.

## Comparativa con modelos similares

| Modelo | Variante | Cuantizacion | Tamano en disco | Pasos | Licencia | Notas |
|---|---|---|---|---|---|---|
| EverWorld-Omni-1.0-ComfyUI Turbo | Turbo | INT8 / FP8 / BF16 | 31,70 / 31,67 / 61,73 GiB | 6 | MiniMax H3 Community License | Single-file para ComfyUI |
| EverWorld-Omni-1.0-ComfyUI Base | Base | INT8 / FP8 / BF16 | 31,70 / 31,67 / 61,73 GiB | 50 | MiniMax H3 Community License | Mismo modelo que Turbo, mas pasos |
| EverWorld-Omni-1.0 | Base original | no disponible | no disponible | no disponible | no disponible | Repositorio base no cuantizado |
| EverWorld-Omni-1.0-Turbo | Turbo original | no disponible | no disponible | no disponible | no disponible | Repositorio base no cuantizado |
| MiniMax-H3 | Base original | no disponible | no disponible | no disponible | MiniMax H3 Community License | Modelo origen del derivado |

| Aspecto | EverWorld-Omni-1.0-ComfyUI | Bases no cuantizadas | MiniMax-H3 |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto / duracion | no disponible | no disponible | no disponible |
| Rendimiento | sin benchmarks publicados | sin benchmarks publicados | no disponible |
| Disponibilidad | HF, single-file para ComfyUI | HF | HF |

## Limitaciones y advertencias

- Restriccion territorial severa: la licencia heredada de MiniMax-H3 (MiniMax H3 Community License Agreement) excluye el uso en la Union Europea, Reino Unido, Corea del Sur y Estados Unidos. Al descargar, el usuario confirma que se encuentra en el territorio aplicable.
- Es un Model Derivative, no una licencia propia: la model card remite al LICENSE y al NOTICE del repositorio y exige el cumplimiento de la Acceptable Use Policy de MiniMax.
- El autor advierte que los tamanos indicados son de disco, no picos de VRAM; el dimensionamiento real de memoria no se publica en la ficha.
- Los videos mostrados en la model card son evaluaciones nativas del modelo base, no mediciones de los ficheros cuantizados; no hay datos de calidad o velocidad para INT8 ConvRot, FP8 scaled ni BF16.
- Requiere componentes externos no incluidos en el repo (text encoder Qwen3-VL 32B y dos VAE de MiniMax-H3), lo que complica el despliegue y el control de versiones.
- Compatibilidad de formato: los ficheros solo encajan con ComfyUI (libreria diffusion-single-file), no con servidores de inferencia LLM estandar.
- Recomendacion del autor de no usar LoRAs externos de Lightning o Turbo con el muestreo nativo; hacerlo puede degradar la calidad.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion para este modelo.
- El repo ocupa 268,7 GB en total, aunque solo se requiere descargar uno de los seis checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- Modelo base: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Variante Turbo: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo
- Dataset asociado: https://huggingface.co/datasets/EverWorld/EverWorld-Omni-1.0-MultiRef300
- Repositorio GitHub: https://github.com/everworld-games/EverWorld-Omni
- Guia de VRAM y velocidad: https://github.com/everworld-games/EverWorld-Omni/blob/main/docs/VRAM_BENCHMARK.md
- MiniMax-H3 en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Componentes ComfyUI de MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/blob/main/LICENSE
- Aviso NOTICE: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/blob/main/NOTICE
- Checksums SHA256: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/blob/main/SHA256SUMS
- Galeria de ejemplos: https://everworld.games/en/omni/#showcase
- Flujos de trabajo: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_t2va.json?download=true , https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_i2va.json?download=true , https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_fl2va.json?download=true , https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_ref2va.json?download=true
- Directorio de checkpoints: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/tree/main/diffusion_models
