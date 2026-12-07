# DeepLearnPhysics/panda-v2-instance.next-aiss_ft_wand-sk-like-1k

## Resumen

panda-v2-instance.next-aiss_ft_wand-sk-like-1k es un modelo de segmentacion de instancias para fisica de particulas desarrollado por DeepLearnPhysics. Se trata de un ajuste fino (fine-tuning) del codificador panda-v2.next-aiss, preentrenado sobre el conjunto NEXT-AISS, adaptado mediante LoRA de rango 16 y entrenado junto con la cabeza de segmentacion sobre 1.000 eventos etiquetados del dataset WAND SK-like. Los pesos publicados corresponden al mejor checkpoint de validacion del experimento `panda-v2-wand-n1000-from-next`, evaluado sobre el split de test del articulo asociado.

El modelo opera sobre nubes de puntos (point clouds) generadas por el detector Panda V2 y produce, para cada punto, un identificador de instancia, una clase y una confianza. Forma parte de la linea de investigacion "Panda Diplomacy", centrada en aprendizaje de representaciones a nivel de sensor aplicable tanto a fisica de altas energias como a fisica nuclear. Con 60.122.830 parametros y un repositorio de 0,2 GB, es un modelo compacto orientado a tareas de reconstruccion y analisis de eventos, no a generacion de texto.

Su relevancia actual radica en el uso de tecnicas de foundation models (preentrenamiento a gran escala seguido de transferencia con LoRA) aplicadas a dominios cientificos especializados, lo que permite reutilizar representaciones aprendidas en un experimento para otro con muy pocos datos etiquetados (1.000 eventos). El modelo se distribuye a traves de la libreria `pimm` (particle-imaging-models), que gestiona la carga, inferencia y postprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre nubes de puntos con codificador transformer (Panda V2, `panda-v2m1`) y cabeza de segmentacion de instancias; adaptacion LoRA de rango 16 |
| Parametros totales | 60.122.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre eventos/nubes de puntos, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision 3D / nubes de puntos para fisica de particulas) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria de inferencia | pimm |
| Tamano del repositorio | 0,2 GB |
| Datasets de entrenamiento | DeepLearnPhysics/next-aiss (preentrenamiento), DeepLearnPhysics/wand-sk-like (fine-tuning, 1.000 eventos) |
| Backend de atencion | FlashAttention por defecto; `attention_backend="torch"` en GPUs sin FlashAttention |

## Arquitectura y entrenamiento

El modelo se construye sobre el detector Panda V2 (`panda-v2m1`), una arquitectura de segmentacion de instancias para nubes de puntos concebida para datos de detectores de fisica de particulas. El codificador base es `panda-v2.next-aiss`, preentrenado sobre el conjunto NEXT-AISS, lo que proporciona representaciones a nivel de sensor transferibles entre experimentos. Sobre este codificador se aplica una adaptacion LoRA de rango 16, y el modelo completo (codificador adaptado mas cabeza de segmentacion) se ajusta de forma supervisada sobre 1.000 eventos etiquetados de WAND SK-like.

El flujo de entrenamiento sigue un esquema de transferencia en dos fases: preentrenamiento autosupervisado o a gran escala sobre NEXT-AISS y posterior fine-tuning con pocas etiquetas sobre el dominio objetivo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o eventos del preentrenamiento, la composicion exacta del dataset, ni sobre el uso de RLHF/DPO (tecnicas no aplicables a este tipo de modelo). La innovacion principal es la transferencia de representaciones entre experimentos de fisica mediante LoRA, que reduce drasticamente los requisitos de datos etiquetados en el dominio destino.

## Capacidades

- Segmentacion de instancias sobre nubes de puntos: asigna a cada punto un identificador de instancia, una clase y una confianza mediante `model.postprocess(output)`.
- Procesamiento de eventos del detector Panda V2 en fisica de particulas.
- Transferencia de dominio: representaciones preentrenadas en NEXT-AISS adaptadas a WAND SK-like con solo 1.000 eventos etiquetados.
- Inferencia acelerada en GPU con soporte de FlashAttention, con alternativa en backend `torch` para GPUs sin FlashAttention.
- Integracion con la libreria `pimm` para carga (`pimm.from_pretrained`), ejecucion (`model(batch)`) y postprocesado.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento; es un modelo puramente perceptivo sobre datos 3D.

## Casos de uso

- Reconstruccion de eventos en experimentos de neutrinos tipo SK: el modelo segmenta las trazas y depositos de energia en nubes de puntos del detector Panda V2, permitiendo identificar particulas individuales dentro de un evento con contexto completo del detector.
- Analisis de datos de WAND con pocas etiquetas: gracias al preentrenamiento en NEXT-AISS y al ajuste LoRA, permite obtener un segmentador funcional con solo 1.000 eventos etiquetados, adecuado para experimentos con presupuesto de anotacion limitado.
- Transferencia entre experimentos de fisica: sirve como punto de partida para adaptar la segmentacion a nuevos detectores o configuraciones mediante fine-tuning adicional con LoRA.
- Generacion de etiquetas automaticas a gran escala: las salidas de instancia y confianza pueden usarse para preetiquetar grandes volumenes de eventos y reducir el trabajo manual de anotacion.
- Control de calidad y monitorizacion del detector: la segmentacion por punto permite detectar patrones anomalos o ruido en las lecturas del detector comparando las instancias predichas con las esperadas.
- Investigacion en representaciones de sensor: el codificador preentrenado puede reutilizarse como extractor de caracteristicas para tareas downstream (clasificacion de eventos, regresion de energia) en el marco de "Panda Diplomacy".
- Reproducibilidad de resultados cientificos: al publicarse los pesos exactos evaluados en el split de test del articulo, permite reproducir y verificar los resultados reportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que estos son los pesos evaluados sobre el split de test del articulo "Panda Diplomacy" (arXiv:2609.00611), pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 60,1 millones de parametros, los pesos en precision completa ocupan aproximadamente 0,24 GB (60.122.830 x 4 bytes), por lo que la VRAM necesaria es modesta y dominada por las activaciones de la nube de puntos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de CUDA; se recomienda una GPU con FlashAttention para el maximo rendimiento. En GPUs sin FlashAttention debe pasarse `attention_backend="torch"`.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) dado el reducido tamano del modelo; no se dispone de cifras oficiales de VRAM pico.
- Opciones de despliegue: libreria `pimm` (carga mediante `pimm.from_pretrained(..., device="cuda")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de segmentacion de instancias sobre nubes de puntos en fisica de particulas con los que establecer una comparacion de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Dominio muy especifico: el modelo esta entrenado para eventos del detector Panda V2 y el dataset WAND SK-like; su uso fuera de ese dominio requerira reentrenamiento o fine-tuning.
- Datos de entrenamiento limitados: el ajuste se realizo sobre solo 1.000 eventos etiquetados, lo que puede limitar la generalizacion a configuraciones o condiciones no representadas.
- Licencia no disponible: no se especifica licencia en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; debe consultarse con los autores antes de cualquier despliegue productivo.
- Riesgo de sesgo hacia las condiciones del dataset: el rendimiento puede degradarse ante cambios en el detector, el ruido o la distribucion de eventos respecto a WAND SK-like.
- Dependencia de la libreria `pimm`: la inferencia y el postprocesado requieren esta libreria y las transformaciones de evaluacion especificas del repositorio (`configs/panda/v2/wand-sk-like/instance-panda-v2m1-1a-transfer-lora.py`).
- Requiere atencion al backend: en GPUs sin FlashAttention es obligatorio configurar `attention_backend="torch"`, lo que puede afectar al rendimiento.
- Sin capacidades de texto, razonamiento linguistico ni multilingues; no es adecuado para tareas de NLP.
- Riesgo de falsos positivos o instancias mal asignadas en eventos con alta densidad de puntos o solapamiento, inherente a la segmentacion de instancias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.next-aiss_ft_wand-sk-like-1k
- Codificador base: https://huggingface.co/DeepLearnPhysics/panda-v2.next-aiss
- Repositorio pimm (particle-imaging-models): https://github.com/DeepLearnPhysics/particle-imaging-models
- Dataset NEXT-AISS: https://huggingface.co/datasets/DeepLearnPhysics/next-aiss
- Dataset WAND SK-like: https://huggingface.co/datasets/DeepLearnPhysics/wand-sk-like
- Articulo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics": https://arxiv.org/abs/2609.00611
