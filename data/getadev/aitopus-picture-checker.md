# GETADEV/aitopus-picture-checker

## Resumen

Aitopus picture checker es un modelo de clasificación de imágenes en formato GGUF derivado de NotSoSafety Vision Large (`v0.10-preview`), desarrollado por GETADEV. Se trata de una conversión de cuantización del modelo base NotSoCompany/notsosafety-vision-large, orientada a un caso de uso muy concreto: la moderación de contenido en el dispositivo del usuario dentro del producto Aitopus, aplicada a cada imagen generada por un modelo local antes de mostrarla o guardarla.

El modelo se distribuye como un único archivo GGUF de aproximadamente 0,5 GB, con pesos de atención y MLP redondeados a 8 bits (formato Q8_0 de ggml) y el resto de componentes (embeddings de parche y posición, sonda de pooling, cabeza de clasificación, normas y sesgos) mantenidos en coma flotante de 32 bits. Cuenta con 428.778.620 parámetros según los metadatos del Hub.

Su relevancia radica en que ofrece una alternativa de moderación visual ejecutable en local, con licencia Apache 2.0 y sin dependencia de servicios externos, lo que permite filtrar contenido sensible en pipelines de generación de imágenes sin enviar datos a terceros. No obstante, el propio autor advierte de que el archivo emplea nombres de tensor propios y no es legible por otros programas GGUF, por lo que su integración está restringida al entorno para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de visión derivado de SigLIP 2 con cabeza de clasificación (clasificación de imágenes) |
| Parametros totales | 428.778.620 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Q8_0 (atención y MLP a 8 bits); embeddings, sonda de pooling, cabeza, normas y sesgos en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con nombres de tensor propios; no legible por otros programas GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NotSoCompany/notsosafety-vision-large (`v0.10-preview`), cuyo backbone de visión deriva de SigLIP 2 de Google LLC bajo licencia Apache 2.0. La conversión realizada por GETADEV no reentrena ningún peso: se limita a transformar el formato de safetensors a GGUF, redondear las matrices de atención y MLP a Q8_0, mantener el resto de parámetros en FP32, ampliar la segunda capa de cada MLP con 16 columnas de ceros, convertir la convolución de parches en una matriz sobre parches aplanados y separar los pesos conjuntos de query, key y value de la capa de pooling en tres tensores independientes.

Según la model card, ninguna de estas transformaciones altera el resultado. En siete imágenes ordinarias, ninguna puntuación se desvió más de 0,016 respecto al original en precisión completa. En 287 obras de museo y fotos cotidianas, algunas con desnudos, el archivo produjo el mismo veredicto que el archivo de 8 bits del fabricante original para cada imagen, y la puntuación más alta leída por la regla de decisión de Aitopus se desplazó como máximo 0,07. No hay información disponible sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO.

## Capacidades

- Clasificación de imágenes orientada a moderación de contenido sensible.
- Detección de desnudos y contenido sexual mediante puntuaciones por categoría.
- Señal específica `vision/subject/minor` para derivar imágenes a revisión humana.
- Ejecución en el dispositivo del usuario (inferencia local, sin llamadas a red).
- Integración como filtro previo a la visualización o guardado de imágenes generadas.
- Salida de múltiples puntuaciones (la regla de decisión de Aitopus lee diez de ellas).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Moderación previa a la visualización en aplicaciones de generación de imágenes local: el modelo se ejecuta sobre cada imagen recién generada y bloquea su presentación si las puntuaciones superan los umbrales configurados, evitando que contenido sensible llegue a la interfaz.
- Filtrado en el guardado de imágenes generadas: antes de escribir a disco, el pipeline consulta las puntuaciones del modelo y descarta o cuarentena el archivo, lo que permite mantener un historial limpio sin servicios externos.
- Enrutado a revisión humana: la puntuación `vision/subject/minor` se utiliza como señal para derivar la imagen a un revisor humano cuando supera un umbral, integrándose en un flujo de escalado de moderación.
- Aplicaciones de escritorio y móviles con requisitos de privacidad: al ejecutarse en local con un archivo de 0,5 GB, el modelo encaja en productos que no pueden enviar imágenes de usuarios a servidores de terceros por motivos regulatorios o de confianza.
- Control parental en herramientas de creación de imágenes: el filtro se sitúa entre el modelo generador y la salida final, aplicando umbrales ajustables según el perfil de usuario.
- Auditoría de corpus de imágenes: el modelo puede procesar lotes de fotografías u obras de arte para asignar puntuaciones de contenido sensible y clasificar el corpus antes de su publicación o almacenamiento.
- Investigación sobre moderación visual en abierto: al tener licencia Apache 2.0 y derivar de SigLIP 2, sirve como referencia reproducible para comparar estrategias de cuantización Q8_0 frente a FP32 en tareas de clasificación sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta dos validaciones internas: una desviación máxima de 0,016 en siete imágenes ordinarias respecto al modelo en precisión completa, y coincidencia de veredicto en 287 imágenes frente al archivo de 8 bits del fabricante original, con un desplazamiento máximo de 0,07 en la puntuación más alta leída por la regla de decisión.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa aproximadamente 0,5 GB, por lo que la inferencia cabe holgadamente en GPU de consumo; se estima un pico de memoria en torno a 1 GB incluyendo buffers de activación, aunque no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas de gama baja y media, así como en Apple Silicon con Metal y en CPU.
- Opciones de despliegue: el archivo usa nombres de tensor propios y, según la model card, ningún otro programa GGUF lo lee; el despliegue está restringido al runtime de Aitopus. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GETADEV/aitopus-picture-checker | 428.778.620 | No aplica (visión) | Clasificación de imágenes / moderación | Apache 2.0 | GGUF propietario, solo runtime Aitopus |
| NotSoCompany/notsosafety-vision-large | No disponible | No aplica (visión) | Clasificación de imágenes / moderación | Apache 2.0 (según la card del derivado) | Safetensors en Hugging Face |
| SigLIP 2 (Google LLC) | No disponible en la información | No aplica (visión) | Clasificación y representación visual genérica | Apache 2.0 | Disponible en Hugging Face |

## Limitaciones y advertencias

- El modelo tiene falsos negativos y falsos positivos reconocidos por el autor: omite parte de lo que busca y marca contenido que no debería.
- La puntuación `vision/subject/minor` es una señal del fabricante para enviar a revisión humana; el archivo no es una herramienta para detectar material de abuso sexual infantil y no debe usarse con ese fin.
- Los nombres de tensor son propios de Aitopus: ningún otro programa GGUF puede leer el archivo, lo que limita su portabilidad y su evaluación independiente.
- No se especifican idiomas soportados ni datos de sesgo; al ser un modelo de visión, el sesgo depende de la composición del dataset original, no documentada en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se mantienen las atribuciones del fabricante original en `LICENSE`, `NOTICE` y `CREDITS.jsonl.gz`, así como la atribución a SigLIP 2 de Google LLC.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: al tratarse de un clasificador, los errores se manifiestan como puntuaciones mal calibradas, no como texto inventado.
- Para producción se recomienda combinar el filtro con revisión humana en los umbrales críticos, dado que el autor no publica métricas de precisión o recall.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GETADEV/aitopus-picture-checker
- Modelo base: https://huggingface.co/NotSoCompany/notsosafety-vision-large
