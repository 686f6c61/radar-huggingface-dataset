# mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF

## Resumen

Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo base PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS. Se trata de una variante "abliterated" y "uncensored" de un modelo Qwen4 de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), disenada para reducir los rechazos (refusal reduction) del modelo original.

El modelo base declara capacidades multimodales (vision) y de generacion de texto, con etiquetas que indican soporte de llama.cpp y endpoints compatibles. Esta publicacion concreta ofrece cuantizaciones con imatrix (denominadas i1) en un rango muy amplio de precisiones, desde IQ1_S (20,1 GB) hasta Q6_K y superiores, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores.

Su relevancia radica en que combina una arquitectura MoE eficiente (pocos parametros activos por token) con una ventana de contexto y capacidades multimodales, y en que la variante abliterated elimina los mecanismos de rechazo, algo relevante para investigadores que estudian el comportamiento de modelos sin alineamiento restrictivo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal |
| Parametros totales | 56.376.690.560 (metadatos del Hub; la nomenclatura del nombre indica 35B) |
| Parametros activos | ~3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) de tipo transformer, con capacidades multimodales (etiqueta "multimodal" y mencion explicita a que es un modelo de vision con ficheros mmproj en el repositorio estatico). La nomenclatura "35B-A3B" indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, lo que sugiere que el conteo real puede incluir componentes adicionales (posiblemente el proyector multimodal u otras capas).

El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y se presenta como "uncensored" con "refusal-reduction". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las cuantizaciones publicadas por mradermacher emplean imatrix (importance matrix) para mejorar la calidad de las precisiones bajas, y se ofrecen tanto cuantizaciones estaticas (en repositorio separado) como i1.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (heredadas del modelo Qwen4 base, aunque no se detallan benchmarks).
- Capacidades multimodales: el modelo es de vision, con ficheros mmproj disponibles en el repositorio estatico.
- Reduccion de rechazos: la variante abliterated/uncensored responde a peticiones que el modelo original rechazaria.
- Compatibilidad con llama.cpp y endpoints compatibles (etiquetas del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando con el modelo base sin modificar.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (22-31 GB) permiten ejecutar el modelo en GPUs de 24-32 GB (RTX 3090/4090) con llama.cpp, algo inviable con el modelo en bf16.
- Generacion de texto en ingles en entornos locales: con cuantizaciones Q4_K_M (~35-40 GB) se obtiene un equilibrio calidad/tamano para uso conversacional en una sola GPU de 48 GB o en configuraciones multi-GPU.
- Procesamiento de imagenes y texto (vision): usando los ficheros mmproj del repositorio estatico, el modelo puede describir imagenes y responder preguntas visuales, util para prototipos de analisis de documentos o capturas.
- Evaluacion de cuantizaciones: el amplio rango de quants (de IQ1_S a Q6_K) permite medir el impacto de la precision en la calidad de un modelo MoE multimodal, util para decidir el punto de despliegue optimo.
- Fine-tuning o experimentacion con MoE: al ser un MoE con pocos parametros activos, es adecuado para experimentos de eficiencia computacional y para comparar el comportamiento de variantes abliterated frente a las alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF): desde ~20 GB (IQ1_S) hasta ~40-45 GB (Q6_K) o mas en precisiones superiores; las cuantizaciones Q4_K_M suelen rondar 35-38 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para precisiones altas; RTX 3090/4090 (24 GB) solo con cuantizaciones IQ2/IQ3; RTX A6000 (48 GB) para Q4/Q5.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones IQ1/IQ2/IQ3 (20-31 GB), con perdida de calidad en las mas bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y servidores compatibles con endpoints; el modelo base en transformers/bf16.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF (este) | 56,4B totales (metadatos), ~3B activos | no disponible | Apache 2.0 | GGUF (i1) | Variante abliterated/uncensored, multimodal |
| PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS (base) | 56,4B totales | no disponible | Apache 2.0 | safetensors/bf16 | Modelo base sin cuantizar |
| mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF (estatico) | 56,4B totales | no disponible | Apache 2.0 | GGUF (estatico) | Mismas cuantizaciones sin imatrix, incluye mmproj |
| Modelos Qwen4 MoE no abliterated | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration y el etiquetado "uncensored" implican que el modelo puede generar contenido que modelos alineados rechazarian; esto supone riesgos para uso en produccion sin filtros adicionales.
- Sesgos conocidos: no disponibles, pero al ser un modelo entrenado principalmente en ingles, el sesgo linguistico y cultural hacia el ingles es probable.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las cuantizaciones de muy baja precision (IQ1/IQ2) degradan la calidad y aumentan el riesgo de salidas incoherentes.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la variante abliterated pueden tener implicaciones legales o eticas segun el uso; se recomienda revisar la licencia del modelo base.
- Caveat para produccion: el repositorio ocupa 687,6 GB por la multitud de cuantizaciones; conviene descargar solo el fichero necesario. Las cuantizaciones IQ1_S/IQ1_M estan marcadas por el autor como "for the desperate" y "mostly desperate", con calidad muy baja.
- El modelo es multimodal y requiere ficheros mmproj (en el repositorio estatico) para las capacidades de vision; sin ellos, solo funciona como modelo de texto.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF
- Modelo base: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
