# dawahealth/anemia_screeniing

## Resumen

Anemia Screening es un clasificador de imagenes basado en DINOv2, desarrollado por Dawa Health, que detecta anemia a partir de fotografias de la conjuntiva (parpado inferior interno) tomadas con un telefono movil. El modelo clasifica la palidez conjuntival en dos clases (`anaemia` y `no_anaemia`) y esta pensado para cribado no invasivo en entornos de atencion primaria y salud materno-infantil, sin necesidad de extraccion de sangre.

El modelo parte del backbone `facebook/dinov2-small` afinado y anade una cabeza clasificadora lineal. El checkpoint publicado (`dinov2_classifier_best.pt`) ocupa 1,34 MB, lo que corresponde a la cabeza clasificadora y no al backbone completo. La entrada es de 224 x 224 RGB y la salida son probabilidades softmax de dos clases. Es relevante porque aborda un caso de uso medico de bajo recurso (point-of-care) con un modelo ligero que puede ejecutarse en CPU.

La model card incluye una advertencia critica: el modelo requiere estadisticas de normalizacion especificas del dataset (`ref_mean.npy`, `ref_std.npy`) y no las de ImageNet, ya que la distribucion de color de las imagenes conjuntivales es muy distinta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 (backbone `facebook/dinov2-small` afinado) + cabeza clasificadora lineal (384 -> 512 -> 256 -> 4) |
| Parametros totales | no disponible (el checkpoint publicado ocupa 1,34 MB; el backbone no se distribuye en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta `en`; la salida es una clase, no texto) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | PyTorch (`.pt`), junto con `ref_mean.npy` y `ref_std.npy` |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes que utiliza como extractor de caracteristicas un backbone DINOv2 afinado (`facebook/dinov2-small`). Sobre las caracteristicas del backbone se aplica una cabeza lineal con la arquitectura 384 -> 512 -> 256 -> 4, segun la documentacion de los tests. La entrada se preprocesa a 224 x 224 RGB con estadisticas de normalizacion propias del dataset (`ref_mean.npy`, `ref_std.npy`), no con las de ImageNet. La salida son probabilidades softmax de dos clases (`anaemia` y `no_anaemia`).

No se han publicado en la informacion disponible detalles sobre el numero de imagenes de entrenamiento, la composicion del dataset, el regimen de afinado (congelacion de capas, learning rate, epocas) ni si se emplearon tecnicas de aumento de datos o balanceo de clases. La model card menciona un conjunto de tests automatizados (32 tests, 98 % de cobertura) que validan la carga del checkpoint, la finitud de los pesos, la arquitectura de la cabeza, las estadisticas de normalizacion, el pipeline de preprocesado, el forward pass y la determinacion en CPU.

## Capacidades

- Clasificacion binaria de imagenes conjuntivales en `anaemia` y `no_anaemia`.
- Salida con puntuacion de confianza (probabilidad softmax entre 0,0 y 1,0).
- Inferencia en CPU con PyTorch, sin necesidad de GPU.
- Preprocesado especifico para imagenes conjuntivales con estadisticas de normalizacion propias.
- Pensado para integracion en aplicaciones moviles de cribado (Dawa Health).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Cribado de anemia en atencion primaria: un agente comunitario de salud toma una foto de la conjuntiva con un movil y el modelo devuelve `anaemia` o `no_anaemia` con confianza, permitiendo derivar a los casos positivos sin extraccion de sangre.
- Salud materna: integracion en aplicaciones de seguimiento del embarazo para detectar anemia en controles prenatales en entornos con acceso limitado a laboratorio.
- Salud infantil: cribado rapido en campanas de nutricion o pediatria para priorizar a ninos que requieren analitica de hemoglobina.
- Triage en zonas rurales: despliegue en dispositivos de bajo coste (CPU) donde no hay laboratorio, usando el modelo como primera barrera antes de derivar al hospital.
- Investigacion epidemiologica: procesamiento por lotes de fotografias conjuntivales recogidas en estudios de campo para estimar prevalencia de anemia.
- Validacion de pipelines de cribado: el modelo y sus tests automatizados (32 tests, 98 % de cobertura) sirven como base reproducible para desarrolladores que quieran integrar cribado de anemia en sus propias herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint publicado ocupa 1,34 MB y la model card indica ejecucion en CPU; el backbone DINOv2-small no se distribuye en el repo, por lo que el consumo real depende de como se cargue.
- GPU recomendadas: no disponible. El modelo esta disenado para inferencia en CPU y en dispositivos moviles.
- Cabe en GPU consumer: si, aunque no se especifican requisitos; por el tamano del backbone DINOv2-small es esperable que quepa en cualquier GPU consumer, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: PyTorch (ejemplo en la model card con `torch.load` y `model.eval()`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia, el modelo se basa en `facebook/dinov2-small`, pero no se ofrecen datos de rendimiento frente a otros clasificadores de anemia conjuntival.

## Limitaciones y advertencias

- No sustituye la medicion de hemoglobina en laboratorio.
- No esta validado para clasificar gravedad (leve, moderada, severa).
- Todos los resultados positivos requieren seguimiento clinico.
- Requiere usar las estadisticas de normalizacion del dataset (`ref_mean.npy`, `ref_std.npy`); usar las de ImageNet degrada significativamente el rendimiento.
- Licencia AGPL-3.0-only: si se despliega como servicio de red, hay que liberar el codigo fuente modificado bajo AGPL-3.0; para uso comercial o propietario hay que contactar con Dawa Health (hello@dawahealth.co).
- No se han publicado datos sobre sesgos, composicion demografica del dataset de entrenamiento ni riesgo de alucinacion (es un clasificador, no un modelo generativo).
- El checkpoint publicado (1,34 MB) no incluye el backbone DINOv2 completo; es necesario disponer de `facebook/dinov2-small` para la inferencia.
- La model card menciona una cabeza con salida de 4 clases en la descripcion de los tests, mientras que la seccion de clases y el ejemplo de uso indican 2 clases; esta discrepancia no se aclara en la informacion disponible.
- El identificador del modelo en Hugging Face (`anemia_screeniing`) contiene una errata respecto al enlace de citacion (`anemia_screening`).

## Enlaces

- Hugging Face: https://huggingface.co/dawahealth/anemia_screeniing
- Dawa Health: https://dawahealth.co
- DINOv2 (Meta): https://dinov2.metademolab.com/
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Contacto: hello@dawahealth.co
