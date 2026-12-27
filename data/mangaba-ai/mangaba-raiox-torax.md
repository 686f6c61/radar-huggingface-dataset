# mangaba-ai/Mangaba-RaioX-Torax

## Resumen

Mangaba-RaioX-Torax es un clasificador binario de radiografías de tórax pediátricas que distingue entre imagen normal y neumonía. Lo desarrolla Mangaba AI, empresa brasileña centrada en despliegues on-premises, y parte del modelo base Microsoft BiomedCLIP (ViT-B/16 con codificador de texto PubMedBERT de 256 tokens), sobre el que se han ajustado los cuatro últimos bloques del codificador visual y una cabeza de dos clases inicializada desde los vectores de texto.

El modelo resuelve una tarea concreta de cribado asistido en imagen médica, no la generación de texto ni el razonamiento general: procesa una radiografía, extrae un embedding visual normalizado y aplica una capa lineal que devuelve la probabilidad de neumonía. Su relevancia radica en que mejora de forma medible al BiomedCLIP sin ajuste sobre el conjunto de test oficial (acierto del 89,9 % frente al 84,1 %, y AUC de 0,982 frente a 0,922) manteniendo una sensibilidad del 99,0 %, lo que lo hace útil como herramienta de triaje de investigación con revisión médica obligatoria.

El modelo ocupa unos 0,3 GB en el repositorio y suma 86.192.898 parámetros según los metadatos del Hub. Está publicado con licencia MIT, admite entrada en portugués e inglés para las etiquetas y textos, y se distribuye en formato safetensors para su uso con `open_clip_torch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión ViT-B/16 (codificador visual de BiomedCLIP) con cabeza lineal de 2 clases |
| Parametros totales | 86.192.898 (codificador visual + cabeza, según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de secuencia de texto; el texto base PubMedBERT usa 256 tokens) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en safetensors de precisión completa) |
| Idiomas soportados | portugués y inglés (etiquetas y textos asociados; la entrada es imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224`, un modelo visión-lenguaje biomédico con codificador visual ViT-B/16 y codificador de texto PubMedBERT de 256 tokens. El ajuste afecta a los cuatro últimos bloques del ViT, la normalización final y la proyección, con una tasa de aprendizaje de 1e-5, y a una cabeza de dos clases con tasa 1e-3 inicializada a partir de los vectores de texto del modelo base. La inferencia normaliza el embedding visual y aplica proyección lineal con softmax para obtener la probabilidad de la clase neumonía.

El entrenamiento usó el conjunto de Kermany et al. (CC BY 4.0), con 5.216 radiografías de entrenamiento y un 10 % reservado para validación. Se ejecutaron cinco épocas con lote de 32, pérdida ponderada por clase y aumentos ligeros de recorte y rotación, en unos 30 minutos sobre un Mac M5. Las pruebas se hicieron sobre el conjunto de test oficial de 624 radiografías (390 con neumonía), sin solapamiento con el entrenamiento.

## Capacidades

- Clasificación binaria de imagen: devuelve probabilidad de neumonía frente a normal en radiografías de tórax pediátricas.
- Extracción de embedding visual normalizado (clase `visual` del codificador ViT-B/16) reutilizable para otras cabezas o comparativas por similitud.
- Uso con umbral configurable (`config.json` incluye el campo `limiar`, con 0,5 como valor por defecto) para ajustar sensibilidad y especificidad al servicio.
- Producción de probabilidad calibrada mediante softmax sobre la cabeza de dos clases, apta para umbralización simple.
- Soporte de entrada RGB redimensionada mediante el preprocesado estándar de `open_clip`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades multilingües de generación; es un modelo discriminativo de imagen.
- No incluye generación de texto ni informe radiológico.

## Casos de uso

- Investigación en cribado pediátrico: como pre-filtro sobre lotes de radiografías para señalar candidatas con neumonía (sensibilidad 99,0 % con umbral 0,5), priorizando la revisión humana en casos positivos.
- Validación de pipelines de imagen médica: el modelo sirve como referencia reproducible sobre el test público de Kermany para comparar nuevas arquitecturas o preprocesados antes de pasar a datos propios.
- Herramienta de evaluación docente: en entornos de formación radiológica, el sistema puntúa radiografías pediátricas y confronta la predicción del modelo con la lectura del estudiante.
- Extracción de embeddings para búsqueda por similitud: la salida normalizada del codificador visual permite construir índices vectoriales de radiografías y recuperar casos parecidos por distancia coseno.
- Integración en visores o PACS de laboratorio con un script Python mínimo (según el ejemplo de la model card): inferencia sobre una radiografía dada y devolución de probabilidad y etiqueta.
- Desarrollo de cabezas específicas: los pesos del ViT-B/16 ajustados sirven como inicialización para clasificadores derivados (por ejemplo, otras patologías con un conjunto etiquetado propio).
- Evaluación de calibración de umbral: ajustar el `limiar` de 0,5 con radiografías del propio hospital para equilibrar especificidad (74,8 % por defecto) y sensibilidad.
- Telemedicina rural en Brasil: despliegue on-premise por el tamaño reducido del repositorio (0,3 GB) y la ausencia de dependencias de un servicio de text2text, útil en entornos con conectividad limitada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el test oficial de Kermany (624 radiografías, 390 con neumonía), con intervalos de 95 % por remuestreo:

| Modelo | Acierto | AUC | Sensibilidad | Especificidad |
|---|---|---|---|---|
| BiomedCLIP sin entrenamiento (texto) | 84,1 % | 0,922 | 81,5 % | 88,5 % |
| Mangaba-RaioX-Torax (limiar 0,5) | 89,9 % (87,5-92,3) | 0,982 (0,974-0,989) | 99,0 % | 74,8 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros de razonamiento o código) en la información disponible, y no tendrían sentido en un modelo discriminativo de imagen.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; por el tamaño del repositorio (0,3 GB en safetensors) y la arquitectura ViT-B/16, cabe en tarjetas con pocos GB, pero no se publica cifra concreta.
- GPU recomendadas: cualquier GPU capaz de ejecutar ViT-B/16 en `float32`/`fp16`; el autor entrenó en un Mac M5 con 30 minutos de cómputo, por lo que el ajuste y la inferencia son viables en hardware de consumo.
- Compatibilidad con GPU de consumo: sí, por tamaño del modelo y operación de un solo pase sobre una imagen de 224×224; no se detallan latencias ni throughput.
- Opciones de despliegue: `open_clip_torch` + PyTorch (flujo documentado en la model card); no se publican recetas para vLLM, llama.cpp, Ollama ni TGI (tampoco aplican a un clasificador de imagen).
- Latencias y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto / entrada | Rendimiento en test Kermany | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-RaioX-Torax | 86.192.898 | Imagen 224×224 (ViT-B/16) | Acierto 89,9 %, AUC 0,982, sens. 99,0 %, esp. 74,8 % | MIT | Hugging Face (mangaba-ai) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible en la información | Imagen 224×224 + texto 256 tokens | Acierto 84,1 %, AUC 0,922, sens. 81,5 %, esp. 88,5 % (zero-shot) | MIT (según model card del ajuste) | Hugging Face (microsoft) |
| Otros clasificadores de neumonía en radiografía de tórax | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada otros modelos comparables con datos de rendimiento verificables; el único contrapunto directo documentado es el propio BiomedCLIP sin ajuste.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que sirve para investigación y cribado asistido, siempre con revisión de un médico.
- Cobertura demográfica limitada: las radiografías son pediátricas y proceden de un único hospital de Guangzhou (China). En adultos u otro equipamiento el rendimiento debe medirse de nuevo.
- Solo dos clases: no distingue neumonía bacteriana de viral ni detecta otras patologías torácicas.
- Sesgo hacia la clase positiva con el umbral 0,5: sensibilidad 99,0 % pero especificidad 74,8 %, es decir, uno de cada cuatro casos normales se marcaría como positivo. Es necesario recalibrar el umbral con datos del propio servicio.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero sí a la confianza epistemológica: las probabilidades del softmax pueden no estar calibradas fuera del dominio de entrenamiento y no constituyen un diagnóstico.
- Depende de un único conjunto de test (Kermany) y no se ha validado en cohortes externas ni en ensayo clínico.
- Licencia: MIT declarada en la model card, pero la propiedad intelectual del ajuste se adjudica a Mangaba AI y a su fundador, con la titularidad pendiente de cesión a la empresa; cualquier uso comercial debe verificar los términos del modelo base (BiomedCLIP) y del dataset Kermany (CC BY 4.0).
- La model card está redactada en portugués y las etiquetas se documentan en `pt` y `en`; no se garantiza consistencia de etiquetas multilingües.
- No existen datos públicos sobre robustez a perturbaciones, artefactos de adquisición o cambios de escáner.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-RaioX-Torax
- Modelo base BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Informe técnico: https://www.mangaba.ia.br/artigos/raio-x-torax-biomedclip-ajustado
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Colección Modelos de tarea: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Web de empresa: https://mangaba.ia.br
- Dataset usado: hf-vision/chest-xray-pneumonia (según la model card, referencia a Kermany et al., CC BY 4.0)
