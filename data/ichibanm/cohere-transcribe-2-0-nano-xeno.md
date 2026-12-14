# ichibanm/cohere-transcribe-2.0-nano-XENO

## Resumen

cohere-transcribe-2.0-nano-XENO es una redistribución de los pesos del modelo CohereLabs/cohere-transcribe-2.0-nano, un sistema de reconocimiento automático del habla (ASR) desarrollado por CohereLabs. La particularidad de esta ficha no reside en el modelo en sí, sino en el método de empaquetado: los pesos BF16 originales se han comprimido con el códec XENO, que según el autor es una compresión sin pérdida bit a bit, no una cuantización. Cada tensor se verifica mediante sha256 al desempaquetar, y el autor declara 0 discrepancias sobre 939 tensores.

El modelo base es un ASR de tipo transformer (arquitectura cohere_asr_v2) distribuido en formato safetensors y pensado para usarse con la librería transformers. El repositorio ocupa 0,6 GB, lo que sitúa al modelo en la gama "nano" de Cohere para transcripción. La relevancia de esta variante es logística: reduce el peso del archivo principal de 869,9 MB a 578,0 MB (66,44 % del original) sin alterar la salida numérica del modelo.

Es importante subrayar que este repositorio no añade capacidades nuevas al modelo base ni lo afina para ninguna tarea adicional. Es un contenedor alternativo de pesos que exige un cargador específico (el script `qwen4_xnt.py` del repositorio xeno-2765) para reconstruir un `.safetensors` estándar antes de cargarlo con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (transformer para reconocimiento automatico del habla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica; compresion sin perdida XENO sobre BF16 (no es cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | contenedor XNT1 (`.xnt`) con tensores BF16 comprimidos y 24 tensores int64 en crudo; requiere reconstruccion a safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base CohereLabs/cohere-transcribe-2.0-nano, etiquetado como cohere_asr_v2 y orientado a transcripcion de audio a texto. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, datos de entrenamiento, numero de horas de audio ni procesos de ajuste (RLHF, DPO u otros). Tampoco se documenta si el modelo incorpora innovaciones como decodificacion especulativa o atencion lineal.

La contribucion tecnica de este repositorio concreto es el formato de contenedor XNT1: una cabecera binaria `XNT1` seguida de una longitud de cabecera en little-endian, un JSON de metadatos y los blobs concatenados. Cada entrada del JSON describe nombre, dtype, forma, metodo (`bf16` comprimido o `raw`), longitudes, offset y sha256 de los bytes originales del tensor. Los 24 tensores int64 se almacenan sin comprimir, y el archivo `fp8_scales.safetensors` (unos 20 KB) se distribuye tal cual porque la cabecera del contenedor superaria cualquier ganancia. No hay entrenamiento ni ajuste adicional: el contenido numerico es identico al del modelo base segun la verificacion declarada por el autor.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun el pipeline_tag del repositorio.
- Carga mediante transformers tras reconstruir los pesos a safetensors.
- Verificacion de integridad por tensor mediante sha256 durante el desempaquetado (`verify=True`).
- Compresion sin perdida de pesos BF16 (ratio declarado del 66,44 % sobre el archivo principal).
- No se documentan capacidades de vision, audio generativo, tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Archivado y distribucion de pesos con menor huella de almacenamiento: el contenedor XNT1 reduce el archivo principal de 869,9 MB a 578,0 MB, util para espejos internos o artefactos de CI donde el ancho de banda es limitado.
- Verificacion de integridad en pipelines de despliegue: el sha256 por tensor permite comprobar que los pesos reconstruidos coinciden bit a bit con el original antes de servir el modelo en produccion.
- Transcripcion de audio en aplicaciones de dictado o subtitulado, usando el modelo base una vez reconstruido a safetensors y cargado con transformers.
- Evaluacion comparativa de codecs de compresion de pesos: sirve como caso de referencia para medir ratios y coste de desempaquetado frente a cuantizaciones con perdida (int8, fp8, GGUF Q4).
- Reproducibilidad de experimentos de ASR: al garantizar identidad bit a bit, permite descartar la compresion como fuente de variacion en resultados entre ejecuciones.
- Educacion y auditoria de formatos: el esquema XNT1 documentado (cabecera, JSON, offsets, hashes) es un ejemplo didactico de contenedor de tensores verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de compresion y verificacion de integridad:

| Metrica | Valor |
|---|---|
| Tamano original de `model.safetensors` | 869,9 MB |
| Tamano tras compresion XENO | 578,0 MB |
| Ratio de compresion | 66,44 % |
| Tensores verificados | 939 |
| Discrepancias sha256 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base, cuyo numero de parametros no se especifica.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Despliegue: no es cargable directamente por vLLM, llama.cpp, Ollama ni TGI en su formato actual; requiere el cargador `qwen4_xnt.py` del repositorio xeno-2765 para reconstruir un `.safetensors` y despues usar transformers.
- Latencia y throughput: no disponibles; el desempaquetado anade un paso previo de reconstruccion de pesos que no forma parte de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ichibanm/cohere-transcribe-2.0-nano-XENO | no disponible | no disponible | XNT1 (reconstruible a safetensors) | apache-2.0 | Pesos identicos al base, comprimidos sin perdida |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | safetensors | apache-2.0 | Modelo base original, carga directa con transformers |
| Otras variantes ASR de la familia Cohere | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo nuevo ni afinado: cualquier limitacion del modelo base (sesgos, alucinacion en transcripcion, cobertura idiomatica) se hereda sin cambios.
- El formato XNT1 no es estandar: sin el cargador de xeno-2765 no se puede cargar en transformers, vLLM ni herramientas convencionales.
- El paso de reconstruccion a safetensors requiere espacio en disco temporal equivalente al archivo descomprimido (869,9 MB) ademas del contenedor.
- La afirmacion de compresion sin perdida se basa en la verificacion del autor; conviene reproducir el chequeo sha256 de forma independiente antes de confiar en la identidad bit a bit.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- Cobertura de idiomas, contexto de audio maximo y calidad de transcripcion no estan documentados en la informacion disponible.
- La licencia apache-2.0 del contenedor y del modelo base permite uso comercial, pero debe conservarse la atribucion a CohereLabs y al autor del codec.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ichibanm/cohere-transcribe-2.0-nano-XENO
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Codigo del codec XENO: https://github.com/bahira/xeno-2765
- Apoyo al autor del codec: https://ko-fi.com/bahira
