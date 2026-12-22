# mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF

## Resumen

Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1, que a su vez deriva del Moonlight-16B-A3B-Instruct de Moonshot AI. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 15.960.110.208 parametros totales (aproximadamente 16B) y 3B parametros activos por token, orientado a tareas conversacionales e instrucciones en ingles. La variante OBLITERATED es una version "abliterated", es decir, con las direcciones de rechazo eliminadas mediante tecnicas de abliteration, lo que modifica el comportamiento de seguridad del modelo original.

La relevancia de esta ficha radica en que combina dos factores practicos: por un lado, el formato GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o motores compatibles; por otro, la cuantizacion con imatrix (etiquetada como i1) ofrece un rango amplio de niveles de compresion, desde IQ1_S (5,2 GB) hasta Q6_K (tamano no listado en el extracto), lo que facilita el despliegue en GPUs con VRAM limitada. El repositorio ocupa 197,5 GB en total y acumula 11.262 descargas, lo que indica un uso activo de la comunidad.

Es importante senalar que la licencia declarada en los metadatos del Hub es "other", mientras que la model card indica "mit" con un enlace a la licencia del modelo base de MoonshotAI. Esta discrepancia debe verificarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y dimensiones no disponibles |
| Parametros totales | 15.960.110.208 (aproximadamente 16B) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_1 y superiores (Q5, Q6, Q8 segun lista de quants del autor) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | "other" en metadatos del Hub; la model card declara MIT con enlace a la licencia de MoonshotAI |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente, Moonlight-16B-A3B-Instruct, es un transformer con arquitectura Mixture-of-Experts: de los aproximadamente 16B parametros totales, solo unos 3B se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La variante OBLITERATED aplica tecnicas de abliteration sobre el modelo instruct original, un procedimiento que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones, alterando el comportamiento de seguridad sin reentrenar desde cero.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el modelo original. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion i1 se genero con un fichero imatrix (0,2 GB) para mejorar la calidad de los quants de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a instrucciones.
- Razonamiento y generacion de codigo: capacidades inferidas por la naturaleza instruct del modelo base, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: comportamiento "abliterated", es decir, con las direcciones de rechazo eliminadas, lo que reduce las negativas del modelo a ciertas peticiones.

## Casos de uso

- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF desde IQ1_S (5,2 GB) hasta Q4_K_S (9,8 GB), el modelo puede ejecutarse en GPUs consumer como una RTX 3060 de 12 GB o una RTX 4090, usando llama.cpp u Ollama, para prototipado de asistentes conversacionales en ingles.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el efecto de eliminar las direcciones de rechazo en el comportamiento del modelo, comparando respuestas antes y despues de la abliteration en tareas sensibles.
- Evaluacion de cuantizaciones: el amplio rango de quants i1 (con y sin imatrix) permite medir el impacto de la compresion en calidad y velocidad, util para decidir el punto de equilibrio en produccion.
- Asistencia conversacional en ingles para entornos con recursos limitados: el modelo MoE con 3B parametros activos ofrece un coste de inferencia menor que un denso de 16B, adecuado para chatbots de bajo trafico en servidores modestos.
- Generacion de texto en pipelines de CI/CD: mediante integracion con llama.cpp o servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere compatibilidad), se puede usar para tareas de resumen o generacion de documentacion tecnica en ingles.
- Experimentacion con tecnicas de cuantizacion: el fichero imatrix incluido (0,2 GB) permite a desarrolladores generar sus propias cuantizaciones personalizadas con niveles de precision ajustados a su hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 5,2 GB (IQ1_S) hasta 9,8 GB (Q4_K_S) para los quants listados; los quants superiores (Q5, Q6, Q8) requieren mas VRAM, no detallada en el extracto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones medias; A100 o H100 para el modelo en BF16 completo (aproximadamente 32 GB de pesos).
- Cabe en GPU consumer: si, en GPUs con 8-12 GB de VRAM usando cuantizaciones IQ3 a Q4_K_S; las cuantizaciones IQ1 e IQ2 (5,2-6,7 GB) caben en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de OpenAI (el tag endpoints_compatible lo indica); vLLM y TGI no estan confirmados para este formato GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF (este) | 16B totales / 3B activos | no disponible | other / MIT (segun model card) | GGUF | Variante abliterated, cuantizada con imatrix |
| Moonlight-16B-A3B-Instruct (original, MoonshotAI) | 16B totales / 3B activos | no disponible | MIT (segun enlace de licencia) | safetensors | Modelo base sin abliteration |
| OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1 | 16B totales / 3B activos | no disponible | no disponible | safetensors (BF16) | Version abliterated sin cuantizar |
| mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF | 16B totales / 3B activos | no disponible | other / MIT | GGUF | Quants estaticos, sin imatrix |

## Limitaciones y advertencias

- La abliteration elimina las direcciones de rechazo, lo que puede provocar que el modelo genere contenido que el modelo original rechazaria; no es adecuado para aplicaciones donde se requieran salvaguardas de seguridad estrictas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad en la informacion disponible; como todo modelo de lenguaje, puede inventar datos.
- Limitacion de idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones largas sin consultar la documentacion del modelo base.
- Discrepancia de licencia: los metadatos del Hub indican "other" mientras la model card declara MIT; es imprescindible verificar la licencia real antes de uso comercial.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, Q2_K_S) tienen calidad degradada segun las notas del propio autor ("for the desperate", "very low quality").
- El repositorio ocupa 197,5 GB, lo que requiere espacio en disco considerable si se descargan todos los quants.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Modelo base (OBLITERATUS): https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1
- Modelo original (MoonshotAI): https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia del modelo original: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Quants estaticos: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
