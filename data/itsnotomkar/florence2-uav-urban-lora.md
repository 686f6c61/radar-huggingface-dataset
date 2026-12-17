# itsnotomkar/florence2-uav-urban-lora

## Resumen

`itsnotomkar/florence2-uav-urban-lora` es un repositorio de Hugging Face publicado por el usuario `itsnotomkar` que, por su nombre, corresponde a un ajuste fino mediante LoRA sobre el modelo Florence-2 de Microsoft, orientado a escenas urbanas captadas desde vehículos aéreos no tripulados (UAV). Florence-2 es un modelo de visión-lenguaje multitarea que unifica tareas como detección de objetos, segmentación, captioning o OCR mediante una formulación seq2seq con instrucciones textuales.

El repositorio, sin embargo, no aporta información técnica verificable: la model card es la plantilla automática de Hugging Face sin rellenar, el tamaño del repositorio es de 0.0 GB (lo que sugiere que no se han subido pesos o que solo se han publicado ficheros de configuración), y no consta pipeline, licencia ni idiomas declarados. Las únicas etiquetas disponibles son `transformers`, `safetensors`, `endpoints_compatible` y `region:us`, además de la referencia al artículo de Lacoste et al. (2019) sobre emisiones de carbono, que aparece en la plantilla por defecto.

Por tanto, esta ficha documenta lo que el repositorio declara y marca explícitamente como no disponible todo aquello que no se puede confirmar. Es relevante ahora únicamente como punto de partida para quien quiera reproducir o auditar un ajuste LoRA de Florence-2 en el dominio UAV urbano, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere Florence-2 con adaptadores LoRA; no confirmado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tag `safetensors` sugiere pesos en ese formato, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tag del repositorio); tamano del repo: 0.0 GB |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura, los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO. El nombre del repositorio indica "florence2" y "lora", lo que apunta a un ajuste por adaptadores de bajo rango sobre Florence-2, pero no se documenta el rango de LoRA, las capas adaptadas, la tasa de aprendizaje ni la duración del entrenamiento.

Tampoco se especifica el dataset utilizado para el supuesto ajuste en dominio UAV urbano, ni el procedimiento de preprocesado, ni si se congelaron los pesos base. La model card incluye únicamente los campos de plantilla con la etiqueta "[More Information Needed]".

## Capacidades

- No se documentan capacidades específicas en la model card.
- Por el nombre del repositorio, se infiere que el modelo base Florence-2 soporta tareas de visión-lenguaje como detección de objetos, segmentación, captioning y OCR, pero no hay confirmación de que el ajuste LoRA conserve o modifique estas capacidades.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe.
- No se declara ningún modo especial (thinking, visión, audio) más allá de la naturaleza visión-lenguaje inferida del nombre.

## Casos de uso

- **Detección de objetos en imágenes aéreas urbanas**: si el ajuste LoRA se ha entrenado sobre datos UAV urbanos, podría emplearse para localizar vehículos, peatones o infraestructura en fotogramas de dron. No obstante, al no publicarse pesos ni métricas, no es posible confirmar que el modelo funcione en este escenario.
- **Segmentación de escenas urbanas**: Florence-2 base soporta segmentación guiada por texto; un LoRA en dominio UAV podría adaptar esta tarea a vistas cenitales. Requiere verificación previa con el repositorio real.
- **Captioning automático de vuelos**: generación de descripciones textuales de fotogramas para indexado o informes de inspección. La viabilidad depende de que los pesos estén efectivamente publicados.
- **Inspección de infraestructura**: análisis de tejados, carreteras o fachadas a partir de imágenes de dron. No hay evidencia en el repositorio de que el ajuste cubra estas clases.
- **Prototipado académico**: uso como referencia para reproducir un pipeline de fine-tuning LoRA sobre Florence-2 con datos UAV. Es el caso de uso más realista dado el estado del repositorio.
- **Auditoría de adaptadores LoRA**: el repositorio puede servir para estudiar cómo se estructura un adaptador LoRA en el ecosistema `transformers`, aunque el tamaño de 0.0 GB sugiere que los ficheros de pesos podrían no estar presentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se declaran parámetros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints, pero no se documenta configuración de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes del repositorio para establecer una comparativa rigurosa. Como referencia contextual, Florence-2 (Microsoft) se distribuye bajo licencia MIT y con tamaños de aproximadamente 0.23B y 0.77B de parámetros, pero no se confirma que este repositorio herede esas características.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| itsnotomkar/florence2-uav-urban-lora | no disponible | no disponible | no disponible | repositorio con 0.0 GB y 0 descargas |
| Florence-2-base (Microsoft) | ~0.23B (referencia externa) | no disponible en esta ficha | MIT (referencia externa) | publicado en Hugging Face |
| Florence-2-large (Microsoft) | ~0.77B (referencia externa) | no disponible en esta ficha | MIT (referencia externa) | publicado en Hugging Face |

## Limitaciones y advertencias

- La model card es la plantilla automática sin contenido: no hay información sobre sesgos, riesgos ni limitaciones.
- El tamaño del repositorio es 0.0 GB, lo que sugiere que los pesos del adaptador LoRA podrían no estar publicados; no debe asumirse que el modelo es descargable y funcional.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se declaran idiomas soportados ni longitud de contexto.
- El ajuste, si existe, está orientado a un dominio muy específico (UAV urbano) y podría degradar el rendimiento de Florence-2 en tareas generales fuera de ese dominio.
- Riesgo de alucinación en tareas de captioning y OCR: no evaluado en este repositorio.
- No hay métricas de evaluación publicadas, por lo que no es posible validar la calidad del ajuste.
- Cualquier uso en producción requeriría primero verificar la existencia real de los pesos, la licencia y el rendimiento en el dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itsnotomkar/florence2-uav-urban-lora
- Artículo citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact#compute
