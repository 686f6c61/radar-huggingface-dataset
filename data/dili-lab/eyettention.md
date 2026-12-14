# DiLi-Lab/Eyettention

## Resumen

Eyettention es un modelo de investigación, no un modelo de lenguaje generativo, que predice las trayectorias oculares (scanpaths) de lectores humanos mientras procesan texto. Lo desarrollan los autores del paper original en el laboratorio aeye-lab y esta ficha corresponde a un reempaquetado publicado por DiLi-Lab, que reorganiza la implementación original como paquete `Eyettention`, añade inferencia sobre texto crudo, reproducción de prefijos de scanpath, un endpoint handler y una interfaz Gradio. Resuelve un problema de modelado cognitivo computacional: predecir qué palabras o caracteres fijará la mirada un lector, en qué orden y con qué distribución de probabilidad, algo útil para psicolingüística, evaluación de legibilidad y sistemas de lectura asistida.

Tecnicamente es el primer modelo de doble secuencia para esta tarea: procesa simultáneamente la secuencia de palabras y la secuencia cronológica de fijaciones, y las alinea mediante un mecanismo de atención entre secuencias. Se evaluó en el corpus inglés CELER y en el corpus chino Beijing Sentence Corpus (BSC), con evaluación intra y entre conjuntos de datos, estudio de ablación y análisis cualitativo. No es un transformer decoder de propósito general ni soporta generación de texto: sus pesos son checkpoints PyTorch (`.pth`) que emiten índices de fijación y distribuciones de probabilidad por paso, no duraciones de fijación.

El repositorio ocupa 0,9 GB, la licencia es MIT y el checkpoint se apoya en activos BERT que deben descargarse de Hugging Face o estar en caché local. La relevancia actual es acotada y muy específica: sirve como línea base reproducible para quien investigue predicción de movimientos oculares en lectura, y como ejemplo de integración de un modelo cognitivo en un endpoint compatible con despliegue tipo Inference Endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble secuencia con atencion cruzada entre secuencia de palabras y secuencia de fijaciones (basada en BERT para codificar el texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la model card advierte de usar frases cortas dentro de los limites configurados del checkpoint |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pth` en coma flotante) |
| Idiomas soportados | ingles (CELER) y chino (BSC) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), mas ficheros de normalizacion `.pickle` y activos BERT descargados de Hugging Face |

## Arquitectura y entrenamiento

Eyettention es un modelo de doble secuencia: una rama codifica la secuencia de palabras del estímulo textual (con representaciones tipo BERT) y otra codifica la secuencia cronológica de fijaciones ya observadas. La alineación entre ambas se realiza mediante atención entre secuencias, de modo que cada paso de generación del scanpath consulta tanto el texto como el historial de fijaciones previas. La generación es autorregresiva sobre posiciones de fijación: el modelo emite en cada paso una distribución de probabilidad sobre posiciones, donde el índice 0 corresponde al token CLS, las posiciones 1..N a palabras o caracteres chinos y N+1 al token SEP; la interpretación debe detenerse en el primer SEP.

El entrenamiento se realizó sobre datos de seguimiento ocular de lectura: el corpus CELER para inglés y el Beijing Sentence Corpus para chino, con evaluación separada por frases nuevas (`test_mode text`) y por lectores nuevos (`test_mode subject`), además de un ajuste NRS y un identificador de lector. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La innovación destacable es precisamente el mecanismo de atención cruzada entre las dos secuencias y la capacidad de reproducir un prefijo de scanpath observado antes de muestrear el resto, lo que permite condicionar la predicción a fijaciones reales ya registradas.

## Capacidades

- Predicción de scanpaths de lectura: genera secuencias de índices de fijación sobre palabras (inglés) o caracteres (chino) a partir de texto crudo.
- Salida de distribuciones de probabilidad por paso (`density_steps`), no solo la posición elegida, lo que permite analizar incertidumbre del modelo.
- Reproducción de prefijos: acepta `previous_scanpath` para rejugar fijaciones observadas antes de continuar el muestreo.
- Evaluación en dos regímenes: generalización a frases nuevas y a lectores nuevos.
- Soporte de identificador de lector (`main_*_reader_identifier`), orientado a modelar diferencias individuales.
- Inferencia en CPU y GPU (`device="cpu"` o `device="cuda"`).
- Interfaz de endpoint mediante `EndpointHandler` con entrada en diccionario y parámetros `dataset`, `device`, `max_pred_len`, `checkpoint_path` y `previous_scanpath`.
- Interfaz web Gradio en el puerto 7860 para probar el modelo con texto introducido manualmente.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni etiquetas think.

## Casos de uso

- Investigación en psicolingüística: usar el modelo como línea base reproducible para comparar teorías de control ocular en lectura, ejecutando los scripts de evaluación sobre CELER y BSC con modos `text` y `subject`.
- Estudio de legibilidad de textos: predecir qué palabras concentran fijaciones y con qué distribución, para detectar fragmentos que probablemente ralenticen la lectura antes de publicar contenido.
- Modelado de diferencias entre lectores: emplear el identificador de lector y el ajuste NRS para analizar cómo varía el scanpath predicho entre perfiles, útil en experimentos de lectura comparada.
- Validación de estímulos experimentales: generar scanpaths sintéticos para frases candidatas y descartar aquellas con patrones de fijación anómalos antes de reclutar participantes en un estudio de eye-tracking.
- Sistemas de lectura asistida: integrar el endpoint handler en una herramienta que anticipe dónde necesitará ayuda un lector con dificultades y resalte la palabra siguiente probable.
- Docencia y demostraciones: desplegar la interfaz Gradio para mostrar en clase cómo un modelo de atención alineado predice movimientos oculares sobre una frase en inglés o chino.
- Reutilización como componente: el handler basado en diccionario permite envolver la inferencia en un servicio compatible con endpoints sin reescribir el código de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Eyettention supera a los modelos del estado del arte en predicción de scanpaths y menciona evaluación intra y entre conjuntos de datos en distintos idiomas, estudio de ablación y análisis cualitativo, pero no incluye cifras concretas en el material proporcionado. No se inventan números.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,9 GB e incluye checkpoints y datos auxiliares, por lo que la huella en memoria es modesta, pero no se publica una cifra de VRAM.
- GPU recomendadas: no disponibles; los scripts históricos invocan CUDA directamente y aceptan `--gpu`, por lo que requieren un entorno con CUDA para los experimentos.
- Inferencia en CPU: soportada explícitamente (`device="cpu"`), lo que sugiere que el modelo cabe en memoria de sistema de una máquina convencional.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; el código espera CUDA y dependencias con versiones históricas de PyTorch y Transformers.
- Opciones de despliegue: ejecución directa como paquete Python, `EndpointHandler` para servicios basados en diccionario y aplicación Gradio (`python -m Eyettention.app`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyettention (este) | no disponible | no disponible | Doble secuencia con atencion cruzada, predice scanpaths en lectura | MIT | Hugging Face, reempaquetado por DiLi-Lab |
| ScanDL2 | no disponible | no disponible | Prediccion de scanpaths; la model card advierte de usar un entorno separado por incompatibilidad de dependencias | no disponible | no disponible |
| Modelos del estado del arte citados en el paper | no disponible | no disponible | Prediccion de scanpaths en lectura; Eyettention afirma superarlos | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite tool calling ni razonamiento multi-paso.
- La salida contiene índices de fijación y distribuciones de probabilidad por paso, pero no duraciones de fijación; cualquier análisis que requiera tiempos debe obtenerse por otra vía.
- Solo cubre inglés (CELER) y chino (BSC); no hay soporte documentado para castellano ni otros idiomas.
- Los nombres de dataset distinguen mayúsculas y minúsculas (`celer`, `BSC`); un error en este parámetro provoca fallo de carga.
- Con un prefijo de scanpath proporcionado, `max_pred_len` deja de ser un límite estricto de longitud total, lo que puede producir secuencias más largas de lo esperado.
- Requiere activos BERT descargables de Hugging Face o en caché local; en entornos sin red la inferencia falla si no están precargados.
- Las dependencias mantienen versiones históricas de PyTorch y Transformers que pueden necesitar ajustes según la versión de Python y la plataforma; el preprocesado local exige `LAC` y una instalación compatible de PaddlePaddle, y la carga de Excel del BSC requiere `openpyxl`.
- Varios scripts experimentales llaman a CUDA directamente, por lo que el flujo de experimentos no funciona en un entorno solo CPU.
- La licencia MIT permite uso comercial, pero el modelo está pensado para investigación en modelado cognitivo; no se documentan sesgos específicos ni tasas de alucinación, y no se han publicado métricas en la información disponible.
- El repositorio registra 0 descargas y 0 likes, y no tiene pipeline declarado, señal de que se trata de un artefacto de investigación sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DiLi-Lab/Eyettention
- Paper original (arXiv 2304.10784): https://arxiv.org/abs/2304.10784
- Implementación original de los autores: https://github.com/aeye-lab/Eyettention
- Repositorio del corpus CELER: https://github.com/berzak/celer
- Beijing Sentence Corpus (BSC): https://osf.io/vr3k8/
