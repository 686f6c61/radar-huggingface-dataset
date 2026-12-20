# kusuriya-labs/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw

## Resumen

Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw es una cuantización de precisión mixta (EXL3 a 3,05 bits por peso, con embeddings en int8_w32) del modelo Swift 1.5 Qwen3.8-Flash-Next en su variante "heretic v2", un finetune del modelo base ukisai/Swift1.5-Qwen3.8-Flash-Next. Lo publica el usuario kusuriya-labs y está pensado para ejecutarse con el motor de inferencia shelf, con soporte explícito de ROCm, y mantiene la torre de visión en precisión original (987 tensores) para entrada de imagen y texto.

El modelo es de arquitectura MoE con recuperación n-gram/PLE (tablas de búsqueda ngram4, familia qwen4exp), y la variante "heretic" es un ajuste orientado a eliminar rechazos (abliterated/uncensored) manteniendo el rendimiento de razonamiento. La cuantización reduce el peso total a unos 74 GiB repartidos en 7 shards de pesos más 16 shards de tablas n-gram.

Es relevante ahora porque demuestra un pipeline de cuantización agresiva (3,05 bpw) sobre un MoE multimodal con visión intacta, con métricas de fidelidad frente al modelo original (KL de logits de primer token: media 0,0269, mediana 0,0042) y datos de rendimiento por nivel de esfuerzo de razonamiento. Su licencia es restrictiva (Swift Open License v1.0 más Qwen Community License) y el repositorio está "gated".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con recuperación n-gram/PLE, familia qwen4exp; incluye torre de visión |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,05 bpw (cuerpo), int8_w32 (embeddings), bf16 (hyperconnection desde la capa 20, incluido mixer), 5 bits de suelo en attention y shared experts; visión en precisión original |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 (otra; hereda también Qwen Community License) |
| Formato de pesos | safetensors (7 shards de modelo + 16 shards de tablas n-gram; ~74 GiB totales) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con mecanismo de recuperación n-gram/PLE (tablas de búsqueda de perfil ngram4, familia qwen4exp) y capacidad multimodal: acepta imagen y texto (pipeline image-text-to-text) gracias a una torre de visión que en esta cuantización se conserva en precisión original (987 tensores de visión). La variante "heretic v2" es un finetune del modelo base orientado a reducir rechazos (etiquetas abliterated, uncensored), con adaptadores fusionados cuyo origen se documenta en BAKE_PROVENANCE.txt.

La cuantización se realizó con la herramienta shelf_quantize.py convert del repositorio shelf, con calibración sobre un corpus de 250 filas × 2048 columnas y semilla 0. El cuerpo principal se cuantiza a 3,05 bpw en formato EXL3, los embeddings a int8_w32, y las capas de hyperconnection (a partir de la capa 20, incluido el mixer) permanecen en bf16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El modelo expone niveles de esfuerzo de razonamiento (xhigh, medium, low) con etiquetas think.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (xhigh, medium, low), medidos por número de tokens de razonamiento.
- Entrada multimodal imagen-texto: la torre de visión se mantiene en precisión original, por lo que admite prompts con imagen.
- Razonamiento matemático y de dominio científico (medido en GPQA-Diamond).
- Reducción de rechazos: en las pruebas del autor, 0 rechazos sobre 50 y 136 prompts dañinos (juicio estricto, con y sin razonamiento) y 0 rechazos excesivos sobre 24 prompts inocuos.
- Conversación multi-turno (etiqueta conversational).
- Multilingüe limitado a inglés y chino; incluye plantilla de chat específica para chino tradicional (zh_tw.jinja).
- Compatible con endpoints (etiqueta endpoints_compatible) y con el motor shelf sobre ROCm.
- No se documenta soporte de tool calling, function calling ni uso agéntico en la información disponible.

## Casos de uso

- Evaluación de cuantizaciones agresivas en MoE multimodales: usar el modelo para medir la degradación de calidad frente al BF16 original mediante la KL de logits de primer token (media 0,0269, mediana 0,0042) y comparar curvas de rendimiento por esfuerzo de razonamiento.
- Razonamiento científico y técnico de alto esfuerzo: en modo xhigh alcanza 87,07 % en GPQA-Diamond con una media de 8.817 tokens de razonamiento, adecuado para análisis de problemas complejos donde la latencia no es crítica.
- Despliegue en clústeres AMD con ROCm: el modelo está etiquetado para ROCm y el motor shelf, lo que permite servir inferencia en GPUs AMD sin conversión adicional.
- Aplicaciones de visión y lenguaje: al conservar la torre de visión en precisión original, sirve para tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados en inglés y chino.
- Investigación sobre alineación y rechazos: la variante heretic con 0 rechazos en prompts dañinos permite estudiar el comportamiento de modelos sin filtros de seguridad en entornos controlados, con las advertencias legales correspondientes.
- Prototipado con presupuesto de memoria ajustado: con 3,05 bpw y ~74 GiB totales, es una opción para probar un MoE multimodal grande en hardware donde la versión BF16 no cabría, aceptando la pérdida de precisión documentada.
- Generación de texto en chino tradicional: la plantilla zh_tw.jinja facilita conversaciones en ese idioma dentro del soporte zh del modelo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (GPQA-Diamond, razonamiento activado, 5 semillas agrupadas, 990 ejecuciones por nivel):

| Nivel de esfuerzo | GPQA-Diamond | Tokens de razonamiento (media) |
|---|---|---|
| xhigh | 87,07 % | 8.817 |
| medium | 81,31 % | 2.770 |
| low | 83,43 % | 3.041 |

Fidelidad frente al modelo upstream: KL de logits de primer token con media 0,0269 y mediana 0,0042. Tasa de rechazo: 0 sobre 50 y 136 prompts dañinos (juicio estricto, con y sin razonamiento); 0 rechazos excesivos sobre 24 prompts inocuos.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 78,7 GB; peso total de los ficheros del modelo: aproximadamente 74 GiB (7 shards de modelo más 16 shards de tablas n-gram).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (~74 GiB) se necesita al menos un dispositivo o conjunto con capacidad superior a esa cifra más overhead de activaciones y caché KV, que no está documentado.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está etiquetado para ROCm, lo que apunta a GPUs AMD (modelos concretos no especificados).
- ¿Cabe en GPU de consumo? No disponible; con ~74 GiB de pesos no cabe en GPUs de consumo individuales típicas (24 GB), salvo reparto en múltiples dispositivos, extremo no documentado.
- Opciones de despliegue: motor shelf (repositorio github.com/kusuriya-labs/shelf), con conversión mediante tools/quantize/shelf_quantize.py convert; etiqueta endpoints_compatible; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conocen los tokens de razonamiento medios por nivel de esfuerzo (2.770 a 8.817), que condicionan la latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Swift1.5-Qwen3.8-Flash-Next Heretic EXL3) | MoE multimodal, finetune heretic | EXL3 3,05 bpw + int8_w32 | no disponible | GPQA-Diamond 87,07 % (xhigh) | swift-open-license-1.0 + Qwen Community License | Hugging Face, gated |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | MoE multimodal | BF16 (upstream) | no disponible | no disponible | swift-open-license-1.0 | Hugging Face |
| Qwen3.8-Flash-Next (referencia de familia) | MoE multimodal | no disponible | no disponible | no disponible | Qwen Community License | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada para establecer una comparativa cuantitativa más allá del propio modelo base y la referencia de familia.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina deliberadamente los rechazos ante prompts dañinos (0 rechazos en 50 y 136 prompts de prueba), lo que implica riesgo de generar contenido dañino o inapropiado; no es apto para despliegue orientado a público general sin filtros externos.
- Sesgos conocidos: no disponibles; al ser un finetune heretic sobre un modelo Qwen, puede heredar sesgos del modelo base, no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; la cuantización a 3,05 bpw introduce degradación medida frente al upstream (KL media 0,0269), que puede afectar a la fiabilidad en tareas sensibles.
- Limitaciones de idioma: solo inglés y chino (con plantilla específica para chino tradicional); no se documenta soporte de español.
- Restricciones de licencia: swift-open-license-1.0 más Qwen Community License; el uso comercial está sujeto a ambas licencias, que deben revisarse antes de producción.
- Repositorio "gated": requiere solicitud de acceso en Hugging Face.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Dependencia del motor shelf y de ROCm: no hay documentación de compatibilidad con los motores de inferencia más habituales (vLLM, llama.cpp, TGI), lo que limita las opciones de despliegue.
- Calibración de la cuantización sobre un corpus pequeño (250 filas × 2048 columnas, semilla 0): la fidelidad puede variar en dominios alejados del corpus de calibración.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Fecha de creación del repositorio: 2026-12-20; con 0 descargas y 1 like, es un modelo reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor de inferencia shelf: https://github.com/kusuriya-labs/shelf
