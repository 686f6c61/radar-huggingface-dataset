# kigimues/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje multimodal nativo y de pesos abiertos desarrollado por Moonshot AI. Se trata del primer modelo de la serie K3.1 y, segun la model card, el modelo mas capaz de la clase 3T de la compania. Parte de Kimi K3 y se ha post-entrenado con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios, lo que lo orienta a tareas agenticas: programacion, creacion 3D, investigacion financiera y precision factual.

Arquitectura Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104 mil millones activos por token. Consta de 93 capas (una densa) y combina dos tipos de atencion: 69 capas con KDA y 24 capas con Gated DSA. Dispone de 896 expertos, de los cuales se seleccionan 16 por token, mas 2 expertos compartidos, con una dimension latente de MoE de 3584 y una dimension oculta por experto de 3072.

La ventana de contexto alcanza el millon de tokens, lo que lo situa en la gama alta para cargas de trabajo con documentos extensos y agentes de multiples pasos. El repositorio de Hugging Face ocupa 1561,4 GB y se distribuye en formato safetensors con cuantizacion de 8 bits mediante compressed-tensors. La licencia es propia ("kimi-k3.1-pro"), no estandar, por lo que conviene revisar sus terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida KDA + Gated DSA |
| Parametros totales | 2,8 billones (2.780.110.363.392) |
| Parametros activos | 104 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits (compressed-tensors) en el repositorio publicado |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia propia, "other") |
| Formato de pesos | safetensors |
| Capas | 93 (1 densa) |
| Composicion de capas de atencion | 69 KDA + 24 Gated DSA |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza de indice DSA | 128 |
| Cabezas de indice DSA | 32 |
| Top-K de indice DSA | 2048 |
| Dimension latente de MoE | 3584 |
| Dimension oculta por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 93 capas con una unica capa densa. La innovacion principal reside en la composicion de atencion: 69 capas emplean KDA y 24 capas emplean Gated DSA (DeepSeek Sparse Attention con compuerta), con 32 cabezas de indice de dimension 128 y un Top-K de 2048. Esta combinacion busca equilibrar eficiencia computacional y capacidad de modelado en contextos de hasta un millon de tokens. La capa MoE usa 896 expertos con seleccion de 16 por token, mas 2 expertos compartidos, sobre una dimension latente de 3584 y una dimension oculta de 3072 por experto.

El post-entrenamiento se basa en aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream, partiendo de Kimi K3. La model card no detalla el numero de tokens de preentrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas como RLHF o DPO de forma separada; esa informacion no esta disponible en los datos proporcionados. Tampoco se especifican innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, orientado a tareas agenticas.
- Capacidades multimodales nativas: el pipeline es image-text-to-text, por lo que procesa imagenes junto con texto.
- Programacion y generacion de codigo, con mejoras declaradas en tareas de coding.
- Creacion 3D, segun la model card.
- Investigacion financiera y analisis de dominios especializados.
- Precision factual mejorada respecto a la version base Kimi K3.
- Ventana de contexto de un millon de tokens para documentos y conversaciones extensas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentacion extensa: con un millon de tokens de contexto, el modelo puede ingerir bases de codigo completas, expedientes o informes anuales y responder preguntas sobre ellos sin fragmentacion.
- Agentes autonomos multi-paso: su orientacion agentica y su post-entrenamiento en dominios downstream lo hacen adecuado para flujos que encadenan busqueda, razonamiento y ejecucion de acciones.
- Generacion y revision de codigo en produccion: puede integrarse en pipelines de revision de pull requests o generacion de tests, aunque el soporte de tool calling no esta confirmado.
- Investigacion financiera asistida: extraccion y sintesis de datos de informes, comparativas y analisis de riesgos sobre corpus largos.
- Creacion 3D y modelado asistido: generacion y descripcion de escenas o assets a partir de imagenes y texto.
- Asistentes multimodales: atencion al cliente o soporte tecnico que combina capturas de pantalla, imagenes de producto y texto en conversaciones multi-turno.
- Extraccion de informacion estructurada: procesamiento de contratos o formularios escaneados combinando vision y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1561,4 GB en 8 bits, por lo que se requiere un clúster multi-GPU de gran escala; no cabe en una GPU individual.
- GPU recomendadas: despliegue en nodos con multiples aceleradores de clase H100 o superior; no disponible el numero exacto de GPUs necesario.
- No cabe en GPU de consumo (RTX 4090, etc.) en ninguna configuracion razonable.
- Opciones de despliegue: transformers con soporte de compressed-tensors; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1M | kimi-k3.1-pro (propia) | Hugging Face |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia propia ("kimi-k3.1-pro"): es imprescindible revisar los terminos antes de cualquier uso comercial; no es una licencia open source estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; la model card declara mejoras en precision factual, pero no las cuantifica.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento homogeneo fuera de los idiomas principales.
- Sesgos conocidos: no documentados en la informacion disponible.
- Requisitos de hardware extremos (mas de 1,5 TB en 8 bits): el despliegue en produccion exige infraestructura de clúster, lo que limita su adopcion.
- El repositorio pertenece al usuario "kigimues" y no a la organizacion oficial de Moonshot AI, lo que conviene verificar antes de confiar en la procedencia de los pesos.
- Soporte de tool calling y modo thinking no confirmados: validar antes de disenar agentes que dependan de estas capacidades.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que las afirmaciones de mejora no son verificables de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kigimues/Kimi-K3.1-Pro
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Chat: https://www.kimi.ai
- Homepage: https://www.moonshot.ai
- API Quickstart: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
