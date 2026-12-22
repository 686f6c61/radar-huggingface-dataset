# Carangueijo-Labs/Carangas-2B-MLX-8bit

## Resumen

Carangas-2B-MLX-8bit es una build cuantizada a 8 bits en formato MLX del modelo base Carangueijo-Labs/Carangas-2B, publicada por Carangueijo-Labs. Está diseñada específicamente para ejecutarse en Apple Silicon (M1, M2, M3 y M4) mediante la librería `mlx-lm`, lo que permite inferencia local en Mac sin necesidad de GPU dedicada. El modelo base pertenece a la familia arquitectónica `qwen3_5` según las etiquetas del repositorio, con 2.000 millones de parámetros nominales y soporte para portugués (incluido pt-br) e inglés.

La relevancia de esta build radica en que ofrece una alternativa de despliegue ligero para entornos Apple, con un tamaño de repositorio de 2,0 GB y licencia Apache-2.0, lo que facilita su uso tanto en investigación como en productos comerciales. No obstante, la model card advierte explícitamente de que los benchmarks publicados para el modelo base en BF16 no representan el rendimiento de esta versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen3_5`, segun etiquetas del repo) |
| Parametros totales | 2B (nominal, segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Portugues (pt, pt-br), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Carangas-2B mas alla de la etiqueta `qwen3_5`, que sugiere una arquitectura transformer de la familia Qwen 3.5. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta build concreta es una cuantizacion a 8 bits del modelo base realizada con MLX, orientada a la ejecucion en Apple Silicon.

La unica innovacion tecnica documentada en esta ficha es el propio proceso de cuantizacion MLX a 8 bits, que reduce el peso del modelo a 2,0 GB en disco para hacer viable su carga en memoria unificada de chips Apple. No se han publicado detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones en la informacion proporcionada.

## Capacidades

- Generacion de texto en portugues (incluido portugues de Brasil) e ingles.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen 3.5, aunque no documentadas explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a portugues e ingles segun las etiquetas del repositorio.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio en macOS: el modelo se integra con `mlx-lm` mediante `mlx_lm.chat` y puede ejecutarse en local en un Mac con chip M1 o superior, ofreciendo un asistente conversacional en portugues o ingles sin dependencia de la nube.
- Prototipado rapido de aplicaciones NLP en portugues: desarrolladores que necesiten un modelo ligero para tareas de generacion de texto en pt-br pueden cargarlo en memoria unificada y iterar sin costes de API.
- Generacion de texto en entornos con privacidad estricta: al ejecutarse completamente en local en Apple Silicon, es adecuado para procesar documentos sensibles en portugues que no pueden salir del dispositivo.
- Educacion e investigacion: util como modelo de referencia para estudiar tecnicas de cuantizacion MLX a 8 bits y comparar rendimiento frente al modelo base en BF16.
- Chatbot de bajo coste para sitios web o herramientas internas: con 2 GB de peso, puede desplegarse en un Mac mini como backend de un servicio conversacional en portugues.
- Traduccion y resumen portugues-ingles: el soporte bilingue permite tareas basicas de traduccion y resumen de documentos entre ambos idiomas, aunque sin garantias de calidad publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base Carangueijo-Labs/Carangas-2B para benchmarks completos en BF16 y advierte de que esas puntuaciones no representan el rendimiento de esta build cuantizada a 8 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB de peso en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda al menos 8 GB de RAM unificada para dejar margen al sistema y al contexto.
- GPU recomendadas: chips Apple M1, M2, M3 o M4 (requisito explicito de la build MLX). No es compatible con GPU NVIDIA o AMD en su forma actual.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon; no aplica a GPUs consumer de NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.chat --model Carangueijo-Labs/Carangas-2B-MLX-8bit`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para esta build.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Carangas-2B-MLX-8bit | 2B (nominal) | no disponible | Apache-2.0 | MLX 8-bit / Apple Silicon |
| Carangueijo-Labs/Carangas-2B (base) | 2B (nominal) | no disponible | Apache-2.0 | BF16 / multiplataforma |
| Qwen 2.5 1.5B Instruct | 1.5B | 32K (segun documentacion publica de Qwen) | Apache-2.0 | safetensors / GGUF / multiplataforma |
| Llama 3.2 1B Instruct | 1.2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors / GGUF / multiplataforma |

La comparativa se limita a datos publicos de los modelos alternativos; no hay benchmarks del modelo evaluado que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- La model card advierte explicitamente de que los benchmarks en BF16 del modelo base no representan el rendimiento de esta version cuantizada a 8 bits.
- El recuento de parametros de 2B es nominal y no ha sido verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El soporte linguistico se limita a portugues e ingles; no hay evidencia de capacidades en castellano u otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking, por lo que no deben asumirse en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la ficha del modelo base por si existen condiciones adicionales.
- El modelo solo es ejecutable en Apple Silicon mediante MLX; no hay builds oficiales documentadas para otras plataformas en esta ficha.
- Al ser un modelo de 2B, es esperable un riesgo de alucinacion superior al de modelos de mayor tamano, aunque no se han publicado evaluaciones especificas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-2B-MLX-8bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-2B
