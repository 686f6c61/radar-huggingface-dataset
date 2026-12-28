# BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted-adapters

## Resumen

Repositorio de adaptadores LoRA enmascarados (masked LoRA) publicados por el usuario BashCache sobre el modelo base `BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted`, que a su vez deriva de GSAI-ML/LLaDA-8B-Base. El experimento combina dos tecnicas: poda semi-estructurada sobre pesos de entrada de los bloques de atencion y MLP (se anulan 3 de cada 10 pesos consecutivos, ratio keep:group = 7:10) y ajuste fino mediante adaptadores LoRA de rango 8 y alpha 32 con dropout 0.1 sobre WikiText-2 y C4. Las puntuaciones K-FAC ponderadas por SNR se calibraron tambien con WikiText-2 para decidir que posiciones podar.

El interes del artefacto es metodologico: sirve como banco de pruebas reproducible para evaluar como afecta la poda semi-estructurada al modelo de difusion enmascarada LLaDA-8B, y propone adaptadores LoRA con mascara que mantienen a cero las posiciones podadas durante el ajuste. El repositorio pesa 0.2 GB, lo que confirma que contiene solo pesos de adaptador y no los pesos completos del modelo de 8B parametros.

No se trata de un modelo listo para produccion: no publica licencia, idiomas, pipeline ni evaluacion de benchmarks, y los adaptadores requieren codigo externo para fusionarse con los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LLaDA-8B-Base (difusion enmascarada de tipo transformer); adaptadores LoRA sobre atencion y MLP |
| Parametros totales | No disponible (adaptadores); modelo base: no disponible en la informacion proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`best_adapter.safetensors`, `final_adapter.safetensors`) |

## Arquitectura y entrenamiento

El objeto publicado son adaptadores LoRA enmascarados con rango 8, alpha 32 y dropout 0.1, aplicados sobre el modelo de difusion enmascarada LLaDA-8B-Base. Antes del ajuste, el modelo base paso por una poda semi-estructurada: en cada matriz de atencion y MLP se anulan 3 de cada 10 pesos de entrada consecutivos (keep:group = 7:10). La seleccion de que posiciones anular se guio por puntuaciones K-FAC ponderadas por SNR, calibradas con WikiText-2. Los adaptadores respetan la mascara de poda: las posiciones podadas permanecen a cero durante el ajuste.

El ajuste se realizo sobre WikiText-2 y C4 durante 4096 pasos, aunque solo se evalua el checkpoint `best_adapter.safetensors` correspondiente al paso 450, seleccionado segun la perdida de validacion con mascara aleatoria. `final_adapter.safetensors` contiene el estado al final del entrenamiento. Los archivos no estan en formato PEFT: segun la model card, deben fusionarse con `load_and_merge_adapters` del codigo de poda del autor, por lo que no son directamente cargables con `PeftModel.from_pretrained` ni con las herramientas habituales de despliegue sin esa funcion intermedia.

## Capacidades

- Ajuste fino sobre el modelo base LLaDA-8B-Base mediante adaptadores LoRA de rango 8 con mascara de poda.
- Generacion de texto en el paradigma del modelo base (difusion enmascarada), heredada de LLaDA-8B-Base: no detallada en la model card.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.
- El artefacto principal es experimental: su funcion es servir de banco de pruebas de poda semi-estructurada, no un modelo de proposito general.

## Casos de uso

- Investigacion en compresion de modelos: utilizar los adaptadores para medir el impacto de anular 3 de cada 10 pesos consecutivos en las matrices de atencion y MLP de un modelo de difusion enmascarada de 8B, comparando `best_adapter.safetensors` y `final_adapter.safetensors` frente al modelo base sin poda.
- Estudios de robustez a la poda: repetir el procedimiento K-FAC ponderado por SNR sobre otros datasets de calibracion (por ejemplo, dominios distintos de WikiText-2) y comparar la perdida de validacion con mascara aleatoria.
- Reproducibilidad de metodologias LoRA enmascaradas: el codigo de `load_and_merge_adapters` permite verificar el flujo completo de fusion de adaptadores sobre pesos podados, util como referencia para implementar variantes en otros modelos.
- Analisis de formato no PEFT: usar el repositorio como caso de estudio de integracion de adaptadores fuera del ecosistema PEFT en pipelines de evaluacion propios.
- Evaluacion de checkpoints intermedios: el contraste entre el paso 450 y el paso 4096 permite estudiar la trayectoria de convergencia del ajuste LoRA sobre un modelo previamente podado.
- Docencia y formacion: ejemplo concreto de combinacion de tecnicas de pruning, seleccion de posiciones por informacion mutua aproximada (K-FAC) y ajuste eficiente de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 0.2 GB, consistente con adaptadores LoRA de rango 8 sobre un modelo de 8B y no con los pesos completos.
- Para inferencia o evaluacion es necesario cargar el modelo base LLaDA-8B-Base con la poda semi-estructurada aplicada y fusionar los adaptadores; la VRAM requerida equivale a la del modelo base de 8B, no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible. Segun el tamano habitual de un modelo de 8B, se requeriria una GPU con al menos 16 GB de VRAM en cuantizacion de 16 bits para pesos mas KV cache, pero la model card no aporta datos de cuantizacion para este modelo concreto.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se indica ninguno en la model card. Al no estar en formato PEFT, no se puede asumir compatibilidad directa con vLLM, Ollama o llama.cpp; se necesita `load_and_merge_adapters` del codigo de poda del autor y, tras la fusion, exportar el modelo resultante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted-adapters` | adaptadores LoRA (base de 8B) | no disponible | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| `BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| GSAI-ML/LLaDA-8B-Base | 8B (segun el identificador) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento, contexto ni licencia para ninguna de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no hay licencia declarada, lo que impide conocer si se permite uso comercial.
- No se publican idiomas soportados ni pipeline, por lo que no se puede asumir comportamiento multilingue.
- Los adaptadores no estan en formato PEFT y requieren fusion explicita con `load_and_merge_adapters`; una carga directa con herramientas estandar fallara.
- La evaluacion reportada en la model card se limita a la perdida de validacion con mascara aleatoria del paso 450; no hay metricas de calidad de generacion ni de benchmarks publicos.
- La poda semi-estructurada de 3 de cada 10 pesos puede degradar la calidad respecto al modelo base sin poda; no hay comparativa publicada para cuantificar la perdida.
- El uso de WikiText-2 en calibracion y en el ajuste introduce riesgo de sobreajuste al dominio analizado.
- Los adaptadores se ajustaron 4096 pasos, pero solo se evalua el paso 450; no se documenta si el checkpoint final mejora o empeora respecto a este.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del autor. Se hereda el comportamiento y los sesgos del modelo base LLaDA-8B-Base.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted-adapters
- Modelo base intermedio: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted
- Modelo base original: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
