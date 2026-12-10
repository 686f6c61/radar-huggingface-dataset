# MedMLX/radimagenet-mlx

## Resumen

MedMLX/radimagenet-mlx es un repositorio de pesos convertidos a formato nativo MLX de cuatro encoders de imagen preentrenados con RadImageNet, un dataset de radiología de gran escala. El trabajo original de RadImageNet corresponde a Xueyan Mei y colaboradores del BioMedical Engineering and Imaging Institute (Icahn School of Medicine at Mount Sinai); este repositorio, mantenido por MedMLX, se limita a repaquetar esos pesos para su ejecución en Apple Silicon. No es un modelo generativo ni un LLM, sino un conjunto de extractores de características visuales para imagen médica.

El paquete incluye cuatro arquitecturas convolucionales clásicas (ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2) sin cabezas de clasificación, exportadas en safetensors float32 junto con configuración declarativa del grafo. El objetivo es ofrecer extracción de características espaciales y pooled en hardware Apple (chips M-series) sin depender de TensorFlow o PyTorch, facilitando flujos de investigación en imagen médica on-device.

Su relevancia es acotada pero concreta: cubre un nicho de transferencia de aprendizaje en radiología sobre macOS, con licencia MIT y verificación numérica frente a los modelos Keras originales. El tamaño del repositorio es de 0,4 GB y el pipeline declarado es image-feature-extraction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet50, DenseNet121, InceptionV3, InceptionResNetV2), sin cabeza de clasificación |
| Parametros totales | no disponible (cuatro backbones; el detalle por arquitectura no se publica en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (hereda la licencia del proyecto RadImageNet original) |
| Formato de pesos | safetensors (MLX) con configuración declarativa del grafo |

## Arquitectura y entrenamiento

Los cuatro backbones son redes convolucionales estándar de visión: ResNet50 (conexiones residuales), DenseNet121 (conexiones densas), InceptionV3 (módulos inception con convoluciones factorizadas) e InceptionResNetV2 (híbrido de inception y residual). Los pesos distribuidos aquí son conversiones de los modelos Keras preentrenados publicados por el proyecto RadImageNet original; no se ha realizado entrenamiento adicional en este repositorio.

El preentrenamiento original de RadImageNet se realizó sobre un corpus de imágenes radiológicas de gran escala (el paper de Mei et al., 2022, en Radiology: Artificial Intelligence, describe el dataset y el método). Los pesos convertidos omiten las cabezas de clasificación y exponen tanto características espaciales como pooled, lo que los hace aptos como extractores de features para transferencia. La validación reportada por el autor consiste en comparar las salidas de los modelos MLX con los Keras originales sobre entradas sintéticas de 224 × 224, comprobando que las salidas espaciales y pooled caen dentro de las tolerancias numéricas registradas; no se aportan métricas de precisión clínica.

## Capacidades

- Extracción de características de imagen médica (radiología) a partir de los cuatro backbones.
- Salida de features espaciales (mapas de activación) y pooled (vector global), útil para tareas downstream como clasificación, segmentación o recuperación.
- Ejecución nativa en Apple Silicon mediante MLX, sin dependencia de TensorFlow o PyTorch.
- Integración con la CLI de MedMLX y su servidor MCP para flujos automatizados.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente.
- No soporta visión generalista fuera del dominio radiológico para el que fue preentrenado.

## Casos de uso

- Extracción de embeddings radiológicos para búsqueda por similitud: usar el vector pooled de ResNet50 o DenseNet121 para indexar estudios y recuperar casos morfológicamente parecidos en un repositorio local.
- Transferencia de aprendizaje en investigación: congelar el backbone y entrenar una cabeza ligera para clasificación de hallazgos en un dataset propio, aprovechando que los pesos ya vienen preentrenados en dominio médico.
- Prototipado on-device en macOS: ejecutar la extracción de features en un Mac con chip M-series sin GPU dedicada, útil para entornos de investigación con recursos limitados.
- Preprocesado para pipelines de segmentación: emplear los mapas espaciales como entrada de un decodificador de segmentación en tareas de imagen médica.
- Validación cruzada de modelos: comparar arquitecturas (ResNet50 frente a InceptionResNetV2) sobre el mismo conjunto de imágenes para elegir el backbone más adecuado en una tarea concreta.
- Docencia y reproducción de experimentos: al estar en formato MLX y con licencia MIT, sirve para replicar resultados del paper de RadImageNet en entornos Apple sin montar un stack de deep learning completo.
- Integración en herramientas de anotación: usar la CLI o el servidor MCP de MedMLX para generar features automáticamente al cargar imágenes en un visor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es la comparación numérica de las salidas MLX frente a los modelos Keras originales sobre entradas sintéticas de 224 × 224, que verifica la fidelidad de la conversión pero no el rendimiento clínico ni métricas de tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que cada backbone individual es ligero y cabe holgadamente en memoria unificada de un Mac.
- GPU recomendadas: Apple Silicon (chips M-series) es el objetivo declarado; no se documenta soporte para A100, H100 ni RTX 4090 en esta información.
- Cabe en consumer GPU: sí, en el sentido de que el tamaño es reducido; sin embargo, la implementación está orientada a MLX y Apple Silicon, no a CUDA.
- Opciones de despliegue: paquete `radimagenet-mlx` (Python 3.13), CLI de MedMLX (`medmlx run ...`) y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/radimagenet-mlx | CNN (4 backbones) | imagen 224 × 224 | MIT | Hugging Face, MLX |
| RadImageNet original (BMEII-AI) | CNN (4 backbones) | imagen 224 × 224 | MIT | GitHub + archivo de pesos |
| Encoders ImageNet (ResNet50, etc.) | CNN | imagen 224 × 224 | variable | amplia |

La comparación principal es con los pesos originales de RadImageNet: misma arquitectura y mismos pesos, pero en formato Keras/TensorFlow. La diferencia es el runtime (MLX frente a Keras) y el empaquetado. Frente a encoders preentrenados en ImageNet, la ventaja declarada es el dominio radiológico del preentrenamiento; no se aportan métricas comparativas en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Los pesos son conversiones, no un modelo nuevo; los méritos científicos corresponden al equipo de RadImageNet.
- La validación reportada se limita a tolerancias numéricas sobre entradas sintéticas; no establece precisión clínica ni aptitud para uso médico.
- Uso previsto: investigación y educación. No debe emplearse en diagnóstico clínico sin validación adicional.
- Dependencia de Apple Silicon y MLX; no hay soporte documentado para CUDA ni otras plataformas en esta información.
- Riesgo de sesgo heredado del dataset RadImageNet original (composición, equipos y poblaciones de origen no detalladas aquí).
- La licencia MIT permite uso comercial, pero obliga a conservar el aviso de copyright de BMEII-AI al redistribuir los pesos.
- El repositorio tiene muy poca tracción (15 descargas, 0 likes), lo que limita la evidencia comunitaria sobre su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/radimagenet-mlx
- Página del modelo: https://medmlx.org/models/radimagenet-mlx/
- GitHub del paquete: https://github.com/MedMLX/radimagenet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original RadImageNet: https://github.com/BMEII-AI/RadImageNet
- Archivo de pesos original: https://drive.google.com/file/d/1UgYviv2K6QPM1SCexqqab5-yTgwoAFEc/view
- Paper RadImageNet: https://doi.org/10.1148/ryai.210315
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Archivos del repositorio: https://huggingface.co/MedMLX/radimagenet-mlx/tree/main
