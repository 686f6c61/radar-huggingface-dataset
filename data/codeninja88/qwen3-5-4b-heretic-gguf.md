# codeninja88/Qwen3.5-4B-Heretic-GGUF

## Resumen

Qwen3.5-4B-Heretic-GGUF es una cuantizacion en formato GGUF (Q4_K_M, aproximadamente 2,6 GB) del modelo codeninja88/Qwen3.5-4B-heretic, un derivado de la familia Qwen3.5 de 4B parametros. El repositorio lo publica el usuario codeninja88 bajo licencia Apache 2.0 y esta pensado para su uso directo en entornos de inferencia local como LM Studio, Ollama o llama.cpp.

El modelo base emplea la arquitectura `qwen35`, descrita en la model card como hibrida entre SSM (state space model) y atencion, lo que exige versiones recientes de los motores de inferencia compatibles. Con 4.205.751.296 parametros en los metadatos del Hub y un tamano de repositorio de 2,7 GB, el objetivo es ofrecer un modelo conversacional de ~4B ejecutable en hardware de consumo.

La relevancia de esta ficha es limitada por la escasez de documentacion: el autor no publica datos de entrenamiento, benchmarks, idiomas soportados ni detalles del proceso de cuantizacion, y el repositorio no registra descargas ni likes en el momento de la consulta. Se trata, por tanto, de una publicacion reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida SSM + atencion (identificador `qwen35` segun la model card) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo emplea la arquitectura `qwen35`, que combina capas SSM con mecanismos de atencion. No se proporciona informacion sobre el numero de capas, dimensiones de atencion, tamano de estado recurrente ni configuracion del tokenizador. El modelo base es codeninja88/Qwen3.5-4B-heretic, a su vez derivado de la familia Qwen3.5 de 4B parametros, pero el repositorio no documenta el proceso de ajuste que da lugar a la variante "Heretic".

No hay datos sobre tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla el metodo de cuantizacion empleado para generar el archivo Q4_K_M, mas alla de la mencion del propio formato y del tamano aproximado de 2,6 GB. La unica innovacion tecnica destacable es la propia arquitectura hibrida SSM + atencion, que en la practica implica requisitos de version minima en los motores de inferencia.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Razonamiento, codigo, matematicas: no documentado en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el repositorio no declara idiomas.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Vision, audio u otras modalidades: no documentado.

## Casos de uso

- **Prototipado local de asistentes conversacionales**: el archivo GGUF Q4_K_M de ~2,6 GB puede cargarse en LM Studio u Ollama para probar un chatbot de ~4B parametros en un portatil con GPU de consumo, sin necesidad de infraestructura en la nube.
- **Evaluacion de arquitecturas hibridas SSM + atencion**: al ser un modelo `qwen35`, sirve para probar el soporte de esta arquitectura en versiones recientes de llama.cpp u Ollama, comparando latencia y uso de memoria frente a transformers clasicos.
- **Integracion en pipelines de inferencia compatibles con endpoints**: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante APIs compatibles con OpenAI, util para montar un servicio interno de generacion de texto en pruebas de concepto.
- **Generacion de texto offline en entornos aislados**: el formato GGUF permite ejecutar el modelo sin conexion en estaciones de trabajo sin acceso a internet, por ejemplo en entornos de investigacion con requisitos de confidencialidad.
- **Base para cuantizaciones adicionales o fine-tuning ligero**: al estar bajo Apache 2.0, el modelo puede redistribuirse y modificarse, por lo que es candidato para experimentos de cuantizacion a Q3/Q5/Q8 o para LoRA sobre tareas concretas.
- **Banco de pruebas de herramientas de inferencia**: util para validar la compatibilidad de LM Studio, Ollama o llama.cpp con pesos GGUF de arquitectura hibrida y detectar regresiones en versiones nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 3-4 GB con la cuantizacion Q4_K_M (~2,6 GB de pesos mas overhead de contexto y estado KV/SSM). El estado recurrente de la parte SSM anade un consumo dependiente de la longitud de contexto, no cuantificado en la informacion disponible.
- **GPU recomendadas**: cualquier GPU con al menos 4-6 GB de VRAM para ejecucion completa en GPU; en el rango profesional, A100, H100 o L40S son sobredimensionadas para este tamano. No hay datos especificos del autor.
- **Cabe en GPU de consumo**: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs integradas con memoria unificada de 8 GB o mas, siempre que el motor soporte la arquitectura `qwen35`.
- **Opciones de despliegue**: llama.cpp, Ollama y LM Studio, segun la propia model card. No se menciona soporte en vLLM ni TGI.
- **Latencia y throughput estimados**: no disponible. La model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Heretic-GGUF | 4,2B | no disponible | Apache 2.0 | GGUF Q4_K_M | Arquitectura hibrida SSM + atencion; sin benchmarks publicados |
| Qwen3.5-4B-heretic (base) | 4,2B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo del que deriva esta cuantizacion; sin datos adicionales en la informacion disponible |
| Alternativas de ~4B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada para establecer una comparativa numerica |

No se dispone de datos suficientes para comparar rendimiento, contexto o calidad frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- **Documentacion muy escasa**: la model card no describe datos de entrenamiento, idiomas, contexto ni proceso de cuantizacion, lo que dificulta evaluar su idoneidad en produccion.
- **Sin benchmarks ni validacion comunitaria**: el repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de calidad.
- **Riesgo de alucinacion**: inherente a los modelos de ~4B parametros; no hay evaluaciones que lo cuantifiquen.
- **Sesgos conocidos**: no documentados. Al desconocerse la composicion del dataset de entrenamiento no es posible evaluar sesgos.
- **Dependencia de versiones recientes de los motores**: la arquitectura `qwen35` (hibrida SSM + atencion) exige LM Studio, Ollama o llama.cpp actualizados; versiones antiguas pueden no cargar el modelo o producir resultados incorrectos.
- **Idiomas no declarados**: no se especifica que idiomas soporta; el uso en castellano no esta garantizado.
- **Licencia Apache 2.0**: permite uso comercial y modificaciones con atribucion, pero el autor no ofrece garantias ni soporte.
- **Variante "Heretic"**: no se documenta que ajuste o modifica respecto al modelo Qwen3.5 original, por lo que su comportamiento puede diferir del modelo de referencia de la familia.
- **Cuantizacion unica**: solo se publica Q4_K_M; no hay variantes de mayor o menor precision para ajustar el equilibrio calidad/memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/codeninja88/Qwen3.5-4B-Heretic-GGUF
- Modelo base: https://huggingface.co/codeninja88/Qwen3.5-4B-heretic
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
