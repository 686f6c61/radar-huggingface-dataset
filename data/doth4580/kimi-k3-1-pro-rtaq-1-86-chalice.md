# doth4580/Kimi-K3.1-Pro-RTAQ-1.86-CHALICE

## Resumen

Kimi-K3.1-Pro-RTAQ-1.86-CHALICE es un paquete de cuantización publicado por el usuario doth4580 sobre el modelo multimodal moonshotai/Kimi-K3.1-Pro, desarrollado originalmente por Moonshot AI. Se trata de una compresión agresiva a 1,86 bits por peso (bpw) de un modelo MoE de 2,8 billones de parámetros totales con 104.000 millones de parámetros activos, 93 capas y una ventana de contexto de 1 millón de tokens, orientada a su despliegue en clústeres de NVIDIA DGX Spark con GPU GB10.

El paquete combina cuatro técnicas de cuantización propietarias (RTAQ, CMPQ, JointQ y CHALICE-NVFP4) sobre dos formatos de almacenamiento: contenedores TFP5 v5 para los expertos enrutados del MoE y tensores NVFP4/BF16 estándar para el núcleo denso, la espina crítica y el codificador visual MoonViT-V2 de 401 millones de parámetros. El resultado ocupa 714,5 GB en disco y reduce el modelo a 82,03 GiB por rango con TP=8, dejando entre 22 y 25 GiB libres por rango con contexto activo de 256K.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización sub-2-bit aplicada a un modelo de razonamiento de escala extrema, con protección explícita de los expertos críticos para la terminación del razonamiento; por otro, advierte de que no es un modelo autónomo, sino un artefacto de pesos que requiere código personalizado y hardware Blackwell específico. Las descargas y los likes registrados son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente con 93 capas: 69 KDA (atención lineal) + 24 Gated DSA; 896 expertos enrutados top-16; activación SiTU-GLU; codificador visual MoonViT-V2 (401M) |
| Parametros totales | 44.091.415.296 en el checkpoint safetensors del repo; 2,8T en el modelo base según la model card |
| Parametros activos | 104B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base); 256K de contexto activo en el despliegue de referencia |
| Tipos de cuantizacion | Asym-TFQ5 variable-rate (1,5–4,0 bpw, media 1,8635 bpw), CHALICE-NVFP4, Gold BF16, KV cache bf12 |
| Idiomas soportados | en, zh, code |
| Licencia | kimi-k3.1-pro (other, ver LICENSE del repo) |
| Formato de pesos | safetensors (94 shards nonmoe) + contenedores binarios TFP5 v5 (.tffp5) + codebook PWV5 v5 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 93 capas que combina dos mecanismos de atención: 69 capas KDA (atención lineal, presumiblemente una variante de atención con decaimiento o kernel) y 24 capas Gated DSA (atención dispersa con compuerta). El bloque MoE utiliza 896 expertos enrutados con top-16 y activación SiTU-GLU, además de expertos compartidos. La model card menciona también atención latente MoE y AttnRes como componentes de la arquitectura. El codificador visual es MoonViT-V2 con 401M de parámetros, lo que habilita la pipeline image-text-to-text.

El entrenamiento original de Kimi-K3.1-Pro no se detalla en la información disponible: no se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta esta ficha es el proceso de cuantización posterior. Los expertos enrutados (247.296 matrices, 594,08 GiB) se almacenan en 92 contenedores TFP5 v5 con un codebook gaussiano PWV5 compartido y verificado por XXH64. La asignación RTAQ fija un umbral tau de 0,8 y distribuye las tasas en cinco niveles (rate_x2 de 3 a 8, es decir, 1,5 a 4,0 bpw); los 13 expertos por capa críticos para la etiqueta de cierre de razonamiento se fijan a 3,33 bpw para evitar bucles de razonamiento infinito, mientras que los expertos fríos bajan a 1,67 bpw. CMPQ (lambda 0,05) atenúa la deriva secuencial en la calibración LDLQ a lo largo de las 92 capas, y JointQ re-resuelve las escalas acopladas por el Hessiano con una búsqueda Viterbi de trellis de L=16, equilibrado Sinkhorn en FP16 y transformada FWHT-128 ortonormal bilateral, con una tasa de aceptación del 100% en las 92 capas. La calibración FragCal-DC usa 393.216 tokens, incluidos 8.407 en posiciones de cierre de pensamiento sin solapamiento con la evaluación.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento explícito (etiquetas think) heredado del modelo base.
- Generación de código, con soporte declarado del idioma code en la model card.
- Capacidades multimodales de imagen a texto mediante el codificador MoonViT-V2.
- Comprensión multilingüe limitada a inglés, chino y código.
- Soporte de contexto largo de hasta 1M tokens en el modelo base; 256K de contexto activo en el despliegue de referencia con TP=8.
- Decodificación especulativa sin pérdida para muestreo con temperatura mayor que cero, mediante el drafter complementario DSpark-CHALICE-NVFP4.
- Almacenamiento en caché de prefijos (prefix caching) y caché KV bf12 sin pérdida.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni uso como agente autónomo, aunque el modelo base se describe como "agentic".

## Casos de uso

- Despliegue de razonamiento multimodal en clústeres DGX Spark: el paquete está dimensionado para 8 nodos GB10 con 82,03 GiB por rango, lo que permite servir un modelo de 2,8T en hardware de 128 GiB de memoria unificada coherente por nodo.
- Análisis de documentos largos con imágenes: la combinación de contexto de 256K activo y codificador visual permite procesar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Asistencia de código en producción con decodificación especulativa: el drafter DSpark de 1,52 GiB acelera la generación manteniendo salida idéntica al muestreo del modelo grande, adecuado para autocompletado e integración en pipelines de CI/CD.
- Razonamiento matemático y lógico de cadena larga: el modo de pensamiento con etiquetas think y la protección de los expertos de cierre permiten cadenas de razonamiento extensas sin bucles infinitos, útil en verificación formal o resolución de problemas.
- Investigación en cuantización extrema: el paquete sirve como referencia reproducible de técnicas sub-2-bit (RTAQ, CMPQ, JointQ) sobre un MoE de 92 capas, con verificación XXH64 de integridad y métricas de distorsión por capa (16,59 dB en L91, 17,02 dB en L92).
- Atención al cliente multilingüe en inglés y chino: conversaciones multi-turno con contexto largo y caché de prefijos para reducir latencia en prompts repetidos.
- Evaluación comparativa de formatos NVFP4 frente a trellis TFQ5: el pack separa explícitamente el núcleo denso en NVFP4 (314 matrices, 13,91 GiB) y los expertos en TFP5, lo que facilita estudios de calidad por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas del proceso de cuantización: 1,8635 bpw medios en las 247.296 matrices enrutadas, 100% de verificación XXH64 correcta, 100% de aceptación de JointQ en 92/92 capas y relaciones señal-ruido de reconstrucción de 16,59 dB (L91) y 17,02 dB (L92).

## Requisitos de hardware

- VRAM estimada: 82,03 GiB por rango con TP=8 (665,4 GiB en total), dejando 22–25 GiB libres por rango con contexto de 256K y salida máxima de 64K.
- GPU recomendadas: 8× NVIDIA DGX Spark con GB10 (sm_121a, 128 GiB de memoria unificada coherente). El formato NVFP4 y las instrucciones PTX empleadas requieren arquitectura Blackwell.
- No cabe en GPU de consumo convencionales: el tamaño del pack (714,5 GB en disco) y la necesidad de memoria unificada coherente lo excluyen de RTX 4090 o similares.
- Opciones de despliegue: librería custom del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El drafter especulativo se integra como companion separado.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificación especulativa está habilitada y que la caché de prefijos reduce el coste de prompts repetidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-RTAQ-1.86-CHALICE (este) | 2,8T totales / 104B activos | 1M (256K activo en despliegue) | Asym-TFQ5 1,86 bpw + NVFP4 + BF16 | kimi-k3.1-pro | Hugging Face, 0 descargas |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8T totales / 104B activos | 1M | BF16 | kimi-k3.1-pro | Hugging Face |
| doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 (drafter) | no disponible | no disponible | NVFP4 + BF16 | no disponible | Hugging Face, 1,52 GiB |
| Inferact/Kimi-K3.1-Pro-DSpark (drafter BF16) | no disponible | no disponible | BF16 | no disponible | Hugging Face, 4,62 GiB |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este pack frente al modelo base ni frente a otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- La cuantización a 1,86 bpw es agresiva: aunque se protegen los expertos de cierre de razonamiento, puede degradar la calidad en tareas sensibles no cubiertas por la calibración.
- El modelo base puede alucinar; la cuantización no corrige este comportamiento y podría amplificarlo en dominios poco representados en el dataset de calibración.
- Idiomas limitados a inglés, chino y código: no hay soporte declarado de castellano ni de otras lenguas.
- La licencia kimi-k3.1-pro es de tipo "other" y remite al archivo LICENSE del repo; es imprescindible revisarla antes de cualquier uso comercial.
- Requiere hardware Blackwell (GB10, sm_121a) y código personalizado; no es desplegable en stacks estándar como vLLM o llama.cpp sin adaptación.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay evidencia de comunidad ni de validación independiente.
- El campo de parámetros totales del checkpoint safetensors (44.091.415.296) no coincide con los 2,8T declarados en la model card; conviene verificar la integridad del repo antes de confiar en él.
- El uso de decodificación especulativa sin pérdida requiere el drafter complementario, que es un artefacto separado y con su propia licencia.
- La ventana de contexto activa en el despliegue de referencia es de 256K, no de 1M, por limitaciones de memoria del clúster.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Kimi-K3.1-Pro-RTAQ-1.86-CHALICE
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Drafter complementario: https://huggingface.co/doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4
- Drafter BF16 de referencia: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Licencia: LICENSE dentro del repositorio de Hugging Face
