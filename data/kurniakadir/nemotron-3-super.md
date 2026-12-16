# KurniaKadir/nemotron-3-super

## Resumen

Nemotron-3 Legal Agentic Bundle es un paquete de dos modelos publicado por el usuario KurniaKadir en Hugging Face, orientado a agentes legales autonomos en el sudeste asiatico y la Gran China. El componente principal, denominado Super, es una cuantizacion de 6 bits en formato MLX del modelo NVIDIA-Nemotron-3-Super-120B-A12B, con 120.000 millones de parametros totales y 12.000 millones activos (arquitectura MoE). El segundo componente, Bolt, se basa en NVIDIA-Nemotron-3.5-Bolt-E4B-4GB y actua como modelo rapido para triaje, extraccion y enrutado.

El paquete se presenta con la etiqueta `graph-ml`, que en este contexto no implica una red neuronal de grafos, sino generacion aumentada por recuperacion con estructura de grafo: grafos de citas, conflictos, propiedad y dependencias contractuales. La propuesta es deliberadamente no centrada en Estados Unidos, cubriendo jurisdicciones de derecho civil y common law en Malasia, Indonesia, Filipinas, Vietnam, Bangladesh, China y Singapur. La licencia declarada es MIT.

La relevancia actual reside en la combinacion de un modelo de razonamiento grande con ventana de contexto amplia y un modelo pequeno de baja latencia, ambos con la misma familia de tokenizador, lo que permite compartir estado de agente y contabilidad de tokens sin retokenizar entre etapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base NVIDIA-Nemotron-3-Super-120B-A12B |
| Parametros totales | 120.000 millones (componente Super); aproximadamente 4.000 millones (componente Bolt) |
| Parametros activos | 12.000 millones (componente Super) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (componente Super); cuantizacion del componente Bolt no disponible |
| Idiomas soportados | en, ms, jv, de, vi, tl, id, zh, bn |
| Licencia | MIT |
| Formato de pesos | MLX (libreria `mlx`); safetensors y GGUF no disponibles |

## Arquitectura y entrenamiento

El componente Super deriva de NVIDIA-Nemotron-3-Super-120B-A12B, un modelo de mezcla de expertos con 120.000 millones de parametros totales y 12.000 millones activos por token, cuantizado a 6 bits para ejecucion en MLX sobre memoria unificada de Apple Silicon. El componente Bolt deriva de NVIDIA-Nemotron-3.5-Bolt-E4B-4GB, un modelo denso de aproximadamente 4.000 millones de parametros pensado para inferencia en GPU de 24 GB o en portatil. Ambos comparten familia de tokenizador BPE de estilo Nemotron/Llama, lo que permite reutilizar el andamiaje de prompts y el estado del agente entre los dos modelos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El autor declara el dataset `KurniaKadir/multimodal-knowledge-agent` como fuente de datos asociada, pero no se detalla su contenido ni su volumen. La innovacion destacable del paquete no es arquitectonica sino de orquestacion: la integracion con una capa de herramientas MCP y con recuperacion estructurada en grafo sobre PostgreSQL 17 con pgai, pgvector y pgvectorscale, usando CTE recursivas para recorrer cadenas de citas, conflictos de interes y cadenas de propiedad. El autor indica explicitamente que el modelo no es una red neuronal de grafos.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a analisis legal: sintesis de doctrina, memorandos IRAC y analisis de clausulas con multiples restricciones.
- Soporte de tool calling y function calling mediante integracion con una capa MCP (Model Context Protocol).
- Capacidades de agente autonomo: recuperacion iterativa sobre legislacion y jurisprudencia, con trazado de citas.
- Capacidades multilingues en nueve idiomas: ingles, malayo, javanes, aleman, vietnamita, tagalo, indonesio, chino y bengali.
- Recuperacion translingue bidireccional: una consulta en malayo puede recuperar una ley en ingles y una subsidiaria en malayo.
- Extraccion y clasificacion de clausulas, etiquetado de privilegio legal, redaccion y validacion de formato (componente Bolt).
- Analisis sobre subgrafos: determinacion de si un precedente sigue vigente, deteccion de conflictos de interes, trazado de beneficiario ultimo y analisis de brechas de cumplimiento.
- Modo de razonamiento extendido: no disponible como capacidad documentada de forma explicita.

## Casos de uso

- Investigacion legal autonoma: el componente Super recorre un grafo de citas para determinar si un precedente sigue siendo derecho vigente, trazando cadenas de revocacion y distincion, y sintetiza el resultado en un memorando con referencias verificables.
- Revision y redaccion de contratos: el paquete compara clausulas contra el playbook del despacho en cualquiera de los idiomas soportados, usando el grafo de dependencias entre clausulas para detectar fallos en cascada cuando se modifica una clausula.
- Diligencia debida corporativa: el grafo de propiedad (empresas, accionistas, directores) permite trazar el beneficiario ultimo y detectar participaciones cruzadas, con el modelo razonando sobre el subgrafo recuperado.
- Analisis de brechas de cumplimiento: se mapean obligaciones de GDPR, PDPA de Malasia, UU PDP de Indonesia y PIPL de China a politicas internas y evidencias mediante el grafo de obligaciones.
- Triaje de intake y enrutado jurisdiccional: el componente Bolt clasifica consultas entrantes, determina la jurisdiccion aplicable y enruta al componente Super solo los casos que requieren razonamiento profundo, reduciendo coste de inferencia.
- Comunicacion multilingue con clientes: traduccion y redaccion de actualizaciones en lenguaje claro entre los idiomas soportados, bajo supervision de un abogado.
- Redaccion y anonimizacion de documentos: Bolt aplica etiquetado de privilegio y redaccion antes de que el contenido llegue al modelo grande o salga del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las metricas `accuracy`, `perplexity`, `precision` y `d-matrix/dmx_perplexity`, pero no incluye valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- Componente Super: aproximadamente 1 GPU de 80 GB (A100 o H100) sirviendo con TGI, o ejecucion en MLX a 6 bits sobre memoria unificada de 128 GB (Apple Silicon de gama alta).
- Componente Bolt: aproximadamente 1 GPU de 24 GB (RTX 4090, L4 o A10) sirviendo con TGI, o ejecucion en portatil mediante MLX.
- Cabe en GPU de consumo: el componente Bolt si, en tarjetas de 24 GB; el componente Super no cabe en GPU de consumo convencional y requiere memoria unificada de 128 GB en Apple Silicon o GPU de centro de datos.
- Opciones de despliegue: TGI (text-generation-inference), vLLM y MLX, segun indica el autor. No se menciona soporte de llama.cpp ni Ollama.
- Almacenamiento de recuperacion: PostgreSQL 17 con pgai, pgvector y pgvectorscale como almacen unico para datos transaccionales, embeddings y busqueda hibrida RRF; Qdrant queda descartado en el diseno recomendado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3 Legal Agentic Bundle (Super) | 120B totales / 12B activos | no disponible | MoE multilingue con RAG en grafo para agentes legales | MIT | Hugging Face, MLX 6 bits |
| NVIDIA-Nemotron-3-Super-120B-A12B | 120B totales / 12B activos | no disponible | Modelo base de proposito general | no disponible en la informacion | Hugging Face |
| NVIDIA-Nemotron-3.5-Bolt-E4B-4GB | aproximadamente 4B | no disponible | Modelo denso pequeno de baja latencia | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos ni con alternativas de la misma categoria, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no proporciona asesoramiento legal y que toda salida es un borrador que debe revisar un abogado cualificado en la jurisdiccion correspondiente.
- Riesgo de alucinacion en citas y referencias normativas: no se documentan mecanismos de verificacion automatica de citas mas alla del grafo de recuperacion.
- La cobertura linguistica declarada incluye aleman, lo que resulta atipico para un paquete centrado en el sudeste asiatico; no se explica su inclusion.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- La longitud de contexto no esta disponible, lo que impide evaluar si el modelo soporta documentos legales extensos en una sola pasada.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en noviembre de 2026; se trata de un artefacto sin validacion comunitaria.
- La licencia MIT se aplica al paquete, pero las condiciones de los modelos base (NVIDIA y mlx-community) no se detallan en la informacion disponible y podrian imponer restricciones adicionales para uso comercial.
- El pipeline declarado es `graph-ml`, no `text-generation`, lo que puede afectar a la integracion automatica en algunas plataformas de despliegue.
- El diseno depende fuertemente de infraestructura externa (PostgreSQL con pgai y capa MCP); sin ella, el modelo funciona como un generador de texto generico y pierde su valor diferencial.

## Enlaces

- Hugging Face: https://huggingface.co/KurniaKadir/nemotron-3-super
- Modelo base Super: https://huggingface.co/mlx-community/NVIDIA-Nemotron-3-Super-120B-A12B-6bit
- Modelo base Bolt: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Dataset declarado: https://huggingface.co/datasets/KurniaKadir/multimodal-knowledge-agent
