# BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted-adapters

## Resumen

Repositorio de adaptadores LoRA enmascarados publicados por el usuario BashCache sobre el modelo LLaDA-8B-Instruct (desarrollado originalmente por GSAI-ML), un modelo de difusion para generacion de texto. El objetivo declarado en la model card es adaptar el modelo base tras un proceso de poda semi-estructurada y ponderada por SNR (relacion senal-ruido), con ajuste fino sobre WikiText-2, C4 y Alpaca.

El repositorio contiene unicamente los pesos de los adaptadores (`best_adapter.safetensors` correspondiente al paso 3900 de 5422, y `final_adapter.safetensors` del final del entrenamiento), no el modelo completo ni el formato PEFT estandar, por lo que requiere el codigo de poda del autor para fusionarlos mediante `load_and_merge_adapters`. El tamano del repositorio es de 0,2 GB.

Es relevante como material de investigacion sobre combinacion de poda estructurada y adaptacion LoRA en modelos de difusion para texto, pero no es un modelo desplegable de forma autonoma y carece de informacion de licencia, idiomas o benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LLaDA-8B-Instruct (difusion para generacion de texto) con adaptadores LoRA enmascarados |
| Parametros totales | no disponible (adaptadores con rango r=8, alpha=32, dropout 0.1 sobre modelo base de 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores no PEFT; requieren merger con codigo propietario) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct de GSAI-ML, una arquitectura de difusion enmascarada para generacion de texto (no autoregresiva). Sobre el se aplican adaptadores LoRA con rango 8, alpha 32 y dropout 0.1, donde las posiciones podadas permanecen a cero durante el entrenamiento.

El entrenamiento combina una poda semi-estructurada en la que se anulan 4 de cada 10 pesos de entrada consecutivos en cada matriz de atencion y MLP (ratio keep:group 6:10), con puntuaciones K-FAC ponderadas por SNR calibradas en WikiText-2. El ajuste fino se realiza sobre los datasets WikiText-2, C4 y Alpaca. Se selecciono `best_adapter.safetensors` (paso 3900 de 5422) mediante perdida de validacion con mascara aleatoria.

## Capacidades

- Generacion de texto mediante el modelo base LLaDA-8B-Instruct (no se documentan capacidades adicionales derivadas de los adaptadores).
- Ajuste especifico al dominio de los datasets de entrenamiento: WikiText-2, C4 y Alpaca.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- No se documentan capacidades propias de los adaptadores mas alla de la adaptacion tras poda.

## Casos de uso

- Investigacion en poda y compresion de modelos de difusion para texto: los adaptadores permiten estudiar el impacto de la poda semi-estructurada 6:10 con puntuaciones K-FAC ponderadas por SNR sobre el modelo base LLaDA-8B-Instruct.
- Experimentos de merge de adaptadores: sirven para reproducir el flujo `load_and_merge_adapters` y evaluar la diferencia entre `best_adapter` (paso 3900) y `final_adapter` (paso 5422).
- Estudio de ajuste fino sobre WikiText-2, C4 y Alpaca en modelos de difusion, comparando perdida de validacion con mascara aleatoria frente a otras tecnicas de adaptacion.
- Base para comparativas academicas de metodos de pruning y LoRA no-PEFT en modelos de lenguaje generativos por difusion.
- Evaluacion de robustez: analizar como afecta la anulacion de 4 de cada 10 pesos en matrices de atencion y MLP a la generacion de texto del modelo base.
- Reproducibilidad de benchmark interno del autor: el adaptador seleccionado (paso 3900) se presenta como la referencia evaluada, util para replicar resultados.
- No es adecuado para despliegue en produccion directo ni para uso final sin el codigo de fusion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los adaptadores de forma aislada; dependera del modelo base LLaDA-8B-Instruct tras el merge.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los adaptadores no estan en formato PEFT y requieren el codigo de poda del autor (`load_and_merge_adapters`) para fusionarse antes de usar el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted-adapters | Adaptadores r=8 sobre base 8B | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted (modelo base de los adaptadores) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| GSAI-ML/LLaDA-8B-Instruct (modelo base original) | 8B | no disponible | no disponible | no disponible | Hugging Face (referenciado) |

No se dispone de informacion suficiente sobre alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo base LLaDA-8B-Instruct puede alucinar como cualquier modelo generativo, pero no se documenta en la informacion.
- Limitaciones de contexto o idioma: no disponibles; no se indica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia no esta declarada en el repo; el uso comercial no puede asumirse sin consultar la del modelo base original (GSAI-ML/LLaDA-8B-Instruct).
- Los adaptadores no estan en formato PEFT; requieren la funcion `load_and_merge_adapters` del codigo de poda del autor para poder fusionarse con el modelo base.
- Solo se evaluo `best_adapter.safetensors`; no hay datos publicados de rendimiento ni benchmarks.
- Repositorio con 0 descargas y 0 likes y nombre prefijado como "temp", lo que sugiere un artefacto experimental y no un modelo validado para produccion.
- La poda 6:10 sobre atencion y MLP introduce degradacion potencial no cuantificada en la informacion disponible.
- El modelo base es de difusion enmascarada, no autoregresivo; las herramientas y frameworks habituales para modelos causales pueden no ser directamente compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted-adapters
- Modelo base de los adaptadores: https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted
- Modelo original LLaDA-8B-Instruct: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
