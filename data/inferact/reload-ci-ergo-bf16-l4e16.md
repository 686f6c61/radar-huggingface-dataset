# Inferact/reload-ci-Ergo-bf16-L4E16

## Resumen

Inferact/reload-ci-Ergo-bf16-L4E16 es un checkpoint de pruebas derivado de Amazon-FMR/Ergo-bf16, publicado por el usuario Inferact para validar el flujo de recarga de pesos (weight reload/refit) de vLLM en integración continua. No es un modelo destinado a inferencia de calidad: es una muestra reducida que conserva los nombres de tensores, dtypes, layout de cuantización y valores reales del modelo original, eliminando únicamente capas y expertos para reducir su tamaño.

El checkpoint mantiene las 4 primeras capas del modelo fuente (frente a las 64 originales) y 16 de los 256 expertos enrutados por capa MoE (frente a los 256 del original), con 0 capas MTP. El resultado son 9.060.713.520 parámetros en formato safetensors y bf16, suficiente para ejercitar el pipeline de recarga sin necesidad de recursos de un modelo completo.

Su relevancia es puramente de ingeniería: sirve como fixture reproducible para el test `tests/model_executor/model_loader/test_reload_refit.py` de vLLM, permitiendo verificar que la carga y recarga de pesos funciona con arquitecturas MoE y layouts de cuantización reales. No debe evaluarse por su calidad generativa, que queda degradada por el recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE (derivada de Amazon-FMR/Ergo-bf16; recorte de 4 capas y 16 expertos) |
| Parametros totales | 9.060.713.520 |
| Parametros activos | no disponible (el modelo fuente es MoE, pero el numero de parametros activos del recorte no se publica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (checkpoint en bf16; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (otra; incluye Acceptable Use Policy en el Exhibit A) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es un recorte estructural del modelo Amazon-FMR/Ergo-bf16 en la revision `173c7520f36aca27fd694aeb5835c42b1a182827`. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), del que se conservan las 4 primeras capas y 16 de los 256 expertos enrutados por capa. Los cambios de configuracion respecto al original son `num_experts` de 256 a 16 y `num_hidden_layers` de 64 a 4. No se conservan capas MTP.

No se ha realizado entrenamiento adicional: los tensores conservan nombres, dtypes, layout de cuantizacion y valores del modelo fuente; solo se han eliminado capas y expertos. El archivo `README.json` del repositorio registra la revision de origen y los parametros del recorte. No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto: teoricamente posible, pero degradada por el recorte de capas y expertos; no apta para evaluacion de calidad.
- Razonamiento y matematicas: no evaluables en este checkpoint.
- Codigo: no evaluable en este checkpoint.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Uso previsto: fixture de integracion continua para el test de recarga de pesos de vLLM.

## Casos de uso

- Validacion de recarga de pesos en vLLM: el checkpoint se usa en `tests/model_executor/model_loader/test_reload_refit.py` para comprobar que el cargador de pesos recarga correctamente tensores con nombres y layout reales de un modelo MoE.
- Pruebas de integracion continua en pipelines de vLLM: sirve como fixture ligero (9.060 M parametros) que cabe en GPUs de laboratorio y permite ejecutar el test de refit en cada PR sin cargar el modelo completo de 64 capas.
- Verificacion de compatibilidad de layout de cuantizacion: al conservar el layout de cuantizacion del modelo fuente, permite detectar regresiones en el manejo de tensores cuantizados durante la recarga.
- Pruebas de carga de checkpoints MoE: valida el manejo de `num_experts` reducido y la seleccion de expertos enrutados en el cargador.
- Reproducibilidad de fallos: al fijar la revision de origen y los parametros del recorte en `README.json`, permite reproducir bugs de carga de forma determinista.
- Desarrollo de herramientas de inspeccion de pesos: util para probar utilidades que leen safetensors y verifican nombres y dtypes sin necesidad de un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no es para evaluacion de calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en bf16 (9.060 M parametros x 2 bytes), sin contar overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer de gama alta con 24 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (por ejemplo, RTX 3090/4090) en bf16.
- Opciones de despliegue: vLLM (uso previsto, como fixture de CI); otras opciones no documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|
| Inferact/reload-ci-Ergo-bf16-L4E16 | 9.060 M | no disponible | amazon-ergo-open-weight-license | Fixture de CI para recarga de pesos en vLLM |
| Amazon-FMR/Ergo-bf16 | no disponible (64 capas, 256 expertos) | no disponible | amazon-ergo-open-weight-license | Modelo base completo |
| Otros checkpoints de CI de vLLM | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para inferencia de calidad: el recorte de capas y expertos degrada la calidad generativa; el autor lo indica explicitamente.
- Sesgos conocidos: no disponible; al ser un recorte, heredaria los del modelo fuente, no documentados aqui.
- Riesgo de alucinacion: no evaluable en este checkpoint.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: se distribuye bajo la amazon-ergo-open-weight-license, que incluye una Acceptable Use Policy (Exhibit A); es necesario revisar el `LICENSE.md` antes de cualquier uso, incluido el comercial.
- Caveat para produccion: no usar en produccion; su unico proposito documentado es el test de CI de vLLM.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto interno de pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-Ergo-bf16-L4E16
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia del modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Revision de origen: `173c7520f36aca27fd694aeb5835c42b1a182827` en Amazon-FMR/Ergo-bf16
- Test de vLLM referenciado: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM)
