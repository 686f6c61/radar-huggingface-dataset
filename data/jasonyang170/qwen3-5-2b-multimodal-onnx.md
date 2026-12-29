# JasonYANG170/Qwen3.5-2B-Multimodal-ONNX

## Resumen

Qwen3.5-2B-Multimodal-ONNX es una conversión a formato ONNX del modelo multimodal Qwen3.5-2B de Alibaba/Qwen, publicada por el usuario JasonYANG170 en Hugging Face. Está orientada a su uso con Transformers.js (versión 4) y el pipeline `image-text-to-text`, de modo que permite ejecutar un modelo de visión y lenguaje en entornos JavaScript/Node.js sin necesidad de Python ni de un stack de inferencia tradicional.

El repositorio pesa 5,5 GB y contiene únicamente pesos en precisión FP16 exportados a ONNX, reutilizando la estructura de grafo, el codificador, los embeddings y la configuración de ejecución del repositorio de la comunidad ONNX `onnx-community/Qwen3.5-2B-ONNX`. Según la model card, el autor no ha realizado pruebas de inferencia de extremo a extremo, por lo que debe tratarse como una conversión experimental más que como un artefacto validado en producción.

Su relevancia radica en que facilita la integración de un modelo multimodal de 2B parámetros en aplicaciones web o de escritorio basadas en JavaScript, un nicho que tradicionalmente queda fuera del ecosistema de modelos de visión-lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal imagen-texto basado en Qwen3.5-2B; arquitectura interna no detallada en la model card) |
| Parámetros totales | 2B (según el nombre del modelo y el base_model Qwen/Qwen3.5-2B) |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (único formato incluido); no se distribuyen versiones int8, int4 ni GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros externos de datos en shards) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original ni el proceso de entrenamiento. Se indica únicamente que el modelo base es `Qwen/Qwen3.5-2B`, que el pipeline es `image-text-to-text` (entrada de imagen y texto, salida de texto) y que la conversión a ONNX reutiliza grafo, codificador, embeddings y configuración de ejecución del repositorio ONNX Community correspondiente, respetando el layout de pesos original del lenguaje y conservando los operadores fusionados y transformaciones específicas de upstream.

No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF, DPO) ni innovaciones de decodificación. Por tanto, no se pueden documentar detalles de entrenamiento.

## Capacidades

- Generación de texto conversacional a partir de entradas multimodales (imagen + texto).
- Pipeline `image-text-to-text`: descripción de imágenes y respuesta a preguntas sobre ellas.
- Ejecución en JavaScript/Node.js mediante Transformers.js 4 con el paquete `@huggingface/transformers@4`.
- Inferencia en CPU por defecto; soporte para cambiar el dispositivo mediante la variable de entorno `DEVICE`.
- Selección explícita de precisión (`dtype: "fp16"`) al cargar el modelo.
- Requiere un runtime ONNX Runtime con soporte para las extensiones de Microsoft.
- Capacidades de tool calling, agentes, razonamiento multi-paso o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en aplicaciones web: usando Transformers.js en el navegador o en Node.js, se pueden generar descripciones de imágenes subidas por usuarios sin enviar los datos a un servidor Python.
- Prototipado de asistentes visuales en Node.js: adecuado para prototipos y demos donde se prioriza la integración con JavaScript sobre el rendimiento.
- Generación de alt-text para accesibilidad: la funcionalidad imagen-texto del pipeline permite producir textos alternativos de forma local.
- Aplicaciones de escritorio con Electron: al no requerir stack Python, el modelo puede embeberse en aplicaciones Electron o Tauri que ejecuten Node.js.
- Filtrado y clasificación de imágenes mediante preguntas: el modelo acepta preguntas en texto junto a la imagen, lo que permite construir preguntas específicas para clasificar o moderar contenido.
- Educación y experimentación: el formato ONNX con FP16 y el tamaño de 2B lo hacen viable para pruebas en máquinas de desarrollo con GPU modesta o en CPU.

Nota: dado que la model card advierte de que no se han realizado pruebas de inferencia de extremo a extremo, estos casos de uso deben considerarse orientativos y requieren validación previa por parte del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 2B parámetros en FP16, la carga de pesos ronda aproximadamente los 4 GB, más la memoria activada (KV cache y tensores intermedios) del codificador visual; el repositorio ocupa 5,5 GB por los shards y ficheros auxiliares.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16. GPU profesionales como A100 o H100 son compatibles pero sobredimensionadas para un modelo de 2B.
- Consumer GPU: sí, cabe en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores; en GPU con 6-8 GB puede ser viable con margen reducido.
- CPU: el script de referencia utiliza CPU por defecto; con un runtime ONNX Runtime con extensiones de Microsoft y una CPU moderna con AVX2 puede ejecutarse, aunque con latencia mayor.
- Opciones de despliegue: Transformers.js 4 en Node.js (64 bits) o navegador; ONNX Runtime (con extensiones de Microsoft) para otros entornos; no se distribuyen versiones GGUF, por lo que llama.cpp u Ollama no son opciones directas con estos pesos.
- Latencia y throughput: no disponibles; no se ha publicado información de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Multimodal-ONNX | 2B | No disponible | ONNX FP16 | Apache 2.0 | Hugging Face (repositorio de usuario) |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face (organización Qwen) |
| onnx-community/Qwen3.5-2B-ONNX | 2B | No disponible | ONNX | Apache 2.0 | Hugging Face (comunidad ONNX) |

Los tres artefactos corresponden al mismo modelo base; el repositorio de JasonYANG170 es una variante específicamente adaptada a Transformers.js que reutiliza la configuración de la versión de onnx-community. No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card declara explícitamente que no se han realizado pruebas de inferencia de extremo a extremo; el artefacto debe considerarse no validado.
- Solo se incluye la variante FP16, lo que aumenta los requisitos de memoria frente a cuantizaciones int8 o int4.
- Requiere un ONNX Runtime con soporte para extensiones de Microsoft, lo que limita la portabilidad a determinados entornos.
- El script de ejemplo usa CPU por defecto; el rendimiento en CPU puede ser bajo para casos interactivos.
- No se especifican idiomas soportados ni longitud de contexto en la información proporcionada.
- No hay información sobre sesgos, tasas de alucinación o restricciones adicionales de uso más allá de la licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Dado el escaso historial del repositorio (0 descargas, 0 likes, creado el 2026-12-29), no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-2B-Multimodal-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio ONNX Community de referencia: https://huggingface.co/onnx-community/Qwen3.5-2B-ONNX/tree/315216e893038beefcc6eba41ac168913dd0d879
- Paquete Transformers.js: `@huggingface/transformers@4` (npm)
