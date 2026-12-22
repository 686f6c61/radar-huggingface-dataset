# AFSmile/PolluxCNN

## Resumen

PolluxCNN es una red neuronal convolucional (CNN) publicada por el usuario AFSmile en Hugging Face, diseñada para una tarea de clasificación binaria de imágenes: distinguir entre gatos y perros. El modelo se distribuye como un archivo de pesos de PyTorch (`pollux_cnn.pth`) de aproximadamente 1 MB, lo que lo convierte en un modelo extremadamente ligero y adecuado para entornos con recursos muy limitados.

Se trata de un proyecto de pequeño alcance, con 0 descargas y 2 likes en el momento de la consulta, y sin model card detallada más allá de la descripción básica de la tarea. No se proporcionan datos sobre arquitectura interna, conjunto de entrenamiento, métricas ni hiperparámetros. Su relevancia es principalmente educativa o experimental: sirve como ejemplo mínimo de pipeline de clasificación de imágenes con PyTorch y licencia Apache 2.0.

La entrada esperada es una imagen RGB de tamaño TAMAÑO×TAMAÑO (el valor concreto de TAMAÑO no está especificado en la model card) y la salida es una de dos clases: gato o perro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional); capas concretas no disponibles |
| Parametros totales | no disponible (pesos de ~1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas en castellano: gato, perro) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de una red neuronal convolucional (CNN) implementada en PyTorch. No se especifican el número de capas, los canales, el tipo de bloques convolucionales, la función de activación, ni si emplea normalización por lotes o conexiones residuales. Tampoco se detalla el tamaño de entrada exacto (la card usa el marcador "TAMAÑO×TAMAÑO").

No hay información sobre el conjunto de datos de entrenamiento (número de imágenes, procedencia, balance de clases), el número de épocas, la función de pérdida, el optimizador ni si se aplicaron técnicas de aumento de datos. Tampoco se menciona validación, métricas de evaluación ni procesos de ajuste fino o RLHF (no aplicables a este tipo de modelo). El único dato técnico concreto es que los pesos ocupan aproximadamente 1 MB, lo que sugiere una red de tamaño reducido.

## Capacidades

- Clasificación binaria de imágenes: distingue entre gato y perro.
- Entrada de imagen RGB de tamaño TAMAÑO×TAMAÑO (valor no especificado).
- Inferencia en PyTorch mediante carga del archivo `pollux_cnn.pth`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general más allá de la clasificación binaria.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de pensamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Clasificación rápida de imágenes en prototipos educativos: el modelo permite demostrar un pipeline completo de carga de imagen, preprocesado, inferencia y etiquetado en PyTorch con un archivo de pesos de 1 MB, ideal para talleres y tutoriales.
- Filtrado preliminar en aplicaciones de mascotas: en una aplicación de adopción o de registro de mascotas, el modelo puede etiquetar automáticamente fotos subidas por usuarios como gato o perro antes de pasarlas a un sistema de gestión.
- Clasificación en dispositivos con recursos muy limitados: al ocupar ~1 MB, puede ejecutarse en CPU o en dispositivos embebidos (Raspberry Pi, microcontroladores con PyTorch Lite) donde modelos más grandes no caben.
- Etiquetado asistido de pequeños conjuntos de datos: para construir o ampliar un dataset de imágenes de mascotas, el modelo puede preetiquetar imágenes y reducir el trabajo manual de anotación.
- Integración en pipelines de visión como componente de juguete: sirve como bloque de clasificación en demos de sistemas mayores (por ejemplo, un sistema que primero detecta un animal y luego lo clasifica) para validar la arquitectura del pipeline.
- Pruebas de despliegue y empaquetado: por su tamaño reducido, es útil para probar flujos de exportación, contenedores Docker, APIs de inferencia o integración con frameworks de serving sin consumir recursos significativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan ~1 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; funciona en CPU. Cualquier GPU (RTX 4090, A100, H100, etc.) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e integrada.
- Opciones de despliegue: PyTorch nativo (carga de `.pth`), TorchScript, ONNX Runtime, PyTorch Lite para dispositivos embebidos. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. El modelo es una CNN binaria de ~1 MB sin métricas publicadas; no se conocen en la información proporcionada modelos comparables con datos verificables de parámetros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolluxCNN | no disponible (~1 MB de pesos) | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no puede evaluarse el sesgo por raza, iluminación, fondo o especie.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de entrenamiento (otras especies, imágenes ambiguas o de baja calidad).
- Limitaciones de contexto o idioma: no aplica contexto textual; las etiquetas están en castellano (gato, perro). El tamaño de entrada exacto (TAMAÑO) no está especificado, lo que dificulta la integración sin inspeccionar el código o los pesos.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no obstante, al no haber documentación sobre el dataset de entrenamiento, no puede garantizarse la ausencia de restricciones derivadas de los datos.
- Caveats para producción: el modelo tiene 0 descargas y 2 likes, sin métricas de evaluación ni model card detallada; no se recomienda su uso en producción sin validación propia. El repositorio indica un tamaño de 0.0 GB, coherente con el archivo de ~1 MB, pero conviene verificar la integridad de los pesos al descargarlos.

## Enlaces

- Hugging Face: https://huggingface.co/AFSmile/PolluxCNN
- Página alternativa del autor: https://smile-96s.pages.dev/#
