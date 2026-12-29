# mradermacher/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed-GGUF

## Resumen
Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed-GGUF es una cuantizacion GGUF realizada por mradermacher sobre el modelo nicoboss/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed. Se trata de un derivado "abliterated" (sin las capas de rechazo habituales) del Mistral Small 3.2 24B Instruct de junio de 2025, con el ajuste posterior de Huihui y una correccion de compatibilidad con llama.cpp. El modelo base cuenta con 23.572.403.200 parametros y se distribuye bajo licencia Apache 2.0.

Resuelve el problema de ejecutar un modelo de 24B en local en formatos comprimidos y con comportamiento menos restrictivo, manteniendo un rendimiento conversacional multilingue. Es relevante ahora porque Mistral Small 3.2 es un referente abierto en la franja de 24B y esta cuantizacion cubre desde Q2_K (9,0 GB) hasta Q8_0 (25,2 GB), ademas de suplementos multimodales mmproj.

La ficha documenta las versiones GGUF proporcionadas por mradermacher, con indicaciones de uso a traves de llama.cpp y compatibilidad con endpoints. No se dispone de datos de entrenamiento ni de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Mistral Small 3.2 24B; los metadatos no especifican tipo) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0; cuantizaciones imatrix/weighted disponibles en la variante i1-GGUF |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con suplementos multimodales mmproj) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base ni del derivado abliterated. Se trata de una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) del modelo nicoboss/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed, que a su vez deriva de Mistral Small 3.2 24B Instruct 2506 con una modificacion "abliterated" (tecnica que elimina direcciones de rechazo en los pesos) y un ajuste de compatibilidad con llama.cpp.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del proceso de entrenamiento. Los metadatos indican los tags abliterated y uncensored, y que existe una version con cuantizaciones weighted/imatrix en el repositorio i1-GGUF.

## Capacidades
- Generacion de texto conversacional en 24 idiomas (entre ellos espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali).
- Comportamiento "abliterated": reduce los rechazos del modelo base, orientado a casos de uso sin censura.
- Soporte multimodal: el repositorio incluye suplementos mmproj (f16 y Q8_0) compatibles con llama.cpp para entrada de imagen.
- Uso conversacional y compatible con endpoints (tag endpoints_compatible).
- Capacidades especificas de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso
- Ejecucion local en portatil o estacion de trabajo: con cuantizaciones Q4_K_S (13,6 GB) o Q4_K_M (14,4 GB) el modelo cabe en GPU de consumo de 16 GB o en configuraciones con offload parcial a CPU mediante llama.cpp.
- Procesamiento de documentos con imagenes: los suplementos mmproj permiten usar el modelo como asistente multimodal ligero para describir o extraer informacion de imagenes en entornos locales.
- Atencion al cliente multilingue: los 24 idiomas soportados permiten desplegar conversaciones en espanol, ingles, frances, aleman, etc., sin modelo adicional.
- Generacion de contenido sin restricciones editoriales: el ajuste abliterated lo hace adecuado para investigacion sobre comportamiento de modelos, auditoria de rechazos o redaccion creativa en dominios donde el modelo base es restrictivo.
- Servidores de bajo coste: los formatos Q5_K_M (16,9 GB) y Q6_K (19,4 GB) permiten servir el modelo en GPU de 24 GB (RTX 4090, A10, A5000) con llama.cpp o vLLM (segun soporte GGUF).
- Prototipado rapido en investigacion: descarga directa de GGUF y ejecucion con llama.cpp/Ollama sin conversion, con 41.256 descargas registradas en el repositorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada segun cuantizacion: Q2_K 9,0 GB; Q3_K_S 10,5 GB; Q3_K_M 11,6 GB; Q3_K_L 12,5 GB; IQ4_XS 13,0 GB; Q4_K_S 13,6 GB; Q4_K_M 14,4 GB; Q5_K_S 16,4 GB; Q5_K_M 16,9 GB; Q6_K 19,4 GB; Q8_0 25,2 GB. Anadir entre 0,6 GB (mmproj Q8_0) y 1,0 GB (mmproj f16) si se usa vision.
- GPU recomendadas: A100/H100 para Q8_0 o servicio concurrente; RTX 4090 (24 GB) para Q5_K_M/Q6_K; RTX 3090/4080 (16-24 GB) para Q4_K_M; GTX 4060 Ti 16 GB para Q4_K_S.
- Cabe en GPU de consumo: si, en modelos de 16 GB o superiores con cuantizaciones Q4; con 12 GB es necesario offload parcial a CPU.
- Opciones de despliegue: llama.cpp (compatibilidad corregida mediante el ajuste llamacppfixed), Ollama, y servidores compatibles con endpoints; vLLM para GGUF no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (mradermacher GGUF) | 23,57B | No disponible | Apache 2.0 | GGUF en Hugging Face | Abliterated, multimodales mmproj |
| nicoboss/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed | No disponible | No disponible | Apache 2.0 | Pesos base en Hugging Face | Modelo base del que deriva esta cuantizacion |
| Variante i1-GGUF (mradermacher) | 23,57B | No disponible | Apache 2.0 | GGUF imatrix en Hugging Face | Misma familia con cuantizaciones weighted de mayor calidad |
| Mistral Small 3.2 24B Instruct original | 24B | No disponible | Apache 2.0 | Pesos oficiales en Hugging Face | Sin ajuste abliterated; comportamiento alineado con rechazos |

## Limitaciones y advertencias
- El ajuste abliterated elimina las capas de rechazo del modelo base, por lo que aumenta el riesgo de generar contenido sensible, sesgado o potencialmente danino; no es adecuado para despliegues expuestos a usuarios sin moderacion.
- El authors no publica datos de evaluacion del proceso abliterated; no se conoce el impacto real en calidad frente al modelo original.
- Riesgo de alucinacion inherente a modelos de 24B; no hay benchmarks publicados en la informacion disponible que permitan cuantificarlo.
- La cuantizacion introduce perdida de calidad respecto a los pesos originales; las variantes Q2_K/Q3_K (9-12,5 GB) son las mas afectadas.
- La licencia Apache 2.0 del repositorio cubre la cuantizacion, pero conviene revisar la licencia del modelo base de Mistral y del derivado de Huihui antes de uso comercial.
- El modelo base tiene 24 idiomas declarados; fuera de esa lista el rendimiento puede degradarse.
- Los metadatos de la ficha no confirman capacidades de tool calling ni longitud de contexto; conviene validar ambos antes de integrar en produccion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed-GGUF
- Variante imatrix: https://huggingface.co/mradermacher/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed-i1-GGUF
- Modelo base: https://huggingface.co/nicoboss/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed
- Vista general y lista de descargas: https://hf.tst.eu/model#Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-llamacppfixed-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
