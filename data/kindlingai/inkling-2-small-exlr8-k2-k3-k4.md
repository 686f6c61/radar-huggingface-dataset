# kindlingai/inkling-2-small-exlr8-k2-k3-k4

## Resumen

Inkling-2-Small EXLR8 (K2/K3/K4, mul1) es una cuantizacion multi-ancho del modelo multimodal thinkingmachines/Inkling-2-Small-MXFP8, publicada por kindlingai en el formato de trellis EXLR8. El modelo base es un Mixture-of-Experts multimodal de 48 capas con 384 expertos enrutados por capa (18.432 slots de experto en total), atencion hibrida 5:1 local/global con ventana deslizante de 1024 tokens y una torre de vision de 23 capas. Esta version cuantizada conserva los pesos no expertos en MXFP8/BF16/FP32 y almacena cada experto enrutado en tres anchos de trellis (K2, K3 y K4) para que el ancho de servicio se seleccione en tiempo de carga mediante manifiesto.

La relevancia de esta ficha radica en que permite desplegar un MoE multimodal de gran tamano con distintos niveles de fidelidad y coste de memoria sin reentrenar ni recuantizar, algo especialmente util en inferencia con tensor-parallel (TP 1, 2, 3, 4 y 8). El repositorio ocupa 691,1 GB e incluye un drafter MTP de 5 capas para decodificacion especulativa, lo que apunta a un caso de uso orientado a servidores con GPU de alta capacidad mas que a equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal no enlazado (model_type: inkling2), 48 capas, atencion hibrida 5:1 local/global, AttnRes |
| Parametros totales | no disponible (el repo pesa 691,1 GB en cuantizacion multi-ancho) |
| Parametros activos | no disponible (top-8 routing sobre 384 expertos por capa) |
| Longitud de contexto | no disponible (ventana deslizante local de 1024 tokens en 40 capas; 8 capas de atencion global) |
| Tipos de cuantizacion | EXLR8 trellis en anchos K2, K3 y K4 (codebook mul1, redondeo FP8 E4M3); pesos no expertos en MXFP8; resto en BF16/FP32 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis EXLR8, dense MXFP8, MTP drafter) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 48 capas con hidden_size 4608 e intermediate_size 2304. Todas las capas (L0-L47) son MoE enrutadas con 384 expertos por capa, routing top-8 y cero expertos compartidos; cada proyeccion tiene 18 unidades de 128 canales y 36 bloques del lado oculto. La atencion es hibrida: 40 capas usan ventana deslizante local de 1024 tokens y 8 capas (L5, L11, L17, L23, L29, L35, L41 y L47) son de atencion global. Se incluyen consultas de residual de atencion por profundidad (AttnRes) preservadas en FP32, y una torre de vision de 23 capas con 422 tensores. El checkpoint incluye ademas un drafter MTP de 5 capas (3,42 GB) copiado tal cual del upstream, pensado para decodificacion especulativa.

La cuantizacion se realizo con exlr8enc usando el codebook mul1 (0x83DCD12D), rotacion Hadamard en bloques de 128, shrinkage de Hessiano tau = 8000 y shrink_min_erank = 200. Los 18.432 slots de experto fueron auditados matematicamente antes de publicar: 0 fallos duros, 0 inversiones de monotonicidad (K4 < K3 < K2) y verificacion independiente de decodificacion frente a los pesos MXFP8 upstream. El error relativo de Frobenius medio (mediana) es de 0,2618 en K2, 0,1320 en K3 y 0,0670 en K4, lo que da una guia clara del compromiso fidelidad/memoria. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados mediante la torre de vision de 23 capas.
- Razonamiento multi-paso y modo de pensamiento (el modelo base incluye etiquetas think en su plantilla de chat).
- Soporte de tool calling y function calling segun la plantilla de chat heredada del modelo base.
- Capacidades de agente y razonamiento encadenado con el drafter MTP para decodificacion especulativa.
- Multilingue limitado: la model card declara unicamente ingles (en).
- Seleccion de ancho de cuantizacion en tiempo de carga (K2/K3/K4) via manifiesto, lo que permite ajustar precision y memoria por despliegue.
- Compatibilidad con tensor-parallel en grados 1, 2, 3, 4 y 8 mediante indices pre-sliced.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y mantener conversaciones multi-turno, aprovechando la torre de vision y la ventana deslizante de 1024 tokens para contexto reciente.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando OCR implicito en la torre de vision con generacion de texto estructurado.
- Asistentes de codigo con entrada visual: el modelo puede interpretar diagramas de arquitectura o capturas de errores y generar codigo o explicaciones, con tool calling para ejecutar comandos en pipelines de CI/CD.
- Despliegue en servidores con tensor-parallel: los indices pre-sliced para TP 1/2/3/4/8 permiten repartir los 18.432 slots de experto entre varias GPU, adecuado para clusters con A100 u H100.
- Servicio de inferencia de bajo coste con K2: seleccionando el ancho K2 en el manifiesto se reduce la memoria a costa de un error de Frobenius medio de 0,2618, util para prototipado y entornos de staging.
- Servicio de alta fidelidad con K4: para produccion donde la precision importa, K4 ofrece un error de Frobenius medio de 0,0670 con el mismo codigo de carga, cambiando solo el manifiesto.
- Decodificacion especulativa en produccion: el drafter MTP de 5 capas incluido en el repo permite acelerar la generacion en servidores vLLM o TGI sin entrenamiento adicional.
- Evaluacion de investigacion sobre cuantizacion trellis: el repo publica hashes SHA256, auditorias por experto y verificacion de monotonicidad, lo que lo convierte en un caso de estudio reproducible para investigacion en compresion de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de pesos (error relativo de Frobenius y `herr` por capa) para los tres anchos de cuantizacion:

| Ancho | Error Frobenius relativo (min / p50 / p95 / max) | `herr` mediano por capa (mediana / max-p95 / max global) |
|---|---|---|
| K2 | 0,2617 / 0,2618 / 0,3234 / 0,3606 | 0,02961 / 0,04393 / 0,04741 |
| K3 | 0,1320 / 0,1320 / 0,1642 / 0,1829 | 0,00734 / 0,01104 / 0,01192 |
| K4 | 0,0669 / 0,0670 / 0,0834 / 0,0929 | 0,00188 / 0,00283 / 0,00306 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio completo pesa 691,1 GB, por lo que la inferencia requiere repartir los pesos entre varias GPU. Con tensor-parallel de grado 8 el peso por GPU rondaria decenas de GB, aunque no se publica el desglose por ancho.
- GPU recomendadas: A100 (40/80 GB) u H100 (80 GB) en configuraciones multi-GPU con TP 2, 4 u 8; el modelo no cabe en una unica GPU de consumo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer similares, dado el tamano del checkpoint y el numero de expertos.
- Opciones de despliegue: el formato EXLR8 requiere un loader especifico que decodifique trellis con codebook mul1 y redondee a FP8 E4M3 antes de la transformada Hadamard; no se indica soporte nativo en vLLM, llama.cpp, Ollama o TGI en la informacion disponible. La libreria declarada es `trellis`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, esta variante se compara con su propio modelo base y con los otros anchos de la misma publicacion:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| thinkingmachines/Inkling-2-Small-MXFP8 | no disponible (48 capas, 384 expertos/capa) | no disponible | Apache 2.0 | MXFP8 | Modelo base sin cuantizacion trellis |
| kindlingai/inkling-2-small-exlr8-k2-k3-k4 | no disponible | no disponible | Apache 2.0 | EXLR8 trellis K2/K3/K4 | Tres anchos seleccionables en carga |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la model card; al ser un modelo entrenado solo en ingles, el sesgo cultural y linguistico sera anglocentrico.
- Alucinacion: no hay evaluaciones publicadas de tasas de alucinacion; el uso en produccion requiere validacion propia.
- Idioma: solo se declara soporte de ingles (en); el rendimiento en castellano no esta garantizado.
- Contexto: la ventana global no se especifica; 40 de las 48 capas usan ventana deslizante de 1024 tokens, lo que limita el contexto efectivo en esas capas.
- Licencia: Apache 2.0 heredada del modelo base, permisiva para uso comercial, pero el formato EXLR8 exige un loader compatible con el codebook mul1 (0x83DCD12D) y redondeo FP8 E4M3; sin ese loader los pesos no son utilizables.
- Integridad: el repo incluye hashes SHA256 y checksums xxhash64 por unidad; es recomendable ejecutar `sha256sum -c hashes/SHA256SUMS` antes de desplegar.
- Compatibilidad de herramientas: no se confirma soporte en frameworks de inferencia estandar (vLLM, TGI, llama.cpp); el despliegue depende de la libreria trellis y de un loader propio.
- Coste de infraestructura: 691,1 GB de checkpoint y necesidad de tensor-parallel implican un coste de almacenamiento y de GPU elevado.
- Fecha de publicacion: el repositorio fue creado el 2026-12-08 y actualizado el 2026-12-16; con 94.251 descargas y 0 likes, la adopcion comunitaria es aun limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/inkling-2-small-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Especificacion del formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Plataforma de codificacion Campfire: https://campfire.kindlingai.dev
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
