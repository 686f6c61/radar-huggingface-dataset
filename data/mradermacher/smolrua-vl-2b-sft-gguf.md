# mradermacher/SmolRUA-VL-2B-SFT-GGUF

## Resumen

SmolRUA-VL-2B-SFT-GGUF es la version cuantizada en formato GGUF del modelo AI2Robotics-XLab/SmolRUA-VL-2B-SFT, una variante de vision-lenguaje de 2B parametros afinada (SFT) por AI2Robotics-XLab y publicada en cuantizaciones estaticas por mradermacher. El modelo esta orientado a robotica, con etiqueta de pipeline `robotics` y referencia al conjunto de datos LIBERO, lo que sugiere su uso en tareas de manipulacion y control guiado por lenguaje e imagen.

La relevancia practica de esta ficha radica en que el repositorio GGUF permite ejecutar un modelo multimodal de ~1,73 mil millones de parametros en hardware convencional mediante llama.cpp y derivados, con un rango de cuantizaciones desde Q2_K (0,9 GB) hasta f16 (3,6 GB), ademas de los ficheros mmproj necesarios para la parte de vision. La licencia es `lfm1.0` (LFM Open License v1.0), por lo que conviene revisar sus condiciones antes de un uso comercial.

Los metadatos disponibles no incluyen informacion sobre arquitectura interna, longitud de contexto ni datos de entrenamiento, por lo que las secciones correspondientes se completan con "no disponible" cuando procede.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de tipo vision-lenguaje, base SmolRUA-VL-2B; detalles internos no publicados en la informacion disponible) |
| Parametros totales | 1.728.801.600 (~1,73B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (mas mmproj en Q8_0 y f16) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas por mradermacher) |

Tamano del repositorio en Hugging Face: 16,5 GB (incluye todas las cuantizaciones). Libreria declarada: transformers (etiqueta), con pesos en GGUF.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base AI2Robotics-XLab/SmolRUA-VL-2B-SFT en la informacion proporcionada. El nombre y la etiqueta de pipeline indican un modelo multimodal de vision-lenguaje de aproximadamente 2B parametros, con un modulo mmproj para la torre de vision en el paquete GGUF (ficheros mmproj-f16 y mmproj-Q8_0), lo que confirma la presencia de un codificador visual acoplado a un modelo de lenguaje.

El sufijo "SFT" indica afinamiento supervisado (supervised fine-tuning) sobre el modelo base, y las etiquetas `robotics` y `libero` apuntan a entrenamiento o evaluacion orientados a tareas de robotica y al benchmark/dataset LIBERO. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni el uso de RLHF o DPO. Tampoco se indica si el modelo emplea tecnicas de decodificacion especulativa o atencion lineal. Las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1) y, segun la model card, no habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Comprension de imagenes y lenguaje (modelo multimodal vision-lenguaje via fichero mmproj).
- Generacion de texto conversacional (etiqueta `conversational`), orientada a instrucciones y control guiado por lenguaje.
- Aplicaciones roboticas: el pipeline declarado es `robotics` y las etiquetas incluyen `libero`, lo que sugiere soporte para tareas de manipulacion guiadas por instrucciones.
- Capacidad multimodal para interpretar observaciones visuales (por ejemplo, imagenes de camara en un entorno de robot).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (`en`).
- Modo de razonamiento (thinking mode): no disponible.
- Audio: no disponible.

## Casos de uso

- Control de robots manipuladores guiado por lenguaje: el modelo recibe instrucciones textuales e imagenes de camara y genera acciones o planes de movimiento; es adecuado por su afinado SFT en dominios de robotica (etiquetas `robotics` y `libero`) y por su tamano reducido (~1,73B), que permite inferencia en el borde.
- Evaluacion y prototipado en simulacion con LIBERO: al estar vinculado a LIBERO, puede utilizarse en entornos simulados para reproducir o ampliar experimentos de tareas de manipulacion sin necesidad de gran infraestructura.
- Asistentes visuales en dispositivos de borde: con cuantizaciones Q4_K_S/Q4_K_M (~1,2 GB) y mmproj-Q8_0 (0,3 GB), el modelo cabe en GPU de consumo o incluso en CPU, lo que permite desplegar un asistente vision-lenguaje en un robot o estacion local sin conexion a la nube.
- Pipeline de vision para tareas de percepcion y descripcion: el modelo puede describir imagenes o escenas y responder preguntas sobre ellas en ingles, util en monitorizacion o etiquetado asistido de datos roboticos.
- Generacion de instrucciones o subtareas para planificadores de alto nivel: al ser un modelo conversacional e instruido, puede convertir una orden general en subtareas textuales que otro modulo ejecute.
- Investigacion academica en modelos pequenos multimodales: con licencia lfm1.0 y pesos GGUF accesibles, es util para experimentos de comparacion de cuantizaciones o de eficiencia de inferencia en robotica.
- Integracion en prototipos con llama.cpp/Ollama: el formato GGUF permite cargar rapidamente el modelo en herramientas estandar para demostraciones de vision-lenguaje en robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones especificas de LIBERO en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q2_K: ~0,9 GB de pesos (mas overhead); alrededor de 1,2-1,5 GB en total con contexto.
  - Q4_K_S / Q4_K_M: ~1,2 GB de pesos; ~1,6-2,0 GB en total con mmproj-Q8_0 (0,3 GB).
  - Q8_0: ~1,9 GB de pesos; ~2,5-3,0 GB en total con mmproj.
  - f16: ~3,6 GB de pesos; ~4,5-5,0 GB en total con mmproj-f16 (0,5 GB).
- GPU recomendadas: el tamano reducido permite usar cualquier GPU de consumo; RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070/4090 sobran para todas las cuantizaciones. Para despliegue en servidor no se necesita A100/H100, aunque pueden usarse.
- Cabe en GPU de consumo: si; con Q4_K_M (~1,2 GB) funciona incluso en GPUs de 4-6 GB, y en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y segun la etiqueta `endpoints_compatible` puede estar soportado por endpoints compatibles; los pesos originales (safetensors) se usarian con transformers/vLLM, no los GGUF. No se dispone de instrucciones especificas para TGI con GGUF.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolRUA-VL-2B-SFT-GGUF (este) | ~1,73B | No disponible | Si (mmproj) | lfm1.0 | GGUF en HF (mradermacher) |
| AI2Robotics-XLab/SmolRUA-VL-2B-SFT (base sin cuantizar) | ~2B | No disponible | Si | lfm1.0 | Pesos originales en HF |
| Otros modelos pequenos vision-lenguaje orientados a robotica | No disponible | No disponible | Si | No disponible | No disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no hay informacion sobre evaluaciones de sesgo).
- Riesgo de alucinacion: no cuantificado; los modelos pequenos (~1,73B) con SFT suelen presentar mayor propension a errores en tareas abiertas, especialmente sin evaluacion publicada.
- Limitaciones de contexto: la longitud de contexto no esta publicada; no asumir ventanas largas.
- Idioma: solo ingles (`en`); no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Licencia: `lfm1.0` (LFM Open License v1.0), etiquetada como `other`; deben revisarse las condiciones de uso comercial y redistribucion en el fichero LICENSE antes de integrarlo en produccion.
- Orientacion a dominio: el modelo esta afinado para robotica/LIBERO; su rendimiento en tareas generales de vision-lenguaje fuera de ese dominio no esta documentado.
- Cuantizaciones: las cuantizaciones de baja precision (Q2_K, Q3_K_*) pueden degradar la calidad de forma notable, especialmente en un modelo multimodal; se recomienda Q4_K_M o superior para uso serio. La model card indica que no habia cuantizaciones ponderadas/imatrix disponibles.
- Dependencia de mmproj: para usar la parte multimodal hay que cargar tambien el fichero mmproj correspondiente; no basta el archivo de pesos principal.
- Metadatos escasos: no hay info de arquitectura interna, contexto ni entrenamiento, lo que dificulta evaluar riesgos en produccion.
- Descargas: 0 descargas y 1 like en el momento de la consulta; proyecto con baja adopcion, sin evidencia de uso en produccion.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/SmolRUA-VL-2B-SFT-GGUF
- Modelo base: https://huggingface.co/AI2Robotics-XLab/SmolRUA-VL-2B-SFT
- Pagina de overview del modelo (mradermacher): https://hf.tst.eu/model#SmolRUA-VL-2B-SFT-GGUF
- Guia de uso de GGUF (TheBloke, referencia citada): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion (FAQ de mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Patrocinador del trabajo de cuantizacion: https://www.nethype.de/
