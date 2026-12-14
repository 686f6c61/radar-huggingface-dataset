# gatheluck/raev2-k7-ssv2-lora

## Resumen

RAEv2-k7-ssv2-lora es un adaptador LoRA para clasificacion de video construido sobre el modelo de vision facebook/dinov3-vitl16-pretrain-lvd1689m. Lo publica el usuario gatheluck en Hugging Face y esta etiquetado dentro de la categoria vision-model-baselines, concretamente como baseline de clasificacion de video sobre el conjunto de datos Something-Something v2 (ssv2). El nombre del repositorio sugiere la variante k7 de una familia denominada RAEv2, aunque la model card no aporta documentacion adicional al respecto.

El modelo no es un modelo generativo de lenguaje ni un transformer multimodal completo: es un adaptador de bajo rango (LoRA) que adapta un backbone ViT-L/16 de DINOv3, preentrenado con el conjunto LVD-1689M, a una tarea concreta de clasificacion de acciones en video. Su relevancia es, por tanto, la de un artefacto de investigacion reproducible para establecer lineas base en reconocimiento de acciones, no la de un modelo listo para produccion general.

La informacion publica disponible es muy escasa: cero descargas, cero likes, repositorio de 0.0 GB (lo que sugiere que los pesos no estan subidos o son de tamano despreciable en el momento de la consulta) y acceso restringido mediante gating. Cualquier dato no confirmado en la model card se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre backbone ViT-L/16 (DINOv3); clasificacion de video |
| Parametros totales | no disponible (el backbone DINOv3 ViT-L/16 tiene aproximadamente 300 M, pero el adaptador no documenta su recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no hay contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin salida de lenguaje) |
| Licencia | dinov3-license (heredada del modelo base; acceso restringido) |
| Formato de pesos | no disponible (repo de 0.0 GB en la consulta) |

## Arquitectura y entrenamiento

El modelo base es facebook/dinov3-vitl16-pretrain-lvd1689m, un Vision Transformer con parches de 16x16 y escala Large (ViT-L/16) perteneciente a la familia DINOv3, preentrenado de forma auto-supervisada sobre el corpus LVD-1689M. Sobre ese backbone se aplica un adaptador LoRA, es decir, matrices de bajo rango insertadas en las capas del transformer que se entrenan mientras los pesos originales permanecen congelados. La tarea de destino es clasificacion de video sobre Something-Something v2, un benchmark de reconocimiento de acciones con interacciones objeto-persona donde el movimiento temporal es determinante.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset mas alla de la referencia a ssv2, el uso de RLHF/DPO (no aplica en clasificacion) ni innovaciones tecnicas especificas del adaptador. La etiqueta k7 del nombre no viene explicada en la model card. Tampoco se documenta el regimen de entrenamiento (learning rate, rank del LoRA, epochs, aumentos de datos) ni el esquema de agregacion temporal de frames.

## Capacidades

- Clasificacion de video: prediccion de etiquetas de accion sobre clips, orientada al benchmark Something-Something v2.
- Extraccion de caracteristicas visuales: al apoyarse en DINOv3 ViT-L/16, puede emplearse como encoder de frames o clips para tareas downstream.
- Aprendizaje por transferencia: el adaptador LoRA permite reutilizar el backbone con bajo coste de almacenamiento.
- No soporta generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (sin salida de lenguaje).
- Capacidades especiales: no documentadas (sin thinking mode, sin audio, sin vision-language).

## Casos de uso

- Linea base en investigacion de reconocimiento de acciones: sirve para comparar metodos propios contra un adaptador LoRA sobre DINOv3 en ssv2, con la ventaja de que el backbone congelado reduce el coste de entrenamiento.
- Prototipado de clasificacion de gestos en video: se puede afinar o evaluar sobre clips cortos de interacciones manuales, un dominio cercano a ssv2.
- Extraccion de embeddings de video para busqueda por similitud: usar el encoder adaptado para indexar clips y recuperar los mas parecidos en una base vectorial.
- Preetiquetado de datasets de video: generar etiquetas iniciales sobre grandes volumenes de clips para revision humana posterior, dado el bajo coste del adaptador.
- Moderacion de contenido en video basada en acciones: detectar categorias de accion predefinidas en flujos de camara, siempre que se valide el dominio objetivo.
- Investigacion en eficiencia de adaptacion: estudiar como un LoRA de bajo rango modifica las representaciones de un ViT-L/16 preentrenado auto-supervisadamente, comparando con fine-tuning completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un ViT-L/16 en fp16 requiere del orden de 1-2 GB para los pesos del backbone, mas memoria para activaciones segun la resolucion y el numero de frames; el adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: no disponibles en la documentacion. Por tamano del backbone, una GPU consumer de 8-16 GB (RTX 3060/4070/4080) deberia ser suficiente para inferencia en fp16, y una A100/H100 para entrenamiento o lotes grandes.
- Cabe en GPU consumer: previsiblemente si, aunque no esta verificado en la model card.
- Opciones de despliegue: no documentadas. Al tratarse de un modelo de vision, no aplican vLLM, llama.cpp ni Ollama; el despliegue habitual seria via PyTorch o Transformers con el adaptador PEFT cargado sobre el backbone.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-ssv2-lora | no disponible (backbone ViT-L/16) | no aplica | Clasificacion de video (ssv2) | dinov3-license | Gated en HF |
| facebook/dinov3-vitl16-pretrain-lvd1689m | aprox. 300 M | no aplica | Vision general (backbone) | dinov3-license | Publico en HF |
| VideoMAE (variantes ViT) | 87 M - 632 M | no aplica | Clasificacion de video | MIT / CC BY-NC | Publico en HF |
| TimeSformer | 121 M | no aplica | Clasificacion de video | Apache 2.0 | Publico en repos de investigacion |

Los datos de los modelos alternativos son orientativos y no proceden de la informacion proporcionada para este repositorio; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no detalla entrenamiento, hiperparametros ni evaluacion, lo que impide reproducir resultados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y puede no estar disponible para descarga automatica.
- Licencia dinov3-license: conviene revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales a las habituales.
- Especificidad de dominio: entrenado para ssv2, por lo que el rendimiento fuera de ese conjunto de acciones es incierto.
- Sin capacidades de lenguaje: no puede usarse para tareas de texto, razonamiento o agentes.
- Riesgo de sesgo: los datasets de video de acciones humanas suelen infrarrepresentar ciertos contextos culturales y demograficos; no se documenta mitigacion.
- Riesgo de alucinacion: en clasificacion se traduce en predicciones erroneas con alta confianza; no hay calibracion publicada.
- Repositorio de 0.0 GB en la consulta: verificar que los pesos esten realmente disponibles antes de integrarlo en un pipeline.
- Sin garantias de mantenimiento: cero descargas y actualizacion unica sugieren un artefacto de investigacion sin soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-ssv2-lora
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Dataset Something-Something v2: https://developer.qualcomm.com/software/ai-datasets/something-something
- Repositorio DINOv3 (referencia del backbone): https://github.com/facebookresearch/dinov3
