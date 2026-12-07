# cokeadrink/h3-10eros-v1-hybrid-int8

## Resumen

`cokeadrink/h3-10eros-v1-hybrid-int8` es un paquete de ficheros de modelos empaquetados para la caché gestionada de modelos de Runpod, no un modelo nuevo entrenado por su autor. El repositorio agrupa cinco ficheros ya existentes: un checkpoint de difusión `10Eros_Max_8stepTurbo_v1.0_hybrid-int8_HQ.safetensors` procedente de TenStrip, un text encoder derivado de Qwen3-VL 32B cuantizado a 4 bits publicado por LokkenJP, dos VAE (vídeo en INT8 y audio en FP32) de Comfy-Org y un upscaler latente 3D en FP16 de LBH-123-AI. Todos ellos operan sobre el ecosistema MiniMax-H3, cuyo modelo base es `MiniMaxAI/MiniMax-H3`.

El interés del paquete es operativo: permite desplegar un pipeline de generación de vídeo con audio sobre infraestructura serverless de Runpod sin descargar pesos en tiempo de ejecución, cargando directamente desde un snapshot montado y fijado por commit. El trabajador asociado valida tamaños de fichero y aborta antes de inicializar la GPU si algo no cuadra, lo que reduce fallos en producción. El tamaño total del repositorio es de 42.354.775.566 bytes (42,4 GB).

No se trata de un modelo de lenguaje conversacional sino de un conjunto de componentes para difusión vídeo-a-vídeo o texto-a-vídeo con audio, por lo que las métricas habituales de MMLU o HumanEval no aplican. La información publicada no incluye parámetros totales, longitud de contexto ni datos de entrenamiento, ya que el mantenedor declara explícitamente que no ha entrenado ni modificado los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion sobre MiniMax-H3: checkpoint de difusion + text encoder Qwen3-VL 32B + VAE de video + VAE de audio + upscaler latente 3D |
| Parametros totales | no disponible (el text encoder Qwen3-VL es de 32B; el checkpoint de difusion no declara recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 hibrido (checkpoint de difusion y VAE de video), W4G128 con proteccion W6 (text encoder), FP32 (VAE de audio), FP16 (upscaler latente) |
| Idiomas soportados | no disponible |
| Licencia | other (MiniMax H3 Community License Agreement, con terminos adicionales de LTX 2.3, Wan 2.2 y Krea 2 para las porciones derivadas) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete no entrena nada: ensambla cinco artefactos preexistentes. El componente central es el checkpoint de difusion `10Eros_Max_8stepTurbo_v1.0_hybrid-int8_HQ`, un modelo turbo de 8 pasos derivado de la familia 10Eros-Max de TenStrip, que a su vez se apoya en MiniMax-H3. El text encoder es una variante de Qwen3-VL de 32B mil millones de parametros cuantizada a 4 bits con granularidad de grupo 128 y proteccion selectiva a 6 bits en ciertas capas (W4G128 con W6 protegido), con un peso de 15,35 GB; esta publicada por LokkenJP bajo el nombre `TenEros_Max_optimized_learned`. Los dos VAE provienen de Comfy-Org: uno de video en INT8 con convolucion rotada y otro de audio en FP32. El upscaler latente 3D en FP16, de LBH-123-AI, opera en el espacio latente antes de la decodificacion final.

Cuatro de los cinco ficheros se copiaron sin cambios desde el bundle anterior `cokeadrink/h3-10eros-beta7-fix1-int8` (commit `8c0b3ed5`); solo el checkpoint de difusion se incorporo directamente desde TenStrip. No hay informacion publicada sobre volumen de tokens, composicion del dataset, RLHF/DPO ni innovaciones de atencion. La etiqueta "8stepTurbo" sugiere destilacion por destilacion de pasos (pocos pasos de muestreo), pero el mantenedor no documenta el procedimiento.

## Capacidades

- Generacion de video a partir de texto o de video de entrada, apoyada en el checkpoint de difusion 10Eros-Max v1 en modo turbo de 8 pasos.
- Generacion de audio sincronizado, gracias al VAE de audio en FP32 incluido en el bundle.
- Codificacion de prompts multimodales texto-imagen mediante el text encoder Qwen3-VL 32B, que aporta comprension visual al pipeline.
- Reescalado latente 3D previo a la decodificacion, mediante el upscaler convolucional de LBH-123-AI, orientado a mejorar resolucion o detalle temporal.
- Carga determinista desde snapshot fijado por commit, con validacion de tamano de fichero antes de inicializar GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; el text encoder se usa como componente del pipeline de difusion, no como modelo conversacional autonomo.
- Cobertura multilingue: no disponible.

## Casos de uso

- Generacion de video publicitario de formato corto: el pipeline turbo de 8 pasos permite iterar rapido sobre variaciones de un mismo prompt, y el upscaler latente 3D anade detalle sin reentrenar.
- Creacion de clips con audio integrado: el VAE de audio en FP32 decodifica la pista sonora en el mismo paso de inferencia, util para prototipos de videoclips o piezas musicales.
- Postproduccion asistida: el upscaler latente 3D puede aplicarse sobre latentes existentes para reescalar material ya generado sin regenerar desde cero.
- Despliegue serverless en Runpod: al estar empaquetado para la cache gestionada, encaja en endpoints bajo demanda que arrancan y paran workers, con el snapshot montado y validado por tamano.
- Investigacion en difusion video-audio: el bundle expone por separado checkpoint, text encoder y VAE, lo que facilita ablaciones sobre cada componente sin tocar los demas.
- Integracion en ComfyUI: los ficheros siguen la organizacion de directorios de Comfy-Org (`diffusion_models`, `text_encoders`, `vae`, `latent_upscale_models`), por lo que se pueden cargar en flujos de trabajo existentes de MiniMax-H3.
- Pruebas de reproducibilidad: al fijar commits y validar tamanos, sirve para comparar resultados entre ejecuciones y entre versiones beta7 y v1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 42,4 GB en disco; el text encoder solo pesa 15,35 GB en su variante W4G128, y el checkpoint de difusion en INT8 y los VAE anaden carga adicional. Como referencia orientativa, un pipeline de este tipo suele requerir GPUs de 24 GB o mas, pero el mantenedor no publica cifras.
- GPU recomendadas: no disponibles. Por el perfil de Runpod y el tamano del bundle, son plausibles A100, H100, L40S o RTX 4090, pero no hay confirmacion en la model card.
- Compatibilidad con GPU de consumo: no confirmada. El text encoder de 15,35 GB en 4 bits y el resto de componentes hacen dificil encajar todo en 24 GB sin offloading.
- Opciones de despliegue: worker compatible con la cache gestionada de Runpod, cargando desde snapshot montado y fijado por commit. Tambien es plausible su uso en ComfyUI por la estructura de directorios, aunque no se documenta explicitamente.
- Latencia y throughput: no disponibles. El modo turbo de 8 pasos sugiere inferencia rapida en comparacion con muestreo completo, pero no hay numeros publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cokeadrink/h3-10eros-v1-hybrid-int8 | Bundle de difusion video+audio sobre MiniMax-H3 | no disponible (text encoder 32B) | no disponible | other (MiniMax H3 Community License) | Hugging Face, 0 descargas |
| MiniMaxAI/MiniMax-H3 | Modelo base de la familia H3 | no disponible en esta ficha | no disponible | MiniMax H3 Community License | Hugging Face |
| TenStrip/10Eros-Max | Checkpoint de difusion original | no disponible | no disponible | segun model card de TenStrip | Hugging Face |
| cokeadrink/h3-10eros-beta7-fix1-int8 | Bundle anterior del mismo mantenedor | no disponible | no disponible | other | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: el mantenedor declara no haber entrenado, creado ni modificado los pesos, y no reclama propiedad sobre ellos.
- La licencia es "other": se aplica la MiniMax H3 Community License Agreement, con terminos adicionales de LTX 2.3, Wan 2.2 y Krea 2 para las porciones derivadas. Es imprescindible revisar restricciones territoriales y requisitos de aviso antes de uso comercial.
- El bundle no concede derechos adicionales; la atribucion no sustituye a la copia de licencia ni a los avisos exigidos.
- Sin datos publicados de sesgos, alucinacion, cobertura idiomatica ni evaluacion cualitativa.
- El trabajador asociado no descarga pesos en tiempo de ejecucion: si falta un fichero o el tamano no coincide, aborta antes de inicializar la GPU. Hay que usar un commit fijado del bundle.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni reportes de terceros.
- El pipeline depende de varios eslabones (checkpoint, text encoder, dos VAE, upscaler); un desajuste de version entre ellos puede degradar la calidad sin error explicito.
- No apto como modelo de lenguaje general: no se documentan capacidades conversacionales, tool calling ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cokeadrink/h3-10eros-v1-hybrid-int8
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Checkpoint original 10Eros-Max (TenStrip): https://huggingface.co/TenStrip/10Eros-Max/blob/86b73ae46fe21a583d142b6d41d3889ad324d5ee/10Eros_Max_8stepTurbo_v1.0_hybrid-int8_HQ.safetensors
- Model card de TenStrip: https://huggingface.co/TenStrip/10Eros-Max/blob/86b73ae46fe21a583d142b6d41d3889ad324d5ee/README.md
- Text encoder (LokkenJP): https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/tree/6f06a909eb447438a2f29c18f44226e8bb381371/text_encoder
- VAE de video y audio (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3/tree/54472221d27c695fca9621b0c3ed52f06c4af707/vae
- Upscaler latente 3D (LBH-123-AI): https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/tree/85a0187096046badc0a71ab6bd6be182ab06c0f4/minimax_h3_latent_upscaler_3d_conv_v1
- Bundle anterior beta7: https://huggingface.co/cokeadrink/h3-10eros-beta7-fix1-int8/tree/8c0b3ed5aa3cde2e490e4d08776743e6de4b8248
- Documentacion de cache de modelos de Runpod: https://docs.runpod.io/serverless/endpoints/model-caching
