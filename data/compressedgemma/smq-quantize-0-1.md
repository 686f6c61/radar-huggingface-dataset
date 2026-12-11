# CompressedGemma/SMQ-Quantize-0.1

## Resumen

SMQ-Quantize-0.1 es un repositorio de herramientas publicado por CompressedGemma que implementa SMQ (Symmetric Matrix Quantizer), una suite de cuantizacion y adaptacion consciente de cuantizacion (QAT) para modelos de lenguaje en formato GGUF. A diferencia de los pipelines QAT convencionales basados en descenso de gradiente estocastico, SMQ propone un enfoque totalmente cerrado y algebraico: resuelve escalas y offsets de sub-bloques directamente a partir de matrices de Gram de activaciones mediante ecuaciones normales precondicionadas por Jacobi, y proyecta los resultados sobre la retícula discreta de parametros GGUF.

El paquete incluye tres componentes principales: un cuantizador directo de GGUF (`smq_gguf_convert_live.py`), un motor de QAT algebraico agnostico a la arquitectura (`smq_qat.py` / `train_smq_qat.py`) y un estudio de escritorio en PyQt5 (`smq_gui.py`). Soporta formatos Q2_K, Q3_K, Q4_0 y la familia TQ*_128 (TQ9_128, TQ27_128, TQ81_128), estos ultimos creados por el usuario Ternii y que requieren un runtime parcheado de llama.cpp.

Es relevante porque propone una alternativa sin SGD ni estados de optimizador al problema de la cuantizacion de modelos, con verificacion bit-exacta de ida y vuelta al convertir a FP16. No se trata de un modelo de lenguaje entrenado, sino de una herramienta de compresion y adaptacion aplicable a modelos GGUF existentes. La model card advierte que algunas pasadas forward aun no son compatibles con el metodo QAT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de cuantizacion/QAT algebraica para GGUF (no es un modelo de lenguaje) |
| Parametros totales | no disponible (depende del modelo GGUF de entrada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K, Q4_0, TQ9_128, TQ27_128, TQ81_128 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (entrada y salida); verificacion round-trip en FP16 |

## Arquitectura y entrenamiento

SMQ no entrena un modelo desde cero: opera sobre pesos GGUF existentes. El motor de QAT algebraico sustituye el SGD por un proceso en varias fases. Primero acumula estadisticas de Gram en streaming (C = X^T X, G = X^T Y) sobre tokens de calibracion. Despues resuelve las ecuaciones normales para escalas y offsets de sub-bloques con precondicionamiento de Jacobi, y proyecta sobre la retícula discreta GGUF bajo una metrica de curvatura basada en complemento de Schur con compensacion de residuo escala-offset. Los codigos discretos se actualizan conjuntamente mediante feedback de error de Cholesky por sub-bloque (estilo OBQ/GPTQ) alrededor del objetivo Wiener regularizado por ridge W*, seguido de descenso por coordenadas que preserva fronteras y relajacion de escala acoplada.

Entre las innovaciones destacables: co-adaptacion en forma cerrada de los pesos FP32 de RMSNorm (attn_norm, ffn_norm, output_norm) mediante un sistema de Gram de Hadamard de dimension d x d, que aporta post-compensacion continua por canal de entrada sin coste adicional en bits GGUF; absorcion de residuos de cuantizacion en las proyecciones intermedias (attn_output / o_proj) y finales de bloque (ffn_down / down_proj) directamente en el flujo residual; y ajuste algebraico de la cabeza LM final (output_norm.weight + output.weight) sobre las activaciones de salida del ultimo bloque. Cada estado candidato se valida por fila de salida tanto en tokens de ajuste como en validacion retenida, con verificacion bit-exacta de ida y vuelta FP16 + convertidor. El motor de ejecucion GGUF es agnostico a la arquitectura e incluye soporte de primera clase para Inkling / Inkling-2 / Inkling-2-Loop (Inkling-mini), cache de activaciones MoE en una sola pasada y soporte de atencion lineal hibrida tipo Gated-Delta-Net. Tambien integra matrices de importancia (imatrix) y fallback automatico de tamano de bloque por elegibilidad de tensor.

## Capacidades

- Cuantizacion directa de modelos GGUF a Q2_K, Q3_K, Q4_0 y formatos TQ*_128.
- QAT algebraico en forma cerrada sin SGD, sin estados de optimizador y sin schedules de learning rate.
- Factorizacion cuadratica cerrada de pesos con snapping por complemento de Schur (Q2_K).
- Factorizadores WLS con recuperacion de sub-pico para Q3_K, Q4_0 y TQ*_128.
- Integracion de matrices de importancia (imatrix) para guiar la cuantizacion.
- Co-adaptacion de pesos RMSNorm en FP32 sin coste en bits.
- Absorcion de residuos de cuantizacion en proyecciones o_proj y down_proj.
- Ajuste algebraico de la cabeza LM final.
- Guardas duales por fila de salida y verificacion round-trip bit-exacta.
- Soporte de arquitecturas con MoE (cache de activaciones en una sola pasada).
- Soporte de atencion lineal hibrida (Gated-Delta-Net).
- Soporte de arquitecturas Inkling / Inkling-2 / Inkling-2-Loop.
- Interfaz grafica de escritorio (PyQt5) y CLI.
- Auto-tests incluidos.

## Casos de uso

- Compresion de modelos para despliegue en edge: convertir un modelo GGUF a Q2_K o Q3_K con SMQ para reducir el espacio en disco y la RAM necesaria en dispositivos con recursos limitados, manteniendo la verificacion round-trip bit-exacta como garantia de integridad.
- Recuperacion de calidad tras cuantizacion agresiva: aplicar QAT algebraico sobre un modelo ya cuantizado a 2-3 bits para reducir el error de salida por fila, usando las guardas duales para confirmar mejora monotona en tokens de validacion.
- Investigacion en metodos de cuantizacion: comparar el enfoque cerrado de SMQ (ecuaciones normales, OBQ/GPTQ, Wiener) frente a QAT basado en SGD en terminos de tiempo de calculo, uso de memoria y error final.
- Ajuste fino de RMSNorm en modelos cuantizados: usar la co-adaptacion Hadamard para compensar por canal de entrada el error introducido por la cuantizacion, sin incrementar el tamano del archivo GGUF.
- Despliegue de modelos MoE comprimidos: aprovechar el cache de activaciones en una sola pasada para cuantizar modelos con mezcla de expertos sin recargar multiples veces los expertos.
- Evaluacion de formatos TQ*_128: probar los formatos densos TQ9_128, TQ27_128 y TQ81_128 con el runtime parcheado llama.cpp-tr para medir la relacion calidad/bits frente a Q2_K/Q3_K/Q4_0.
- Integracion en pipelines de CI: automatizar la cuantizacion y verificacion de modelos GGUF con los comandos CLI y los self-tests antes de publicar artefactos.
- Prototipado con interfaz grafica: usar SMQ Studio (PyQt5) para inspeccionar el efecto de la cuantizacion bloque a bloque (como muestran los ejemplos de salida de bloque antes/despues del entrenamiento en Q2K).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente imagenes comparativas de salida de bloque en Q2K antes y despues del entrenamiento, sin metricas numericas (perplejidad, MMLU, HumanEval ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo GGUF de entrada y del formato de cuantizacion elegido (Q2_K, Q3_K, Q4_0 o TQ*_128).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la herramienta opera sobre GGUF y puede ejecutarse en CPU o GPU segun el runtime empleado.
- Opciones de despliegue: llama.cpp estandar para Q2_K, Q3_K y Q4_0; runtime parcheado llama.cpp-tr (https://github.com/ternii-ai/tritq-vllm, Apache-2.0) para los formatos densos TQ9_128, TQ27_128 y TQ81_128 (IDs de tipo GGML 44-46). La suite incluye CLI, GUI PyQt5 y self-tests.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Herramienta | Enfoque | Formatos | Licencia | Runtime requerido |
|---|---|---|---|---|
| SMQ-Quantize-0.1 | QAT algebraico cerrado (sin SGD) | Q2_K, Q3_K, Q4_0, TQ*_128 | Apache-2.0 | llama.cpp estandar o llama.cpp-tr (TQ*) |
| llama.cpp (cuantizacion estandar) | Cuantizacion post-entrenamiento con imatrix | Q2_K, Q3_K, Q4_0, Q5_K, Q6_K, Q8_0 | MIT | llama.cpp |
| GPTQ | Cuantizacion post-entrenamiento con feedback de error OBQ | Principalmente 3-4 bits (no GGUF nativo) | Apache-2.0 | AutoGPTQ / vLLM |
| AWQ | Cuantizacion post-entrenamiento con escalado por canal | 4 bits (no GGUF nativo) | MIT | AutoAWQ / vLLM |

No se dispone de datos de rendimiento comparativo (perplejidad, velocidad) entre SMQ y estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La propia model card advierte que algunas pasadas forward no son compatibles con el metodo QAT y que el autor esta trabajando en ello; no debe asumirse cobertura universal de arquitecturas.
- Los formatos TQ9_128, TQ27_128 y TQ81_128 no cargan en llama.cpp estandar: requieren el runtime parcheado llama.cpp-tr, lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la version 0.1 sugiere un estado temprano de desarrollo; no hay evidencia de uso en produccion.
- No hay resultados de benchmarks publicados, por lo que no es posible verificar cuantitativamente la afirmacion de que TQ* es "muy superior a Q2K/3K/4 por bit usado".
- No se especifican idiomas soportados; al ser una herramienta de cuantizacion, las capacidades linguisticas dependen del modelo base.
- No se documentan sesgos ni tasas de alucinacion, ya que no es un modelo generativo.
- La licencia Apache-2.0 permite uso comercial, pero el runtime llama.cpp-tr debe verificarse por separado (tambien Apache-2.0 segun la model card).
- Los formatos TQ*_128 son creacion de otro autor (Ternii), lo que introduce una dependencia externa no mantenida por CompressedGemma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CompressedGemma/SMQ-Quantize-0.1
- Runtime llama.cpp-tr: https://github.com/ternii-ai/tritq-vllm
- Autor de los formatos TQ*: https://huggingface.co/Ternii
