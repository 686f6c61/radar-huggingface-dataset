# local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE es una cuantizacion de precision mixta (2,54 bits por peso) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por local-inference-lab bajo licencia MIT. Su objetivo es ejecutar el modelo completo —incluidos los 384 expertos del MoE— de forma íntegramente residente en VRAM en dos GPU RTX PRO 6000 Blackwell de 96 GB cada una, sin descargar pesos ni caché KV a memoria host.

La receta combina BVT v4.1 con un esquema híbrido E4M3 (HYB-E4M3) y cuantizacion consciente de cuantizacion (QAD) calibrada mediante divergencia KL simetrica sobre politicas on-policy. El resultado es un paquete de 372,25 GiB con soporte de contexto completo de 1.048.576 tokens, vision, decodificacion especulativa con MTP de 7 tokens de borrador y ensenanza estricta de gramaticas para tool calling.

Su relevancia es practica: muestra un camino para servir un MoE multimodal de gran escala en hardware de estacion de trabajo Blackwell (2× RTX PRO 6000) con 8,07 millones de tokens de caché KV residente en VRAM, algo inviable con las cuantizaciones convencionales. La contrapartida es que el formato solo lo carga el runtime FLARE v0.8.0 o superior; ni Transformers, ni vLLM, ni SGLang, ni llama.cpp pueden leerlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MoE) con vision; decodificacion especulativa MTP; detalles del backbone no disponibles |
| Parametros totales | No disponible (la model card menciona 384 expertos preservados) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (`max_model_len=1,048,576`) |
| Tipos de cuantizacion | Cuantizacion mixta BVT v4.1 HYB-E4M3 a 2,54 bpw con QAD (Symmetric-KL QAD v2.2, politicas on-policy); otras variantes no disponibles |
| Idiomas soportados | No disponible en la model card (la etiqueta de HF indica "no disponibles") |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` en revision `gb202`, empaquetado propio cargable solo por FLARE v0.8.0+ |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo de mezcla de expertos con capacidad vision y pipeline `image-text-to-text`; la model card no detalla el numero de capas, la dimension oculta ni el numero total de parametros. Esta publicacion conserva los 384 expertos en su totalidad y aplica una cuantizacion de 2,54 bits por peso: pesos de expertos comprimidos en un esquema hibrido con formato E4M3 para los componentes mas sensibles y una representacion BVT v4.1 para el resto, con calibracion QAD.

La innovacion tecnica principal es el metodo de cuantizacion consciente: entrenamiento on-policy con perdida de divergencia KL simetrica (Symmetric-KL QAD v2.2) para minimizar el desplazamiento de la distribucion de salida respecto al modelo de referencia. El resultado declarado es un KL de 0,0297 en el conjunto OOD-15, cero fugas de etiquetas de asistente y 8/8 en pruebas de codigo Polyglot. Ademas, el paquete integra decodificacion especulativa (7 tokens de borrador MTP), caché de prefijos compartidos y una particion de ejecucion `gb202-tp2-dcp2` optimizada para dos GPU Blackwell.

## Capacidades

- Generacion de texto y razonamiento de uso general en el modelo base.
- Capacidad multimodal de entrada: imagenes y texto (`image-text-to-text`), con `image_concurrency=4` en el runtime FLARE.
- Contexto de 1.048.576 tokens, con 8.068.096 tokens de caché KV puramente en VRAM y 954 instantaneas de prefijo compartido en la configuracion de referencia.
- Soporte de tool calling mediante gramaticas estrictas (`strict-tool grammar delivery`), con decodificacion especulativa compatible con gramaticas.
- Ejecucion concurrente hasta 32 peticiones (`--max-concurrency 32`).
- Decodificacion especulativa con MTP (`--mtp-draft-tokens 7`).
- Capacidades de codigo, programacion multilingue y agente multi-paso: la model card reporta 8/8 en un conjunto Polyglot de codigo, pero no publica benchmarks estandar.

## Casos de uso

- Analisis de documentos extensos y repositorios completos: con 1.048.576 tokens de contexto y 8,07 millones de tokens de caché KV en VRAM, se puede indexar un monorepo o un expediente documental entero en una sola conversacion sin fragmentacion ni recortes.
- Revision de codigo y migraciones sobre repositorios: el modelo mantiene el arbol de archivos en contexto y puede generar parches coherentes entre ficheros; el rendimiento medido de 406 tok/s en generacion de codigo a 32K permite iterar con retroalimentacion en ciclos de segundos.
- Automatizacion de agentes con tool calling: la entrega de gramaticas estrictas garantiza salidas JSON validadas por esquema, lo que reduce reintentos en orquestadores de agentes y simplifica la integracion en pipelines de CI/CD.
- Atencion al cliente y asistentes multimodales: acepta imagen y texto en la misma peticion (capturas de pantalla, facturas, interfaces) con hasta 32 conversaciones concurrentes por par de GPU.
- Procesamiento de imagenes medicas o industriales en local: al ejecutarse sin offload a host ni salida a la nube, cumple requisitos de confidencialidad estrictos; la concurrencia de vision de 4 imagenes permite procesar lotes pequenos.
- Inferencia on-premise con presupuesto de VRAM acotado: 372,25 GiB de pesos en 2× 96 GB deja aproximadamente 5 GiB por GPU para activaciones y KV, frente a los cientos de GiB que requeriria el modelo sin cuantizar (estimacion no disponible en la model card).
- Despliegue de investigacion en materias de cuantizacion: la publicacion sirve como referencia reproducible de QAD con Symmetric-KL y del impacto medido (0,0297 KL) de un esquema hibrido E4M3 a 2,54 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas propias de fidelidad y rendimiento:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL simetrica | 0,0297 | OOD-15, QAD v2.2 frente al modelo de referencia |
| Fugas de etiquetas de asistente | 0 | Pruebas de fidelidad declaradas |
| Pruebas de codigo Polyglot | 8/8 | Conjunto propio, no especificado |
| Generacion de codigo | 406 tok/s | C=32, contexto de 32K, 31,8K tokens de prefill |
| Velocidad maxima / prefill | 2.029 tok/s | Misma configuracion; la model card no distingue cual corresponde a cada cifra |
| Caché KV en VRAM | 8.068.096 tokens | 2× 96 GB, C=32, 0 offload; 1,88× frente a la configuracion de 2,60 sin offload |
| Uso de VRAM cargado | 90,98 GiB por GPU | `gb202-tp2-dcp2`, 372,25 GiB en total |

No hay comparaciones con modelos similares en la etapa de publicacion.

## Requisitos de hardware

- VRAM: 372,25 GiB de pesos, cargados con 90,98 GiB por GPU en dos aceleradores de 96 GB; no se ha medido una configuracion de una sola GPU.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell (96 GB). La model card menciona etiquetas `gb202` y `tp2`, por lo que no se ha validado en Ampere, Hopper ni en GPU de consumo (RTX 4090 de 24 GB) desde x86-64 no disponible.
- Memoria host: 320 GiB o mas para Engram en RAM; 96–192 GiB es suficiente si se usa Engram en disco (`--embedding-table-cache-size 32G`).
- Software de despliegue: exclusivamente FLARE v0.8.0 o superior (`flare run`, imagen `ghcr.io/local-inference-lab/flare:release`). Transformers, vLLM, SGLang y llama.cpp no cargan este formato.
- Configuracion de referencia: `--deployment gb202-tp2-dcp2`, `CUDA_DEVICE_MAX_CONNECTIONS=32`, `--max-concurrency 32`, `--scheduler-policy balanced`, `--prefix-cache-memory 16G`.
- Rendimiento: 406 tok/s de generacion de codigo y hasta 2.029 tok/s en la misma medida con prefill de 31,8K, a C=32 y 32K de contexto, con 0 errores de servidor registrados.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada: ni el repositorio oficial del modelo base ni terceros ofrecen cifras publicadas con las que contrastar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE | No disponible (384 expertos) | 1.048.576 | KL 0,0297 en OOD-15; 406/2.029 tok/s a C=32 | MIT | Solo FLARE v0.8.0+ |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de 2,54 bpw en otros formatos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Compatibilidad de runtime: el paquete esta firmado y construido para FLARE v0.8.0+; no puede cargarse en Transformers, vLLM, SGLang ni llama.cpp, lo que impide usarlo en orquestadores estandar.
- Requisitos de memoria: 372,25 GiB en disco y 320 GiB de RAM host para la opcion Engram en RAM; sin la configuracion de disco puede no arrancar en nodos convencionales.
- Restriccion de hardware: no hay medidas fuera de 2× RTX PRO 6000 Blackwell; el comportamiento en sistemas de una GPU o en GPU de consumo no esta documentado.
- Fidelidad limitada a un conjunto propio: las cifras (0,0297 KL, 8/8 Polyglot) provienen de pruebas internas no auditadas contra el modelo de referencia completo, que no se ha ejecutado en la misma configuracion.
- Riesgo de alucinacion y sesgo: igual que el modelo base; no se reportan evaluaciones de seguridad, sesgo o tasas de alucinacion.
- Herramientas de idioma: no se declaran idiomas soportados en la model card; la etiqueta de Hugging Face indica "no disponibles".
- Repositorio reciente y sin validacion externa: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; conviene verificar la integridad antes de llevarlo a produccion.
- Licencia MIT: permite uso comercial, pero la model card no aclara si se heredan restricciones adicionales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- FLARE Launchpad: https://flare.local-inference-lab.ai/?model=deepseek-v4.1-flash-1214-bvt41-hyb-e4m3-2.54bpw
- Notas de versiones de FLARE: https://flare.local-inference-lab.ai/releases
- Discord de Local Inference Lab: https://discord.com/invite/localinferencelab
- Imagen de contenedor: ghcr.io/local-inference-lab/flare:release
- Paper tecnico: no disponible
- Demo publica: no disponible
