# caoboilive/scanxpress

## Resumen

Scanxpress es un modelo publicado en Hugging Face por el usuario caoboilive bajo una licencia personalizada denominada "scanxpress". El repositorio, de 49,7 GB, está etiquetado con el formato ONNX y la región "us", lo que sugiere un artefacto orientado a inferencia mediante el runtime de ONNX más que a un modelo de pesos en safetensors o GGUF. No se dispone de información sobre la arquitectura, el número de parámetros ni la longitud de contexto en la información proporcionada.

La model card del autor es prácticamente vacía: solo incluye las directivas de licencia (`license: other`, `license_name: scanxpress`, `license_link: LICENSE`) y ningún dato técnico, descripción de uso, dataset de entrenamiento o evaluación. El pipeline no está declarado, no consta ningún idioma soportado y el repositorio no registra descargas ni interacciones, lo que apunta a una publicación reciente y sin validación por parte de la comunidad.

Por tanto, esta ficha se limita a documentar los metadatos verificables y a marcar explícitamente como "no disponible" todo aquello que el autor no ha hecho público. Cualquier evaluación de capacidades, rendimiento o idoneidad para producción requeriría inspeccionar directamente los ficheros del repositorio y el texto completo de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene artefactos ONNX) |
| Idiomas soportados | no disponible |
| Licencia | scanxpress (license: other, con enlace a LICENSE en el repo) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 49,7 GB |
| Pipeline declarado | no disponible |
| Region declarada | us |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. El único indicio técnico es la etiqueta `onnx`, que indica que los artefactos del repositorio están en formato ONNX, probablemente para su ejecución con ONNX Runtime o con herramientas de conversión derivadas. El tamaño del repositorio (49,7 GB) es compatible con pesos de un modelo de tamaño medio o con múltiples variantes y ficheros auxiliares, pero sin el listado de ficheros no es posible determinar cuántos parámetros contiene ni si hay varias precisiones empaquetadas.

Tampoco consta el volumen de tokens de entrenamiento, la composición del dataset, la existencia de fases de ajuste supervisado, RLHF o DPO, ni ninguna innovación técnica declarada (atención lineal, decodificación especulativa, mezcla de expertos, etc.). La model card no incluye sección de entrenamiento ni de evaluación.

## Capacidades

- No se ha documentado ninguna capacidad en la información disponible.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingües ni lista de idiomas.
- No se declara modo de razonamiento explícito, visión, audio ni ninguna modalidad adicional.
- La única capacidad verificable es la de ser un artefacto ONNX desplegable mediante runtimes compatibles.

## Casos de uso

- Evaluación de despliegue con ONNX Runtime: el formato del repositorio permite probar la carga del modelo en ONNX Runtime o en servidores compatibles (por ejemplo, Triton Inference Server con backend ONNX) para medir latencia y memoria reales antes de comprometerse con él.
- Integración en pipelines de inferencia en el borde (edge): al estar en ONNX, puede exportarse a motores como ONNX Runtime con ejecución en CPU o en aceleradores compatibles, lo que encaja en entornos donde no se dispone de CUDA.
- Prototipado interno con fines de investigación: útil como artefacto de prueba para comparar el rendimiento de ONNX frente a otros formatos en la misma infraestructura.
- Verificación de licencia antes de uso comercial: el caso de uso inmediato es revisar el fichero LICENSE del repositorio para determinar si el uso comercial está permitido, dado que la licencia es personalizada y no estándar.
- Auditoría de seguridad y procedencia: al no haber model card sustantiva, un equipo puede inspeccionar los ficheros ONNX (grafos, operadores, metadatos) para verificar que el artefacto hace lo que declara y no incorpora componentes inesperados.
- Benchmark comparativo de runtimes: servir el mismo artefacto con distintos backends (ONNX Runtime, OpenVINO, TensorRT) para decidir qué stack de inferencia conviene en producción.

En ningún caso estos casos implican que el modelo sea adecuado para tareas de generación, razonamiento o código: no hay evidencia publicada al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (49,7 GB) no equivale al peso en memoria del modelo en ejecución, ya que puede incluir varias precisiones o ficheros auxiliares.
- GPU recomendadas: no disponible. Sin conocer el número de parámetros ni la precisión de los artefactos ONNX, no es posible recomendar un modelo de GPU concreto (A100, H100, RTX 4090, etc.).
- Viabilidad en GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: ONNX Runtime es la opción natural dado el formato; también cabría evaluar OpenVINO, TensorRT o servidores con backend ONNX. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que esperan otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre la arquitectura, el tamaño ni las capacidades del modelo, por lo que no es posible identificar alternativas comparables de la misma categoría ni establecer una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay descripción de uso previsto, datos de entrenamiento ni evaluación, lo que impide valorar sesgos, alucinación o robustez.
- Licencia personalizada ("scanxpress", marcada como `other`): es imprescindible leer el fichero LICENSE del repositorio antes de cualquier uso, especialmente comercial; las condiciones no son asumibles por defecto.
- Sin idiomas declarados: no se puede garantizar el comportamiento en castellano ni en ningún otro idioma.
- Sin pipeline declarado: la integración con herramientas estándar de Hugging Face (transformers, text-generation-inference) no está garantizada.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso por parte de la comunidad ni de validación independiente.
- Riesgo de procedencia: al ser una publicación de un autor individual sin documentación, conviene auditar los artefactos ONNX antes de desplegarlos en producción.
- El tamaño de 49,7 GB puede dificultar la descarga y el almacenamiento en entornos con recursos limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/caoboilive/scanxpress
- Licencia (referenciada en el repositorio): LICENSE dentro del propio repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
