# AnosVoldigoad1/Qwen3.5-2B-Basalt-NVFP4-INT8

## Resumen

Qwen3.5-2B-Basalt-NVFP4-INT8 es un paquete de cuantizacion publicado por AnosVoldigoad1 sobre el modelo base Qwen/Qwen3.5-2B, curado por P.AI Studio para su ecosistema PAI LLM Hub. No es un modelo entrenado desde cero: es una redistribucion del Qwen3.5-2B multimodal (pipeline image-text-to-text) en multiples formatos cuantizados orientados a inferencia local en GPUs NVIDIA Blackwell (sm_120), junto con variantes GGUF e INT8-ConvRot para entornos mas generales. El modelo base cuenta con 1.881.825.088 parametros segun los metadatos del Hub y cubre once idiomas declarados, incluyendo castellano.

El paquete destaca por ofrecer dos ramas: la oficial, derivada directamente del checkpoint de Qwen, y la denominada Heretic, derivada de coder3101/Qwen3.5-2B-heretic con las salvaguardas de rechazo reducidas. Incluye formatos NVFP4 Compact (2,33 GB) y Standard (2,90 GB), INT8-ConvRot en safetensors (3,06-3,18 GB) y GGUF Q4_K_M y Q8_0 (1,27-2,01 GB) con proyector multimodal mmproj-F16. Es relevante ahora porque demuestra la infraestructura emergente de cuantizacion FP4 nativa para las GPUs consumer RTX 50 y porque permite ejecutar un modelo de vision-lenguaje de 2B en 8 GB de VRAM.

La licencia heredada del base es Apache 2.0. El repositorio del Hub ocupa 24,0 GB e incluye tanto los pesos como los ficheros de soporte (tokenizador, configuracion y proyector de vision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 Compact, NVFP4 Standard, INT8-ConvRot, GGUF Q4_K_M, GGUF Q8_0, proyector mmproj-F16 |
| Idiomas soportados | en, fa, ar, zh, de, fr, es, ja, ko, ru, tr y multilingue |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | .basalt, .safetensors (INT8), .gguf |
| Libreria / motor | basalt (PAI-Basalt v0.12.0+ para sm_120); GGUF compatible con llama.cpp |
| Pipeline | image-text-to-text |
| Tarea | conversational, multimodal con vision |
| Metodo de cuantizacion | imatrix para GGUF; rotacion para INT8-ConvRot; NVFP4 nativo Blackwell |
| Requisito de GPU (formatos .basalt) | NVIDIA Blackwell sm_120 (RTX 5050 a RTX 5090) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-2B, un transformer multimodal de aproximadamente 1,88 mil millones de parametros que procesa entradas de imagen y texto (pipeline image-text-to-text). La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni la composicion del dataset de preentrenamiento del modelo base.

Respecto a la cuantizacion, el paquete incluye NVFP4 nativo sobre sm_120 con tablas auxiliares BF16 sin cuantizar en la variante Standard, y empaquetados compactos que reducen las incrustaciones y el proyector de vision a FP4 en la variante Compact. La rama INT8-ConvRot aplica cuantizacion de rotacion en INT8. Los GGUF se generaron con imatrix, y se proporcionan tanto el modelo de lenguaje en Q4_K_M o Q8_0 como el proyector de vision mmproj-F16 (0,67 GB). Las variantes Heretic se derivan de coder3101/Qwen3.5-2B-heretic, que presume de reduccion de rechazos; no se documenta el procedimiento exacto de entrenamiento o destilacion aplicado por el autor original.

## Capacidades

- Generacion de texto conversacional multilingue en once idiomas declarados (en, fa, ar, zh, de, fr, es, ja, ko, ru, tr), con castellano incluido.
- Comprension de imagen (vision): el pipeline image-text-to-text y el fichero mmproj-F16 indican soporte de entradas multimodales imagen + texto.
- Modo conversacional con historial multi-turno.
- Soporte de MTP segun la model card (soporte multimodal y MTP en el paquete NVFP4 Compact).
- Etiquetas think: la model card no las menciona explicitamente; no disponible su confirmacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles explicitamente.
- Variante Heretic sin censura de rechazo (la variante oficial conserva los filtros originales).
- Servidor local con API compatible con OpenAI y Anthropic mediante PAI-Basalt (`basalt.exe serve ... --port 8080 --kv nvfp4`).

## Casos de uso

- Asistente local multimodal en GPUs consumer de 8 GB: la variante NVFP4 Compact (2,33 GB) permite cargar el modelo con vision y MTP en una RTX 5050 o RTX 5060, ofreciendo una alternativa local sin dependencia de la nube para describir imagenes o responder preguntas sobre capturas de pantalla.
- Automatizacion de soporte con imagenes: el modelo puede recibir una imagen de un error o producto junto con texto y devolver una explicacion; su tamano y cuantizacion permiten desplegarlo en un portatil con GPU Blackwell para prototipos rapidos.
- Procesamiento de documentos escaneados: al aceptar image-text-to-text, sirve para extraer resumenes o campos clave de capturas, etiquetas o facturas en flujos de trabajo locales donde la privacidad impide usar API externas.
- Despliegue en llama.cpp sobre hardware heterogeneo: las variantes GGUF Q4_K_M (1,28 GB) y Q8_0 (2,01 GB) con mmproj-F16 permiten ejecutar el modelo en CPU, Vulkan o GPUs anteriores, integrandolo en herramientas como llama.cpp para entornos sin Blackwell.
- Front-end de servidor local compatible con OpenAI y Anthropic: el servidor PAI-Basalt expone la API que permite sustituir llamadas a modelos en la nube en aplicaciones ya escritas para estos formatos, en un entorno de desarrollo o demo offline.
- Experimentacion comparativa de cuantizaciones: el paquete reune seis formatos distintos del mismo modelo (NVFP4 Compact/Standard, INT8-ConvRot, GGUF Q4_K_M/Q8_0, con y sin Heretic), lo que lo convierte en un banco de pruebas practico para medir fidelidad frente a velocidad en hardware Blackwell.
- Evaluacion de la rama Heretic: el investigador interesado en estudiar el efecto de la reduccion de rechazos puede comparar directamente `heretic-*` frente a las variantes oficiales con el mismo formato de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en funcion del formato:
  - NVFP4 Compact (.basalt): 2,33 GB de pesos; la model card recomienda GPUs Blackwell de 4-8 GB.
  - NVFP4 Standard (.basalt): 2,90 GB de pesos; orientado a 12-32 GB de VRAM segun la model card.
  - INT8-ConvRot (.safetensors): 3,06-3,18 GB de pesos.
  - GGUF Q4_K_M: 1,28 GB (mas 0,67 GB del mmproj-F16 para vision).
  - GGUF Q8_0: 2,01 GB (mas 0,67 GB del mmproj-F16).
- GPUs recomendadas: NVIDIA Blackwell sm_120 (RTX 5050, RTX 5060, RTX 5070 Laptop/Desktop y superiores) para los formatos .basalt.
- Cabe en GPU consumer: si, concretamente en GPUs Blackwell de 8 GB en el formato Compact; los GGUF pueden ejecutarse en GPUs anteriores, CPU o Vulkan.
- Opciones de despliegue:
  - PAI-Basalt v0.12.0+ (Windows x64, sm_120) para ficheros .basalt, con servidor local compatible con OpenAI y Anthropic.
  - llama.cpp para los GGUF.
  - El repositorio stock jesdga95/basalt no habilita todas las anchuras de capa de este modelo; se requiere la bifurcacion PAI-Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos cuantizados | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Basalt-NVFP4-INT8 (este paquete) | 1,88 B | no disponible | NVFP4 Compact/Standard, INT8-ConvRot, GGUF Q4_K_M/Q8_0 | Apache 2.0 | Multimodal (vision), variante Heretic, requere motor PAI-Basalt para .basalt |
| Qwen/Qwen3.5-2B (base) | 1,88 B | no disponible | Pesos originales no cuantizados | Apache 2.0 | Checkpoint de referencia; sin cuantizaciones especificas para sm_120 |
| coder3101/Qwen3.5-2B-heretic | no disponible | no disponible | no disponible | no disponible | Base de las variantes Heretic del paquete |
| Otros modelos cuantizados de la misma familia difundidos en GGUF | no disponible | no disponible | GGUF (varias precisiones) | dependiente del base | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Los formatos .basalt requieren PAI-Basalt v0.12.0+ en Windows x64 sobre GPU Blackwell sm_120; el basalt stock no soporta todas las anchuras de capa de este modelo.
- La model card no documenta la longitud de contexto, los detalles de la arquitectura, los datos de entrenamiento ni los benchmarks: la evaluacion de calidad debe realizarse empíricamente.
- Las variantes Heretic reducen los mecanismos de rechazo; su uso en produccion debe considerar los riesgos legales, de confianza y de contenido inapropiado segun el contexto desplegado.
- Riesgo de alucinacion propio de modelos de 2 B parametros: la ventana de contexto desconocida y el tamano reducido sugieren fiabilidad limitada en tareas de razonamiento extenso.
- Como el modelo base es multimodal con vision y el proyector mmproj-F16 no esta incluido en los ficheros .basalt? (se menciona como soporte multimodal dentro del paquete NVFP4): conviene verificar en produccion si la imagen se sirve correctamente desde los .basalt sin fichero separado.
- El repositorio ocupa 24 GB: la descarga completa es costosa; conviene descargar solo el conjunto necesario (`hf download ... --local-dir models`).
- No se garantiza soporte de tool calling ni de agentes; no estan documentados en la model card.
- Los sesgos linguisticos y culturales del modelo base (Qwen) no estan documentados en la informacion disponible; los idiomas con menos presencia en el dataset original pueden degradarse.
- Para la variante Heretic, la licencia Apache 2.0 se hereda del base, pero conviene verificar si el modelo heretic mantiene exactamente los mismos terminos.

## Enlaces

- Hugging Face: https://huggingface.co/AnosVoldigoad1/Qwen3.5-2B-Basalt-NVFP4-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo heretic: https://huggingface.co/coder3101/Qwen3.5-2B-heretic
- Curador P.AI Studio: https://huggingface.co/P-AI-Studio
- Motor PAI-Basalt (releases): https://github.com/P-AI-Studio/PAI-Basalt/releases
- Repositorio PAI-Basalt: https://github.com/P-AI-Studio/PAI-Basalt
- Motor basalt original: https://github.com/jesdga95/basalt
