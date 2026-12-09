# Atomic-Germ/Qwen3.8-Flash-Next-Prune11264-177B-NPU2

## Resumen

Qwen3.8-Flash-Next es un modelo experimental de lenguaje y vision desarrollado por el equipo Qwen (Alibaba) que anticipa la arquitectura que sustentara la futura familia Qwen4. Se distribuye como pesos abiertos bajo licencia comunitaria qwen-community-1.0 y esta pensado para cargas de trabajo agenticas con contextos muy largos. Combina atencion hibrida (Gated DeltaNet mas Qwen Sparse Attention), una mezcla de expertos de 512 expertos y una innovadora capa de embeddings de n-gramas que permite escalar parametros sin disparar el coste computacional.

El modelo declara 125.000 millones de parametros en el modelo de lenguaje con solo 6.000 millones activos, a los que suma 51.000 millones en embeddings de n-gramas y 4.000 millones en un modulo MTP (multi-token prediction). La longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.000.000. Incluye un codificador de vision, por lo que su pipeline es image-text-to-text.

Es relevante ahora porque representa la primera publicacion de pesos bajo esta arquitectura y porque su diseno prioriza la eficiencia en inferencia (menor latencia en contexto largo, offloading de parametros) frente a la carrera por el tamano bruto. Nota importante: el repositorio concreto que nos ocupa es una variante podada y reempaquetada por el usuario Atomic-Germ (sufijo Prune11264-177B-NPU2), con solo 144.912.118 parametros reales en los safetensors y 0,6 GB de peso, muy lejos de las cifras nominales de la model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal Gated DeltaNet + Qwen Sparse Attention, MoE, Gated Residual, embeddings de n-gramas y MTP |
| Parametros totales | 125B en el LM + 51B en embeddings de n-gramas + 4B en MTP (nominal); 144.912.118 en los safetensors de este repositorio podado |
| Parametros activos | 6B en el LM (10 expertos enrutados + 1 compartido de 512 totales) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como other) |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

Otras especificaciones declaradas: dimension oculta 2560, 48 capas, layout 12 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), vocabulario de 248.320 tokens, 512 expertos con dimension intermedia 640, Gated Residual con 4 ramas y rango de cuello de botella 320, y un indexador de QSA basado en MQA con 4 cabezas de query y 1 cabeza de clave compartida con presupuesto de 512 bloques o 2048 tokens.

## Arquitectura y entrenamiento

La arquitectura sustituye el emparejamiento clasico de atencion completa por una combinacion de Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) y Qwen Sparse Attention, que opera a nivel de micro-bloque en lugar de seleccionar tokens individuales, reduciendo la latencia en contextos largos. El bloque se repite en un patron de tres capas con DeltaNet seguidas de una capa con QSA, cada una acompanada de su capa MoE. La capa Gated Residual modula el flujo de informacion en los flujos residuales mediante una compuerta de lectura dependiente de datos y una compuerta escalar de escritura por rama, preservando la estabilidad del entrenamiento.

La innovacion mas singular es la capa de embeddings de n-gramas: indexa bigramas y trigramas en la segunda capa con hasta 20.000.000 de entradas, lo que permite escalar parametros de forma mas barata y facil de descargar a CPU que una expansion equivalente de MoE, algo util en aceleradores con memoria limitada. El recetario de entrenamiento aplica Muon y AdamW a categorias de pesos especificas, elimina el calentamiento tradicional de batch y arranca directamente con el batch objetivo, guiado por leyes de escalado reajustadas. El modelo pasa por preentrenamiento y postentrenamiento; la model card no detalla volumen de tokens, composicion del dataset ni si se empleo RLHF o DPO. Incluye un modulo MTP de una capa entrenado con multiples pasos, orientado a decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de 262.144 tokens.
- Razonamiento y comprension de imagen y texto combinados, gracias al codificador de vision (pipeline image-text-to-text).
- Procesamiento de contexto largo extensible hasta 1.000.000 de tokens, orientado a cargas agenticas.
- Decodificacion especulativa mediante el modulo MTP de una capa.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed para despliegue.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: implicito en el enfoque hacia cargas agenticas, sin detalle de API.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede ingerir manuales, informes o expedientes de cientos de miles de tokens y responder preguntas cruzando texto y figuras, gracias a su contexto nativo de 262.144 tokens y su codificador de vision.
- Asistentes agenticos de larga duracion: sesiones que acumulan historial, resultados de herramientas y trazas de razonamiento se benefician de la atencion dispersa por micro-bloques, que reduce la latencia a medida que crece el contexto.
- Extraccion estructurada de informacion de contratos y facturas escaneadas: la combinacion de vision y contexto largo permite procesar lotes de documentos en una sola pasada sin trocear.
- Razonamiento sobre repositorios de codigo: con contexto de hasta 1.000.000 de tokens puede abarcar monorepos completos para tareas de revision, busqueda semantica o generacion de parches.
- Despliegue en hardware con memoria limitada: la capa de embeddings de n-gramas es susceptible de offloading a CPU, lo que permite servir el modelo en aceleradores con menos VRAM que un MoE equivalente.
- Investigacion en arquitecturas: al ser un preview experimental de la arquitectura Qwen4, sirve para estudiar el comportamiento de Gated DeltaNet, QSA y Gated Residual en entornos controlados.
- Servicio gestionado sin infraestructura: la version oficial Qwen3.8-Flash, disponible en Qwen Cloud, cubre produccion con contexto de 1M y herramientas integradas.

## Benchmarks y rendimiento

La model card incluye una seccion de resultados de benchmarks, pero en la informacion proporcionada solo aparece el marcado y los estilos de la tabla, sin las cifras. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los pesos nominales completos; el repositorio podado ocupa 0,6 GB en safetensors (144,9 millones de parametros), por lo que cabe en cualquier GPU de consumo con cuantizacion en FP16.
- GPU recomendadas para el modelo nominal: no disponible; por el perfil (125B totales, 6B activos mas 51B de embeddings descargables), se intuye un enfoque multi-GPU con offloading, pero no hay cifras publicadas.
- GPU de consumo: el repositorio podado cabe en tarjetas con 8 GB o menos; el modelo completo no cabe en ninguna GPU de consumo.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. Tambien se ofrece la API gestionada de Qwen Cloud.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (este repo, podado) | 144,9 M reales | no aplica | 262.144 (nominal) | qwen-community-1.0 | Pesos abiertos en HF |
| Qwen3.8-Flash (oficial, via Qwen Cloud) | no disponible | no disponible | 1.000.000 por defecto | servicio gestionado | API |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es una variante podada y reempaquetada por un tercero (Atomic-Germ), no la publicacion oficial de Qwen; los 144,9 millones de parametros reales contradicen las cifras nominales de la model card y el comportamiento puede diferir sustancialmente.
- Solo 29 descargas y 0 likes: no hay validacion comunitaria ni evidencia de calidad.
- La licencia qwen-community-1.0 impone condiciones especificas para uso comercial; conviene revisar el archivo LICENSE antes de desplegar.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- El soporte de tool calling y agentes no esta confirmado de forma explicita.
- La model card incluye estilos y marcado de tabla de benchmarks sin cifras, lo que impide verificar el rendimiento declarado.
- Al ser un preview experimental de arquitectura, no se garantiza estabilidad de API ni compatibilidad futura.
- No hay informacion sobre cuantizaciones disponibles ni sobre el proceso de alineacion (RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atomic-Germ/Qwen3.8-Flash-Next-Prune11264-177B-NPU2
- Blog oficial: https://qwen.ai/blog?id=qwen3.8-flash-next
- Informe tecnico: https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf
- Repositorio en GitHub: https://github.com/QwenLM/Qwen3.8-Flash-Next
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Version oficial Qwen3.8-Flash: https://www.qwencloud.com/models/qwen3.8-flash
