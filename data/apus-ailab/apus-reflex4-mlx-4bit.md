# apus-ailab/APUS-Reflex4-MLX-4bit

## Resumen

APUS-Reflex4-MLX-4bit es una edición cuantizada a 4 bits en formato MLX del modelo APUS-Reflex4-10M, desarrollada por apus-ailab y orientada a ejecución local en Apple Silicon. El modelo está etiquetado como multimodal y de toma de decisiones (*decision-making*), y su runner incluido admite entradas de texto, capturas de pantalla y secuencias de seis fotogramas ordenados. La arquitectura declarada en los metadatos es `qwen4_moe`, lo que indica un transformer de mezcla de expertos, aunque no se publican detalles de capas, expertos ni parámetros activos.

El modelo se presenta como candidato privado con un paquete completo de 33,22 GB y soporte para dos modos de inferencia: T1, que puntúa opciones de forma inmediata, y T3, que revisa evidencia en un bucle latente de seis ranuras. La longitud de contexto estándar es de 4.096 tokens, con un modo experimental de documentos largos. Es relevante ahora porque propone un flujo de decisión multimodal ejecutable en portátiles Mac con cuantización de 4 bits, aunque el propio autor advierte de que las pruebas de extremo a extremo del paquete completo en Mac están pendientes y que ni la variante de 1M ni la de 10M han sido validadas de principio a fin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe` segun metadatos) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (modo estandar); modo de documento largo experimental |
| Tipos de cuantizacion | 4 bits en formato MLX |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX) |
| Tamano del repositorio | 33,2 GB |
| Modelo base | apus-ailab/APUS-Reflex4-10M (relacion: cuantizado) |
| Libreria de inferencia | MLX |
| Plataforma objetivo | Apple Silicon (entorno nativo arm64) |

## Arquitectura y entrenamiento

Los metadatos identifican la arquitectura como `qwen4_moe`, es decir, una mezcla de expertos basada en la familia Qwen, cuantizada a 4 bits para MLX. El paquete incluye un runner propio que soporta dos profundidades de decisión: T1, que puntúa las opciones candidatas de forma directa, y T3, que revisa la evidencia en un bucle latente de seis ranuras. Las puntuaciones son relativas a las opciones presentadas, no probabilidades absolutas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. El modelo base declarado es APUS-Reflex4-10M, del que esta variante es una cuantización; el autor indica que el paquete completo de 33,22 GB no ha sido probado de extremo a extremo en Mac y que el modo de documento largo es experimental.

## Capacidades

- Generación de texto en ingles y chino.
- Toma de decisiones entre opciones con puntuación relativa (modo T1, inmediato).
- Razonamiento en profundidad con revisión de evidencia en bucle latente de seis ranuras (modo T3).
- Entrada multimodal: texto, capturas de pantalla y secuencias de seis fotogramas ordenados.
- Consultas sobre documentos largos en modo experimental (`memory`), con la pregunta al final del documento.
- Ejecución local en Apple Silicon mediante el runner incluido y la librería MLX.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento con etiquetas think.

## Casos de uso

- Selección entre opciones con restricciones numéricas: el ejemplo oficial plantea elegir entre A (coste 18) y B (coste 24) con presupuesto 20; el modelo puntúa ambas opciones y devuelve A como elección. Es adecuado porque el runner está diseñado para puntuar candidatos de forma relativa.
- Revisión de decisiones con evidencia adicional: el modo T3 recorre la evidencia en un bucle latente de seis ranuras, útil para casos donde la primera impresión puede ser engañosa y se requiere reconsiderar.
- Análisis de capturas de pantalla: el runner acepta screenshots como entrada, por lo que puede emplearse para evaluar interfaces o estados visuales y elegir una acción entre alternativas.
- Evaluación de secuencias de vídeo cortas: admite seis fotogramas ordenados, lo que permite decidir sobre acciones a partir de una secuencia temporal breve.
- Consultas sobre documentos extensos: el modo `memory` experimental permite formular una pregunta situada al final de un documento, siempre que se cuente con almacenamiento temporal suficiente.
- Prototipado local en Mac: al ser un paquete MLX de 4 bits con scripts de inicio rápido (`verify`, `setup`, `generate`, `check`, `decide`), es adecuado para experimentar con flujos de decisión multimodal sin infraestructura en la nube.
- Evaluación comparativa de opciones en entornos de bajo presupuesto: la puntuación relativa entre alternativas permite integrarlo en procesos de selección simples donde no se requiere una probabilidad calibrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con entorno nativo arm64; el runner está pensado para macOS.
- Tamano del paquete: 33,22 GB, por lo que se requiere espacio en disco y almacenamiento temporal adicional para el modo de documento largo.
- VRAM unificada estimada: no disponible; el recuento de parámetros del repositorio no está verificado y el autor no publica cifras de memoria.
- GPU recomendadas: no disponible. El modelo está orientado a chips de Apple (serie M), no a GPU NVIDIA.
- Cabe en GPU de consumo: no disponible como dato verificado; el formato MLX apunta a memoria unificada de Apple Silicon, no a CUDA.
- Opciones de despliegue: runner propio del paquete (`quickstart.sh` con subcomandos `verify`, `setup`, `generate`, `check`, `decide` y `memory`) sobre la librería MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.12, Bash y la CLI de Hugging Face (`hf download`), con conexión de red para la instalación; la inferencia se ejecuta en local.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de parámetros que permitan una comparación cuantitativa fiable con alternativas de la misma categoría. La información disponible solo permite comparar aspectos de formato y licencia:

| Aspecto | APUS-Reflex4-MLX-4bit | Alternativas comparables |
|---|---|---|
| Categoria | Toma de decisiones multimodal en MLX | No disponible |
| Parametros | No disponible | No disponible |
| Contexto | 4.096 tokens | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Disponibilidad | Hugging Face, 14 descargas, 0 likes | No disponible |

## Limitaciones y advertencias

- El autor lo declara candidato privado: las pruebas del paquete completo en Mac están pendientes.
- Ni la variante de 1M ni la de 10M han sido validadas de extremo a extremo.
- El modo de documento largo es experimental y requiere almacenamiento temporal suficiente.
- El contexto estándar es de solo 4.096 tokens, insuficiente para muchas tareas de producción con documentos extensos.
- Solo se declaran ingles y chino; no hay soporte documentado de otros idiomas, incluido el castellano.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- Las puntuaciones de decisión son relativas a las opciones presentadas, no probabilidades calibradas, lo que limita su uso como estimador de confianza.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al no haber benchmarks ni validación end-to-end el riesgo en producción es alto.
- Dependencia de Apple Silicon y de la librería MLX: no es desplegable en infraestructura CUDA sin conversión adicional.
- La licencia Apache 2.0 permite uso comercial, pero el estado de candidato privado y la ausencia de validación desaconsejan su uso en producción sin evaluación propia.
- El paquete incluye avisos de terceros (`runtime/LICENSE-ms-swift`) que conviene revisar antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit
- Modelo base: https://huggingface.co/apus-ailab/APUS-Reflex4-10M
- Pesos fuente (revision fijada): https://huggingface.co/apus-ailab/APUS-Reflex4-10M/tree/9a7d48843a38a92656bb952a3e4e847f3b6546db
- Avisos de ms-swift: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit/blob/main/runtime/LICENSE-ms-swift
- Sumas de verificacion: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit/blob/main/SHA256SUMS
- README en chino: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit/blob/main/README_zh.md
- Licencia: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit/blob/main/LICENSE
