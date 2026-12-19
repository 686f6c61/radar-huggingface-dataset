# ciprianv/kimi-k3.1-pro-unrestricted-dspark-flare-gb10-tp16

## Resumen

`ciprianv/kimi-k3.1-pro-unrestricted-dspark-flare-gb10-tp16` es un repositorio de pesos publicado en Hugging Face por el usuario `ciprianv` que contiene una variante "unrestricted" (etiquetada como *abliterated* y *uncensored*) del modelo MoE `moonshotai/Kimi-K3.1-Pro` de Moonshot AI, obtenida mediante un fine-tune sobre `audnai/penclaw-Kimi-K3.1-pro-unrestricted`. El paquete está orientado a un despliegue muy concreto: un nodo DGX Spark con GPUs GB10 (arquitectura SM121), tensor parallel de 16 vías y transporte RoCE, todo ello empaquetado con la librería `flare`.

La relevancia de esta ficha es fundamentalmente operativa: se trata de un artefacto de despliegue especializado, no de un modelo nuevo con benchmarks propios. El repositorio ocupa 1504,3 GB y está almacenado en formato safetensors con cuantización de 8 bits, lo que confirma que el objetivo es servir un modelo de gran tamaño en hardware de escritorio o de borde con memoria unificada y comunicación entre nodos.

El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es `kimi-k3.1-pro` (categoría `other`), lo que obliga a revisar los términos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según las etiquetas del repositorio; detalles de capas y atención no disponibles |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (según la etiqueta `8-bit`); no se detallan esquemas concretos (INT8, FP8, etc.) |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (categoría `other`) |
| Formato de pesos | safetensors |
| Libreria de despliegue | flare |
| Tamano del repositorio | 1504,3 GB |
| Modelo base | moonshotai/Kimi-K3.1-Pro; fine-tune de audnai/penclaw-Kimi-K3.1-pro-unrestricted |
| Acceso | restringido (gated) |
| Topologia prevista | DGX Spark, GB10 (SM121), tensor parallel 16, RoCE |

## Arquitectura y entrenamiento

El modelo base es `moonshotai/Kimi-K3.1-Pro`, descrito en las etiquetas como una arquitectura MoE. El repositorio no documenta el número de capas, la dimensión oculta, el número de expertos, la proporción de expertos activos ni la longitud de contexto, por lo que no es posible caracterizar la arquitectura más allá de la familia MoE indicada por el autor.

Sobre el proceso de entrenamiento tampoco hay información: no se especifican tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. Lo que sí se explicita es la cadena de derivación: el modelo parte de `moonshotai/Kimi-K3.1-Pro`, pasa por `audnai/penclaw-Kimi-K3.1-pro-unrestricted` (una variante descrita como *uncensored*) y sobre esa base se aplica el ajuste que da lugar a este repositorio, etiquetado como *abliterated*, es decir, con las direcciones de rechazo del modelo suprimidas o reducidas.

La innovación técnica del paquete no está en el modelo sino en el empaquetado: la librería `flare` junto con las etiquetas `gb10`, `sm121`, `tp16` y `roce` indica que los pesos están preparados para ejecutarse con tensor parallel de 16 vías sobre GPUs GB10 conectadas por RoCE, un perfil típico de clúster de DGX Spark. En la información disponible no se detalla si se emplea decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto en pipeline `text-generation`.
- Razonamiento y generación de código: capacidades heredadas del modelo base `moonshotai/Kimi-K3.1-Pro`, aunque no se documentan resultados que las cuantifiquen.
- Comportamiento "unrestricted": el ajuste *abliterated*/*uncensored* reduce los mecanismos de rechazo del modelo base, lo que cambia el perfil de respuestas ante peticiones sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el ajuste *abliterated* permite estudiar cómo se comporta un MoE de gran escala cuando se eliminan las direcciones de rechazo, comparando respuestas frente al modelo base original en un entorno controlado de laboratorio.
- Evaluación de despliegue en clúster DGX Spark: el repositorio está empaquetado para GB10 con tensor parallel 16 y RoCE, por lo que sirve como referencia para validar topologías de inferencia distribuida en hardware de memoria unificada.
- Pruebas de cuantización 8-bit a gran escala: con 1504,3 GB de pesos en safetensors, el artefacto permite medir pérdida de calidad y throughput de esquemas de 8 bits sobre un MoE de gran tamaño.
- Benchmarking de la librería `flare`: al ser un paquete específico de esa librería, es un caso de prueba para medir latencia, escalado de tensor parallel y estabilidad de la comunicación RoCE.
- Generación de texto en pipelines internos sin filtros corporativos: en entornos donde se requiere control editorial propio y no se desea el filtrado por defecto del modelo base, el ajuste *uncensored* evita rechazos que interrumpen flujos de trabajo.
- Reproducción de experimentos de fine-tuning: al estar documentada la cadena `moonshotai/Kimi-K3.1-Pro` → `audnai/penclaw-Kimi-K3.1-pro-unrestricted` → este repositorio, sirve para reproducir y auditar el efecto de cada etapa de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (1504,3 GB) es el tamaño de los ficheros en disco, no una medida directa de memoria de inferencia; el recuento de parámetros no está verificado y no debe inferirse de él.
- GPU recomendadas: el repositorio está etiquetado para GB10 (SM121) en nodos DGX Spark con tensor parallel 16 y RoCE. No se documentan otras configuraciones.
- GPU de consumo: no hay información que confirme que el modelo quepa en una GPU de consumo (RTX 4090, etc.); el tamaño del artefacto hace improbable su ejecución en una única GPU consumer.
- Opciones de despliegue: librería `flare` (según el campo `library` del repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ciprianv/kimi-k3.1-pro-unrestricted-dspark-flare-gb10-tp16 | no disponible | no disponible | sin benchmarks publicados | kimi-k3.1-pro (`other`) | restringida (gated) |
| moonshotai/Kimi-K3.1-Pro | no disponible | no disponible | no disponible en esta ficha | no disponible | modelo base de referencia |
| audnai/penclaw-Kimi-K3.1-pro-unrestricted | no disponible | no disponible | no disponible | no disponible | modelo intermedio de la cadena de fine-tune |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El ajuste *abliterated*/*uncensored* reduce los mecanismos de rechazo: el modelo puede producir contenido que el modelo base bloquearía, con implicaciones legales y de seguridad en producción.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados que permitan estimarlo.
- Sesgos conocidos: no documentados en el repositorio.
- Idiomas soportados: no declarados, por lo que no se garantiza cobertura multilingüe.
- Licencia `kimi-k3.1-pro` (categoría `other`): es obligatorio revisar los términos del modelo base y del fine-tune intermedio antes de cualquier uso comercial; la licencia no es estándar y puede imponer restricciones adicionales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas en CI/CD.
- Dependencia de hardware específico: el empaquetado está pensado para GB10/SM121 con tensor parallel 16 y RoCE; su portabilidad a otras topologías no está documentada.
- El recuento de parámetros del repositorio no está verificado; no deben extraerse conclusiones de tamaño o VRAM a partir de él.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de validación ni de estabilidad en producción.
- Fecha de creación y actualización (diciembre de 2026) corresponden a los metadatos del repositorio; no hay historial de versiones documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ciprianv/kimi-k3.1-pro-unrestricted-dspark-flare-gb10-tp16
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Fine-tune intermedio: https://huggingface.co/audnai/penclaw-Kimi-K3.1-pro-unrestricted
