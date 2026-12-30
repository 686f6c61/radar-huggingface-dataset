# BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters

## Resumen

Adaptador LoRA publicado por BashCache que acompaña a un modelo base podado de Dream-org/Dream-v0-Instruct-7B. El adaptador tiene rango 8, alpha 32 y dropout 0,1, y se ha ajustado sobre WikiText-2, C4 y Alpaca. El modelo base asociado se ha podado con puntuaciones SNR-weighted K-FAC (calibración con WikiText-2) hasta una esparsidad objetivo del 30 % en pesos de atención y MLP, con puntuación individual de filas q/k/v y columnas o, y media armónica de gate/up/down para los canales MLP.

El repositorio solo contiene el adaptador (1,2 GB en formato PEFT safetensors) y depende de una versión parcheada del código de Dream, ya que las MLP podadas tienen anchuras por capa (`intermediate_sizes` en `config.json`) que el código estándar de Dream no carga. No hay información publicada sobre licencia, idiomas ni benchmarks, y el uso en producción exige aplicar antes los parches de compatibilidad.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de investigación sobre poda estructurada con LoRA, no de un modelo listo para despliegue general. Sirve como referencia para quienes investiguen compresión de modelos Dream-v0-Instruct y adaptadores PEFT sobre arquitecturas podadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo base Dream-org/Dream-v0-Instruct-7B con potencial poda a 30 % en atención y MLP; adaptador PEFT LoRA (r=8, alpha=32, dropout 0,1) |
| Parametros totales | no disponible (modelo base de 7B; número exacto tras poda no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT; librería `peft`) |

## Arquitectura y entrenamiento

El modelo base es Dream-org/Dream-v0-Instruct-7B, sobre el que se aplica una poda estructurada guiada por puntuaciones SNR-weighted K-FAC con WikiText-2 como conjunto de calibración, hasta una esparsidad del 30 % en pesos de atención y MLP. Las filas q/k/v y las columnas o se puntúan individualmente, y la puntuación de canal MLP es la media armónica de gate, up y down. Como resultado, las MLP tienen anchuras intermedias distintas por capa (`intermediate_sizes` en `config.json`), lo que requiere el parche `dream_compat_patches` (en `utils/dream_utils.py` del código de poda) para cargarse correctamente.

Sobre ese modelo base podado se añade un adaptador LoRA (r=8, alpha=32, dropout 0,1) ajustado con WikiText-2, C4 y Alpaca. No se detalla número de tokens de entrenamiento, composición por fuente, ni si hubo RLHF/DPO; la informaciòn disponible no lo indica.

## Capacidades

- Generación de texto en el dominio del modelo base (Dream-v0-Instruct, 7B).
- Ajuste de instrucciones mediante LoRA entrenado sobre WikiText-2, C4 y Alpaca.
- Compatibilidad con el ecosistema PEFT para cargar y descargar el adaptador por separado.
- Capacidades adicionales del modelo base (tool calling, agentes, visión, multilingüismo, modo thinking) no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre poda estructurada: permite reproducir el efecto de la poda SNR-weighted K-FAC al 30 % en atención y MLP sobre Dream-v0-Instruct, comparando con el modelo sin podar.
- Estudio de adaptadores LoRA sobre modelos podados: el adaptador r=8 se puede entrenar y desactivar para medir cuánto recupera el rendimiento tras la poda.
- Ajuste ligero por instrucciones: usar WikiText-2/C4/Alpaca como base para experimentos de instrucción con bajo coste de parámetros.
- Pruebas de compatibilidad de código: evaluar `dream_compat_patches` y `intermediate_sizes` en el pipeline de carga de Dream.
- Evaluación de la interacción entre calibración y poda: cambiar el conjunto de calibración (por ejemplo, de WikiText-2 a C4) y medir diferencias.
- Docencia y análisis de K-FAC: ilustrar cómo se combinan puntuaciones SNR, K-FAC y agregación por media armónica en pesos de atención y MLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha del autor. El adaptador ocupa aproximadamente 1,2 GB en disco en formato PEFT safetensors; el modelo base de 7B requerirá memoria adicional proporcional.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Despliegue: PEFT (carga sobre el modelo base podado); requiere `dream_compat_patches`. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters | no disponible (base 7B podado al 30 %) | no disponible | no disponible | Hugging Face (repo PEFT, 0 descargas, 0 likes) | Requiere parches de Dream; calibración WikiText-2; LoRA r=8/alpha=32 |
| Dream-org/Dream-v0-Instruct-7B | 7B | no disponible | no disponible | Hugging Face | Modelo base sin podar |
| Otros adaptadores PEFT sobre Dream-v0-Instruct | no disponible | no disponible | no disponible | no disponible | Sin información comparable en la búsqueda |

No se dispone de datos de benchmarks para una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no queda claro si el adaptador puede usarse comercialmente; conviene revisar la licencia del modelo base antes de cualquier uso en producción.
- La poda al 30 % en atención y MLP y la anchura intermedia variable por capa pueden degradar la calidad respecto al modelo base no podado; no hay métricas publicadas.
- Es obligatorio aplicar `dream_compat_patches` (en `utils/dream_utils.py` del código de poda) antes de cargar el modelo; el código estándar de Dream no carga `intermediate_sizes`.
- La calibración se hizo exclusivamente con WikiText-2, lo que puede sesgar el comportamiento de la poda hacia ese dominio.
- El repositorio solo contiene adaptadores, no el modelo base; es necesario descargar también `BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic`.
- Los 0 descargas y 0 likes indican que no ha sido validado por la comunidad; debe considerarse un artefacto experimental.
- Riesgo de alucinación y sesgos del modelo base: no evaluados ni documentados.
- No se indican idiomas soportados ni contexto máximo.

## Enlaces

- https://huggingface.co/BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters
- Modelo base: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic
- Modelo original: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Repositorio del código de poda y parches: no disponible
