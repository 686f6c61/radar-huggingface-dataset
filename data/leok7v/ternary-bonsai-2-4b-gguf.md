# leok7v/Ternary-Bonsai-2-4B-gguf

## Resumen
Ternary Bonsai 2 4B es un modelo multimodal de 4.000 millones de parametros con pesos ternarios, desarrollado originalmente por Prism ML y re-hospedado aqui por leok7v como instantanea fija de un solo archivo. El modelo parte de una base Qwen 3.5 y se distribuye en formato GGUF modificado (extension `.ggxf`) que empaqueta en un unico archivo los pesos de texto, el proyector de vision y la tarjeta de muestreo, evitando que el modelo degrade silenciosamente a solo texto o se muestree de forma incorrecta.

La relevancia de este repositorio es doble: por un lado, preserva los pesos originales bajo licencia Apache 2.0 aunque el repositorio upstream desaparezca o se mueva; por otro, introduce dos mejoras de empaquetado orientadas a inferencia en dispositivo (movil y edge). La primera es el bloque de cuantizacion `PTQ1_0`, que almacena 128 pesos ternarios en 28 bytes (1,75 bits por peso). La segunda es la inclusion de una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa en el propio archivo.

Todos los tensores son byte a byte identicos a los de `prism-ml/Ternary-Bonsai-2-4B-gguf`; no se ha recuantizado ni convertido nada. Los archivos solo se pueden cargar en el runtime ChatOKF, no en lectores GGUF estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen 3.5) con pesos ternarios y cabeza MTP de prediccion multi-token; rotacion Hadamard plegada en los pesos (bloque 512, version 2, cabeza atada) |
| Parametros totales | 4B (aproximadamente, segun el nombre del modelo; el recuento exacto no esta disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: `PTQ1_0` (1,75 bits/peso, 128 pesos en 28 bytes) y `Q2_0`; cabeza MTP en Q8_0; proyector de vision en Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF modificado (`.ggxf`), con alineacion de 16 KB (`general.alignment = 16384`) |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal de aproximadamente 4B de parametros construido sobre una base Qwen 3.5, con pesos ternarios (trits en {-1, 0, +1} con escala FP16 por bloque). El archivo `PTQ1_0` almacena 128 trits en 28 bytes: 24 bytes de cuantizacion `qs`, 2 bytes `qh` y una escala FP16 `d`, con un orden de elementos no secuencial (elementos 0..79 en `qs[0..15]`, 80..119 en `qs[16..23]`, 120..127 en `qh`). Los pesos llevan plegada una rotacion Hadamard (claves `prism.hadamard.*`, bloque 512, version 2, cabeza atada), de modo que el runtime debe aplicar la transformacion de activaciones correspondiente.

El bloque tiene 33 capas (`qwen35.block_count = 33`), de las cuales la capa 32 es la cabeza MTP (`qwen35.nextn_predict_layers = 1`) con 15 tensores: 8 matrices de pesos en Q8_0 y 7 normas F32. Esa cabeza proviene del archivo upstream `PQ2_0-MTP-Q8_0.gguf` y no esta en la lista de rotacion Hadamard; un runtime que no hace drafting simplemente la ignora. El proyector de vision (`mmproj-Q8_0`, 298 tensores) se integra en el mismo archivo que los pesos de texto. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles.
- Comprension de imagenes: el pipeline es `image-text-to-text` y el proyector de vision Q8_0 va incluido en cada archivo.
- Razonamiento con modo de pensamiento (thinking): la tarjeta de muestreo define dos configuraciones, con thinking activado (temperatura 1.0, top_p 0.95, top_k 20, min_p 0, presence_penalty 1.0) y desactivado (0.7 / 0.80 / 20 / 0 / 1.5), con `repetition_penalty` 1.0 y penalizaciones sobre los ultimos 64 tokens.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction) integrada en los archivos `-MTP.ggxf`.
- Ejecucion en dispositivo (on-device) gracias a la cuantizacion ternaria de 1,75 bits por peso.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, codigo, matematicas ni audio.

## Casos de uso
- Asistente multimodal en movil: al empaquetar pesos de texto, proyector de vision y tarjeta de muestreo en un solo archivo alineado a 16 KB (tamano de pagina de un iPhone), el modelo se puede mapear en memoria sin arrastrar paginas parciales de tensores vecinos, lo que reduce la huella y simplifica el despliegue en iOS.
- Descripcion y analisis de imagenes en edge: el pipeline `image-text-to-text` con proyector Q8_0 permite tareas de captioning o respuesta a preguntas sobre imagenes sin depender de la nube.
- Chat con modo de razonamiento controlado: la tarjeta de muestreo incluida permite alternar entre thinking activado y desactivado segun la latencia y la calidad requeridas, sin configuracion manual externa.
- Inferencia con decodificacion especulativa: los archivos `-MTP.ggxf` incluyen la cabeza de prediccion multi-token, de modo que un runtime compatible (ChatOKF) puede acelerar la generacion aceptando varios tokens por paso.
- Archivo y reproducibilidad de modelos: al ser una instantanea fija con hashes SHA-256 documentados por archivo y por tensor de origen, sirve como referencia verificable para auditorias o para entornos donde el repositorio upstream no es accesible.
- Evaluacion de cuantizacion ternaria: los archivos `Q2_0` se conservan como referencia y el `PTQ1_0` se valida contra ellos, lo que facilita comparar el impacto de ambos bloques de almacenamiento en la misma infraestructura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el archivo `PTQ1_0-MTP.ggxf` ocupa 1.448.411.136 bytes (aproximadamente 1,35 GiB) y el `Q2_0-MTP.ggxf` 1.710.964.736 bytes (aproximadamente 1,59 GiB); el `Q2_0.ggxf` sin MTP ocupa 1.582.727.168 bytes (aproximadamente 1,47 GiB). El repositorio completo suma 4,7 GB. A esa huella de pesos hay que anadir la memoria de la cache KV (el archivo `PTQ1_0` declara 50 KV, el `Q2_0` 50 KV y los `-MTP` 69 KV) y el estado de activaciones, cuyo tamano no se detalla.
- GPU recomendadas: no se especifican en la informacion disponible.
- GPU de consumo: por el tamano de los archivos (1,35-1,59 GiB de pesos), cabe en GPU de consumo con 4-8 GB de VRAM, aunque no se confirma en la documentacion.
- Opciones de despliegue: unicamente ChatOKF. Los archivos `.ggxf` no estan pensados para cargarse en otros lectores GGUF (llama.cpp estandar, Ollama, vLLM, TGI), ya que anaden tensores y claves de metadatos propios (`clip.*`, `general.generation_config_json`, `tokenizer.ggml.eos_token_ids`, `qwen35.nextn_predict_layers`, `qwen35.block_count`) y usan el id de tipo 1042 para los tensores ternarios en los archivos Q2_0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 4B (este re-host) | ~4B | no disponible | Ternaria PTQ1_0 / Q2_0, MTP Q8_0, vision Q8_0 | Apache 2.0 | Solo ChatOKF (`.ggxf`) |
| Ternary Bonsai 2 4B upstream (prism-ml) | ~4B | no disponible | PTQ1_0, Q2_0, PQ2_0, DFlash2, proyector BF16 | Apache 2.0 | GGUF estandar, multiples archivos |
| Qwen 3.5 base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros de la misma categoria (4B multimodales cuantizados para on-device) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Compatibilidad restringida: los `.ggxf` requieren ChatOKF; no se espera que carguen en llama.cpp, Ollama ni otros lectores GGUF. El id de tipo 1042 de los tensores ternarios en los archivos Q2_0 es una convencion de ChatOKF.
- Dependencia de la rotacion Hadamard: el runtime debe aplicar la transformacion de activaciones correspondiente a los pesos plegados (`prism.hadamard.*`); sin ella los resultados serian incorrectos.
- Este repositorio no es la fuente autoritativa: la model card completa, benchmarks, empaquetados adicionales (PQ2_0, DFlash2, proyector BF16) y el whitepaper estan en el repositorio original de Prism ML.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de 4B en ingles, cabe esperar las limitaciones tipicas de ese tamano, pero no hay datos verificados.
- Sin datos de contexto maximo ni de rendimiento en benchmarks, lo que impide validar su idoneidad para tareas de contexto largo o de razonamiento complejo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen 3.5 podria tener condiciones adicionales que no se detallan en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/leok7v/Ternary-Bonsai-2-4B-gguf
- Repositorio upstream: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Fork de llama.cpp de PrismML (rama `prism`, referencia para `block_ptq1_0`): no se proporciona URL en la informacion disponible
- Whitepaper y model card completa: no se proporciona URL en la informacion disponible
