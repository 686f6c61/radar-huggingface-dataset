# kjarni-ai/bge-m3

## Resumen

kjarni-ai/bge-m3 es un empaquetado del modelo de embeddings BAAI/bge-m3, desarrollado originalmente por el Beijing Academy of Artificial Intelligence (BAAI), preparado por kjarni-ai para ejecutarse localmente mediante la librería Kjarni sin necesidad de runtime de Python, servidor ni servicio en la nube. El modelo mapea textos en más de 100 idiomas a un mismo espacio vectorial de 1024 dimensiones, con una longitud máxima de entrada de 8192 tokens, y está pensado para tareas de similitud semántica y recuperación de información multilingüe.

Los pesos son idénticos bit a bit a los del modelo original en formato PyTorch; la única diferencia es el empaquetado: los pesos se almacenan en safetensors y solo se incluye la cabeza densa de embeddings, omitiendo las cabezas sparse (`sparse_linear.pt`) y multi-vector (`colbert_linear.pt`), la exportación ONNX y las imágenes del repositorio original. El repositorio ocupa 2,3 GB y se distribuye bajo licencia MIT.

Su relevancia radica en que permite desplegar un modelo de embeddings multilingüe de calidad probada (BGE-M3) en entornos nativos (Rust, C++, C#, Go, Python, línea de comandos) sin dependencias de Python, lo que simplifica la integración en producción y reduce la huella de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors sin cuantizar en el repo) |
| Idiomas soportados | más de 100 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 |
| Tamano del repositorio | 2,3 GB |
| Modelo base | BAAI/bge-m3 |
| Libreria | kjarni |

## Arquitectura y entrenamiento

El modelo subyacente, BAAI/bge-m3, es un encoder transformer basado en XLM-RoBERTa con 567,75 millones de parámetros. El entrenamiento original de BAAI emplea destilación de autoconocimiento (self-knowledge distillation) para unificar tres funcionalidades en un solo modelo: recuperación densa, recuperación dispersa (sparse) y recuperación multi-vector (ColBERT). El empaquetado de kjarni-ai conserva únicamente la cabeza densa: toma la salida del primer token y la normaliza, replicando el comportamiento del modelo original para embeddings densos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de este repositorio remite a la del modelo original para esos detalles. La innovación principal de este empaquetado no es algorítmica sino de distribución: pesos en safetensors con equivalencia bit a bit respecto al `pytorch_model.bin` original, y ejecución nativa en múltiples lenguajes mediante la librería Kjarni, con resultados de similitud que coinciden con transformers hasta cuatro decimales en los ejemplos publicados.

## Capacidades

- Generación de embeddings de texto densos de 1024 dimensiones para similitud semántica y recuperación.
- Soporte multilingüe: textos en más de 100 idiomas comparten el mismo espacio vectorial, permitiendo búsqueda cruzada entre idiomas (por ejemplo, consulta en inglés contra documentos en alemán o español).
- Entradas de hasta 8192 tokens, adecuadas para documentos largos.
- Ejecución local sin Python, servidor ni servicios en la nube mediante la librería Kjarni.
- API disponible en línea de comandos, Python, Rust, C# (C++23) y Go.
- No incluye generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es exclusivamente un modelo de embeddings.
- No incluye las modalidades sparse ni multi-vector (ColBERT) del modelo original.

## Casos de uso

- Búsqueda semántica multilingüe: indexar un corpus de documentos en varios idiomas y recuperar pasajes relevantes con consultas en otro idioma, aprovechando el espacio vectorial compartido de 1024 dimensiones y la ventana de 8192 tokens para fragmentos largos.
- Sistemas de preguntas y respuestas sobre documentación: embeber manuales técnicos y artículos de soporte para localizar el fragmento que responde a una pregunta del usuario, como ilustra el ejemplo de la model card con consultas en inglés contra textos en alemán y español.
- Clasificación y agrupamiento de textos: calcular similitudes entre documentos para deduplicación, clustering temático o etiquetado automático en pipelines de procesamiento de datos.
- RAG (generación aumentada por recuperación): usar el modelo como recuperador denso en arquitecturas RAG, alimentando a un LLM con los pasajes más similares a la consulta; su ventana de 8192 tokens permite indexar chunks grandes sin perder contexto.
- Moderación y detección de duplicados: comparar mensajes o publicaciones contra una base de referencia para detectar contenido repetido o similar a escala, con despliegue nativo en Rust o Go para alto rendimiento.
- Integración en aplicaciones de escritorio o embebidas: al no requerir runtime de Python ni servidor, puede incrustarse en aplicaciones nativas en C++, C# o Go para funciones de búsqueda y recomendación offline.
- Sistemas de recomendación de contenido: calcular similitud entre ítems (artículos, productos, tickets) para sugerir elementos relacionados en función de sus representaciones vectoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite a la del modelo original BAAI/bge-m3 para benchmarks y evaluación. Los únicos datos numéricos publicados son los ejemplos de similitud de la model card: 0,945 entre "How do I reset my password?" y "Wie setze ich mein Passwort zurück?", 0,939 con "¿Cómo restablezco mi contraseña?" y 0,493 con "What time does the shop open?", valores que coinciden con transformers hasta cuatro decimales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en precisión completa (fp32) para los 567,75 millones de parámetros; alrededor de 1,2 GB en fp16/bf16 si se convierte, aunque el repositorio solo distribuye safetensors sin cuantizar.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM libre; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs consumer de gama media como RTX 3060 (12 GB) o superiores.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: librería Kjarni (nativa, sin Python) en línea de comandos, Python, Rust, C#, C++23 y Go; al conservar la arquitectura XLM-RoBERTa y los ficheros de configuración y tokenizer originales, los pesos son compatibles con transformers y con servidores de embeddings basados en transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/bge-m3 | 567,75 M | 8192 tokens | 1024 | MIT | Hugging Face, librería Kjarni |
| BAAI/bge-m3 (original) | 567,75 M | 8192 tokens | 1024 | MIT | Hugging Face, transformers |
| BAAI/bge-large-en-v1.5 | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |
| multilingual-e5-large | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

El modelo empaquetado es funcionalmente equivalente al original BAAI/bge-m3 en su modo denso, con la diferencia de que omite las cabezas sparse y multi-vector y la exportación ONNX. Frente a alternativas como bge-large-en-v1.5 o multilingual-e5-large, la ventaja principal es el soporte de 8192 tokens de contexto y más de 100 idiomas en un único modelo; los datos detallados de esos comparadores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye la cabeza densa: no están disponibles las modalidades sparse ni multi-vector (ColBERT) del modelo original, ni la exportación ONNX.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo derivado de BAAI/bge-m3, hereda los sesgos de sus datos de entrenamiento originales, no detallados aquí.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero las similitudes pueden ser engañosas en dominios muy especializados o con textos muy cortos.
- Limitaciones de contexto: entradas superiores a 8192 tokens deben truncarse o dividirse; la calidad de la representación puede degradarse en documentos que superen ese límite.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright y la atribución a BAAI.
- Caveats para producción: el repositorio tiene 82 descargas y 0 likes, y la librería Kjarni está probada con la versión 0.9.5; conviene verificar compatibilidad de versiones antes de desplegar. Kjarni y este empaquetado no están afiliados ni respaldados por BAAI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/bge-m3
- Modelo original BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Documentación de Kjarni: https://kjarni.ai
- Instalación de Kjarni: https://kjarni.ai/install.sh
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Librería transformers: https://github.com/huggingface/transformers
- Paper BGE M3-Embedding (arXiv:2402.03216): https://arxiv.org/abs/2402.03216
- Licencia MIT: https://opensource.org/licenses/MIT
