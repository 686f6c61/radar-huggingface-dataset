# karwin7664/VX-P6-Uncensored-T5-Q5K-Q51

## Resumen

VX-P6-Uncensored-T5-Q5K-Q51 es una cuantización GGUF de clase Q5 (5,72 bits por peso, bpw) generada por el usuario karwin7664 (bajo el sello VoltaXceed/Xceed) a partir de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva del modelo base Qwen/Qwen3.8-Flash-Next. El modelo sigue una arquitectura de mezcla de expertos (MoE) etiquetada como qwen4exp, con 176.943.899.520 parámetros totales según los metadatos del Hub. El paquete completo ocupa 121,5 GB e incluye shards GGUF estándar (90,76 GB) más una tabla de embeddings posicionales PLE en IQ4_NL residente en RAM (28,80 GB), lo que da un total de 119,56 GB.

La propuesta principal es permitir la ejecución de un modelo MoE de esta escala en configuraciones de VRAM de 96-128 GB, concretamente 6× V100 de 16 GB o 4× GPU de 32 GB, con una residencia en VRAM del 99,1 % en el caso de 6× V100. El autor declara compatibilidad directa con llama.cpp estándar y con su motor propio VoltaXceed, además de incluir un drafter especulativo de una capa (mtp.vxd) para decodificación especulativa.

Es relevante ahora porque combina tres elementos poco habituales en cuantizaciones publicadas: tipos GGUF estándar (Q5_K en gate/up, Q5_1 en down) sin formatos propietarios, un proceso de calibración con imatrix de 300.000 tokens sobre una variante «uncensored», y un ajuste explícito a hardware Volta (V100), que sigue siendo el denominador común en clústeres de bajo coste y en ofertas de GPU en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), etiquetada como qwen4exp en la model card; derivada de Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card cita pruebas de prefill a 4K, 16K y 32K, sin declarar la ventana máxima) |
| Tipos de cuantizacion | Q5_K (gate/up), Q5_1 (down), IQ4_NL (tabla PLE residente en RAM), F32 2D actualizado a BF16; 5,72 bpw global en la parte GPU |
| Idiomas soportados | en, ko, zh |
| Licencia | other (license_name: qwen-community-1.0) |
| Formato de pesos | GGUF (más mtp.vxd, drafter especulativo de una capa de 1,89 GB) |

Datos adicionales del paquete: tamaño del repositorio 121,5 GB; 1.178 descargas; 0 likes; creado el 30-11-2026 y actualizado el 30-12-2026; pipeline text-generation.

## Arquitectura y entrenamiento

La model card identifica el modelo como una mezcla de expertos (tag moe, arquitectura qwen4exp) obtenida por cuantización de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez parte de Qwen/Qwen3.8-Flash-Next. No se documentan en la información disponible el número de expertos, el número de expertos activos por token, la dimensión oculta ni el número de capas.

El proceso de cuantización es el elemento técnico mejor documentado: se trata de una recuantización completa («100 % freshly quantized») con tipos GGUF estándar, empleando Q5_K para las proyecciones gate y up, Q5_1 para las proyecciones down y promoviendo todos los tensores 2D en F32 a BF16. La calibración se realizó con una imatrix de 300.000 tokens sobre el corpus de la variante «uncensored». El resultado son 90,76 GB de shards para GPU más 28,80 GB de tabla PLE en IQ4_NL que se mantiene residente en RAM, sumando 119,56 GB. El paquete incluye además un drafter especulativo de una sola capa (mtp.vxd, 1,89 GB, huella 5a393b88a1ee86be) declarado como «drop-in» y con 0 discrepancias frente al modelo principal.

No se dispone de información sobre el dataset de preentrenamiento, el volumen de tokens, la composición de idiomas del entrenamiento ni sobre si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto de tipo conversacional (pipeline text-generation, tag conversational). La información disponible no detalla capacidades de razonamiento o matemáticas verificadas.
- Soporte de decodificación especulativa mediante el drafter mtp.vxd incluido, que acelera la decodificación con 0 discrepancias declaradas.
- Capacidades multilingües en inglés, coreano y chino (en, ko, zh). No hay otros idiomas declarados.
- Ejecución en GPU Volta (V100/Titan V) mediante VoltaXceed a partir de la versión 0.1.3, con kernels AVX2 para Q5_K y prefill sobre Tensor Cores de Volta; el autor declara además compatibilidad con llama.cpp estándar.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que indica que puede servirse en infraestructura de inferencia compatible con Hugging Face TGI.
- Variante «uncensored»: el autor indica que parte de una versión sin censura de Qwen3.8-Flash-Next. No se documenta qué capacidades específicas cambian respecto al modelo base.
- No se declaran en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Inferencia de un MoE de 177.000 millones de parámetros en clústeres de V100 de 16 GB: el modelo está ajustado para ocupar el 99,1 % de la VRAM en 6× V100-16GB y reporta 151,89 tok/s de decodificación en ese montaje, lo que permite usar hardware Volta ya amortizado en lugar de H100 para servir el modelo.
- Despliegue en 4× GPU de 32 GB (128 GB): la model card declara esta configuración como objetivo, con los shards GGUF más la tabla PLE residente en RAM.
- Servicio de chat multilingüe en inglés, coreano y chino: el modelo cubre los tres idiomas declarados en la model card, adecuado para asistentes conversacionales en esos mercados.
- Generación de texto en producción con llama.cpp: al usar exclusivamente tipos GGUF estándar, se puede integrar sin parches en servidores llama.cpp existentes, lo que simplifica el mantenimiento de la infraestructura.
- Aceleración de decodificación con decodificación especulativa: el drafter mtp.vxd de 1,89 GB se puede añadir al servidor para reducir la latencia de generación con 0 discrepancias declaradas.
- Evaluación de cuantizaciones y del impacto de la calibración con imatrix: la recuantización documentada (Q5_K/Q5_1, BF16 para tensores 2D, IQ4_NL para PLE) sirve como referencia para comparar configuraciones de cuantización sobre el mismo modelo base.
- Investigación sobre modelos sin censura en entornos controlados: la variante uncensored permite experimentar con dominios donde el filtrado del modelo base resulta restrictivo, siempre que la licencia y la normativa aplicable lo permitan.

## Benchmarks y rendimiento

La model card publica únicamente resultados de longitud de prefill y velocidad de decodificación sobre V100-SXM2-16GB a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16 y relax 0.30:

| Hardware y modo | Residencia en VRAM | Decodificacion (con mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|---:|
| 6× V100-16GB (96 GB, 2 PIX x8 + 4 NV2, PP-6) | 99,1 % | 151,89 tok/s (2,32×) | 481,4 / 986,3 / 1.185,5 tok/s (27,7 s) |
| 4× V100-16GB NVLink (64 GB, PP-4, con offload a RAM) | ~66 % | 65,50 tok/s | 380,0 / 719,9 / 829,6 tok/s (39,5 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 90,76 GB de shards GGUF para GPU más 28,80 GB de tabla PLE en IQ4_NL residente en RAM. El autor indica un nivel de 96-128 GB de VRAM.
- Configuraciones validadas por el autor: 6× V100-16GB (96 GB, residencia del 99,1 %) y 4× GPU de 32 GB (128 GB).
- Configuración con offload: 4× V100-16GB NVLink con particionado PP-4 y descarga a RAM arroja ~66 % de residencia en VRAM y 65,50 tok/s.
- No cabe en una GPU de consumo individual: ni en RTX 4090 (24 GB) ni en GPUs de 32 GB, dado que solo los shards ocupan 90,76 GB.
- GPUs recomendadas: V100 SXM2/PCIe de 16 GB en clúster, o GPUs de 32 GB (el autor cita disponibilidad en Vast.ai y RunPod mediante plantillas propias). El motor CUDAXceed declara soporte para arquitecturas NVIDIA desde sm_61 hasta sm_121a, con builds nativos por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Opciones de despliegue: VoltaXceed (>= v0.1.3, nativo para Volta), llama.cpp estándar, y el hub CUDAXceed para el resto de arquitecturas. También se ofrecen plantillas de despliegue en Vast.ai y RunPod.
- Latencia y throughput declarados: 151,89 tok/s de decodificación en 6× V100-16GB con mtp.vxd; prefill de 1.185,5 tok/s a 32K en esa misma configuración (27,7 s). No se declaran cifras de latencia por petición.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada, salvo el modelo base del que deriva. Comparativa limitada al linaje declarado:

| Modelo | Relacion | Parametros totales | Contexto | Licencia |
|---|---|---:|---|---|
| Qwen/Qwen3.8-Flash-Next | Modelo base | no disponible | no disponible | no disponible |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | Base sin censura | no disponible | no disponible | no disponible |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | Cuantizaciones GGUF de referencia | no disponible | no disponible | no disponible |
| VX-P6-Uncensored-T5-Q5K-Q51 | Esta ficha | 176.943.899.520 | no disponible | other (qwen-community-1.0) |

## Limitaciones y advertencias

- La licencia es «other» con nombre qwen-community-1.0. No se detallan en la información disponible las condiciones de uso comercial, atribución ni restricciones específicas; deben revisarse en el archivo LICENSE del repositorio antes de cualquier despliegue en producción.
- Es una versión «uncensored» sobre una variante sin censura del modelo base: se debe evaluar el riesgo de generar contenido inapropiado o no conforme a políticas antes de exponerla a usuarios finales.
- Riesgo de alucinación no cuantificado: no se publican benchmarks de calidad (MMLU, HumanEval, GSM8K) ni evaluaciones de fidelidad, por lo que el impacto de la cuantización Q5_K/Q5_1 sobre la precisión respecto al modelo original no está verificado con datos.
- Solo tres idiomas declarados (inglés, coreano y chino): no hay soporte confirmado para español ni otros idiomas.
- La ejecución de referencia requiere hardware Volta (V100) o clústeres de 96-128 GB de VRAM; la residencia en VRAM del 99,1 % se logra únicamente con 6× V100-16GB, y con 4× V100-16GB el rendimiento baja a 65,50 tok/s y el 66 % de residencia.
- La decodificación especulativa depende de un archivo propietario mtp.vxd (1,89 GB) con una huella concreta (5a393b88a1ee86be); no se documenta si es compatible con motores distintos de los del autor o con versiones futuras del modelo.
- La tabla PLE en IQ4_NL (28,80 GB) debe permanecer en RAM, lo que añade un requisito de memoria del sistema que no siempre se contabiliza al planificar el despliegue.
- Los resultados de rendimiento publicados proceden del autor del paquete y están medidos en una configuración concreta; no hay verificación independiente en la información disponible.
- El uso de avisos promocionales de plataformas de GPU en la model card y la ausencia de evaluación de calidad dificultan la comparación objetiva con otras cuantizaciones del mismo modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizaciones GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Plantillas de despliegue en nube: https://github.com/wjsghk7664/cudaxceed-cloud
- X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
