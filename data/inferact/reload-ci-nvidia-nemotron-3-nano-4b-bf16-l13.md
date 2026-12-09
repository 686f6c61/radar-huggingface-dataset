# Inferact/reload-ci-NVIDIA-Nemotron-3-Nano-4B-BF16-L13

## Resumen

Este repositorio no es un modelo entrenado para producir respuestas, sino un checkpoint de pruebas derivado de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16. El autor, Inferact, ha recortado el modelo original conservando solo las 13 primeras capas y eliminando las capas MTP y los expertos enrutados, con el objetivo de disponer de un artefacto ligero que ejercite el pipeline de recarga de pesos de vLLM (concretamente la prueba `tests/model_executor/model_loader/test_reload_refit.py`). La model card indica de forma explicita que no esta pensado para evaluar calidad de inferencia.

El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA, con arquitectura hibrida `nemotron_h` (combinacion de capas Mamba y atencion, segun el patron `hybrid_override_pattern` que aparece en la configuracion). El recorte mantiene nombres de tensor, dtypes, layout de cuantizacion y valores reales del modelo fuente; solo se han eliminado capas y expertos, de modo que los pesos conservados son autenticos y no sinteticos.

Su relevancia es, por tanto, de infraestructura: sirve para validar que los cargadores y mecanismos de refit de vLLM manejan correctamente checkpoints parciales de arquitecturas hibridas con pesos en BF16. No es un modelo para desplegar en produccion ni para comparar rendimiento con alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (hibrida, con patron de capas M/M*; pesos en BF16) |
| Parametros totales | 1.807.277.920 (segun safetensors del repo recortado) |
| Parametros activos | no disponible (el recorte elimina los expertos enrutados; el modelo queda denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el repo; sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (con `custom_code` para la arquitectura) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Nemotron 3 Nano 4B, identificada en los tags como `nemotron_h`. La configuracion original declara 42 capas ocultas y un patron hibrido `hybrid_override_pattern` que alterna bloques de tipo M y M* (capas Mamba y capas de atencion, segun la nomenclatura del modelo fuente). El recorte reduce `num_hidden_layers` de 42 a 13 y trunca el patron a `M-M-M-MM-M-M*`, conservando las 13 primeras capas. Se eliminan tambien las capas MTP (multi-token prediction) y los expertos enrutados, de modo que el artefacto resultante es denso.

No se ha realizado ningun entrenamiento adicional: los tensores conservan los valores, dtypes y layout de cuantizacion del modelo original en la revision `dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f`. El repositorio incluye un `README.json` que registra la revision de origen y los parametros del recorte. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible, ya que la model card se limita a documentar el proceso de corte.

## Capacidades

- No es un modelo funcional para generacion: al conservar solo 13 de 42 capas y eliminar las capas MTP, la salida no tiene calidad utilizable.
- Su capacidad real es la de servir como fixture de pruebas para el cargador de pesos de vLLM en arquitecturas hibridas.
- Permite validar la recarga en caliente (weight reload / refit) de checkpoints parciales con tensores en BF16.
- Ejercita el manejo de `custom_code` y de configuraciones con `hybrid_override_pattern` truncado.
- No dispone de tool calling, agentes, vision ni modo de razonamiento utilizables.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pruebas de integracion continua en vLLM: ejecutar `tests/model_executor/model_loader/test_reload_refit.py` contra un checkpoint real y ligero (3,6 GB) para verificar que la recarga de pesos no rompe con arquitecturas hibridas.
- Validacion de cargadores personalizados: comprobar que el codigo de `nemotron_h` registrado via `custom_code` resuelve correctamente los nombres de tensor tras un recorte de capas.
- Desarrollo de herramientas de refit: usar el checkpoint como entrada reproducible para probar utilidades que actualizan pesos en un servidor en marcha sin reiniciar el proceso.
- Pruebas de regresion en CI de infraestructura: detectar cambios incompatibles en el formato de configuracion (`num_hidden_layers`, `hybrid_override_pattern`) antes de desplegar versiones nuevas del motor de inferencia.
- Benchmarking de tiempo de carga: medir latencia de carga y mapeo de pesos en un artefacto de 1,8 mil millones de parametros en BF16 sin necesidad de descargar el modelo completo de 4B.
- Docencia y experimentacion con arquitecturas hibridas: inspeccionar la estructura de capas M y M* en un checkpoint pequeno para entender como se organiza el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que el checkpoint no es apto para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB en BF16 solo para pesos; el modelo no esta pensado para inferencia real.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede cargar los pesos para pruebas de carga; para CI es suficiente una GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060/4060 y superiores) para tareas de carga y refit.
- Opciones de despliegue: vLLM es el motor objetivo (tags `vllm`); no se documentan soportes para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un checkpoint de pruebas no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferact/reload-ci-NVIDIA-Nemotron-3-Nano-4B-BF16-L13 | 1.807.277.920 | no disponible | Fixture de CI para recarga de pesos en vLLM | NVIDIA Nemotron Open Model License | Hugging Face (0 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | no disponible en la informacion (modelo base de 4B) | no disponible | Modelo de proposito general | NVIDIA Nemotron Open Model License | Hugging Face |
| Otros checkpoints de prueba de Inferact | no disponible | no disponible | Fixtures de CI | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa funcional con alternativas de la misma categoria.

## Limitaciones y advertencias

- No apto para produccion ni para evaluacion de calidad: la model card lo declara explicitamente ("Not for inference quality").
- Modelo truncado: solo 13 de 42 capas y sin capas MTP, por lo que las salidas carecen de coherencia.
- Sin expertos enrutados: el comportamiento difiere del modelo base original.
- Sesgos y riesgo de alucinacion: no evaluados; al no ser un modelo funcional, no aplica una evaluacion estandar, pero cualquier salida debe considerarse no fiable.
- Restricciones de licencia: se rige por la NVIDIA Nemotron Open Model License; el archivo `LICENSE` del modelo fuente esta vacio, por lo que conviene consultar el enlace oficial antes de cualquier uso.
- Idiomas y contexto: no documentados en este repositorio.
- Uso previsto limitado a pruebas de infraestructura; no debe emplearse como sustituto del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Inferact/reload-ci-NVIDIA-Nemotron-3-Nano-4B-BF16-L13
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Revision del modelo base: `dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f`
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Prueba de vLLM referenciada: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM)
