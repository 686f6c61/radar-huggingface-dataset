# mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF es la version cuantizada en formato GGUF del modelo OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic, publicada por el cuantizador mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B), derivado de la familia Qwen4 y ajustado para japones e ingles. El modelo base ha sido modificado con tecnicas de "abliteration" o decensoring (etiquetas heretic, uncensored, decensored, abliterated) para reducir los rechazos del modelo en dominios sensibles.

La relevancia de esta publicacion radica en que ofrece cuantizaciones GGUF listas para usar en llama.cpp y otros motores compatibles, con tamanos que van desde 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0), lo que permite desplegar un MoE de 35B en hardware de consumo de gama alta o en servidores con una o dos GPU. Ademas, incluye ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que indica soporte de entrada multimodal en el modelo base.

El repositorio tiene 3.602 descargas y 4 likes en el momento de la consulta, fue creado y actualizado el 13 de diciembre de 2026, y se distribuye bajo licencia Apache 2.0. No se dispone de pipeline declarado ni de resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; derivado de Qwen4 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16; versiones i1 (imatrix) en repo separado |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |
| Tamano del repositorio | 413,0 GB |
| Libreria | transformers |
| Modelo base | OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta configuracion permite un coste computacional por token similar al de un modelo denso de 3B, manteniendo la capacidad representacional de un modelo de 35B. Los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, cifra que puede incluir componentes adicionales como el proyector multimodal o embeddings; no se dispone de desglose detallado.

El modelo base ha sido sometido a un proceso de "abliteration" o decensoring, orientado a eliminar o reducir los mecanismos de rechazo aprendidos durante el ajuste por alineamiento. Se desconoce el numero de tokens de entrenamiento, la composicion del dataset y si hubo fases de RLHF, DPO u otras tecnicas de alineamiento en el modelo original. Tampoco se dispone de informacion sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.) en la documentacion proporcionada. La presencia de ficheros mmproj sugiere que el modelo base incorpora un proyector multimodal para entrada de imagenes, aunque no se detallan las capacidades exactas.

## Capacidades

- Generacion de texto conversacional en japones e ingles, segun los idiomas declarados.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen, aunque no se documentan explicitamente en la informacion disponible.
- Entrada multimodal: los ficheros mmproj-Q8_0 y mmproj-f16 indican soporte de vision en el modelo base, si bien no se especifica el tipo de entradas admitidas.
- Modo conversacional: el pipeline no esta declarado, pero las etiquetas incluyen "conversational" y "endpoints_compatible".
- Comportamiento decensored: el ajuste heretic/abliterated reduce los rechazos del modelo en dominios sensibles, lo que puede ser relevante para investigacion y aplicaciones que requieran menor filtrado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a japones e ingles segun los metadatos.

## Casos de uso

- Asistentes conversacionales en japones: el modelo puede gestionar dialogos multi-turno en japones e ingles gracias a su entrenamiento especifico en estos idiomas, siendo adecuado para productos dirigidos al mercado japones.
- Investigacion sobre alineamiento y seguridad: la variante decensored permite estudiar el comportamiento de modelos sin mecanismos de rechazo, util para analisis de sesgos, jailbreaks y robustez.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar un MoE de 35B en equipos con 48 GB de VRAM o en configuraciones con descarga parcial a RAM mediante llama.cpp.
- Procesamiento de documentos con imagenes: si el proyector multimodal funciona segun lo esperado, el modelo puede emplearse para tareas de comprension de documentos escaneados o capturas con texto en japones.
- Generacion de codigo y asistencia tecnica: aunque no se documenta explicitamente, la familia Qwen suele incluir capacidades de codigo; el modelo puede integrarse en entornos de desarrollo para autocompletado y explicacion de codigo.
- Prototipado rapido con Ollama o llama.cpp: al estar en formato GGUF con multiples cuantizaciones, es adecuado para pruebas locales sin necesidad de infraestructura de GPU de datacenter.
- Fine-tuning posterior: el modelo base en safetensors (OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic) puede servir como punto de partida para ajustes especificos en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero, sin contar overhead de contexto):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB
  - Q3_K_M: 29,6 GB
  - Q3_K_L: 31,0 GB
  - IQ4_XS: 31,8 GB
  - Q4_K_S: 35,3 GB
  - Q4_K_M: 36,7 GB
  - Q5_K_S: 40,8 GB
  - Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
  - mmproj-Q8_0: 0,7 GB; mmproj-f16: 1,0 GB (solo si se usa vision)
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4 requieren al menos 40-48 GB de VRAM agregada, lo que apunta a A100 40/80 GB, H100, RTX A6000 (48 GB) o configuraciones multi-GPU.
- Cabe en GPU de consumo: las cuantizaciones Q2_K a Q3_K_L (25,7-31,0 GB) pueden caber en RTX 4090 (24 GB) solo con descarga parcial a RAM; en RTX 5090 o GPUs con 32 GB serian mas viables. No se confirma compatibilidad exacta.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio y otros motores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa; para ellos habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Decensored, ja/en, multimodal |
| OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-i1-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas, mayor calidad |
| Qwen4-35B-A3B (original, si existe) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | No confirmado en la informacion proporcionada |

No se dispone de datos de benchmarks ni de contexto para realizar una comparativa cuantitativa con alternativas de la misma categoria. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el proceso de abliteration puede alterar el comportamiento del modelo en dominios sensibles y aumentar la probabilidad de respuestas inapropiadas o no seguras.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Limitaciones de contexto e idioma: solo se declaran japones e ingles; el rendimiento en castellano u otros idiomas no esta garantizado. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base ha sido modificado con tecnicas de decensoring; el usuario debe evaluar el cumplimiento normativo y etico en su jurisdiccion.
- Caveats para produccion: el modelo no tiene pipeline declarado ni benchmarks publicados; el tamano del repositorio (413 GB) implica costes de almacenamiento y descarga considerables. Las cuantizaciones Q2 y Q3 pueden degradar significativamente la calidad.
- El modelo base pertenece a una familia (Qwen4) cuya existencia y especificaciones no se confirman en la informacion proporcionada; conviene verificar la procedencia antes de usarlo en produccion.
- La presencia de etiquetas "heretic" y "abliterated" sugiere que el modelo puede no seguir las politicas de seguridad habituales; no se recomienda su uso en aplicaciones orientadas al publico general sin filtros adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
