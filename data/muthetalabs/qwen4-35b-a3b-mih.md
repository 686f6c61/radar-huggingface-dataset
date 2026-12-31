# MuThetaLabs/Qwen4-35B-A3B-Mih

## Resumen

Qwen4-35B-A3B-Mih es un conjunto de cuatro paquetes cuantizados del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE multimodal de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado por MuThetaLabs y publicado bajo licencia Apache-2.0. La cuantizacion se realiza con el codec propietario Mih (variante Mih42) y esta disenada para ejecutarse en Haro Engine, con el objetivo de llevar un modelo de 35B a GPUs de consumo de 8 a 24 GB y a Macs con Apple Silicon de 16 GB.

La propuesta tecnica clave es que la compresion no toca la vision nativa, los embeddings ni las capas de atencion/recurrentes: solo se cuantiza el resto, y el resultado se ofrece en cuatro niveles de fidelidad (Ultra, Pro, Balanced y Lite) que van de 15,5 GB a 8,0 GB. El repo incluye ademas la integracion con decodificacion especulativa DFlash2 y con el paginado de KV de memoria constante de Haro Engine, que segun la model card mantiene el consumo de VRAM y la velocidad de lectura planos desde 64K hasta 4M de tokens.

El modelo resulta relevante porque combina tres cosas poco habituales en un mismo artefacto: arquitectura MoE de gran tamano con solo 3B activos, vision multimodal preservada tras la cuantizacion y contexto largo (hasta 4M de tokens) en hardware de consumo. Aun asi, el proyecto es muy reciente (creado el 23 de diciembre de 2026) y tiene un despliegue y adopcion todavia reducidos: 53 descargas y 12 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (con capas de atencion y recurrentes) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 4M de tokens (la model card cita `64K` a `4M`; el ejemplo de arranque fija `--max-context 1048576`) |
| Tipos de cuantizacion | Codec Mih (Mih42) en cuatro niveles: Ultra (15,5 GB), Pro (11,7 GB), Balanced (9,8 GB) y Lite (8,0 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mih` (overlay cuantizado para Haro Engine) sobre un GGUF nativo Q8_0; vibra de vision en `mmproj-BF16.gguf`; drafter DFlash2 en `.vxdf` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 35B parametros totales con 3B activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 3B y una capacidad de representacion de 35B. La model card menciona explicitamente que los archivos cuantizados mantienen a precision completa los embeddings, las capas de atencion y recurrentes y la vision nativa; la combinacion de atencion con capas recurrentes apunta a una arquitectura hibrida, aunque el detalle exacto de proporciones y mecanismos no esta disponible en la informacion proporcionada.

No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens vistos ni la composicion del preentrenamiento del modelo base. Tampoco se documenta si hubo etapas de RLHF o DPO. Las innovaciones tecnicas destacables documentadas en el repo son: el codec Mih/Mih42 con herencia de FITQ 2.0 (matematica Fisher/LDLQ adaptada offline), el paginado de KV de memoria constante de Haro Engine y la decodificacion especulativa DFlash2. El drafter de DFlash2 se distribuye separado en `.vxdf` y se activa con `--draft dflash2`.

## Capacidades

- Generacion de texto y razonamiento en modo de pensamiento, con control del numero de tokens de razonamiento segun el nivel de cuantizacion.
- Vision multimodal nativa, preservada sin cuantizar y servida mediante un `mmproj-BF16.gguf` aparte.
- Contexto largo de hasta 4M de tokens con consumo de VRAM constante gracias al paginado de KV de Haro Engine; la model card reporta 3,2M de tokens rellenados en una RTX 3090 de 250 W con recuperacion exacta tipo needle.
- Decodificacion especulativa mediante DFlash2, que mantiene la generacion interactiva en GPUs de escritorio, portatiles de 80 W y Mac Mini de 16 GB, y 175 tok/s a 4M de contexto en una RTX 3090.
- Soporte de codigo y matematicas: no documentado de forma especifica en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Analisis de documentos extensos con vision: la combinacion de contexto de hasta 4M de tokens y vision nativa permite alimentar el modelo con PDFs escaneados, informes tecnicos o expedientes completos y hacer preguntas sobre ellos sin trocear el documento, manteniendo el consumo de VRAM constante gracias al paginado de KV.
- Despliegue local en estacion de trabajo con RTX 4090 o similar: el paquete Ultra de 15,5 GB cabe en 24 GB de VRAM y ofrece la mayor fidelidad para tareas de razonamiento, con DFlash2 reduciendo la latencia percibida en generacion interactiva.
- Portatiles y Mac Mini de 16 GB: los paquetes Balanced (9,8 GB) y Lite (8,0 GB) permiten ejecutar un modelo de 35B totales en un portatil de 80 W o en un Mac Mini de 16 GB con Apple Silicon, algo inviable con el modelo en precision completa.
- Preguntas y respuestas sobre bases documentales muy grandes: el contexto de varios millones de tokens permite inyectar manuales, normativas o repositorios completos y recuperar informacion exacta (needle recall documentado a 3,2M de tokens) sin un pipeline RAG obligatorio.
- Asistente con entrada de imagen en local: al mantener la vision a maxima precision, el modelo sirve para describir capturas, extraer texto de imagenes o interpretar graficos en entornos donde no se puede enviar la imagen a una API externa.
- Evaluacion y prototipado de cuantizacion: el repo publica recibos de evaluacion abiertos (MuThetaLabs/open-eval-receipts) y METRICS.md, lo que permite a investigadores reproducir la comparacion entre los cuatro niveles de fidelidad y decidir el compromiso calidad/memoria.
- Inferencia de alto rendimiento en contexto largo: con 175 tok/s a 4M de contexto en una RTX 3090, es utilizable para generacion de resumenes o continuaciones sobre corpus masivos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a METRICS.md y al dataset MuThetaLabs/open-eval-receipts para las tablas completas de evaluacion, pero los valores numericos no aparecen en la informacion facilitada. Los unicos datos cuantitativos de rendimiento documentados son:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de decodificacion | 175 tok/s | RTX 3090 de 250 W, contexto de 4M, decodificacion especulativa DFlash2 |
| Contexto maximo verificado | 3,2M tokens | RTX 3090 de 250 W, needle recall exacto |
| Reduccion de tokens de pensamiento | Aproximadamente la mitad en preguntas de razonamiento dificiles | Niveles de mayor precision frente a niveles inferiores |

## Requisitos de hardware

- VRAM estimada para inferencia segun el paquete: Ultra 15,5 GB, Pro 11,7 GB, Balanced 9,8 GB y Lite 8,0 GB; a estos valores hay que sumar el estado KV, el GGUF nativo Q8_0 de referencia, el `mmproj-BF16.gguf` para vision y el drafter DFlash2 `.vxdf`.
- GPUs recomendadas por nivel: 24 GB o mas (RTX 4090, RTX 3090, A100, H100) para Ultra y Pro; 16 GB para Balanced; 8 a 12 GB para Lite.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con Ultra/Pro, y en GPUs de 8 a 16 GB con Lite y Balanced. La model card verifica ademas ejecucion en una RTX 3090 de 250 W, un portatil de 80 W y un Mac Mini de 16 GB.
- Opciones de despliegue: Haro Engine (`haro-server`), servidor HTTP en `127.0.0.1:8080` segun el ejemplo de arranque; requiere el archivo `config.json` y los ficheros complementarios (`mmproj-BF16.gguf`, drafter `qwen4_dflash2_5l.vxdf`). No se documentan vLLM, llama.cpp, Ollama ni TGI para el formato `.mih`; el linaje de runtime citado incluye llama.cpp/ggml y Strata.
- Latencia y throughput: 175 tok/s a 4M de contexto en RTX 3090 con DFlash2; no se proporcionan cifras de latencia por token ni de throughput en el resto de configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato y despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Mih (este) | 35B / 3B | Hasta 4M | `.mih` + Haro Engine + GGUF base | Apache-2.0 | 53 descargas, 12 likes, repo de 71,5 GB |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | Pesos del modelo base | Apache-2.0 | Modelo base publico en Hugging Face |
| Alternativas MoE de ~30-35B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks ni de specs verificadas de otros modelos MoE del mismo rango en la informacion proporcionada; la unica referencia directa y verificable es el modelo base Qwen/Qwen4-35B-A3B, del que este repositorio es una cuantizacion.

## Limitaciones y advertencias

- Dependencia de un runtime especifico: los pesos `.mih` estan pensados para Haro Engine y no se documenta compatibilidad con vLLM, llama.cpp, Ollama u otros servidores; el despliegue exige ademas archivos auxiliares (GGUF nativo, `mmproj-BF16.gguf`, drafter `.vxdf`).
- Perdida de fidelidad por cuantizacion: los niveles Balanced y Lite reducen el tamano a 9,8 GB y 8,0 GB respectivamente; la propia model card indica que la precision afecta tanto a la puntuacion como al numero de tokens de pensamiento generados.
- Contexto maximo dependiente del motor: alcanzar 4M de tokens requiere el paginado de KV de Haro Engine; el ejemplo de arranque fija `--max-context 1048576` y `--max-tokens 131072`, por lo que el limite practico depende de la configuracion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fiabilidad ni de tasas de alucinacion; al ser un modelo base sin informacion de alineamiento, el riesgo debe asumirse como no caracterizado.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Sesgos: no hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.
- Adopcion temprana: 53 descargas y 12 likes; el proyecto no tiene historial de uso en produccion ni versionado estable documentado.
- Licencia: Apache-2.0 permite uso comercial, pero las condiciones de las dependencias del runtime (Haro Engine, codec Mih, drafter DFlash2 y lineage FITQ 2.0) deben verificarse por separado en sus respectivos repositorios.

## Enlaces

- Hugging Face: https://huggingface.co/MuThetaLabs/Qwen4-35B-A3B-Mih
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Haro Engine: https://github.com/MuThetaLabs/haro
- Codec Mih: https://github.com/MuThetaLabs/mih
- Calculadora de capacidad de memoria: https://huggingface.co/spaces/MuThetaLabs/haro-capacity-calculator
- Recibos de evaluacion abiertos: https://huggingface.co/datasets/MuThetaLabs/open-eval-receipts
- Metricas detalladas (METRICS.md): https://huggingface.co/MuThetaLabs/Qwen4-35B-A3B-Mih/blob/main/METRICS.md
