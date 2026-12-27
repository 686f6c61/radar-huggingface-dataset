# BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise-adapters

## Resumen

Estos son adaptadores LoRA (PEFT) publicados por el usuario BashCache sobre el modelo base `BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise`, que a su vez deriva de Dream-org/Dream-v0-Base-7B, un modelo de difusion para generacion de texto. El paquete combina un proceso de poda estructural guiado por puntuaciones SNR-weighted K-FAC (calibracion sobre WikiText-2) con un ajuste fino mediante LoRA sobre WikiText-2 y C4, con un objetivo de esparsidad del 23 % en los pesos de atencion y MLP. La atencion se puntua por cabeza y el MLP por canal.

Es relevante para quienes investigan compresion de modelos de difusion para texto: los adaptadores permiten recuperar calidad tras la poda sin reentrenar los 7B parametros completos, y el repositorio documenta una peculiaridad de compatibilidad (MLPs con anchos por capa que el codigo estandar de Dream no carga) que obliga a aplicar parches especificos antes de la inferencia. El repositorio ocupa 1,2 GB y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelo de difusion para texto (Dream-v0-Base-7B); rango r=8, alpha=32, dropout 0,1 |
| Parametros totales | 7B en el modelo base (Dream-v0-Base-7B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El modelo base es Dream-v0-Base-7B, un modelo de generacion de texto por difusion (no autorregresivo). Sobre el se aplica una poda estructural con puntuaciones SNR-weighted K-FAC calibradas en WikiText-2, con esparsidad objetivo del 23 % en pesos de atencion y MLP; la atencion se puntua por cabeza y el MLP por canal, lo que produce MLPs con anchos intermedios distintos por capa (`intermediate_sizes` en `config.json`).

Posteriormente se entrena un adaptador LoRA (r=8, alpha=32, dropout 0,1) sobre WikiText-2 y C4 para recuperar el rendimiento perdido por la poda. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO. El adaptador debe cargarse sobre `BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise`, no directamente sobre Dream-v0-Base-7B.

## Capacidades

- Generacion de texto mediante difusion (modelo base Dream).
- Ajuste fino eficiente con LoRA sobre el modelo podado.
- Recuperacion de calidad tras poda estructural del 23 % en atencion y MLP.
- Compatibilidad con el ecosistema PEFT.
- Requiere aplicar `dream_compat_patches` (en `utils/dream_utils.py` del codigo de poda) antes de cargar el modelo, por los anchos de MLP por capa.
- Tool calling, agentes, vision, audio y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en compresion de modelos de difusion para texto: evaluar el impacto de la poda SNR-weighted K-FAC al 23 % y la recuperacion con LoRA frente al modelo base Dream-v0-Base-7B sin podar.
- Reproduccion de experimentos de poda: el repositorio permite replicar el pipeline (calibracion en WikiText-2, adaptadores LoRA sobre WikiText-2 y C4) y comparar configuraciones de esparsidad.
- Despliegue con ahorro de memoria: al podar atencion y MLP al 23 %, se reduce el coste de inferencia respecto al 7B completo, util en entornos con VRAM limitada.
- Benchmarking de generacion de texto por difusion: medir perplejidad en WikiText-2 y C4 tras la poda y el ajuste LoRA.
- Punto de partida para ajustes finos posteriores: los adaptadores LoRA pueden extenderse o combinarse con nuevos adaptadores para dominios especificos sin reentrenar el modelo completo.
- Estudio de compatibilidad de codigo: validar los parches `dream_compat_patches` necesarios para cargar MLPs con anchos por capa en frameworks PEFT/Dream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo base de 7B parametros: la inferencia en bf16 requiere aproximadamente 14 GB de VRAM solo para pesos, mas activaciones y cache.
- El repositorio de adaptadores ocupa 1,2 GB; el modelo podado completo debe cargarse ademas del adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para bf16; en consumer, RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen ajustado.
- Cuantizacion a 4/8 bits (no documentada) permitiria ejecucion en GPUs de 8-12 GB, pero no hay datos publicados al respecto.
- Opciones de despliegue: no disponibles; el codigo estandar de Dream no carga los MLPs podados, por lo que se requieren los parches `dream_compat_patches`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise-adapters | 7B base (adaptador LoRA, r=8) | No disponible | No disponible | HF, 0 descargas |
| Dream-org/Dream-v0-Base-7B | 7B | No disponible | No disponible | HF (modelo base original) |
| BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise | 7B podado al 23 % | No disponible | No disponible | HF (modelo base del adaptador) |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: verificar los terminos de uso comercial antes de desplegar.
- Idiomas soportados no disponibles; el ajuste se realizo sobre WikiText-2 y C4 (principalmente ingles).
- Los MLPs podados tienen anchos por capa (`intermediate_sizes`) que el codigo estandar de Dream no carga: es obligatorio aplicar `dream_compat_patches` antes de la inferencia o el modelo fallara.
- El adaptador debe cargarse sobre `BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise`, no sobre Dream-v0-Base-7B directamente.
- Riesgo de alucinacion y sesgos: no documentados; los modelos de difusion para texto pueden mostrar comportamientos distintos a los autorregresivos.
- Sin benchmarks publicados: el rendimiento tras la poda y el LoRA no esta cuantificado en la model card.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.
- La poda al 23 % puede degradar tareas especificas no cubiertas por WikiText-2/C4.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise-adapters
- Modelo base del adaptador: https://huggingface.co/BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise
- Modelo original: https://huggingface.co/Dream-org/Dream-v0-Base-7B
