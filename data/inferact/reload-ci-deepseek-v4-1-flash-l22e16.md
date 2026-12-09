# Inferact/reload-ci-DeepSeek-V4.1-Flash-L22E16

## Resumen

`Inferact/reload-ci-DeepSeek-V4.1-Flash-L22E16` es un checkpoint reducido del modelo `deepseek-ai/DeepSeek-V4.1-Flash`, publicado por el usuario Inferact con fines exclusivamente de integracion continua. No se trata de un modelo entrenado ni ajustado, sino de un recorte estructural del modelo original que conserva los nombres de tensores, los tipos de datos, el esquema de cuantizacion y los valores reales del modelo fuente, eliminando unicamente capas y expertos para reducir el tamano.

El proposito declarado es servir como fixture en las pruebas de recarga de pesos de vLLM (`tests/model_executor/model_loader/test_reload_refit.py`). El autor indica explicitamente que no debe emplearse para evaluar calidad de inferencia. El checkpoint conserva las primeras 22 capas de las 40 originales, 16 de los 384 expertos enrutados por capa MoE y 3 capas MTP, con pesos en fp8 de 8 bits y un total de 20.594.562.214 parametros reales segun los safetensors.

Es relevante ahora porque documenta el esquema arquitectonico interno de DeepSeek-V4.1-Flash (expertos enrutados, capas MTP, mecanismo Engram, compresion por capas) en un artefacto publico y ligero (15,9 GB), lo que permite a desarrolladores de vLLM validar rutas de carga y refit sin descargar el modelo completo. No obstante, carece de valor como modelo generativo: la poda de expertos y capas degrada severamente cualquier capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (mezcla de expertos) y capas MTP; derivada de deepseek_v41 |
| Parametros totales | 20.594.562.214 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura `deepseek_v41` del modelo base DeepSeek-V4.1-Flash: un transformer con capas de mezcla de expertos (MoE) de 384 expertos enrutados por capa en el original, capas MTP (multi-token prediction) para decodificacion especulativa y un mecanismo denominado Engram con tablas hash de vocabulario dimensionadas por numeros primos. El recorte conserva las primeras 22 capas de las 40 originales, 16 de los 384 expertos enrutados por capa MoE y 3 capas MTP, y reduce el vocabulario Engram de 16.000.000 a 4096 filas y los expertos enrutados de DSpark MTP de 128 a 16. Los ratios de compresion por capa se truncan y remapean a `[0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 0, 0, 0]`, y los identificadores de capa fuente de indice a `[2, 8, 14, 20]`.

No hay entrenamiento propio: el autor declara que los tensores son reales y provienen del modelo fuente en la revision `314113f8a7dadb388215396ba5fbee2c610a04d6`, y que solo se han eliminado capas y expertos. No se documentan datos de entrenamiento, tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el artefacto es un recorte de pesos, no un modelo entrenado. El fichero `README.json` registra la revision fuente y los parametros del recorte.

## Capacidades

- No es un modelo apto para generacion de texto, razonamiento, codigo ni matematicas: la poda de capas y expertos invalida su uso como modelo generativo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- Capacidades especiales (modo thinking, vision, audio) no disponibles en este recorte.
- Su unica funcion verificable es servir de fixture para pruebas de carga y recarga de pesos en vLLM.

## Casos de uso

- Pruebas de integracion continua en vLLM: el checkpoint se usa en `tests/model_executor/model_loader/test_reload_refit.py` para validar la ruta de recarga de pesos sin necesidad de descargar el modelo completo.
- Validacion de refit en caliente: permite comprobar que el cargador de vLLM reemplaza tensores correctamente entre revisiones, gracias a que conserva nombres y dtypes reales del modelo fuente.
- Desarrollo de herramientas de inspeccion de safetensors: al mantener el layout de cuantizacion fp8 y los nombres de tensores, sirve para probar parsers y utilidades de analisis de pesos.
- Pruebas de compatibilidad de configuracion: los cambios documentados en `text_config` (ratios de compresion, expertos enrutados, Engram) permiten validar el parseo de configuraciones MoE complejas.
- Banco de pruebas de memoria y carga: con 15,9 GB y 20.594 millones de parametros, es util para medir tiempos de carga y consumo de memoria en entornos de CI con recursos limitados.
- Verificacion de pipelines de cuantizacion: al conservar el esquema fp8 del original, permite comprobar que las herramientas de conversion respetan el layout de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no es apto para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo generativo; para carga en pruebas, el repo ocupa 15,9 GB en disco y requiere al menos esa cantidad de memoria o de VRAM si se carga completo.
- GPU recomendadas: no disponibles para inferencia; para las pruebas de CI basta con una GPU con capacidad suficiente para alojar los pesos fp8 (por ejemplo, A100 40 GB o H100), aunque no se documenta.
- Cabe en GPU consumer: probablemente en GPUs con 24 GB o mas (RTX 4090) por el tamano del repo, pero no esta documentado ni validado.
- Opciones de despliegue: vLLM (uso previsto, segun los tags y la ruta de test citada); llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Uso previsto |
|---|---|---|---|---|---|
| Inferact/reload-ci-DeepSeek-V4.1-Flash-L22E16 | 20.594.562.214 | no disponible | MIT | Hugging Face | Fixture de CI para vLLM |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | Hugging Face | Modelo base completo |
| Modelos de recorte para CI de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- No es un modelo para produccion: el autor advierte que no debe usarse para evaluar calidad de inferencia.
- La poda de 18 capas y de 368 expertos por capa MoE degrada severamente cualquier capacidad generativa.
- Riesgo de alucinacion y sesgos: no evaluables, al no ser un modelo funcional.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: MIT, heredada del modelo fuente; el fichero `LICENSE` se copia literalmente de `deepseek-ai/DeepSeek-V4.1-Flash@314113f8a7`.
- El checkpoint esta vinculado a una revision concreta del modelo fuente; cambios en la configuracion de vLLM pueden invalidar las pruebas.
- Solo se conservan los primeros 22 de 40 capas y 3 capas MTP, por lo que no representa fielmente el comportamiento del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-DeepSeek-V4.1-Flash-L22E16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Revision fuente citada: `314113f8a7dadb388215396ba5fbee2c610a04d6` en deepseek-ai/DeepSeek-V4.1-Flash
- Ruta de test de vLLM citada: `tests/model_executor/model_loader/test_reload_refit.py`
