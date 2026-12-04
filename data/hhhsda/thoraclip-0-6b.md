# hhhsda/ThoraCLIP-0.6B

## Resumen

ThoraCLIP-0.6B es un modelo de vision-lenguaje de 0,6 mil millones de parametros desarrollado por el usuario hhhsda, especializado en video quirurgico toracico. El modelo se presenta como un CLIP adaptado a video-text retrieval y reconocimiento de fases quirurgicas en cirugia toracica, dos tareas clave para la indexacion automatica de grabaciones de quirófano y la construccion de sistemas de asistencia en tiempo real. Se distribuye en formato PyTorch con pesos safetensors y un repositorio de 2,5 GB.

La relevancia de este modelo radica en su especializacion: la mayoria de modelos vision-lenguaje genericos rinden mal en dominios clinicos altamente especificos como el video quirurgico, donde el vocabulario visual (instrumental, tejidos, fases del procedimiento) y textual (terminologia quirurgica) difiere radicalmente del dominio natural. ThoraCLIP aborda ese desajuste con un entrenamiento contrastivo especifico del dominio.

El acceso al modelo esta restringido en Hugging Face (gated), por lo que es necesario aceptar condiciones adicionales antes de descargar los pesos. La licencia es la dinov3-license, heredada del backbone DINOv3, lo que condiciona el uso comercial. No se han publicado datos sobre idiomas soportados, benchmarks ni detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo CLIP sobre backbone DINOv3 (según licencia); detalles no disponibles |
| Parametros totales | 0,6 mil millones (600 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | dinov3-license |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de vision-lenguaje con arquitectura tipo CLIP, es decir, un codificador de imagen/video y un codificador de texto entrenados con un objetivo contrastivo para alinear ambos espacios de representacion. La licencia dinov3-license sugiere que el backbone visual deriva de DINOv3, aunque no se detalla si el codificador de texto es propio o reutilizado de otro modelo.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Las tareas declaradas en los tags del repositorio son video-text retrieval y reconocimiento de fases quirurgicas en cirugia toracica, lo que implica un entrenamiento contrastivo sobre pares video-texto del dominio quirurgico.

## Capacidades

- Recuperacion video-texto (video-text retrieval): alineacion de grabaciones quirurgicas con descripciones textuales para busqueda e indexacion.
- Reconocimiento de fases quirurgicas (surgical-phase recognition): clasificacion de segmentos de video en fases del procedimiento toracico.
- Representaciones multimodales compartidas: embeddings de video e imagen alineados con embeddings de texto.
- Especializacion en dominio clinico toracico: vocabulario visual y textual adaptado a cirugia toracica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision general, audio: solo vision de video quirurgico segun los tags; resto no disponible.

## Casos de uso

- Indexacion y busqueda de archivos quirurgicos: generar embeddings de video y texto para permitir busquedas semanticas ("clip de lobectomia con incidencia vascular") sobre el archivo de grabaciones de un hospital, usando la alineacion contrastiva del modelo.
- Etiquetado automatico de fases quirurgicas: clasificar segmentos de video toracico en fases del procedimiento para generar informes estructurados y facilitar la revision posterior por parte del cirujano.
- Control de calidad y docencia: recuperar clips representativos de cada fase para construir material formativo y comparar variabilidad entre cirujanos.
- Analisis retrospectivo de complicaciones: localizar en el archivo de video los segmentos correspondientes a una fase concreta para revisar eventos adversos y apoyar auditorias clinicas.
- Preanotacion para datasets quirurgicos: usar el modelo como generador de etiquetas debiles en video-text retrieval para reducir el coste de anotacion manual en nuevos conjuntos de cirugia toracica.
- Sistemas de asistencia intraoperatoria (fase de investigacion): integrar el reconocimiento de fases como señal auxiliar en prototipos de asistencia al cirujano, siempre bajo validacion clinica y cumplimiento regulatorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,6 B de parametros, en FP16 los pesos ocupan aproximadamente 1,2 GB; en FP32 unos 2,4 GB. La VRAM total dependera del tamaño de las entradas de video y del batch, no disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 en batches pequeños; A100/H100 para procesamiento por lotes de video a gran escala.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: PyTorch nativo (libreria declarada); soporte de vLLM, llama.cpp, Ollama o TGI no disponible, y en general poco probable para un modelo contrastivo de vision-lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoraCLIP-0.6B | 0,6 B | no disponible | Video quirurgico toracico | dinov3-license | Gated en Hugging Face |
| CLIP (OpenAI) | ~0,15-0,4 B (variantes) | 77 tokens de texto | Imagen-texto generico | MIT | Abierto |
| SigLIP | ~0,4 B (variantes) | no disponible | Imagen-texto generico | Apache 2.0 (variantes) | Abierto |
| Modelos quirurgicos especializados | no disponible | no disponible | Video quirurgico | no disponible | no disponible |

La comparativa con alternativas del mismo nicho (modelos de video quirurgico) no esta disponible en la informacion proporcionada. Frente a CLIP y SigLIP, la diferencia principal es la especializacion de dominio, no el rendimiento bruto, que no se ha publicado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse en un dominio clinico concreto, puede generalizar mal fuera de cirugia toracica.
- Riesgo de alucinacion: no aplica de forma directa a un modelo contrastivo, pero las etiquetas de fase predichas pueden ser erroneas y no deben usarse sin supervision clinica.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el uso previsto parece limitado a texto en el idioma del dataset de entrenamiento (no confirmado).
- Restricciones de licencia: la dinov3-license impone condiciones adicionales; es necesario revisar sus terminos antes de cualquier uso comercial o redistribution. El acceso esta restringido (gated) en Hugging Face.
- Caveat para produccion: modelo de investigacion con 2 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; no apto para uso clinico sin validacion externa y cumplimiento regulatorio (MDR/FDA).
- El repositorio pesa 2,5 GB, coherente con pesos en precision alta; verificar el formato exacto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/hhhsda/ThoraCLIP-0.6B
- Licencia DINOv3: no disponible en la informacion proporcionada
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada
