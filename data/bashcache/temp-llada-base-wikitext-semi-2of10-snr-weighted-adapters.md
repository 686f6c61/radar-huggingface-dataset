# BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted-adapters

## Resumen

Este repositorio contiene adaptadores LoRA enmascarados (r=8, alpha=32, dropout 0.1) entrenados sobre GSAI-ML/LLaDA-8B-Base, un modelo de difusion de lenguaje de 8.000 millones de parametros. El entrenamiento se ha realizado con la tecnica de poda semi-estructurada "keep:group = 8:10", que pone a cero 2 de cada 10 pesos consecutivos en todas las matrices de atencion y MLP, calibrando las puntuaciones mediante K-FAC ponderado por SNR sobre WikiText-2.

El proposito del experimento es evaluar el impacto de la poda semi-estructurada en el modelo LLaDA-8B-Base y recuperar parte del rendimiento perdido mediante adaptadores LoRA entrenados sobre WikiText-2 y C4. Se evalua el checkpoint `best_adapter.safetensors` (paso 450 de 4096, seleccionado por perdida de validacion con mascara aleatoria), aunque tambien se incluye el checkpoint final de entrenamiento.

La relevancia actual es limitada y experimental: el repositorio tiene 0 descargas y 0 likes, y su licencia e idiomas no estan declarados. Es un artefacto de investigacion sobre poda y adaptacion eficiente, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA enmascarados sobre transformer de difusion de lenguaje (GSAI-ML/LLaDA-8B-Base) |
| Parametros totales | No disponible (modelo base de 8B; el repositorio de adaptadores ocupa 0,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA; no en formato PEFT) |

## Arquitectura y entrenamiento

El modelo subyacente es LLaDA-8B-Base, un modelo de difusion de lenguaje de 8.000 millones de parametros de GSAI-ML. Sobre el se aplica una poda semi-estructurada que anula 2 de cada 10 pesos consecutivos en cada matriz de atencion y MLP (keep:group = 8:10). Las puntuaciones de importancia de K-FAC se ponderan por la relacion senal-ruido (SNR) calibrada sobre WikiText-2.

Los adaptadores son LoRA con rango 8, alpha 32 y dropout 0.1, y las posiciones podadas permanecen a cero. El ajuste se realiza sobre WikiText-2 y C4, con un total de 4096 pasos. Los adaptadores no estan en formato PEFT: deben fusionarse con `load_and_merge_adapters` del codigo de poda del autor.

## Capacidades

- Generacion de texto mediante el modelo de difusion subyacente LLaDA-8B-Base.
- Modelado de lenguaje y prediccion de tokens enmascarados.
- Fusion de adaptadores para reconstruir un modelo podado con recuperacion parcial de rendimiento.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision, audio, modo thinking: no disponible en la informacion.

## Casos de uso

- Investigacion sobre poda semi-estructurada: analizar como afecta anular 2 de cada 10 pesos en atencion y MLP a la perdida de validacion de LLaDA-8B-Base, comparando el checkpoint `best_adapter` (paso 450) con el final.
- Estudio de LoRA con mascaras: evaluar si adaptadores LoRA enmascarados (r=8, alpha=32, posiciones podadas a cero) recuperan rendimiento tras compresion del modelo.
- Reproduccion de experimentos de calibracion K-FAC ponderada por SNR: replicar el pipeline y validar la seleccion de checkpoint por perdida de validacion con mascara aleatoria.
- Benchmarking de metodos de compresion: usar este repositorio como referencia en tablas comparativas de poda estructurada y semi-estructurada sobre modelos de difusion de lenguaje.
- Desarrollo de codigo de merge: integrar `load_and_merge_adapters` en pipelines propios para combinar adaptadores no PEFT con el modelo base.
- Analisis de dominios WikiText-2 y C4: estudiar el comportamiento del modelo ajustado en datos de enciclopedia y texto web en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El modelo base es de 8B, pero no se declaran cuantizaciones ni requisitos.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los adaptadores requieren fusion con el modelo base mediante el codigo de poda del autor, no PEFT.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted-adapters | No disponible (base 8B) | No disponible | No disponible | Hugging Face, 0 descargas |
| GSAI-ML/LLaDA-8B-Base | 8B | No disponible | No disponible | Modelo base referenciado |
| BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted | No disponible | No disponible | No disponible | Modelo base del finetune |

No se dispone de datos comparativos de rendimiento con otros modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio experimental con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Licencia no declarada: no puede asumirse uso comercial sin verificar los terminos.
- Idiomas no declarados; el ajuste se ha hecho sobre WikiText-2 y C4, predominantemente en ingles.
- Los adaptadores no estan en formato PEFT y requieren codigo especifico (`load_and_merge_adapters`) para su fusion, lo que complica su despliegue.
- La poda semi-estructurada introduce perdida de rendimiento frente al modelo base sin comprimir; no se proporcionan metricas para cuantificarla.
- Riesgo de alucinacion y sesgos: no disponible en la informacion.
- Checkpoint `best_adapter.safetensors` seleccionado por perdida de validacion con mascara aleatoria; su seleccion puede no reflejar el mejor rendimiento en todas las tareas.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted-adapters
- Modelo base del finetune: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted
- Modelo base original: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
