# abdulimperial/SELMA3D-2026-SSL

## Resumen

SELMA3D-2026-SSL es un modelo de segmentación de imágenes médicas en 3D desarrollado por Abdul Qayyum (National Heart and Lung Institute, Imperial College London) como envío a la competición SELMA3D 2026. Se trata de un modelo basado en nnU-Net, el framework de segmentación médica de referencia, que ha sido preentrenado con aprendizaje autosupervisado (SSL) sobre datos no etiquetados antes de su ajuste fino para la tarea de segmentación. El repositorio distribuye tanto el contenedor Docker original del envío como los pesos entrenados y los ficheros de configuración de nnU-Net.

El modelo resuelve el problema de la segmentación volumétrica en imágenes médicas, donde la escasez de anotaciones es un cuello de botella habitual. El uso de SSL permite aprovechar grandes volúmenes de datos sin etiquetar para aprender representaciones útiles, reduciendo la dependencia de anotaciones manuales costosas. El repositorio ocupa 4,0 GB, lo que es coherente con un checkpoint de nnU-Net 3D junto con el contenedor Docker empaquetado.

La información pública disponible es muy limitada: no se especifican la arquitectura exacta, el número de parámetros, la longitud de contexto (no aplicable en el sentido de LLM), los idiomas ni la licencia. Esta ficha refleja únicamente lo que puede verificarse a partir de los metadatos y la model card del repositorio, indicando explícitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (segmentación 3D), preentrenamiento autosupervisado (SSL); detalles de la arquitectura SSL no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión médica, no LLM) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint PyTorch `.pth` sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`checkpoint_best.pth`) + configuración nnU-Net (`plans.json`, `dataset.json`, `dataset_fingerprint.json`); contenedor Docker `.tar.gz` |

## Arquitectura y entrenamiento

El modelo se basa en nnU-Net, un framework de segmentación médica que autoconfigura la arquitectura U-Net (profundidad, número de canales, tamaño de parche, estrategia de muestreo y aumentos de datos) en función del dataset. Según la model card, el modelo ha sido preentrenado con aprendizaje autosupervisado (SSL) antes del ajuste fino, aunque no se detalla la estrategia SSL concreta (por ejemplo, enmascaramiento de parches, contraste, predicción de rotaciones u otras). Tampoco se especifican el número de tokens o volúmenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de refinamiento posteriores.

El repositorio incluye el contenedor Docker original del envío (`selma3d_ssl_pretrained_2026-09-14.tar.gz`) y el archivo de pesos (`model.tar.gz`), que contiene `checkpoint_best.pth`, `plans.json`, `dataset.json` y `dataset_fingerprint.json`. La presencia de `plans.json` y `dataset_fingerprint.json` confirma que se trata de un pipeline nnU-Net estándar con configuración autogenerada. No se han publicado detalles sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.), que en cualquier caso no aplican a este tipo de modelo.

## Capacidades

- Segmentación volumétrica 3D de imágenes médicas mediante nnU-Net.
- Preentrenamiento autosupervisado sobre datos no etiquetados, orientado a mejorar la generalización con pocas anotaciones.
- Ejecución reproducible mediante contenedor Docker (imagen empaquetada con SHA256 verificable).
- Integración con el ecosistema nnU-Net (ficheros `plans.json`, `dataset.json` y `dataset_fingerprint.json`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, de visión general, audio ni modo thinking.

## Casos de uso

- Segmentación de estructuras anatómicas en imágenes médicas 3D: el modelo se aplica sobre volúmenes (TC, RM, etc.) para producir máscaras de segmentación, aprovechando el pipeline nnU-Net y el preentrenamiento SSL para reducir la necesidad de anotaciones.
- Investigación en competiciones de segmentación médica: sirve como baseline reproducible para el reto SELMA3D 2026, con contenedor Docker y pesos verificables por SHA256.
- Preentrenamiento para transferencia a nuevas tareas de segmentación: los pesos SSL pueden servir como inicialización para ajuste fino en datasets con pocas etiquetas.
- Reproducción de resultados: el contenedor Docker permite replicar exactamente el envío original en entornos aislados.
- Evaluación comparativa de métodos SSL en imagen médica: útil para investigadores que comparen estrategias de preentrenamiento autosupervisado sobre nnU-Net.
- Despliegue en pipelines de investigación clínica: integración del checkpoint en flujos nnU-Net existentes para generar segmentaciones en estudios retrospectivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la configuración nnU-Net (tamaño de parche y número de canales) definida en `plans.json`, que no se ha publicado en la información disponible.
- GPU recomendadas: no disponible. Los modelos nnU-Net 3D suelen requerir GPUs con memoria suficiente (típicamente 8-24 GB) según el tamaño de parche, pero no se confirma para este modelo concreto.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: contenedor Docker incluido en el repositorio; ejecución mediante nnU-Net con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SELMA3D-2026-SSL | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas) |
| nnU-Net (vanilla, sin SSL) | no disponible | no aplica | referencia en segmentación médica | código abierto (MIT/Apache según versión) | GitHub oficial |
| Otros envíos SSL a SELMA3D 2026 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Información muy escasa: no se especifican arquitectura exacta, parámetros, dataset de entrenamiento ni estrategia SSL concreta.
- Licencia no declarada: no puede confirmarse el uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Modelo de investigación ligado a una competición: no hay evidencia de validación clínica ni de rendimiento fuera del reto SELMA3D 2026.
- Riesgo de sesgo y falta de generalización: al no documentarse la composición del dataset, se desconoce su comportamiento en poblaciones o equipos de imagen distintos.
- Riesgo de alucinación en el sentido de segmentaciones erróneas: como todo modelo de segmentación, puede producir máscaras incorrectas en casos atípicos; requiere validación por expertos.
- Sin soporte de idiomas ni de texto: no es un modelo de lenguaje ni un asistente conversacional.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni retroalimentación pública.
- Los pesos se distribuyen como checkpoint PyTorch y contenedor Docker; no hay versiones cuantizadas ni formatos ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/abdulimperial/SELMA3D-2026-SSL
- Contacto del autor: a.qayyum@imperial.ac.uk (National Heart and Lung Institute, Imperial College London)
- nnU-Net (framework base): https://github.com/MIC-DKFZ/nnUNet
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales específicos de este modelo.
