# johnlockejrr/Qwen3.8-27B-QSA-GGUF

## Resumen

Qwen3.8-27B-QSA-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-27B, publicada por el usuario johnlockejrr. El repositorio no contiene un modelo original, sino un espejo (mirror) de los pesos cuantizados UD-Q6_K producidos por Unsloth, junto con el proyector de visión (mmproj) en F16, empleados por el port Loom del autor. El modelo base es Qwen/Qwen3.8-27B, un transformer denso de 27.373.132.800 parámetros (unos 27,4 mil millones) desarrollado por el equipo Qwen de Alibaba, distribuido bajo licencia Apache 2.0.

El interés de esta ficha radica en que empaqueta el modelo en un único archivo GGUF de unos 23,1 GB con el proyector multimodal separado, lo que facilita su despliegue en llama.cpp con soporte para los indexadores QSA (Qwen Sparse Attention) de la familia Qwen3.5. La etiqueta "qwen3.5" y la referencia a "Qwen3.5 QSA indexers" indican que el modelo base pertenece a esa generación arquitectónica, que introduce atención dispersa indexada y decodificación multi-token (MTP) dentro del propio GGUF.

La relevancia actual es doble: por un lado, ofrece una vía práctica para ejecutar un modelo de 27B con capacidades de visión y contexto amplio en hardware de consumo o en servidores con una sola GPU; por otro, al ser un mirror de una cuantización de terceros, conviene verificar la procedencia y la integridad de los pesos antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5, con indexadores QSA (atención dispersa) y MTP (multi-token prediction) embebido en el GGUF |
| Parametros totales | 27.373.132.800 (27,4 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF UD-Q6_K (pesos de texto); proyector de visión en F16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) + mmproj GGUF F16 (visión) |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamaño del repositorio | 23,1 GB |
| Descargas | 500 |
| Fecha de creación | 2026-11-25 |
| Última actualización | 2026-11-30 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Qwen3.5 y de la presencia de indexadores QSA, un mecanismo de atención dispersa que reduce el coste computacional en contextos largos seleccionando dinámicamente los bloques de clave-valor relevantes. El GGUF incorpora además MTP (multi-token prediction) dentro del propio archivo, lo que permite decodificación especulativa sin un modelo borrador separado. El componente multimodal se distribuye como un proyector de visión independiente en F16 (mmproj), lo que confirma que el modelo base es multimodal (texto e imagen).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste por preferencias. Tampoco se documenta el proceso de cuantización más allá de que la cuantización UD-Q6_K procede de Unsloth y de que los indexadores QSA fueron generados por el usuario higa2515. Esta ficha es, por tanto, una descripción del artefacto de despliegue, no del modelo original.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta "conversational" del repositorio.
- Procesamiento de imágenes mediante el proyector de visión F16 incluido (mmproj), lo que habilita tareas de visión-lenguaje.
- Razonamiento y decodificación multi-token gracias al MTP embebido en el GGUF.
- Atención dispersa QSA para manejar contextos largos con menor coste de memoria y cómputo.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integración con servidores de inferencia tipo API.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe concreta: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional con imágenes: el modelo puede recibir una captura de pantalla o una fotografía junto a una pregunta en lenguaje natural y responder combinando el proyector de visión F16 con los pesos de texto, útil para soporte técnico guiado por capturas.
- Análisis de documentos escaneados: al ser multimodal, permite extraer y resumir información de facturas, formularios o informes en PDF convertidos a imagen, sin necesidad de un pipeline OCR separado.
- Despliegue local en estación de trabajo: con 23,1 GB en Q6_K, cabe en una GPU de 24 GB (RTX 3090/4090) o en dos de 16 GB, lo que permite prototipar asistentes privados sin enviar datos a la nube.
- Servicio de inferencia autoalojado: la etiqueta "endpoints_compatible" y el formato GGUF facilitan montar un endpoint compatible con la API de OpenAI sobre llama.cpp o servidores derivados, para equipos que necesitan control de costes y soberanía del dato.
- Procesamiento de contextos largos: los indexadores QSA están pensados para reducir el coste de atención en secuencias extensas, adecuado para resumir transcripciones, hilos de correo o expedientes largos.
- Generación asistida con decodificación especulativa: el MTP embebido permite acelerar la generación en llama.cpp sin cargar un modelo borrador adicional, útil en entornos con latencia ajustada.
- Investigación y evaluación de cuantizaciones: al ser un mirror de Unsloth con indexadores de terceros, sirve como banco de pruebas para comparar Q6_K frente a otras cuantizaciones del mismo modelo base en tareas de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos de texto ocupa aproximadamente 23,1 GB en Q6_K; a ello hay que sumar el proyector de visión F16 y la caché KV, por lo que se recomienda un mínimo de 24 GB de VRAM para contexto corto y 32-48 GB para contextos largos.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX 6000 Ada para producción; RTX 3090 o RTX 4090 (24 GB) para uso individual con contexto moderado.
- ¿Cabe en GPU de consumo? Sí, en RTX 3090/4090 con cuantización Q6_K y contexto limitado; en GPUs de 16 GB requeriría cuantizaciones menores (Q4_K_M o inferiores), no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp con una build que soporte los indexadores QSA de Qwen3.5 (por ejemplo, la build de Unsloth); el formato GGUF también es compatible con Ollama y con servidores derivados de llama.cpp. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-QSA-GGUF (este) | 27,4 B | No disponible | Sí (mmproj F16) | Apache 2.0 | GGUF Q6_K |
| Qwen/Qwen3.8-27B (base) | 27,4 B | No disponible | Sí | Apache 2.0 | safetensors |
| Otras cuantizaciones del mismo base (p. ej. Q4_K_M, Q8_0) | 27,4 B | No disponible | Según incluya mmproj | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparado con modelos de otras familias (Llama, Mistral, Gemma) en la información proporcionada, por lo que la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Es un mirror, no una cuantización original: los pesos proceden de Unsloth y los indexadores QSA de higa2515, por lo que la trazabilidad y la integridad deben verificarse antes de un uso crítico.
- Requiere una build específica de llama.cpp con soporte para los indexadores QSA de Qwen3.5; las builds estándar pueden fallar al cargar el modelo o producir resultados incorrectos.
- El proyector de visión se distribuye como archivo separado (mmproj F16); si no se carga junto con los pesos de texto, el modelo pierde la capacidad multimodal.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas en la información disponible; al tratarse de un modelo de 27B, es razonable esperar alucinaciones en tareas de alta precisión, pero no hay datos que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero al ser un artefacto derivado conviene conservar los avisos de atribución del modelo base y de los cuantizadores intermedios.
- El repositorio tiene 500 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria aún escasa.
- No se especifican los idiomas soportados ni la longitud de contexto, dos parámetros críticos para dimensionar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Qwen3.8-27B-QSA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Port Loom del autor: https://huggingface.co/johnlockejrr/Qwen3.8-27B-QSA-loom
- Cuantización e indexadores upstream: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF
- Apoyo al autor: https://ko-fi.com/johnlockejrr
