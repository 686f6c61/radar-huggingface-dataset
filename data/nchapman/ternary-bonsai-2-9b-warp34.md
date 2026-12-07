# nchapman/Ternary-Bonsai-2-9B-warp34

## Resumen

Ternary-Bonsai-2-9B-warp34 es una repack cuantizada del modelo multimodal Ternary-Bonsai-2-9B de PrismML, publicada por el desarrollador independiente nchapman. Se trata de una cuantizacion ternaria pura (esquema W1.58, tambien descrito como 5-trit) que empaqueta los pesos a 1,75 bits por parametro (bpw), lo que reduce el modelo a 2,20 GiB en VRAM y 2,36 GB en disco. El modelo original es un transformer multimodal de aproximadamente 9B parametros con capacidad de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia de esta version radica en que permite ejecutar un modelo multimodal de 9B en GPUs de consumo de 4 a 8 GB, algo imposible con cuantizaciones convencionales de 4 o 8 bits. El autor afirma paridad bit-exacta con el tronco ternario del modelo original de PrismML, e incluye una torre de vision calibrada a 4 bits (W4A16-HGPTQ) y una cabeza MTP nativa.

El modelo esta optimizado especificamente para el runtime warp34, que decodifica de forma nativa los pesos `weight_5trit` con escalas de grupo FP16. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, aunque la model card no detalla la composicion del dataset ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MTP para decodificacion especulativa; tronco ternario puro W1.58 |
| Parametros totales | 4.374.703.856 (segun safetensors; la model card lo describe como modelo de 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria pura 5-trit (1,75 bpw, PTQ1_0); vision tower W4A16-HGPTQ; escalas de grupo FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); decodificacion nativa en warp34 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de PrismML con un tronco de lenguaje ternario puro (W1.58, es decir, pesos restringidos a valores ternarios con factor de escala), una torre de vision y una cabeza de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa. Esta repack aplica una rotacion de Hadamard `H_4096` con signos pre-plegados sobre el tronco, empaqueta `embed_tokens` y `lm_head` tambien en 5-trit, y conserva la torre de vision calibrada a 4 bits junto con la cabeza MTP nativa.

Segun la model card, la conversion es una repack sin perdida (bit-exacta) respecto al tronco ternario del modelo original, realizada mediante cuantizacion post-entrenamiento (PTQ1_0). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovacion tecnica destacable es el empaquetado base-3 exacto a 1,75 bpw, que resulta un 16 % mas pequeno que una cuantizacion de 2 bits y, segun el autor, se ejecuta mas rapido en los kernels CUDA de warp34.

## Capacidades

- Generacion de texto conversacional (tag conversational en el modelo).
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Decodificacion especulativa mediante cabeza MTP nativa; el autor reporta 87,9 % de acierto top-1 y 100,0 % top-5 en codigo.
- Razonamiento multi-paso y generacion de codigo: implicito en el modelo base Qwen3.5 y en las metricas MTP sobre codigo, aunque la model card no detalla evaluaciones de tareas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistentes multimodales en hardware de consumo: el modelo cabe en 2,20 GiB de VRAM, por lo que puede desplegarse en GPUs de 4-8 GB para tareas de descripcion de imagenes y dialogo en local.
- Procesamiento de documentos con imagenes en el borde (edge): escaneres, capturas o formularios pueden enviarse al modelo junto con instrucciones de texto para extraer informacion, gracias a su torre de vision calibrada a 4 bits.
- Prototipado rapido de aplicaciones vision-lenguaje: al ser un paquete completo (tronco, embeddings, vision tower y MTP) en un unico repo de 2,4 GB, permite iterar en estaciones de trabajo sin GPU de datacenter.
- Decodificacion especulativa en produccion de bajo coste: la cabeza MTP verificada permite acelerar la generacion en el runtime warp34, util para servicios de chat con latencia ajustada.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible de empaquetado ternario 5-trit con rotacion de Hadamard, comparando fidelidad bit-exacta frente al modelo original.
- Despliegue en entornos con restricciones de memoria (contenedores, portatiles, dispositivos empotrados con GPU integrada) donde un modelo de 9B en 4 bits no cabria.
- Evaluacion comparativa de tecnicas de cuantizacion: util para medir el impacto de 1,75 bpw frente a 2 bits en calidad y velocidad dentro de warp34.

## Benchmarks y rendimiento

La model card unicamente reporta metricas de la cabeza MTP nativa sobre codigo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| MTP top-1 (codigo) | 87,9 % |
| MTP top-5 (codigo) | 100,0 % |
| Tamano en disco | 2,36 GB |
| VRAM en inferencia | 2,20 GiB |
| Bits por parametro | 1,75 bpw (5-trit) |

## Requisitos de hardware

- VRAM estimada: 2,20 GiB para el modelo completo en 5-trit (segun el autor).
- GPUs recomendadas: el autor indica GPUs de 4-8 GB; cabe en tarjetas de consumo como RTX 3050, RTX 4060, RTX 3060 o integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: runtime warp34 (`warp34 serve nchapman/Ternary-Bonsai-2-9B-warp34`); la libreria declarada es transformers, pero la decodificacion nativa de `weight_5trit` esta optimizada para warp34. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; el autor afirma que el formato de 1,75 bpw corre mas rapido que 2 bits en los kernels CUDA de warp34, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B-warp34 | 4,37B (nominal 9B) | no disponible | 5-trit 1,75 bpw + vision W4A16 | Apache 2.0 | Hugging Face (55 descargas) |
| Ternary-Bonsai-2-4B-warp34 | no disponible | no disponible | 5-trit (1,23 GiB) | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2-2B-warp34 | no disponible | no disponible | 5-trit (0,66 GiB) | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2.5-27B-warp34 | no disponible | no disponible | 5-trit (5,99 GiB) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a modelos multimodales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado para el runtime warp34; fuera de ese ecosistema la decodificacion de los pesos `weight_5trit` puede no ser compatible con herramientas estandar como llama.cpp o vLLM.
- La cuantizacion ternaria extrema (1,75 bpw) puede degradar la calidad frente al modelo original en tareas complejas de razonamiento o vision, aunque el autor afirma paridad bit-exacta con el tronco ternario de PrismML.
- No se documentan sesgos conocidos, composicion del dataset ni idiomas soportados, lo que dificulta evaluar riesgos de sesgo o alucinacion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad factual.
- La discrepancia entre el nombre comercial (9B) y el recuento real de parametros en safetensors (4,37B) debe tenerse en cuenta al planificar recursos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de PrismML y de la torre de vision calibrada.
- El repo tiene muy pocas descargas (55) y ningun like, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/Ternary-Bonsai-2-9B-warp34
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Variante 2B: https://huggingface.co/nchapman/Ternary-Bonsai-2-2B-warp34
- Variante 4B: https://huggingface.co/nchapman/Ternary-Bonsai-2-4B-warp34
- Variante 27B: https://huggingface.co/nchapman/Ternary-Bonsai-2.5-27B-warp34
