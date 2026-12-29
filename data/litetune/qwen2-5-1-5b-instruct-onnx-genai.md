# litetune/qwen2.5-1.5b-instruct-onnx-genai

## Resumen
`litetune/qwen2.5-1.5b-instruct-onnx-genai` es una distribucion del modelo Qwen2.5-1.5B-Instruct de Qwen, convertida a ONNX y cuantizada para su ejecucion con ONNX Runtime GenAI 0.20.0. El modelo base es un transformer decoder-only de 1.500 millones de parametros, ajustado con instrucciones, con una longitud de contexto de 32.768 tokens y entrenado para soportar mas de 29 idiomas.

Lo relevante de este repositorio es la orientacion a ejecucion en dispositivo ("on-device"): incluye cinco carpetas precompiladas para CPU y para GPU mediante WebGPU, con cuantizaciones int4, int8 y fp16. Los tamanos van de 1,03 GB a 3,11 GB, lo que permite desplegar el modelo en portatiles y dispositivos de consumo sin infraestructura de servidor. El repositorio completo ocupa 9,2 GB.

El autor (litetune) proporciona ademas una evaluacion comparativa frente al modelo original en Transformers, mostrando que las variantes int4 obtienen una precision ligeramente superior en una tarea de clasificacion emocional. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion quadratica (no disponible la ficha detallada de la arquitectura en esta distribucion) |
| Parametros totales | ~1.500 millones (segun modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | fp16, int8, int4 |
| Idiomas soportados | Mas de 29 idiomas (segun la model card del modelo base citada en este repositorio); lista exacta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `model.onnx.data`), con libreria `onnxruntime-genai` |
| Tamano del repositorio | 9,2 GB (cinco variantes: cpu-int4 1,14 GB, cpu-int8 2,03 GB, webgpu-fp16 3,11 GB, webgpu-int4 1,03 GB, webgpu-int8 1,91 GB) |
| Revision de origen | `Qwen/Qwen2.5-1.5B-Instruct` en revision `989aa798` |
| Herramienta de conversion | litetune 0.13.1 (`litetune convert onnx`), verificada con `litetune verify` sobre ONNX Runtime GenAI 0.20.0 |
| Entorno de prueba | Apple M5 Pro (CPU y WebGPU) |

## Arquitectura y entrenamiento
El modelo base, `Qwen/Qwen2.5-1.5B-Instruct`, es un transformer decoder-only con atencion full (no utiliza mecanismos lineales ni SSM). Fue entrenado por Qwen mediante preentrenamiento a gran escala seguido de ajuste por instrucciones, aunque esta distribucion no detalla el numero de tokens ni la composicion del dataset. El modelo base declara soporte para 32.768 tokens de contexto y mas de 29 idiomas.

Esta distribucion, realizada con litetune 0.13.1, no reentrena el modelo: convierte la revision `989aa798` de Qwen a formato ONNX y aplica cuantizacion int4/int8 a distintos componentes, generando cinco variantes separadas para CPU y para WebGPU. La verificacion con `litetune verify` comprueba que cada variante responde (sin respuestas vacias, repetidas ni con tokens especiales) y que el runtime y el modelo original renderizan los mismos tokens de prompt. Adicionalmente, se compara la precision en una tarea de clasificacion emocional de 1.000 frases con el modelo original en float32, midiendo la perdida o ganancia en exactitud.

## Capacidades
- Generacion de texto en modo conversacional (chat template aplicado con `apply_chat_template`).
- Instrucciones generales: resumen, redaccion, preguntas y respuestas.
- Razonamiento basico y resolucion de problemas sencillos, propio de un modelo de 1.5B.
- Generacion de codigo de complejidad baja y media.
- Soporte de tool calling/function calling no explicitado en la informacion disponible.
- Capacidad multilingue para mas de 29 idiomas, segun la model card del base citada.
- Ejecucion local en CPU y GPU via WebGPU, con streaming de tokens por token (`Tokenizer.create_stream`).
- Integracion en aplicaciones moviles/escritorio mediante ONNX Runtime GenAI, `flutter_edge_ai_onnx` y guias de despliegue del autor.
- No dispone de capacidades de vision ni audio (modelo texto a texto).

## Casos de uso
- **Asistente conversacional en portatil sin GPU:** el modelo corre en CPU con la variante `cpu-int4/` (1,14 GB), permitiendo un chatbot local con 32K de contexto para redactar correos, resumir documentos o responder dudas sin enviar datos a la nube.
- **Autocompletado y generacion en aplicaciones de escritorio:** integrar el modelo via ONNX Runtime GenAI en una app de notas o correo para sugerir redaccion, con inferencia en el dispositivo y sin coste de API.
- **Asistente en aplicacion Flutter movil:** usar `cpu-int4/` con `flutter_edge_ai_onnx` para ofrecer ayuda contextual a usuarios en Android, iOS o web, manteniendo privacidad de los datos.
- **Clasificacion y etiquetado de texto en lote pequeno/medio:** el modelo puede ejecutar tareas como la clasificacion de emociones descrita en la propia evaluacion (seis clases) sobre cientos de frases en CPU, aunque no es su objetivo principal.
- **Prototipado rapido en el navegador:** ejecutar `webgpu-int4/` en un navegador web con WebGPU activo para generar texto en el cliente, util en demos o entornos sin backend.
- **Generacion de codigo asistida en editores locales:** el modelo (1.5B) puede autocompletar funciones cortas o explicar fragmentos de codigo en un plugin de IDE, siempre que no se precise razonamiento complejo.
- **Procesamiento de prompts largos con 32K de contexto:** casos donde se debe resumir o responder sobre un documento de hasta 32.768 tokens, ejecutandose de forma local.
- **Entorno aislado o sin red:** despliegues en entornos offline (defensa, medicina, legal) que requieren inferencia local y no pueden usar APIs externas.

## Benchmarks y rendimiento
La model card incluye una evaluacion propia sobre 1.000 frases de `dair-ai/emotion` con instruccion para responder con una de seis etiquetas (sadness, joy, love, anger, fear, surprise), medida como exactitud exacta:

| Variante | Exactitud | Cambio vs. original | Bytes de `model.onnx.data` |
|---|---|---|---|
| Original (`Qwen/Qwen2.5-1.5B-Instruct`, float32 en Transformers) | 44,9 % | — | — |
| `cpu-int4/` | 49,1 % | +4,2 puntos (claramente superior) | 1.138.215.783 |
| `cpu-int8/` | 44,6 % | -0,3 puntos (sin diferencia clara) | 2.028.066.196 |
| `webgpu-fp16/` | 45,4 % | +0,5 puntos (sin diferencia clara) | 3.107.423.714 |
| `webgpu-int4/` | 49,1 % | +4,2 puntos (claramente superior) | 1.033.064.472 |
| `webgpu-int8/` | 45,6 % | +0,7 puntos (sin diferencia clara) | 1.908.329.121 |

La model card aclara que este test mide si la conversion cambia las respuestas del modelo, no mide capacidades generales (no hay datos de MMLU, HumanEval ni GSM8K en la informacion proporcionada). El resto de benchmarks del modelo base no se reproducen aqui: "No se han publicado resultados de benchmarks adicionales en la informacion disponible."

## Requisitos de hardware
- **CPU:** las variantes `cpu-int4/` (1,14 GB) y `cpu-int8/` (2,03 GB) se ejecutan en CPU. Probadas por el autor en un Apple M5 Pro, ONNX Runtime GenAI 0.20.0. Como referencia general, cualquier CPU x86-64/ARM moderna con al menos 2-4 GB de RAM libre puede manejar la variante int4.
- **GPU via WebGPU:** las variantes `webgpu-int4/` (1,03 GB), `webgpu-int8/` (1,91 GB) y `webgpu-fp16/` (3,11 GB) requieren `onnxruntime-ep-webgpu` 0.6.0. Probadas en la GPU integrada de un Apple M5 Pro. Compatibles con navegadores/clientes con WebGPU habilitado en GPUs de consumo modernas (AMD, NVIDIA, Apple Silicon, integradas compatibles).
- **No cabe en GPUs de consumo antiguas** sin soporte WebGPU; la documentacion no menciona compatibilidad con CUDA ni ROCm para estas variantes.
- **Opciones de despliegue:** ONNX Runtime GenAI 0.20.0 (`pip install onnxruntime-genai==0.20.0`), `onnxruntime-ep-webgpu` 0.6.0 para WebGPU, integracion en apps moviles via `flutter_edge_ai_onnx` y guias del repo litetune. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.
- **Espacio en disco:** el repositorio completo pesa 9,2 GB, pero solo es necesario descargar la carpeta de la variante concreta (1,03 GB en el minimo) mediante `--include "cpu-int4/*"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| `litetune/qwen2.5-1.5b-instruct-onnx-genai` (este) | 1,5B | 32.768 | Apache 2.0 | ONNX (int4/int8/fp16) para CPU y WebGPU | Distribucion optimizada para on-device con verificacion frente al original |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | 32.768 | Apache 2.0 | safetensors/Transformers | Modelo base original; requiere framework Python y no incluye binarios ONNX listos |
| `onnx-community/Qwen2.5-1.5B-Instruct` (referencia comunitaria) | 1,5B | 32.768 | Apache 2.0 | ONNX para Transformers.js/WebGPU | No ha sido verificado en la informacion proporcionada; distribucion orientada al navegador |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | 32.768 | Apache 2.0 (Qwen) | safetensors | Misma familia, el doble de parametros; mayor calidad pero mas recursos |

No disponemos de resultados de benchmarks comparativos entre esta distribucion y los modelos alternativos mas alla de la evaluacion del modelo base, por lo que las cifras de rendimiento de terceros quedan como "no disponible".

## Limitaciones y advertencias
- **Modelo pequeno (1.5B):** propenso a errores en razonamiento complejo, matematicas avanzadas y codigo de cierta complejidad. El propio autor solo valida rendimiento en una tarea de clasificacion.
- **Riesgo de alucinacion:** el modelo base no incorpora mecanismos de grounding; en generacion abierta existe riesgo de afirmaciones plausibles pero incorrectas.
- **Cuantizacion int4:** aunque en la prueba del autor obtuvo mayor exactitud, la cuantizacion int4 (pesos de 4 bits) introduce degradaciones no sistematicamente medibles en otras tareas; se recomienda validar con `litetune verify` antes de produccion.
- **Contexto efectivo:** aunque declara 32.768 tokens, la calidad de la recuperacion de informacion en ventanas muy largas con un modelo de 1.5B es limitada.
- **Idiomas:** la model card menciona mas de 29 idiomas pero no hay lista ni evaluacion por idioma; el rendimiento en castellano o en idiomas minoritarios no esta documentado.
- **Licencia:** Apache 2.0 permite uso comercial y modificaciones, pero el modelo se distribuye "tal cual" sin garantias; es responsabilidad del usuario validar sesgos y calidad.
- **Entorno de prueba:** solo se ha evaluado en Apple M5 Pro (CPU y WebGPU). El comportamiento en x86, Android real o navegadores con WebGPU parcialmente implementado no esta verificado.
- **Dependencias especificas:** requiere `onnxruntime-genai==0.20.0` y, para WebGPU, `onnxruntime-ep-webgpu==0.6.0`; versiones distintas pueden no cargar los archivos.
- **Sin soporte CUDA/ROCm documentado:** no se ofrece despliegue en GPUs de datacenter NVIDIA o AMD mediante estas carpetas; la ruta GPU es exclusivamente WebGPU.
- **Calidad del prompt:** usa el chat template de Qwen; aplicar manualmente el prompt sin `apply_chat_template` puede degradar notablemente la calidad de las respuestas.
- **Repositorio grande:** 9,2 GB si se descarga completo; es necesario descargar solo la carpeta deseada usando `--include`.

## Enlaces
- Hugging Face: https://huggingface.co/litetune/qwen2.5-1.5b-instruct-onnx-genai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Pagina del modelo en litetune.dev: https://litetune.dev/models/qwen2-5-1-5b-instruct
- Website litetune: https://litetune.dev
- Repositorio GitHub de litetune: https://github.com/DenisovAV/litetune
- Documentacion de verificacion (verify.md): https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guia de uso en apps (apps.md): https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Paquete Flutter `flutter_edge_ai_onnx`: https://pub.dev/packages/flutter_edge_ai_onnx
- Dataset de evaluacion `dair-ai/emotion`: https://huggingface.co/datasets/dair-ai/emotion
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
