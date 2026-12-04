# MidFR-CAI/10Eros-Max-8stepTurbo-v1.0-ref2va-w4a8

## Resumen

10Eros-Max-8stepTurbo-v1.0-ref2va-w4a8 es una cuantizacion de 4 bits del modelo de generacion de video 10Eros-Max, publicado por el usuario MidFR-CAI en Hugging Face. El modelo original, desarrollado por TenStrip, es un modelo de difusion para text-to-video, image-to-video e image-text-to-video que se distribuye bajo la licencia comunitaria MiniMax H3. Este repositorio no introduce ninguna innovacion arquitectonica propia: se limita a reempaquetar el checkpoint original en un formato cuantizado de menor tamano para su uso en ComfyUI.

La relevancia de esta ficha es practica: reduce el peso del modelo de 40,2 GB en bf16 a 10,65 GB, lo que facilita su despliegue en hardware con VRAM limitada. La cuantizacion es de tipo `asym_w4a8_int8` (pesos de 4 bits, activaciones de 8 bits) y afecta a 208 capas lineales, manteniendo el resto de tensores en bf16. El modelo base esta pensado para generacion de video con un esquema Turbo de 8 pasos, lo que sugiere un muestreo rapido, aunque el autor no documenta los parametros de muestreo en este repositorio.

Es importante senalar que el autor declara explicitamente que no se genero ningun video con este archivo antes de subirlo, por lo que la calidad real de la salida cuantizada no esta verificada. Se trata, por tanto, de un artefacto de conveniencia para ComfyUI mas que de un modelo con evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (familia MiniMax H3, tipo `FLOW_AV`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `asym_w4a8_int8` (pesos 4 bits, activaciones 8 bits en kernel), grupo 16, escalas FP8 por grupo |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (con posibles licencias adicionales de LTX 2.3, Wan 2.2 y Krea 2 para porciones derivadas) |
| Formato de pesos | safetensors (`10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_w4a8.safetensors`, 10,65 GB) |

## Arquitectura y entrenamiento

El modelo base es un modelo de difusion para generacion de video de la familia MiniMax H3, identificado por el cargador de ComfyUI como `FLOW_AV`, lo que apunta a una formulacion de flow matching con atencion sobre tokens de video. El checkpoint cuantizado conserva la estructura del original: 208 capas lineales cuantizadas y el resto de tensores copiados sin cambios en bf16.

La cuantizacion se realizo a partir del original en bf16 (no del release int8 de TenStrip) mediante el cuantizador de comfy-kitchen (`AsymW4A8Int8Layout.quantize`), con rotacion ConvRot de grupo 256, tamano de grupo 16, esquema simetrico, codebook Lloyd-Max y escalas de grupo en FP8. No hubo fase de calibracion porque ComfyUI cuantiza las activaciones dentro del kernel en tiempo de ejecucion. El error relativo por capa reportado es de mediana 0,0731 y maximo 0,0734. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de una imagen (image-to-video).
- Generacion de video a partir de imagen y texto combinados (image-text-to-video).
- Muestreo Turbo de 8 pasos segun la nomenclatura del modelo base, orientado a inferencia rapida.
- Integracion nativa en ComfyUI mediante el nodo Load Diffusion Model.
- Soporte de cuantizacion W4A8 para reducir requisitos de VRAM.
- No se documentan capacidades de tool calling, agentes, audio ni razonamiento multi-paso.

## Casos de uso

- Prototipado rapido de video generativo en ComfyUI: el archivo se coloca en `ComfyUI/models/diffusion_models` y se carga con el nodo estandar, lo que permite iterar sobre prompts sin gestionar un checkpoint de 40 GB.
- Despliegue en estaciones de trabajo con VRAM limitada: al ocupar 10,65 GB en disco y usar pesos de 4 bits, reduce la presion de memoria frente al bf16 y facilita su uso en GPUs de gama alta de consumo.
- Generacion de clips a partir de imagenes de referencia: el sufijo `ref2va` y la pipeline image-text-to-video indican uso para animar imagenes fijas con instrucciones textuales.
- Pruebas de concepto de video para marketing o previsualizacion: permite generar borradores de video en local antes de invertir en renderizado de mayor calidad con el modelo bf16.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad entre bf16, int8 y w4a8 en un mismo pipeline de ComfyUI.
- Investigacion sobre eficiencia de difusion: sirve como caso de estudio de cuantizacion post-entrenamiento en modelos de video con flow matching.
- Automatizacion de pipelines creativos en local: al integrarse en ComfyUI, puede encadenarse con nodos de upscaling, interpolacion o postprocesado dentro de un grafo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de error de cuantizacion: error relativo por capa con mediana 0,0731 y maximo 0,0734 en las 208 capas cuantizadas. No se verifico la generacion de video antes de la subida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo pesa 10,65 GB y, al mantener tensores auxiliares en bf16, el consumo real supera el tamano del checkpoint.
- GPU recomendadas: no disponibles; por tamano, se orienta a GPUs con 16 GB de VRAM o mas, aunque el autor no lo confirma.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y modelos con 16 GB o mas, sin confirmacion del autor.
- Opciones de despliegue: ComfyUI (requiere version reciente con soporte de `asym_w4a8_int8`, verificado en el commit `4d64a8bc0`, linea v0.45.0, con comfy-kitchen 0.2.41). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 10Eros-Max-8stepTurbo-v1.0-ref2va-w4a8 (este) | no disponible | no disponible | safetensors w4a8, 10,65 GB | MiniMax H3 Community License | Hugging Face |
| 10Eros-Max (original TenStrip, bf16) | no disponible | no disponible | safetensors bf16, 40,2 GB | MiniMax H3 Community License | Hugging Face |
| 10Eros-Max int8 (TenStrip) | no disponible | no disponible | safetensors int8, 18,8 GB | MiniMax H3 Community License | Hugging Face |

No se dispone de datos de rendimiento para comparar calidad entre las tres variantes. La comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- La calidad de la salida cuantizada no esta verificada: el autor no genero ningun video con este archivo antes de subirlo.
- Los pesos de 4 bits son mas lossy que int8; se espera una diferencia de calidad respecto al release int8 y al bf16 original.
- Requiere una version de ComfyUI con soporte de `asym_w4a8_int8`; versiones antiguas no cargaran el archivo.
- La licencia MiniMax H3 Community License impone restricciones de uso comercial que deben revisarse antes de produccion; ademas, el modelo base declara que aplican las licencias comunitarias de LTX 2.3, Wan 2.2 y Krea 2 a las porciones derivadas.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion de video, agravado por la cuantizacion agresiva.
- No hay informacion sobre el dataset de entrenamiento ni sobre filtros de seguridad.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MidFR-CAI/10Eros-Max-8stepTurbo-v1.0-ref2va-w4a8
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Checkpoint original bf16: https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Modelo MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Documentacion de cuantizacion de ComfyUI: `QUANTIZATION.md` en el repositorio de ComfyUI
- Script de cuantizacion: `quantize_w4a8.py` en este repositorio
