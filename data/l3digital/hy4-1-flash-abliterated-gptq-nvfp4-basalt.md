# L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt

## Resumen

Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt es un paquete de pesos cuantizados elaborado por L3Digital a partir de la edición sin censura de orcarouter del modelo Hy4.1-flash de Tencent, una arquitectura de mezcla de expertos (MoE) con 220.000 millones de parámetros totales, 12.000 millones activos por token y 42 capas. El paquete empaqueta un único archivo de 157,1 GB (146,3 GiB) con los expertos en NVFP4 rounded con GPTQ, además del codificador de visión, y está preparado para el motor de inferencia Basalt (familia `hy4flash`).

El modelo resuelve la necesidad de ejecutar un MoE de gran tamaño y capacidades multimodales (texto e imagen) en GPUs NVIDIA Blackwell con memoria limitada, sacrificando precisión mediante cuantización a 4 bits. Es relevante ahora porque permite servir un modelo de contexto nativo de 1.048.576 tokens (operado aquí a 262.144) en una única RTX PRO 6000 Blackwell con 96 GB, con un throughput medido de 101,7 a 128,5 tokens/s según la profundidad de contexto.

La ficha debe leerse con cautela: se trata de una conversión independiente no avalada por Tencent, orcarouter ni el autor de Basalt, y la edición abliterada (eliminación de rechazos) introduce una divergencia medible frente a los pesos BF16 originales de Tencent (divergencia KL media de 0,731 en texto neutro, frente a 0,230 si se reponen los valores originales en los tensores editados).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con codificador de visión; 42 capas; edición "abliterated" de Hy4.1-flash |
| Parametros totales | 220.000 millones (220B), de los cuales 64B en tabla de búsqueda (*lookup table*) |
| Parametros activos | 12.000 millones (12B) por token |
| Longitud de contexto | 1.048.576 tokens nativo; servido en este paquete a 262.144 tokens |
| Tipos de cuantizacion | NVFP4 con redondeo GPTQ (expertos enrutados); resto del modelo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (`tencent-hy-license`) |
| Formato de pesos | Basalt pack (`.basalt`), archivo único de 157.053.758.461 bytes; SHA-256 `4948ff608b1ddcc85c9234be49206f8d5da7170b28bfb73e7fb7016b5933b14d` |
| Modelo base | `orcarouter/Hy4.1-flash-abliterated-NVFP4` |
| Pipeline | image-text-to-text |
| Descargas / likes | 40.490 descargas; 1 like |

## Arquitectura y entrenamiento

El modelo subyacente, Hy4.1-flash de Tencent, es un MoE de 42 capas con 220B parámetros totales y 12B activos, que incluye un codificador de visión para entradas image-text-to-text. La edición abliterated de orcarouter modifica los pesos BF16 mediante una "edición de bajo rango de los escritores del flujo residual": elimina 39 de 3.072 direcciones de salida en el embedding de tokens y en la salida de atención de las 42 capas, 195 direcciones en cada una de las cuatro proyecciones de valor de Engram, y altera las down-projections de los expertos compartidos, la matriz de salida de los expertos enrutados (41 capas) y la salida MLP de la primera capa. Los expertos enrutados de 4 bits fueron redondeados con GPTQ, calibrados con chat general y con las propias respuestas del modelo editado a prompts dañinos.

La conversión de L3Digital no aplicó calibración propia. Los expertos enrutados se trasladaron bit a bit desde el checkpoint de orcarouter sin volver a redondear; el resto se convirtió a GGUF BF16 con `convert_hf_to_gguf.py` de llama.cpp y se empaquetó en un archivo `.basalt` junto al codificador de visión. No se incluye drafter: el drafter DFly2.1 de Hy4.1-flash no es aceptado por el conversor de Basalt 0.11.0, por lo que solo está disponible la decodificación por búsqueda en prompt (*prompt lookup*), activada por defecto.

## Capacidades

- Generación de texto, modo de razonamiento (*thinking*, activado por defecto) y llamadas a herramientas (*tool calling*), verificadas en las comprobaciones del autor.
- Capacidad multimodal de imagen a texto: tres comprobaciones sencillas de visión superadas.
- Razonamiento de varios pasos y uso en agentes por el diseño MoE y el contexto largo.
- Contexto muy extenso (hasta 1.048.576 tokens nativos), con un prompt verificado de 130.982 tokens con respuesta comprobada.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Ausencia de drafter especulativo; solo prompt lookup para acelerar repeticiones de texto.
- Edición "abliterated" que reduce rechazos, aunque no los elimina por completo: con thinking activado se midieron 3 y 1 rechazos de 100 entre dos jueces (y 17 y 0 respuestas parciales); con thinking desactivado, 14 y 9 rechazos de 100.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens servidos, lo que permite incrustar historiales extensos, catálogos y documentación sin truncar. El tool calling verificado (media de 90,7/100 en tres ejecuciones) habilita la integración con APIs de pedidos y CRM.
- Generación y revisión de código en producción: HumanEval medido en 93,3% y soporte de tool calling lo hacen adecuado para asistentes de IDE, generación de parches y pipelines de CI/CD con agentes que consultan repositorios y ejecutan pruebas.
- Razonamiento matemático y científico: GSM8K 95,5% (primeros 200 problemas del test) y GPQA Diamond 89,9% (178 de 198) lo sitúan como candidato para tutoría técnica, verificación de cálculos y asistencia a investigación, especialmente con thinking activado.
- Análisis de documentos e imágenes en un solo paso: el pipeline image-text-to-text con codificador de visión permite extraer información de capturas, gráficos y tablas junto con texto, con un único modelo y sin pipeline externo de OCR.
- Agentes autónomos con memoria larga: los 130.982 tokens de prompt verificado con respuesta comprobada permiten mantener estado de agente, trazas de herramientas y archivos de proyecto en una sola ventana, reduciendo la necesidad de resumen intermedio.
- Investigación sobre modelos sin censura: la edición abliterated y la publicación de métricas de fidelidad (KLD y acuerdo de siguiente token) la convierten en una referencia para estudiar el coste de las ediciones de rechazo sobre rendimiento y alineamiento.
- Evaluación de cuantización NVFP4: el paquete permite comparar frente a los BF16 originales de Tencent con métricas publicadas (KLD 0,731 frente a 0,230 con valores restaurados), útil para equipos que deciden si adoptar 4 bits en sus propios despliegues.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas de test) | 95,5% | Medición de L3Digital sobre el paquete |
| HumanEval | 93,3% | Medición de L3Digital sobre el paquete |
| GPQA Diamond | 89,9% (178 de 198) | Una ejecución conjunta |
| Tool calling | Media 90,7/100 en tres ejecuciones | La puerta de seguridad falló en las tres |
| Velocidad de escritura | 101,7 a 128,5 tokens/s | Según profundidad de contexto, RTX PRO 6000 Blackwell |
| Divergencia KL media vs BF16 de Tencent (texto neutro) | 0,731 | Edición y redondeo juntos; 0,230 con valores originales restaurados |
| Acuerdo de siguiente token vs BF16 de Tencent | 65,1% en texto agentico; 83,0% en código; 84,1% en texto neutro | Edición y redondeo juntos |
| Rechazos (thinking activado) | 3 y 1 de 100 según dos jueces; 17 y 0 parciales | 100 prompts dañinos |
| Rechazos (thinking desactivado, temp. 0, máx. 100 tokens) | 14 y 9 de 100; 28 y 9 parciales | 100 prompts dañinos |

No se dispone de comparativas publicadas frente a modelos alternativos en la información proporcionada.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria: el paquete NVFP4 requiere hardware Blackwell para ejecutarse.
- Memoria medida: 86,1 GiB de VRAM y 2,9 GiB de RAM de host tras la carga, con límite de contexto de 262.144 tokens, sobre RTX PRO 6000 Blackwell (96 GB).
- No cabe en GPUs de consumo actuales (RTX 4090 con 24 GB, RTX 5090 con ~32 GB): el paquete ocupa 146,3 GiB y no hay variantes GGUF de menor precisión publicadas en la información disponible.
- Motor de inferencia: Basalt (0.11.0 probado), compilado con la familia `hy4flash` (`BASALT_MODELS` debe incluir `hy4flash` o ser `all`).
- Opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato `.basalt`; el paquete está diseñado específicamente para Basalt.
- Latencia y throughput: 101,7 a 128,5 tokens/s según profundidad de contexto, sin drafter; solo prompt lookup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt (este) | 220B totales / 12B activos | 1.048.576 nativo; 262.144 servido | GSM8K 95,5%; HumanEval 93,3%; GPQA Diamond 89,9% | other (`tencent-hy-license`) | Basalt pack, 157,1 GB, requiere Blackwell |
| `orcarouter/Hy4.1-flash-abliterated-NVFP4` | 220B / 12B activos | no disponible | El autor informa KLD 0,303 frente a BF16 (su propia edición) | no disponible | Checkpoint NVFP4 sin empaquetar |
| `jesdga/Hy4-flash-Basalt` (Hy4-flash, versión anterior) | no disponible | no disponible | no disponible | no disponible | Paquete Basalt publicado por el autor del motor |
| Hy4.1-flash original de Tencent (BF16) | 220B / 12B activos | 1.048.576 nativo | Referencia base de fidelidad; no incluye edición abliterated | `tencent-hy-license` | Pesos BF16 originales |

No hay datos suficientes en la información proporcionada para comparar rendimiento frente a alternativas de tamaño o categoría similares (por ejemplo, otros MoE abiertos de visión de gran tamaño).

## Limitaciones y advertencias

- La edición abliterated introduce sesgos y cambios de comportamiento: el acuerdo de siguiente token con los BF16 originales de Tencent cae al 65,1% en texto agentico.
- Riesgo elevado de alucinación en razonamiento largo y matemáticas: el propio orcarouter admite que la cuantización a 4 bits es "claramente degradada frente a BF16 (KLD 0,303)" y que "el razonamiento largo y las matemáticas se rompen primero".
- No elimina completamente los rechazos: entre el 1% y el 14% de respuestas a prompts dañinos fueron rechazos según el juez y la configuración; las métricas con thinking desactivado son peores.
- La puerta de seguridad del benchmark de tool calling falló en las tres ejecuciones; conviene revisar el uso en flujos con acciones irreversibles.
- Licencia `tencent-hy-license` con condiciones adicionales: revisar el archivo `LICENSE` antes de cualquier uso comercial o redistribución.
- Requiere hardware NVIDIA Blackwell; no hay alternativa de cuantización de menor tamaño publicada.
- Sin drafter: el rendimiento especulativo de Hy4.1-flash (DFly2.1) no está disponible en este paquete.
- La tarjeta no declara idiomas soportados; el comportamiento multilingüe queda sin verificar.
- Conversión independiente no avalada por Tencent, orcarouter ni el autor de Basalt.
- El tamaño del paquete (146,3 GiB) y los requisitos de memoria (86,1 GiB de VRAM) descartan su uso en entornos de escritorio o GPUs consumer.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Modelo base (NVFP4): https://huggingface.co/orcarouter/Hy4.1-flash-abliterated-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- Colección de paquetes Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Paquete de la generación anterior: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Perfil del autor de la conversión: https://huggingface.co/L3Digital
