# Edge0/Edge0-145B-NVFP4

## Resumen

Edge0-145B-NVFP4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Edge0, derivado del modelo base Qwen/Qwen3.8-Flash-Next y cuantizado en formato NVFP4 (4 bits). Su nombre indica un total de 145.000 millones de parametros, con una arquitectura "latent MoE" orientada a inferencia en el borde (edge inference). El modelo esta disenado para tareas de generacion de texto, agentes y programacion, y se distribuye bajo la licencia comunitaria propia edge0-community-model-1.0.

La relevancia actual del modelo radica en su enfoque de eficiencia: al combinar una arquitectura MoE con cuantizacion de 4 bits en formato NVFP4 (optimizado para GPUs NVIDIA), busca reducir los requisitos de memoria y computo frente a un modelo denso de parametros equivalentes. El repositorio ocupa 113,8 GB y los metadatos del Hub registran 4.947.698.560 parametros de pesos completos, un dato que no concuerda con el "145B" del nombre y que conviene senalar como discrepancia.

El modelo acumula 34.598 descargas y 328 likes en Hugging Face, con ultima actualizacion en diciembre de 2026, lo que sugiere una adopcion moderada dentro de la comunidad de inferencia local y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) latente, transformer |
| Parametros totales | 145B (segun nombre del modelo); metadatos del Hub: 4.947.698.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits); etiqueta "4-bit" en la model card |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-1.0 (licencia "other") |
| Formato de pesos | GGUF (tag) y formato nativo de la libreria edge0; repo de 113,8 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con una variante denominada "latent MoE" por el autor, disenada especificamente para inferencia en el borde. La cuantizacion NVFP4 (formato de punto flotante de 4 bits de NVIDIA) reduce el peso en memoria de los pesos, lo que permite desplegar un modelo de gran escala en hardware con VRAM limitada. La libreria de inferencia asociada es `edge0`, con soporte CUDA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo es una cuantizacion/derivado de Qwen/Qwen3.8-Flash-Next, por lo que hereda las caracteristicas de entrenamiento del modelo base, pero la model card no detalla esos datos. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Razonamiento y resolucion de tareas de codigo (tags "coding" y "agent").
- Soporte para flujos de agentes y razonamiento multi-paso (tag "agent").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Inferencia en el borde con CUDA (tags "edge-inference" y "cuda").
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Modo de razonamiento extendido (thinking): no disponible en la informacion.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y completar codigo en entornos de desarrollo integrados (IDE) sin depender de la nube, gracias a su cuantizacion de 4 bits que reduce la huella de memoria en GPUs de consumo.
- Agentes autonomos de multiples pasos: los tags "agent" y "coding" indican que puede encadenar llamadas a herramientas y razonamiento iterativo, adecuado para automatizar tareas de desarrollo como refactorizacion o generacion de pruebas.
- Despliegue en el borde (edge computing): orientado a servidores locales o dispositivos con GPU NVIDIA donde no es viable ejecutar un modelo denso de 145B en precision completa.
- Chat conversacional multi-turno: el tag "conversational" y la compatibilidad con endpoints permiten integrarlo en interfaces de chat y APIs compatibles.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de revision o generacion automatica de codigo en flujos de integracion continua, siempre que el entorno disponga de GPU NVIDIA.
- Prototipado rapido de aplicaciones de IA: la libreria `edge0` y el formato GGUF facilitan la carga y experimentacion local para investigadores que evaluan modelos MoE cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta "eval-results", pero no se han proporcionado cifras concretas (MMLU, HumanEval, GSM8K u otras) en los datos disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 113,8 GB, lo que da una referencia del espacio en disco necesario para los pesos cuantizados.
- GPU recomendadas: no disponibles; el tag "cuda" indica soporte para GPUs NVIDIA, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado; la cuantizacion de 4 bits sugiere que puede reducirse la huella, pero el tamano del repo (113,8 GB) supera la VRAM de GPUs de consumo habituales, por lo que se requiere hardware de gama alta o multiples GPUs.
- Opciones de despliegue: libreria `edge0` (nativa), formato GGUF (compatible con llama.cpp/Ollama segun el tag), y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Edge0-145B-NVFP4 | 145B (MoE, 4-bit) | no disponible | edge0-community-model-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE cuantizadas de 4 bits | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria. El unico punto de referencia claro es el modelo base Qwen/Qwen3.8-Flash-Next, del que Edge0-145B-NVFP4 es una derivacion cuantizada.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: el nombre indica 145B, pero los metadatos del Hub registran 4.947.698.560 parametros de pesos completos; conviene verificar antes de planificar recursos.
- Idiomas no especificados: no se documenta que idiomas soporta, lo que limita su uso en aplicaciones multilingues sin evaluacion previa.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en tareas que requieran ventanas largas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta; no se documentan mecanismos de mitigacion.
- Licencia restrictiva: edge0-community-model-1.0 es una licencia "other" propia; es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial.
- Requisitos de hardware elevados: el tamano del repo (113,8 GB) implica que no es desplegable en GPUs de consumo sin cuantizacion adicional o hardware de gama alta.
- Ausencia de benchmarks publicados: no hay cifras verificables de rendimiento, lo que dificulta la comparacion objetiva.
- Dependencia de la libreria `edge0`: el despliegue nativo requiere esta libreria, con menor soporte comunitario que ecosistemas como llama.cpp o vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Edge0/Edge0-145B-NVFP4/blob/main/LICENSE
