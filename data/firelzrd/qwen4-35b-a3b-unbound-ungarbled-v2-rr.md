# firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR

## Resumen

Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR es un merge experimental del modelo MoE Qwen4-35B-A3B (Alibaba Cloud) publicado por el usuario firelzrd. Combina dos linajes: la variante Unbound de nokeep (orientada a reducir bucles de repetición en razonamiento) y el LoRA Ungarbled-v2 de Cold-Serve Labs (que reduce fugas de caracteres de otros idiomas, como formas simplificadas chinas en texto japonés). Sobre esa base se aplica una modificación propia llamada RR (Repetition-Reduced) que pone a cero 1.048.576 pesos de dos cabezas de atención en la última capa.

El modelo resuelve un problema concreto y muy practico en modelos con modo de razonamiento: los bucles de repeticion durante el pensamiento y la contaminacion linguistica cruzada. Segun las mediciones del autor (sobre una release anterior), la tasa de bucles en conversaciones agenticas de programacion baja del 67% al 8%, y las fugas de caracteres de otros idiomas pasan del 38% al 12,5%.

Es relevante para desarrolladores que despliegan modelos MoE de razonamiento en produccion y necesitan fiabilidad en tareas agenticas largas. La arquitectura es exactamente la del Qwen4-35B-A3B original (no es un modelo con capas en bucle), con 56.823.261.843 parametros totales y una licencia Apache-2.0 con obligacion de atribucion a nokeep en servicios alojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion completa y atencion lineal; 40 capas segun la referencia a la capa 39 |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmacion en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; el autor menciona un build INT4 de QEngine en sus mediciones |
| Idiomas soportados | no disponibles oficialmente; el LoRA integrado apunta a japones, aleman, frances y polaco |
| Licencia | Apache-2.0 (con NOTICE de atribucion a "Qwen4-35B-A3B-Unbound by nokeep") |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento nuevo. La base es nokeepai/Qwen4-35B-A3B-Unbound (version v1.4, commit 51d1db6), derivada a su vez de Qwen/Qwen4-35B-A3B de Alibaba Cloud. Sobre ella se integran los 311 modulos LoRA de Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA (atencion, atencion lineal, expertos compartidos y lm_head) mediante W += (alpha/r) * B @ A en float32, redondeado a BF16; segun el autor, sobrevive de media el 96,8% del delta tras el redondeo. Ese LoRA fue entrenado para el Qwen4-35B-A3B original, no para Unbound, y el autor advierte de que aplicarlo aqui no ha sido validado por sus creadores.

La innovacion propia es RR: en la capa 39 (ultima, atencion completa), se ponen a cero las columnas de self_attn.o_proj.weight (matriz [2048, 4096] en BF16) que leen de las cabezas de atencion 9 y 12 (rangos [2304, 2560) y [3072, 3328), 256 columnas cada una). Antes del merge tambien se ponen a cero las columnas correspondientes del LoRA para que los ceros permanezcan. La idea procede de la discusion #130 del repositorio Qwen/Qwen4-35B-A3B ("Fixing thinking loops"). No hay datos de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Razonamiento con modo de pensamiento (etiquetas think), con mitigacion especifica de bucles de repeticion durante el razonamiento.
- Generacion de codigo y tareas agenticas de programacion de varios pasos; las mediciones del autor se hicieron sobre conversaciones agenticas de programacion.
- Matematicas y prosa en las pruebas de velocidad del autor.
- Multilingue: el LoRA integrado reduce fugas de caracteres de otros idiomas en respuestas en japones; se mencionan japones, aleman, frances y polaco.
- Arquitectura MoE con expertos compartidos y atencion lineal combinada con atencion completa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion de larga duracion: el modelo esta disenado para evitar bucles de repeticion en conversaciones agenticas extensas; segun el autor, la tasa de bucles baja del 67% al 8% en 12 conversaciones propensas a bucles, lo que lo hace adecuado para pipelines de edicion de codigo multi-paso.
- Generacion de texto en japones con calidad linguistica: el LoRA Ungarbled-v2 reduce las fugas de formas simplificadas chinas al 12,5% (8/64) en prompts de cuentos, frente al 38% sin el, lo que lo hace util para productos orientados al mercado japones.
- Traduccion y contenido multilingue europeo: el LoRA cubre aleman, frances y polaco, por lo que sirve para generacion de contenido en esos idiomas con menor contaminacion cruzada.
- Razonamiento con modo de pensamiento en produccion: la modificacion RR reduce los bucles durante el pensamiento, lo que resulta util en tareas de razonamiento donde los bucles inflan coste y latencia.
- Atencion al cliente automatizada multilingue: el modelo acepta imagenes y texto y tiene capacidades multilingues; la reduccion de bucles ayuda en conversaciones multi-turno largas.
- Despliegue con decodificacion especulativa en GPUs de consumo: el autor reporta 412-678 tokens/s en 2x RTX 3090 con el drafter DFlash2, lo que permite servir el modelo en hardware no datacenter.
- Evaluacion de tecnicas de ablacion de cabezas: el modelo sirve como caso de estudio reproducible de la tecnica de poner a cero cabezas de atencion para eliminar bucles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay benchmarks generales y que las mediciones de bucles y velocidad provienen de una release anterior (no de Unbound v1.4).

| Metrica | Resultado | Contexto |
|---|---|---|
| Fugas de otros idiomas (japones, 8 prompts x 8 muestras) | 24/64 (38%) -> 8/64 (12,5%), p = 0,002 | Unbound + RR frente a Unbound + RR + Ungarbled-v2 |
| Fugas en texto de pensamiento | 29/64 -> 14/64, p = 0,008 | Mismo experimento |
| Fugas en prompts creativos largos | 8/16 -> 4/16 (no significativo) | Mismo experimento |
| Bucles de repeticion (12 conversaciones agenticas x 2) | 67% (Unbound) -> 29% (RR) -> 8% (RR + Ungarbled-v2) | p = 0,14 frente a RR solo |
| Bucles en prompts que antes no lo hacian | 0/8 | Mismo experimento |
| Velocidad (QEngine, 2x RTX 3090, thinking off, 256 tokens) | Codigo 446-482 tok/s; prosa 412-422 tok/s; matematicas 665-678 tok/s | Con drafter DFlash2 |
| Longitud de aceptacion del draft | 3,08 (3,20 sin el LoRA) | Mismo experimento |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia, el repo pesa 188,9 GB en BF16; en INT4 el autor uso un build de QEngine, pero no publica el consumo de VRAM.
- El autor midio el rendimiento en 2x RTX 3090 (24 GB cada una) con un build INT4 de QEngine y decodificacion especulativa DFlash2, por lo que el modelo cabe en dos GPUs de consumo en cuantizacion INT4.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para el peso BF16 completo (188,9 GB) haria falta un nodo multi-GPU; no se especifican modelos como A100 o H100.
- Opciones de despliegue: transformers (libreria declarada); el autor menciona QEngine como motor de inferencia propio de sus pruebas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 412-678 tokens/s en 2x RTX 3090 con QEngine y DFlash2, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR | 56.823.261.843 totales | no disponible | Sin benchmarks generales; 8% de bucles y 12,5% de fugas en pruebas del autor | Apache-2.0 + NOTICE de nokeep | Hub de Hugging Face, 94 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound | no disponible | no disponible | 67% de bucles en la misma prueba | no disponible | Hub de Hugging Face |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA | LoRA sobre Qwen4-35B-A3B | no disponible | Reduce fugas linguisticas; entrenado sobre el Qwen4-35B-A3B original | Apache-2.0 | Hub de Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B A3B (segun nombre) | no disponible | no disponible | Apache-2.0 | Hub de Hugging Face |

## Limitaciones y advertencias

- Estado experimental: el autor advierte de que la tasa de bucles y la calidad no se han medido sobre Unbound v1.4; las cifras citadas provienen de una release anterior.
- Las mediciones se hicieron sobre un build INT4 de QEngine donde el LoRA solo se fusiono en los modulos BF16 (atencion, atencion lineal, lm_head); los pesos BF16 de este repo incluyen ademas la parte de expertos compartidos del LoRA, que no se ha ejecutado.
- El LoRA Ungarbled-v2 fue entrenado para el Qwen4-35B-A3B original y no para Unbound; aplicarlo aqui no esta validado por sus autores.
- Metodologia limitada: una unica fuente de sesiones con bucles, muestras pequenas, detectores heuristicos de bucles y fugas, y ausencia de benchmarks generales.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, pero el NOTICE de nokeep obliga a que cualquiera que ofrezca el modelo o un derivado como servicio alojado, API o parte de un producto acredite "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- Longitud de contexto e idiomas oficiales no disponibles; el soporte multilingue documentado se limita a las pruebas del LoRA (japones, aleman, frances, polaco).
- Los ceros en las cabezas 9 y 12 de la capa 39 son una ablacion manual sin evaluacion de impacto general en calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR
- Revision anterior de los archivos: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR/tree/f7438d04f2f762009b95cfe446e5d4c64e99374c
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- LoRA Ungarbled-v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusion sobre bucles de pensamiento: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
- Metodologia RR: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- nokeep: https://nokeep.ai
- Cold-Serve Labs: https://huggingface.co/Cold-ServeLabs
- Max77788990 (LoRA German-Fix): https://huggingface.co/Max77788990
