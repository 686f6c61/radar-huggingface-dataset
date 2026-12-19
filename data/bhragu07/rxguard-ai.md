# bhragu07/RxGuard-AI

## Resumen

RxGuard-AI es un proyecto de investigación publicado por el usuario bhragu07 en Hugging Face que implementa un sistema híbrido de reconocimiento óptico de caracteres (OCR) para transcripción de palabras manuscritas individuales, orientado al ámbito de recetas médicas. El modelo se construye a partir de `microsoft/trocr-large-handwritten` y añade 48 adaptadores LoRA de rango 8 sobre las capas de atención del decodificador, entrenados con una combinación de entropía cruzada supervisada y REINFORCE (0,1 de peso) sobre 3.545 imágenes.

El paquete no es un pipeline estándar de Transformers, sino una carpeta de proyecto completa para ejecución local en Python con un servidor propio (`rxguard/serve.py`). Incluye un mecanismo opcional de verificación con revisión manual y un adaptador que requiere un checkpoint supervisado concreto (`ckpt/trocr_v2`) y un cargador personalizado. El autor lo etiqueta explícitamente como "research-only" y advierte de que no debe usarse para identificar, prescribir o dispensar medicamentos.

Su relevancia es limitada pero ilustrativa: muestra un patrón de ajuste fino ligero (LoRA) sobre un modelo TrOCR grande para una tarea de dominio muy específico, con evaluación centrada en "sustituciones críticas" (nombres de medicamentos incorrectos), lo que resulta interesante como caso de estudio de evaluación orientada a riesgo en OCR clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder ViT + decoder transformer) con adaptadores LoRA en la atención del decodificador |
| Parametros totales | No disponible (el repo ocupa 2,4 GB; el modelo base es `microsoft/trocr-large-handwritten`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/trocr-large-handwritten`, un TrOCR de tipo encoder-decoder: un encoder de visión (ViT) procesa la imagen del texto manuscrito y un decoder transformer autorregresivo genera la transcripción. Sobre ese checkpoint se añaden 48 adaptadores LoRA de rango 8 con alpha 16 aplicados a la atención del decodificador. El entrenamiento del adaptador consistió en una pasada sobre 3.545 imágenes, con pérdida de entropía cruzada supervisada más un término de REINFORCE de peso 0,1 usando cuatro muestras por imagen.

El checkpoint supervisado se seleccionó sobre un conjunto de calibración no visto con el criterio "exactitud menos dos veces la tasa crítica". La evaluación se realizó sobre 450 recortes internos, incluidos 225 de nombres no vistos, y la lista de desarrollo cubría las grafías de los 158 nombres distintos de informes no vistos. El propio autor advierte de que las mejoras del modo híbrido (65,11 % de exactitud bruta frente a 64,89 % del supervisado) no pueden atribuirse únicamente al aprendizaje por refuerzo. No se especifican detalles del dataset de entrenamiento más allá del número de imágenes ni si hubo etapas adicionales de alineación.

## Capacidades

- Transcripción OCR de palabras manuscritas individuales en inglés (single-word transcription).
- Reconocimiento de nombres de medicamentos en recortes de informes médicos (dominio específico del proyecto).
- Modo híbrido con adaptador LoRA opcional que requiere un cargador personalizado y el checkpoint `ckpt/trocr_v2`.
- Verificación opcional mediante revisión manual y un comando de verificación con caché que necesita artefactos privados separados.
- Servidor local propio (`rxguard/serve.py`) accesible en `http://127.0.0.1:7861/`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Investigación en OCR de manuscritos médicos: el modelo sirve como banco de pruebas para medir tasas de sustitución crítica (nombres de medicamentos incorrectos) en transcripción de palabras aisladas, con un conjunto de evaluación de 450 recortes y 158 nombres no vistos.
- Estudio de ajuste fino ligero con LoRA: permite reproducir un experimento de adaptación de bajo rango sobre TrOCR-large con una mezcla de supervisión y REINFORCE, útil para comparar metodologías de fine-tuning en tareas de OCR de dominio estrecho.
- Evaluación de sistemas de revisión humana en lazo: el modo selectivo (264/450 lecturas con 251 correctas y 3 sustituciones críticas) ejemplifica cómo diseñar un clasificador de abstención que derive casos dudosos a revisión manual.
- Prototipado de pipelines de extracción documental en entorno local: el servidor Python incluido permite integrar la transcripción en un flujo interno de pruebas sin depender de APIs externas.
- Análisis de riesgo en despliegues clínicos: los datos de "sustituciones críticas" del informe permiten ilustrar por qué un OCR de medicamentos no debe usarse sin verificación humana.
- Docencia y formación en evaluación de modelos: el proyecto documenta métricas orientadas a riesgo (exactitud bruta frente a exactitud selectiva) que son útiles como ejemplo de evaluación más allá de la precisión agregada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exactitud bruta del modo híbrido | 65,11 % |
| Exactitud bruta del checkpoint supervisado | 64,89 % |
| Conjunto de evaluación | 450 recortes internos (225 de nombres no vistos) |
| Ensamble de cobertura completa | 396/450 correctas, 42 sustituciones críticas |
| Ensamble selectivo | 264/450 lecturas, 251 correctas, 3 sustituciones críticas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son métricas internas del proyecto y el autor indica explícitamente que no implican fiabilidad clínica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,4 GB en disco y el modelo base es TrOCR-large, por lo que la inferencia en precisión completa requiere una GPU con varios GB de VRAM (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; el autor indica que se necesita un entorno CUDA compatible con PyTorch y `transformers 5.3.0`.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; por el tamaño del checkpoint es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: servidor local propio (`python rxguard/serve.py --port 7861`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el autor aclara que no es un pipeline estándar de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RxGuard-AI (bhragu07) | No disponible (base TrOCR-large) | No disponible | 65,11 % exactitud bruta en 450 recortes internos | No disponible | Hugging Face, repo de 2,4 GB |
| microsoft/trocr-large-handwritten | No disponible en la información | No disponible | No disponible | No disponible en la información | Hugging Face (modelo base) |
| TrOCR (variantes de Microsoft) | No disponible en la información | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la única referencia clara es el modelo base `microsoft/trocr-large-handwritten`, del que RxGuard-AI deriva mediante adaptadores LoRA.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor prohíbe explícitamente su uso para identificar, prescribir o dispensar medicamentos.
- El propio autor advierte de que ni los resultados ni la lista de evaluación implican fiabilidad clínica.
- Tasa de sustituciones críticas elevada en el ensamble de cobertura completa (42 sobre 450), lo que supone un riesgo relevante en cualquier aplicación real.
- Solo soporta inglés y transcripción de palabras individuales, no líneas ni documentos completos.
- No es un pipeline estándar de Transformers: requiere descargar el repositorio completo, un cargador personalizado y el checkpoint `ckpt/trocr_v2` para el adaptador opcional.
- El comando de verificación con caché necesita artefactos privados separados que no se incluyen.
- No se incluyen imágenes de pacientes; el autor recomienda revisar los términos de licencia del modelo base y de los datos antes de reutilizarlos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Sin descargas ni "likes" en el momento de la consulta, lo que indica ausencia de validación externa.
- Las mejoras del modo híbrido son marginales (65,11 % frente a 64,89 %) y no pueden atribuirse únicamente al aprendizaje por refuerzo, según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/bhragu07/RxGuard-AI
- Modelo base: https://huggingface.co/microsoft/trocr-large-handwritten
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
