# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8 es una cuantizacion en FP8 del modelo multimodal Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" (sin alineamiento de rechazo) del modelo base Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con capacidades de entrada imagen-texto y salida de texto. El artefacto se distribuye como pesos safetensors con cuantizacion de bloque 128x128 en `float8_e4m3fn`, pensado para servir con vLLM y SGLang.

La relevancia de esta ficha es doble: por un lado, documenta un modelo derivado de una familia propietaria de terceros (Qwen4) con modificaciones de alineamiento; por otro, ilustra un patron de cuantizacion agresiva (expertos en FP8, resto en BF16) orientado a reducir huella de memoria en despliegues de produccion. El repositorio declara 56.823.261.843 parametros reales en safetensors y un tamano de 80,7 GB, aunque la model card menciona 75,12 GiB de pesos y una arquitectura nominal de 35B con 3B activos.

Conviene senalar que no hay informacion verificable sobre el entrenamiento original, los datos utilizados ni los resultados de benchmarks. La model card se limita a describir el proceso de cuantizacion y la compatibilidad de esquema con `Qwen/Qwen4-35B-A3B-FP8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con componentes SSM/Linear-Attn, shared experts, routers, hyper-connections y PLE segun la model card |
| Parametros totales | 56.823.261.843 (safetensors); la nomenclatura del modelo indica 35B nominales con 3B activos |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 block-128x128 (`float8_e4m3fn`) en tensores de expertos; vision, atencion, SSM/Linear-Attn, shared experts, routers, hyper-connections, PLE y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

La model card describe un modelo MoE multimodal con vision encoder, atencion, componentes SSM/Linear-Attn, shared experts, routers, hyper-connections, PLE y un modulo MTP (multi-token prediction) con fecha 2026-12-07. La cuantizacion afecta a 31.488 tensores de expertos en FP8 con bloques de 128x128, mientras que el resto de componentes se conserva en BF16 "lossless". El autor reporta una similitud coseno minima de dequantizacion por experto de 0.999647 y cero valores NaN/Inf en las 31.488 proyecciones cuantizadas.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de RLHF/DPO ni las tecnicas de alineamiento aplicadas. El termino "abliteration" en la model card sugiere la eliminacion o reduccion de direcciones de rechazo en el espacio de activaciones, pero no se documenta la metodologia. Tampoco se detalla el proceso de post-entrenamiento multi-etapa mencionado en el titulo.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (entrada de imagenes y texto, salida de texto).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, no verificadas de forma independiente.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible.
- Modo "uncensored": el modelo declara ausencia de mecanismos de rechazo, lo que afecta al comportamiento ante solicitudes sensibles.
- Componente MTP (multi-token prediction) segun la model card, potencialmente util para decodificacion especulativa.
- Compatibilidad de esquema con `Qwen/Qwen4-35B-A3B-FP8`, lo que facilita el intercambio en pipelines existentes.

## Casos de uso

- Despliegue de inferencia multimodal en produccion: el formato FP8 con bloques 128x128 reduce la huella de memoria frente a BF16 y es compatible con vLLM y SGLang, lo que permite servir el modelo en una sola GPU con tensor-parallel-size 1 segun el ejemplo de la model card.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o formularios combinados con instrucciones textuales.
- Investigacion sobre alineamiento y seguridad: al ser una variante "abliterated", sirve como objeto de estudio para analizar como la eliminacion de direcciones de rechazo afecta a las respuestas del modelo en dominios sensibles.
- Evaluacion de tecnicas de cuantizacion: el artefacto documenta metricas de similitud coseno por experto, lo que lo hace util como caso de referencia para comparar estrategias de cuantizacion FP8 en arquitecturas MoE.
- Generacion de codigo asistida: si las capacidades del base Qwen4 se conservan, podria integrarse en asistentes de programacion, aunque no hay benchmarks que lo confirmen.
- Sustitucion directa en infraestructura existente: la compatibilidad de esquema con el FP8 oficial de Qwen4 permite probar esta variante sin reescribir configuraciones de servido.
- Prototipado de asistentes conversacionales multimodales en entornos controlados donde la ausencia de filtros de rechazo sea un requisito explicito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica reportada es la similitud coseno minima de dequantizacion por experto (0.999647) y la ausencia de NaN/Inf en los 31.488 tensores cuantizados, que miden fidelidad de la cuantizacion, no calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 80,7 GB y la model card declara 75,12 GiB de pesos; en FP8 se necesita al menos una GPU con ~80 GB para cargar el modelo completo en un solo dispositivo.
- GPU recomendadas: H100 80GB, A100 80GB, H200 o MI300X. El ejemplo de la model card usa `--tensor-parallel-size 1`, lo que implica una unica GPU de gran capacidad.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin tecnicas adicionales de offload o cuantizacion mas agresiva no documentadas.
- Opciones de despliegue: vLLM (>= 0.8 con soporte Qwen4) y SGLang, ambos con `--trust-remote-code`. No se menciona soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 56,8B reales (35B/3B nominales) | no disponible | FP8 block-128x128 + BF16 | apache-2.0 | Variante abliterated, multimodal |
| Qwen/Qwen4-35B-A3B-FP8 | 35B/3B nominales | no disponible | FP8 | no disponible | Referencia oficial de esquema segun la model card |
| master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored | 35B/3B nominales | no disponible | BF16 | apache-2.0 | Modelo base sin cuantizar del que deriva este artefacto |

No se dispone de datos de benchmarks ni de otros modelos comparables verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ausencia de mecanismos de rechazo implica riesgo elevado de generar contenido danino, ilegal o inseguro; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- Alucinacion: sin benchmarks publicados no es posible estimar la tasa de alucinacion; el proceso de abliteration puede degradar la calibracion del modelo.
- Idiomas y contexto: no se documentan, lo que impide garantizar comportamiento en castellano o en ventanas largas.
- Procedencia incierta: el modelo base es una modificacion no oficial de Qwen4; el autor no documenta el dataset ni el proceso de entrenamiento, lo que dificulta la auditoria.
- Licencia: apache-2.0 declarada, pero la cadena de derivacion desde Qwen4 puede estar sujeta a condiciones adicionales del modelo original no reflejadas en esta ficha.
- Fidelidad de cuantizacion: la similitud coseno de 0.999647 es alta pero no perfecta; en tareas sensibles puede haber degradacion acumulada.
- Requisito de `--trust-remote-code`: ejecutar codigo remoto implica riesgos de seguridad en entornos de produccion.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso real.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Modelo base sin cuantizar: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Referencia de esquema oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
