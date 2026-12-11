# jucee/GLM-5.3-Flash-DFly2

## Resumen

GLM-5.3-Flash-DFly2 es un modelo borrador (*drafter*) de decodificación especulativa, empaquetado en formato GGUF por el usuario jucee para su uso dentro de Jucee, una aplicación de código abierto para macOS que ejecuta modelos grandes en Apple Silicon. El borrador se deriva del checkpoint original `AngelSlim/GLM-5.3-Flash-DFly2-B6` (Apache 2.0) y está diseñado exclusivamente para acelerar la inferencia del modelo objetivo `zai-org/GLM-5.3-Flash` (licencia MIT).

El modelo cuenta con 10.339.277.410 parámetros totales según los safetensors reales, y se distribuye como un único archivo GGUF cuantizado en Q4_K de 5,47 GiB (93 tensores). No es un modelo autónomo: su función es proponer tokens que el modelo objetivo verifica después mediante decodificación especulativa sin pérdida (*lossless*), con coincidencia exacta en modo greedy y muestreo de rechazo exacto.

La relevancia actual radica en que permite aumentar el throughput de decodificación de GLM-5.3-Flash en hardware de consumo Apple Silicon. Según las mediciones publicadas en el repositorio de Jucee v0.2.0, el uso de DFly2 eleva la velocidad de 52,8 a 82,9 tok/s en un Mac Studio en solitario, y de 39,5 a 63,1 tok/s en configuración Pipeline con dos equipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención MLA (multi-head latent attention) y correcciones densas HC; borrador de decodificación especulativa DFly2 |
| Parametros totales | 10.339.277.410 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (expertos enrutados, FFN compartida, proyecciones de atención, matrices densas `hidden_correction.*`); Q8_0 (MLA `k_b`/`v_b` y `eh_proj`); BF16 (matrices HC); F32 (norms y router) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (borrador); modelo objetivo GLM-5.3-Flash bajo MIT |
| Formato de pesos | GGUF (archivo único `GLM-5.3-Flash-DFly2-Q4_K.gguf`, 93 tensores) |

## Arquitectura y entrenamiento

El borrador DFly2 se construye sobre el checkpoint `AngelSlim/GLM-5.3-Flash-DFly2-B6` y hereda la arquitectura del modelo objetivo GLM-5.3-Flash, que emplea atención MLA y matrices densas de corrección (`hidden_correction.*`) junto con una FFN compartida y expertos enrutados. La cuantización del GGUF es mixta y selectiva: Q4_K para los bloques de mayor volumen (expertos, FFN compartida, proyecciones de atención), Q8_0 para las proyecciones MLA `k_b`/`v_b` y `eh_proj`, BF16 para las matrices HC y F32 para norms y router. Esta mezcla busca preservar la precisión en las partes sensibles del mecanismo de atención y del enrutado.

El entrenamiento del borrador DFly2 original no se detalla en la información proporcionada (número de tokens, composición del dataset, RLHF/DPO: no disponible). La innovación técnica clave es la decodificación especulativa sin pérdida: el modelo objetivo verifica cada token propuesto por el borrador, garantizando coincidencia exacta en modo greedy y muestreo de rechazo exacto, de modo que la distribución de salida es idéntica a la del modelo objetivo sin borrador. La conversión a GGUF se realizó con el script `recipes/glm53-dfly2/glm53-dfly2.sh` del repositorio de Jucee.

## Capacidades

- Decodificación especulativa: propone tokens candidatos que el modelo objetivo GLM-5.3-Flash verifica, acelerando la generación sin alterar la distribución de salida.
- Verificación sin pérdida: coincidencia exacta en greedy y muestreo de rechazo exacto, según la model card.
- Integración con Jucee: se descarga y activa automáticamente al bajar GLM-5.3 Flash desde la sección Models → Downloads de la aplicación.
- Ejecución en Apple Silicon: diseñado para macOS 15 o superior en chips Apple Silicon, con soporte Metal.
- Ejecución distribuida: funciona en un solo Mac o en varios Macs juntos (modos Tensor y Pipeline).
- No es un modelo de propósito general: no se documentan capacidades de generación autónoma, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Aceleración de inferencia local en Mac: desplegar GLM-5.3-Flash en un Mac Studio con este borrador eleva el throughput de decodificación de 52,8 a 82,9 tok/s, lo que hace viable la generación interactiva en hardware de consumo.
- Asistentes conversacionales en estación de trabajo: con 82,9 tok/s en un solo Mac Studio, el modelo objetivo puede mantener conversaciones multi-turno con latencia percibida baja sin depender de la nube.
- Inferencia distribuida en clúster doméstico: en configuración Tensor (Mac Studio + MacBook Pro) el borrador mantiene 67,8 tok/s frente a 53,5 sin él, útil para equipos que reparten la carga entre varios Macs.
- Modo Pipeline para flujos por etapas: con 63,1 tok/s frente a 39,5 sin borrador, adecuado para pipelines donde la latencia de cada etapa importa y se prefiere el reparto secuencial entre máquinas.
- Evaluación de modelos en local: investigadores que necesitan probar GLM-5.3-Flash en Apple Silicon pueden usar el borrador para reducir el tiempo de generación en experimentos comparativos.
- Desarrollo de aplicaciones macOS: integradores que construyen sobre Jucee obtienen la aceleración sin gestión manual, ya que la app descarga y activa el borrador automáticamente.
- Reproducibilidad de despliegues: el archivo incluye SHA-256 y tamaño fijados, y el script de descarga verifica ambos y reanuda descargas interrumpidas, lo que facilita despliegues reproducibles.

## Benchmarks y rendimiento

Mediciones publicadas en `recipes/README.md` de Jucee v0.2.0, con `GLM-5.3-Flash-Q4_K-AttnQ8.gguf` como modelo objetivo, media de decodificación sobre ocho prompts y el mismo texto que sin borrador:

| Configuracion | Sin borrador | MTP integrado | DFly2 |
|---|---:|---:|---:|
| Mac Studio en solitario | 52,8 tok/s | 75,4 tok/s | 82,9 tok/s |
| Mac Studio + MacBook Pro, Tensor | 53,5 tok/s | 60,0 tok/s | 67,8 tok/s |
| Mac Studio + MacBook Pro, Pipeline | 39,5 tok/s | 57,8 tok/s | 63,1 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: el archivo GGUF ocupa 5,47 GiB (5.875.173.568 bytes); el repo completo pesa 12,0 GB. En Apple Silicon la memoria unificada debe acomodar tanto el borrador como el modelo objetivo GLM-5.3-Flash.
- GPU recomendadas: chips Apple Silicon (serie M) con macOS 15 o superior; el modelo está pensado para Metal. No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el borrador más el objetivo; no se especifica el mínimo exacto.
- Opciones de despliegue: la aplicación Jucee (instalación mediante `curl -fsSL https://jucee.ai/install.sh | sh` o DMG desde GitHub Releases) o el script `./download_model.sh glm53-dfly2 --dir ~/Models` desde un clon del código fuente. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 82,9 tok/s en Mac Studio en solitario; 67,8 tok/s en Tensor; 63,1 tok/s en Pipeline (medias sobre ocho prompts).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DFly2 (este) | 10.339.277.410 | no disponible | 82,9 tok/s (Mac Studio) | Apache 2.0 | GGUF en Hugging Face, uso via Jucee |
| GLM-5.3-Flash con MTP integrado | no disponible | no disponible | 75,4 tok/s (Mac Studio) | MIT (modelo objetivo) | Hugging Face |
| GLM-5.3-Flash sin borrador | no disponible | no disponible | 52,8 tok/s (Mac Studio) | MIT (modelo objetivo) | Hugging Face |

No se dispone de datos de otros borradores de decodificación especulativa comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador de GLM-5.3-Flash; no genera respuestas por sí mismo ni se puede usar como modelo de chat independiente.
- Dependencia de la aplicación: el flujo documentado está atado a Jucee y a macOS 15 o superior en Apple Silicon; no se documenta compatibilidad con otros runtimes.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto, por lo que no se pueden garantizar requisitos multilingües ni de ventana larga.
- Sesgos y alucinación: no se documentan evaluaciones de sesgo ni de tasa de alucinación; al ser un borrador verificado, la calidad final depende del modelo objetivo, pero no hay datos publicados.
- Licencia: el borrador es Apache 2.0 y el modelo objetivo es MIT, lo que permite uso comercial; sin embargo, conviene revisar las condiciones de la marca Jucee (trademark de Bitnaut, LLC) si se redistribuye la aplicación.
- Reproducibilidad: el archivo está fijado por SHA-256 (`996cd15615e832e1bd2aa647e10c3369851a5b9d45bb6916904d7e8829686673`); cualquier variación del archivo invalida las mediciones publicadas.
- Madurez: el repo tiene 184 descargas y 0 likes, creado el 2026-11-27 y actualizado el 2026-12-10, lo que indica un proyecto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/jucee/GLM-5.3-Flash-DFly2
- Checkpoint original del borrador: https://huggingface.co/AngelSlim/GLM-5.3-Flash-DFly2-B6
- Modelo objetivo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF del modelo objetivo en Jucee: https://huggingface.co/jucee/GLM-5.3-Flash-GGUF
- Repositorio de Jucee: https://github.com/bitnautlabs/jucee
- Script de conversión: https://github.com/bitnautlabs/jucee/blob/main/recipes/glm53-dfly2/glm53-dfly2.sh
- Mediciones de referencia: https://github.com/bitnautlabs/jucee/blob/v0.2.0/recipes/README.md
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Sitio web de Jucee: https://jucee.ai
