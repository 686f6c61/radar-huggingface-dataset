# Mrbizarro/gemma4-12b-ltx25-q4

## Resumen

`Mrbizarro/gemma4-12b-ltx25-q4` es el codificador de texto (text encoder) que acompaña a LTX-2.5, el modelo de generación de vídeo de Lightricks. Se trata de una torre Gemma 4 de 12B parámetros afinada por Lightricks (`model_type: gemma4_unified`), convertida a MLX y cuantizada a 4 bits con tamaño de grupo 64 por el proyecto Phosphene, lo que reduce el peso del repositorio a unos 6,7 GB en un único fichero `safetensors`.

El modelo no es un modelo conversacional ni de propósito general: su única función es codificar prompts de texto para el motor de vídeo LTX-2.5 en Apple Silicon. Es relevante porque LTX-2.5 no funciona correctamente con el encoder Gemma 3 que usaba LTX-2.3 (carga, pero codifica los prompts de forma errónea), de modo que este paquete es un requisito para ejecutar LTX-2.5 en local en macOS de forma offline.

La distribución se realiza bajo la LTX-2.x Community License Agreement, con acceso restringido mediante aceptación de licencia en Hugging Face y restricciones comerciales para entidades con ingresos anuales iguales o superiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (`gemma4_unified`), torre de codificación de texto; detalles de capas y atención no disponibles |
| Parametros totales | 12B (según el nombre del repositorio; el recuento de parámetros de Hugging Face no está verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LTX-2.x Community License Agreement (`license: other`) |
| Formato de pesos | `safetensors` (MLX), fichero único `model-00001-of-00001.safetensors`; incluye `config.json`, tokenizer, `chat_template.jinja` y `phosphene_quant_manifest.json` con sha256 |
| Tamano del repositorio | 6,7 GB |
| Modelo base | `Lightricks/LTX-2.5` (relación: quantized) |
| Libreria / runtime | MLX (Apple Silicon, macOS) |
| Pipeline | `feature-extraction` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la torre de texto Gemma 4 de 12B parámetros con `model_type: gemma4_unified`, afinada por Lightricks como componente del sistema LTX-2.5. El proceso aplicado por Phosphene ha sido únicamente de conversión de layout a MLX y cuantización a 4 bits (grupo 64), sin entrenamiento adicional ni eliminación de componentes, tal como se documenta en `NOTICE.md`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

No hay innovaciones técnicas documentadas a nivel de arquitectura interna (atención lineal, decodificación especulativa, etc.) en la información proporcionada. La innovación práctica del paquete es la cuantización 4-bit en MLX que permite ejecutar el encoder junto con el motor de vídeo en memoria unificada de Apple Silicon, incluyendo equipos de 16 GB.

## Capacidades

- Codificación de prompts de texto para el motor de generación de vídeo LTX-2.5 (text-to-video e image-to-video con audio).
- Extracción de características (`feature-extraction`) como tarea declarada del pipeline.
- Ejecución local y offline en macOS sobre Apple Silicon mediante MLX.
- Incluye `chat_template.jinja`, aunque el autor indica explícitamente que no es un modelo de chat.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es su propósito.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio, modo thinking ni etiquetas think.

## Casos de uso

- Generación de vídeo local en Mac: usar este encoder junto con `Mrbizarro/ltx-2.5-mlx-q4` o `Mrbizarro/ltx-2.5-mlx-q8` para producir clips de 5 segundos con sonido a 1024x576 o 768x448 sin conexión a internet.
- Flujos de trabajo offline y privacidad: al ejecutarse íntegramente en local, permite generar vídeo a partir de prompts que no deben salir de la máquina, algo relevante en entornos editoriales o de investigación con material sensible.
- Integración en la app Phosphene: la aplicación de escritorio para macOS descarga y verifica estos ficheros (sha256 en `phosphene_quant_manifest.json`) e instala el encoder automáticamente con el motor LTX-2.5.
- Automatización de pipelines de vídeo en CI/local: mediante el runtime `dgrauet/ltx-2-mlx` se puede apuntar el motor al directorio del modelo y al del encoder para generar clips de forma programática en estaciones de trabajo Mac.
- Prototipado de prompts para producción: permite iterar localmente sobre la redacción de prompts antes de lanzar renders en infraestructura mayor, reduciendo coste de GPU en la nube.
- Evaluación de requisitos de hardware: sirve para comprobar qué configuración de memoria (16 GB en M5/M4, 24 GB en M4 Pro, 48-96 GB en M4 Pro/M5 Pro/M3 Ultra) es suficiente para un flujo de vídeo concreto antes de invertir en equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica tiempos de render reales de usuarios de Phosphene para un clip de 5 segundos de LTX-2.5 con sonido en calidad Balanced, sobre el paquete base 4-bit con este encoder, incluyendo la carga del modelo:

| Mac | Memoria | Resolución | Tiempo mediano |
|---|---|---|---|
| M5 Max | 64 GB | 1024x576 | 1 min 20 s |
| M3 Ultra | 96 GB | 1024x576 | 1 min 55 s |
| M5 Pro | 48 GB | 1024x576 | 2 min 30 s |
| M4 Max | 64 GB | 1024x576 | 3 min |
| M4 Pro | 48 GB | 1024x576 | 6 min |
| M1 Max | 64 GB | 1024x576 | 5 min 30 s |
| M4 Pro | 24 GB | 768x448 (480p) | 3 min 50 s |
| M5 | 16 GB | 768x448 (480p) | 4 min 55 s |
| M4 | 16 GB | 768x448 (480p) | 10 min 40 s |

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (macOS) con runtime MLX; no hay soporte documentado para CUDA ni CPU x86.
- Peso del repositorio: 6,7 GB en disco para el encoder 4-bit; hay que sumar el paquete del modelo de vídeo LTX-2.5 (4-bit o 8-bit).
- Memoria unificada: los datos de usuarios indican que el flujo completo funciona desde 16 GB (M5 y M4 a 768x448) hasta 96 GB (M3 Ultra a 1024x576).
- GPU recomendadas: no aplica en el sentido de GPU dedicada; los chips Apple Silicon documentados son M1 Max, M4, M4 Pro, M4 Max, M5, M5 Pro, M5 Max y M3 Ultra.
- Despliegue: app Phosphene (macOS, también instalable mediante Pinokio) o el runtime MLX `dgrauet/ltx-2-mlx`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los tiempos medianos de render de la tabla anterior son la única referencia de rendimiento disponible; no se publican métricas aisladas del encoder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Mrbizarro/gemma4-12b-ltx25-q4` | 12B (según nombre) | No disponible | Text encoder para LTX-2.5 en MLX 4-bit | LTX-2.x Community License | Hugging Face, acceso restringido |
| Encoder Gemma 3 de LTX-2.3 | No disponible | No disponible | Text encoder para LTX-2.3 | No disponible | No disponible en la información |
| `Mrbizarro/gemma4-12b-ltx25-q8` | 12B (según nombre) | No disponible | Text encoder para LTX-2.5 en MLX 8-bit | LTX-2.x Community License | Hugging Face, acceso restringido |

La alternativa más directa es la variante q8 del mismo encoder, que sacrifica tamaño en disco y memoria a cambio de mayor fidelidad de pesos. El encoder Gemma 3 de LTX-2.3 no es intercambiable: el autor advierte que LTX-2.5 lo carga pero codifica los prompts incorrectamente.

## Limitaciones y advertencias

- No es un modelo de chat ni de propósito general: solo es útil como encoder de LTX-2.5; usarlo para generación de texto o razonamiento no está soportado.
- Solo admite inglés; los prompts en otros idiomas no están cubiertos por la declaración de idiomas del modelo.
- La cuantización 4-bit (grupo 64) introduce pérdida de precisión respecto a los pesos originales; no se publican métricas de degradación.
- Licencia restrictiva: es una obra derivada de LTX-2.5 bajo la LTX-2.x Community License Agreement, con política de uso aceptable en el Anexo A; cualquier redistribución debe incluir la licencia.
- Uso comercial: las entidades con ingresos anuales iguales o superiores a 10 millones de dólares necesitan una licencia de pago de Lightricks para cualquier uso que no sea no comercial.
- Acceso restringido en Hugging Face: requiere aceptar la licencia y autenticarse con `hf auth login`.
- Dependencia de plataforma: solo Apple Silicon con MLX; no hay rutas documentadas para Linux, Windows o GPUs NVIDIA.
- El recuento de parámetros de Hugging Face no está verificado; el tamaño de 12B procede del nombre del repositorio.
- No se dispone de información sobre sesgos, riesgo de alucinación en la codificación de prompts ni límites de longitud de contexto.
- Phosphene es un proyecto independiente y no está afiliado a Lightricks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mrbizarro/gemma4-12b-ltx25-q4
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Código de LTX-2: https://github.com/Lightricks/LTX-2
- Licencia LTX-2.x Community License Agreement: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Runtime MLX para LTX-2: https://github.com/dgrauet/ltx-2-mlx
- Aplicación Phosphene: https://phosphene.video
- Requisitos de memoria en Mac: https://phosphene.video/mac-requirements
- Benchmarks de Phosphene: https://phosphene.video/benchmarks/
- Repositorio de Phosphene: https://github.com/mrbizarro/Phosphene
- Paquete de vídeo LTX-2.5 MLX 4-bit: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-q4
- Paquete de vídeo LTX-2.5 MLX 8-bit: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-q8
