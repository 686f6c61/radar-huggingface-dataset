# arzaan789/qwen3-1.7b-data-analyst

## Resumen

`arzaan789/qwen3-1.7b-data-analyst` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3-1.7B-Base, publicado por el usuario arzaan789 en Hugging Face. El modelo está especializado en tareas de análisis de datos: generación de consultas SQL, código de Pandas e interpretaciones breves de resultados tabulares. Se distribuye con licencia Apache 2.0 y con pesos en formato safetensors y GGUF, incluyendo una cuantización Q4_K_M lista para su uso con llama.cpp u Ollama.

El ajuste se realizó mediante LoRA SFT (rank 16) sobre un conjunto de datos sintético y generado por plantillas, cubriendo SQL, Pandas e interpretación de resultados, y posteriormente los adaptadores se fusionaron en los pesos originales. El autor lo describe explícitamente como un "pilot fine tune", no como un modelo optimizado para benchmarks, y no presenta reclamaciones de rendimiento.

Su relevancia radica en su tamaño reducido (1.720.574.976 parámetros, aproximadamente 1,7 mil millones) y su orientación a ejecución local, incluyendo Apple Silicon con 8 GB de memoria unificada, lo que lo hace accesible para desarrolladores que necesitan asistencia en tareas de análisis de datos sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 (aprox. 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M incluida en el repositorio; safetensors en precisión original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del Qwen/Qwen3-1.7B-Base. El ajuste se realizó mediante LoRA SFT con rank 16 sobre un conjunto de datos sintético y generado por plantillas, orientado a tres tareas: generación de SQL, generación de código Pandas e interpretación breve de resultados tabulares. Los adaptadores LoRA se fusionaron en los pesos del modelo base, dando lugar a un modelo único en safetensors.

El entrenamiento se llevó a cabo en un Apple M2 Mac con 8 GB de memoria unificada, lo que indica que el proceso se diseñó para ser viable en hardware de consumo. El autor advierte que el conjunto de datos es pequeño, sintético y generado por plantillas, y que estos modelos son ajustes piloto, no versiones optimizadas para benchmarks. No se mencionan técnicas como RLHF, DPO, decodificación especulativa ni atención lineal.

## Capacidades

- Generación de consultas SQL a partir de descripciones en lenguaje natural.
- Generación de código de Pandas para manipulación y análisis de datos tabulares.
- Interpretación breve de resultados tabulares (resúmenes escritos de salidas de consultas o DataFrames).
- Generación de texto conversacional (etiqueta `conversational` en los metadatos).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local en Apple Silicon y con llama.cpp/Ollama.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de consultas SQL en desarrollo: el modelo puede traducir preguntas en lenguaje natural sobre un esquema de base de datos a consultas SQL, integrándose en herramientas internas de exploración de datos.
- Generación de código Pandas en notebooks: el modelo puede producir fragmentos de código para filtrar, agrupar o agregar DataFrames, acelerando el trabajo exploratorio de analistas.
- Interpretación automática de resultados: tras ejecutar una consulta o una operación de Pandas, el modelo puede redactar un resumen breve del resultado tabular para informes o documentación.
- Ejecución local en portátiles Apple Silicon: gracias a su tamaño de 1,7B y a la cuantización Q4_K_M incluida, puede ejecutarse con Ollama o llama.cpp en un Mac con 8 GB de memoria unificada, sin conexión a la nube.
- Prototipado de pipelines de análisis de datos: el modelo puede servir como componente de generación de código en un pipeline que reciba una descripción de tarea y devuelva SQL o Pandas para su validación posterior.
- Educación y formación en análisis de datos: el modelo puede generar ejemplos de consultas SQL y código Pandas para materiales didácticos o ejercicios, dado su enfoque en tareas acotadas.
- Asistencia en entornos con restricciones de privacidad: al ejecutarse localmente con pesos abiertos y licencia Apache 2.0, puede desplegarse en entornos donde los datos no deben salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no realiza reclamaciones de rendimiento y que se trata de ajustes piloto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,7B en Q4_K_M se sitúa típicamente en torno a 1-2 GB, aunque el autor no proporciona cifras.
- GPU recomendadas: no disponible. El autor menciona explícitamente Apple M2 Mac con 8 GB de memoria unificada como entorno de entrenamiento.
- Cabe en GPU de consumo: sí, por tamaño (1,7B) y cuantización Q4_K_M, aunque no se detallan modelos concretos.
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/qwen3-1.7b-data-analyst`), llama.cpp (`./llama-cli -m model-q4_k_m.gguf -n 128 -p "Hello"`), y compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arzaan789/qwen3-1.7b-data-analyst | 1,7B | No disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen3-1.7B-Base (modelo base) | 1,7B | No disponible en la información | Apache 2.0 | Hugging Face |
| Alternativas de análisis de datos de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de información sobre otros modelos comparables en la documentación proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El autor advierte que el conjunto de datos de entrenamiento es pequeño, sintético y generado por plantillas, lo que limita la generalización a dominios reales.
- Se trata de un ajuste piloto, no de una versión optimizada para benchmarks; no hay reclamaciones de rendimiento ni evaluaciones publicadas.
- Riesgo de alucinación: al ser un modelo pequeño (1,7B) ajustado con datos sintéticos, puede generar SQL o código Pandas incorrecto o inventar nombres de columnas y tablas.
- No se especifican los idiomas soportados; la model card está en inglés y el entrenamiento se describe en inglés, por lo que el soporte multilingüe no está garantizado.
- La longitud de contexto no está documentada en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al ser un trabajo derivado de Qwen3-1.7B-Base conviene revisar las condiciones del modelo base.
- No hay información sobre sesgos conocidos ni sobre evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/arzaan789/qwen3-1.7b-data-analyst
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Ejecución con Ollama: `ollama run hf.co/arzaan789/qwen3-1.7b-data-analyst`
