# AutomatosX/AX-Unlimited-OCR-2-AXQ-MXFP4

## Resumen

AX Unlimited-OCR-2 AXQ MXFP4 es un paquete de cuantizacion experimental del modelo baidu/Unlimited-OCR-2, un sistema OCR multimodal desarrollado por Baidu. Lo publica AutomatosX dentro de su linea de trabajo AXQuant, orientada al desarrollo de formatos de cuantizacion. El modelo base resuelve tareas de reconocimiento optico de caracteres sobre documentos, incluyendo documentos largos de multiples paginas, y esta disenado con una arquitectura que combina atencion con ventana deslizante y enrutado selectivo (SR-SWA).

El paquete contiene 3.343.978.497 parametros almacenados en formato MXFP4 con grupo de tamano 32 para 2.196 matrices de atencion, MLP y expertos, mientras que el resto de tensores (623, incluyendo los 108 tensores del enrutador SR-SWA, codificadores de vision, proyector, normas, embeddings y cabeza de salida) conservan sus valores y dtypes originales. El resultado ocupa 2,866 GB, equivalentes a 6,855623 bits por peso medidos.

Es relevante ahora por dos motivos: por un lado, documenta un formato de almacenamiento de cuantizacion de precision mixta con trazabilidad criptografica del origen; por otro, el propio autor advierte de que el paquete no es apto para inferencia completa. No existe ningun comando de inferencia soportado y los perfiles estaticos de oMLX y MTPLX lo marcan como no soportado, por lo que debe tratarse como evidencia de desarrollo y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con SR-SWA (atencion de ventana deslizante con enrutado selectivo), codificador de vision y proyector; detalles completos no disponibles |
| Parametros totales | 3.343.978.497 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 con grupo de tamano 32 (escalas E8M0 en U8); resto de tensores en dtype original |
| Idiomas soportados | multilingue (sin listado concreto) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado MXFP4 propietario de AXQuant) |

## Arquitectura y entrenamiento

El modelo base Unlimited-OCR-2 emplea un grafo SR-SWA que requiere posiciones rotatorias conscientes de pagina y un ciclo de vida de KV multi-pagina. La model card del paquete cuantizado identifica 108 tensores dedicados al enrutador e indexador SR-SWA, lo que sugiere un mecanismo de atencion dispersa o selectiva sobre ventanas deslizantes orientado a documentos largos. El paquete incluye codificadores de vision, proyector y cabeza de salida preservados sin cuantizar.

El proceso de cuantizacion consistio en exportar 2.196 matrices de atencion, MLP y expertos a MXFP4 nativo de MLX con grupo de tamano 32, manteniendo el nombre original `.weight` como U32 y anadiendo `.scales` con un exponente E8M0 por grupo, sin sesgos afines. Los pesos BF16 originales se verificaron contra objetos LFS SHA-256 fijados en el Hub. El plan de cuantizacion es manual y explicitamente no medido: el autor aclara que la cuantizacion no constituye calibracion ni un resultado de calidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes y documentos, segun el modelo base.
- Procesamiento de documentos de multiples paginas gracias al grafo SR-SWA y al ciclo de vida de KV multi-pagina.
- Soporte multilingue declarado, sin listado de idiomas concreto.
- Capacidades de vision mediante codificador de vision y proyector preservados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.
- Inferencia completa en este paquete: no soportada.

## Casos de uso

- Archivo y trazabilidad de formatos de cuantizacion: el paquete sirve como referencia reproducible para estudiar el empaquetado MXFP4 con grupo 32, las escalas E8M0 y la preservacion exacta de tensores protegidos, util para equipos que desarrollan toolkits de cuantizacion.
- Validacion de pipelines de dequantizacion: los 24 samples de matrices decodificados independientemente y comparados con la dequantizacion publica de MLX permiten construir tests de regresion para implementaciones propias.
- Auditoria de procedencia de pesos: los ficheros `axquant_source_binding.json` y `SOURCE_SHA256SUMS.txt` permiten verificar que los pesos derivan del commit `9cf077c4b206e0e2a31879df937b0b0bcba3661c` de baidu/Unlimited-OCR-2.
- Investigacion sobre atencion SR-SWA: los 108 tensores del enrutador e indexador preservados sin cuantizar permiten analizar el comportamiento de esta arquitectura sin la distorsion que introduciria su cuantizacion.
- Base para futuras integraciones en runtime: el autor indica que una integracion futura necesitara su propia validacion de layout y tests de empaquetado exacto, por lo que el paquete sirve como punto de partida para quien implemente el grafo SR-SWA en MLX.
- Docencia sobre cuantizacion de precision mixta: el desglose de 6,855623 BPW medidos frente a los bits nominales del formato es un caso practico para explicar la diferencia entre bits nominales y bits por peso reales de un paquete completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se realizo ninguna carga ni generacion completa del modelo en MLX-LM, MLX-VLM, AX Engine, oMLX o MTPLX, y que no se emite ninguna afirmacion sobre calidad OCR, comportamiento en documentos largos, limites de memoria, velocidad o MTP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete ocupa 2,866 GB en disco, pero no existe ruta de inferencia soportada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato MXFP4 es nativo de MLX, orientado a hardware Apple Silicon, pero no se ha validado ninguna carga.
- Opciones de despliegue: ninguna soportada. oMLX y MTPLX reportan `unsupported` en sus perfiles estaticos y los metadatos primarios de runtime declaran `standard_inference=false`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de inferencia |
|---|---|---|---|---|
| AX Unlimited-OCR-2 AXQ MXFP4 | 3.343.978.497 | no disponible | MIT | No soportada (paquete de referencia) |
| baidu/Unlimited-OCR-2 (BF16) | no disponible | no disponible | MIT | Modelo base original, presumiblemente operativo |
| Otros modelos OCR multimodales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El paquete no admite inferencia completa: no hay comando soportado y los perfiles de runtime lo marcan como no compatible.
- El autor lo describe como evidencia de desarrollo, no como certificado de calidad; no se adjunta ninguna certificacion.
- El plan de cuantizacion es manual y explicitamente no medido; la cuantizacion no equivale a calibracion.
- El aviso de reconstruccion del 2026-11-25 indica que el paquete sera reemplazado por una nueva revision con el toolkit AXQuant mejorado; conviene fijar un commit si se depende de los ficheros actuales.
- Los ficheros Python incluidos son material de archivo sin cambios y su cargador BF16 no puede asumirse compatible con el layout empaquetado.
- Riesgo de alucinacion y sesgos: no evaluados en este paquete al no haberse ejecutado inferencia.
- Limitaciones de contexto e idioma: no documentadas mas alla de la etiqueta "multilingual".
- Uso comercial: la licencia MIT del modelo base se preserva con el aviso oficial de Baidu, pero la ausencia de inferencia funcional limita cualquier uso en produccion.

## Enlaces

- Repositorio del paquete: https://huggingface.co/AutomatosX/AX-Unlimited-OCR-2-AXQ-MXFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Revision del modelo base referenciada: https://huggingface.co/baidu/Unlimited-OCR-2/tree/9cf077c4b206e0e2a31879df937b0b0bcba3661c
- Paper, blog o demo del modelo base: no disponible
