# muntakim1/cardio-nano

## Resumen

Cardio-Nano (`muntakim1/cardio-nano`) es un modelo de vision-lenguaje compacto de 729,78 millones de parametros, adaptado mediante fine-tuning de `Qwen/Qwen3.5-0.8B`, especializado en analisis cardiaco espacial explicable sobre ecocardiografia 2D (dataset CAMUS) y resonancia magnetica cardiaca cine (dataset ACDC). Lo desarrolla el usuario muntakim1 y se publica bajo licencia Apache 2.0 con un aviso explicito de uso exclusivamente investigador.

El modelo resuelve un problema concreto: generar informes clinicos preliminares auditables a partir de un par de imagenes (fin de diastole y fin de sistole) calibradas con espaciado fisico en mm/px. Produce cajas delimitadoras anatomicas, medidas en milimetros (LVIDd, FAC, LVEF, grosores de pared en cuatro sectores), banderas de guia ASE/EACVI y una impresion de patologia de cinco clases. Su relevancia radica en que combina precision metrologica con un tamano de 730M parametros (383 MB en INT4), lo que permite despliegue en hardware de borde.

La arquitectura es un VLM multimodal basado en transformer con innovaciones propietarias agrupadas bajo el nombre GeoDelta-LoRA: acoplamiento de retencion Gated DeltaNet, anclaje de atencion softmax en capas intermedias y supervision metrica ordinal unimodal. Ademas, aplica una poda de vocabulario multilingue sin perdida que reduce el vocabulario de 248.320 a 128.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model multimodal basado en Qwen3.5-0.8B (transformer con Gated DeltaNet y atencion softmax) |
| Parametros totales | 729.778.240 (~730M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (1,4 GB), INT4 (~383 MB) |
| Idiomas soportados | no disponible (vocabulario podado de 248.320 a 128.000 tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Cardio-Nano parte de `Qwen/Qwen3.5-0.8B` y aplica un fine-tuning multimodal sobre datos de imagen y texto medico. La arquitectura hereda el bloque transformer del modelo base, con modulos de atencion Gated DeltaNet y capas de atencion softmax. Sobre esa base, el autor introduce tres contribuciones tecnicas bajo la denominacion GeoDelta-LoRA: (1) acoplamiento de la retencion pasante de Gated DeltaNet, que segun la model card incrementa la retencion de estado ED-ES en 1.150 veces frente a penalizaciones de decaimiento ingenuo; (2) anclaje de atencion softmax en las capas 7 y 11, con una alineacion caja-atencion reportada del 99,69%; y (3) supervision metrica ordinal unimodal.

El entrenamiento utiliza dos datasets publicos: `miyuki17/CAMUS_public` (ecocardiografia 2D) y `MedOtter/ACDC` (resonancia magnetica cardiaca cine). No se detallan en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Una innovacion destacable es la poda de vocabulario multilingue sin perdida, que elimina 123,2 millones de tokens no usados (-14,4% de parametros) con cierre exacto del arbol de fusiones BPE y una aceleracion de inferencia de 1,46 veces, sin perdida estadisticamente significativa de precision.

## Capacidades

- Generacion de informes clinicos estructurados a partir de pares de imagenes ED y ES calibradas en mm/px.
- Localizacion espacial de cajas delimitadoras anatomicas con coordenadas normalizadas 00..99.
- Control de calidad acustica con niveles Good, Medium y Poor, incluyendo abstencion automatica en casos de baja confianza.
- Medicion en milimetros de LVIDd, ratio RV/LV (en MRI), FAC%, LVEF% (en eco) y grosores de pared en cuatro sectores (Sep, Lat, Ant, Inf, Max).
- Generacion de banderas clinicas segun guias ASE/EACVI.
- Clasificacion de patologia ACDC en cinco clases: NOR, MINF, DCM, HCM y ARV.
- Recomendacion de seguimiento clinico.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`) con soporte de multiples imagenes en una misma entrada.
- Soporte de plantillas de chat mediante `apply_chat_template` con opcion `enable_thinking=False`.
- Razonamiento espacial explicable con alineacion caja-atencion verificable.

## Casos de uso

- Prototipado de informes cardiologicos preliminares: el modelo genera borradores estructurados y auditables a partir de pares ED/ES, con cajas delimitadoras y medidas en mm, utiles como punto de partida para revision por cardiologo cualificado.
- Benchmarking de metrologia espacial: permite comparar la precision de modelos ligeros frente a VLMs en la nube en tareas de localizacion y medicion, usando las metricas MRA, tolerancia clinica, MAE de diametro y mIoU.
- Despliegue en hardware de borde: con 383 MB en INT4, puede ejecutarse en dispositivos con recursos limitados para investigacion en entornos sin conectividad o con requisitos de privacidad de datos.
- Investigacion en cuantizacion y poda de vocabulario: el modelo sirve como caso de estudio reproducible de poda sin perdida y de adaptacion LoRA multimodal sobre modelos base pequenos.
- Educacion y formacion medica: puede emplearse para generar ejemplos anotados de ecocardiografia y RM cardiaca con medidas y banderas clinicas, siempre en contexto docente y no diagnostico.
- Evaluacion de calidad de imagen acustica: el modulo de control de calidad con abstencion automatica puede integrarse en pipelines de cribado para descartar imagenes de baja calidad antes de analisis posteriores.
- Comparacion de rendimiento entre modalidades: permite contrastar el comportamiento del modelo en camus (eco 2D) frente a ACDC (RM cine) con las mismas metricas, facilitando estudios comparativos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de test retenidos a nivel de paciente (CAMUS 451-500 y ACDC 101-150, n=100 pacientes no vistos):

| Metrica | Global (n=100) | CAMUS 2D Echo (n=50) | ACDC Cardiac MRI (n=50) |
|---|---:|---:|---:|
| Tasa de completado del informe | 100,0% | 100,0% | 100,0% |
| Grounding de cajas ED+ES (mIoU / IoU@50) | 0,900 / 100,0% | 0,911 / 100,0% | 0,890 / 100,0% |
| MAE grosor de pared 4 regiones | 1,04 mm | 1,04 mm | 1,05 mm |
| MAE grosor maximo | 1,08 mm | 0,98 mm | 1,18 mm |
| MAE LVIDd | 3,22 mm | 3,53 mm | 2,91 mm |
| MAE FAC | 4,96% | 4,99% | 4,93% |
| MAE LVEF | 5,92% | 5,92% | no disponible |
| F1 banderas ASE/EACVI | 77,6% | 69,5% | 85,6% |
| Precision / Macro-F1 patologia ACDC 5 clases | 64,0% / 58,8% | no disponible | HCM 100%, NOR 80%, DCM 80%, MINF 50%, ARV 10% |
| Precision / Balanced Acc calidad CAMUS | 78,0% / 83,7% | Poor 100% (2/2), Med 71%, Good 81% | no disponible |
| Alineacion caja-atencion (BAA) | 99,69% | no disponible | no disponible |

Comparativa espacial frente a VLMs en la nube (n=60, test oficial emparejado):

| Modelo | Huella | Spatial MRA | Tolerancia clinica | MAE diametro LV | mIoU BBox | Precision categoria |
|---|---:|---:|---:|---:|---:|---:|
| GeoDelta-LoRA v3 (base) | 853M (447 MB INT4) | 84,0% | 90,0% | 0,75 mm | 0,862 | 80,0% |
| Stage A Vocab-Pruned (Cardio-Nano) | 730M (383 MB INT4) | 82,7% | 90,0% | 0,70 mm | 0,864 | 80,0% |
| Stage B Cardio-Minimal | 621M (326 MB INT4) | 80,0% | 86,7% | 1,72 mm | 0,859 | 76,7% |
| Google Antigravity Neon | Nube | 69,7% | 66,7% | 5,34 mm | 0,708 | 90,0% |
| OpenAI GPT-6.3 Astra | Nube | 58,7% | 46,7% | 8,59 mm | 0,621 | 80,0% |
| Anthropic Claude Code Opus (n=42 validos) | Nube | 46,7% | 46,7% | 17,68 mm (MRI) | 0,552 | 63,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,4 GB en BF16 y ~383 MB en INT4 solo para pesos; hay que anadir el overhead de activaciones y del procesador de imagenes.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM en BF16; en INT4, modelos consumer de gama de entrada pueden ser suficientes.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores en BF16; en INT4 puede ejecutarse en GPUs con 4 GB o menos.
- Opciones de despliegue: transformers >= 5.0.0 con `AutoModelForImageTextToText` y `AutoProcessor`; `device_map="auto"` para reparto automatico; `endpoints_compatible` en el Hub. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. La model card menciona una aceleracion de 1,46x por la poda de vocabulario, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| Cardio-Nano | 730M | no disponible | Apache 2.0 | VLM cardiaco espacial con informes estructurados | Hugging Face |
| GeoDelta-LoRA v3 (base) | 853M | no disponible | no disponible | Version previa del mismo linaje | Referenciado en model card |
| Stage B Cardio-Minimal | 621M | no disponible | no disponible | Variante reducida del mismo linaje | Referenciado en model card |
| Google Antigravity Neon | no disponible | no disponible | no disponible | VLM en la nube generalista | Servicio en la nube |
| OpenAI GPT-6.3 Astra | no disponible | no disponible | no disponible | VLM en la nube generalista | Servicio en la nube |
| Anthropic Claude Code Opus | no disponible | no disponible | no disponible | VLM en la nube generalista | Servicio en la nube |

## Limitaciones y advertencias

- Aviso medico explicito: el modelo es solo para investigacion, benchmarking y prototipado educativo. No esta aprobado por FDA ni CE y no debe usarse para diagnostico clinico ni atencion al paciente sin verificacion por cardiologo cualificado.
- Riesgo de alucinacion en medidas y banderas clinicas: aunque las metricas reportadas son altas, el modelo puede generar valores plausibles pero incorrectos, especialmente en imagenes de baja calidad.
- Precision limitada en patologia ACDC: la clase ARV obtiene solo un 10% de acierto y MINF un 50%, lo que indica un desequilibrio importante en la clasificacion de patologias.
- Distribucion de datos restringida: entrenado solo con CAMUS y ACDC; el rendimiento fuera de esas modalidades, fabricantes de equipos o poblaciones puede degradarse.
- Idiomas: no se especifican los idiomas soportados tras la poda de vocabulario; el prompt de ejemplo esta en ingles.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el aviso medico del autor restringe el uso clinico.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones multi-turno largas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- Dependencia de calibracion fisica: los resultados dependen de un espaciado mm/px correcto; errores de calibracion se propagan a las medidas.

## Enlaces

- Hugging Face: https://huggingface.co/muntakim1/cardio-nano
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset CAMUS: https://huggingface.co/datasets/miyuki17/CAMUS_public
- Dataset ACDC: https://huggingface.co/datasets/MedOtter/ACDC
