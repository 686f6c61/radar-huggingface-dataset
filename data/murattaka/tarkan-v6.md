# murattaka/tarkan-v6

## Resumen

Tarkan-v6 es un modelo de lenguaje de 350 millones de parametros derivado de `LiquidAI/LFM2.5-350M-Base` mediante preentrenamiento continuado desde cero (continual pretraining) centrado en turco e ingles. Lo publica el usuario murattaka en Hugging Face con licencia Apache 2.0.

El modelo parte de la arquitectura LFM2 de LiquidAI, una familia disenada para despliegue eficiente en dispositivos con recursos limitados, y anade una fase de preentrenamiento continuado sobre datos en turco e ingles. El repositorio se presenta como un paquete completo de investigacion con el codigo de preentrenamiento, la evaluacion y el informe de resultados.

Es relevante porque documenta un caso de ajuste continuado de bajo coste sobre una base compacta de 350M, una estrategia util para investigadores que quieren adaptar modelos pequenos a idiomas con menos representacion, como el turco, sin partir de un entrenamiento completo. El tamano reducido permite ejecucion en GPU de consumo y en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia de LiquidAI; detalles internos no disponibles) |
| Parametros totales | 350M (segun la denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene artefactos joblib, no se detallan cuantizaciones) |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (segun los tags del repositorio); no se confirman safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura base es la de `LiquidAI/LFM2.5-350M-Base`, de la familia LFM2 de LiquidAI, disenada por este fabricante para inferencia eficiente en entornos de recursos reducidos. La model card no detalla la configuracion concreta de capas, atencion o estado recurrente del modelo, por lo que no puede precisarse mas alla de la familia arquitectonica.

El entrenamiento reportado consiste en un preentrenamiento continuado "from-scratch" (desde cero) sobre la base indicada, con foco en turco e ingles. No se proporcionan el numero de tokens consumidos, la composicion del dataset, ni si se aplicaron tecnicas de post-entrenamiento como RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales a las propias de la arquitectura base.

## Capacidades

- Generacion de texto en turco e ingles.
- Modelo de tipo base (no instruct), orientado a continuar texto y servir de punto de partida para ajustes posteriores.
- Capacidades de razonamiento, codigo y matematicas: no documentadas de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a turco e ingles segun los tags.
- Modo de razonamiento tipo think o vision/audio: no disponibles.

## Casos de uso

- Investigacion en preentrenamiento continuado de idiomas de bajos recursos: usar Tarkan-v6 como caso reproducible para estudiar la adaptacion de un modelo base pequeno al turco, aprovechando que el repositorio incluye el informe de evaluacion y el codigo.
- Base para ajuste fino instruct en turco: partir de los pesos del modelo y aplicar SFT sobre datos propios de turco para construir un asistente compacto.
- Prototipado de generacion de texto en entornos sin GPU dedicada: con 350M de parametros, el modelo puede ejecutarse en CPU o en GPU de consumo, lo que facilita pruebas rapidas locales.
- Experimentacion academica con modelos pequenos: comparar el efecto del preentrenamiento continuado sobre una referencia LFM2.5-350M sin modificar el presupuesto de computo.
- Evaluacion de tecnicas de continuado en dos idiomas (tr/en): medir degradacion o mejora del ingles al reforzar turco, usando los artefactos de evaluacion del repositorio.
- Servir de componente intermedio en pipelines de investigacion: el modelo puede integrarse como etapa de generacion base antes de aplicar tecnicas posteriores (destilacion, RL, etc.), dado su tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 350M de parametros, en precision completa (FP32) ~1,4 GB, en FP16/BF16 ~0,7 GB y en cuantizacion de 4 bits ~0,2-0,3 GB (estimacion por tamano; el repo no documenta cuantizaciones).
- GPU recomendadas: cualquier GPU de consumo reciente (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPU de centro de datos (A100, H100) aunque estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, holgadamente, en practicamente cualquier tarjeta con 4 GB o mas de VRAM; tambien es viable en CPU.
- Opciones de despliegue: al distribuir artefactos joblib, la via natural es el codigo Python del repositorio; no se documenta soporte directo para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tarkan-v6 | 350M | no disponible | tr, en | Apache 2.0 | Preentrenamiento continuado sobre LFM2.5-350M-Base; artefactos joblib |
| LiquidAI/LFM2.5-350M-Base | 350M | no disponible | no disponible en esta ficha | no disponible en esta ficha | Modelo base original |
| Otros modelos compactos de 350M-500M | ~350-500M | no disponible | variable | variable | Alternativas de la misma categoria de modelos pequenos |

## Limitaciones y advertencias

- Es un modelo base, no instruct: no se espera que siga instrucciones ni mantenga formato conversacional sin ajuste adicional.
- Riesgo de alucinacion inherente a un modelo de 350M sin datos de evaluacion publicados que lo acoten.
- No se documentan sesgos linguisticos o culturales; sin evaluacion publicada, no puede medirse su comportamiento en dominios sensibles.
- Cobertura idiomatica limitada a turco e ingles; otros idiomas pueden degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de LiquidAI heredadas en la cadena de dependencias.
- La ausencia de benchmarks publicados en la informacion disponible impide validar calidad frente a la base original; en produccion deberian realizarse evaluaciones propias.
- Formato de pesos joblib (no estandarizado para inferencia): puede requerir codigo del autor para cargar el modelo, lo que anade dependencias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/murattaka/tarkan-v6
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Blog, papers, repositorios o demos adicionales: no disponibles en la informacion proporcionada.
