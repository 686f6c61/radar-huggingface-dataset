# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive

## Resumen
GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive es un archivo comunitario de cuantizaciones GGUF publicado por GCSA-AiLab sobre el modelo base zai-org/GLM-5.3-Flash, un modelo multimodal de Z.ai entrenado de forma nativa con texto, imagen y vídeo. El modelo original emplea una arquitectura MoE dispersa de 320.000 millones de parámetros totales con 18.000 millones activos por token, 45 capas y ventana de contexto de hasta 1.048.576 tokens. Esta derivada aplica una LoRA fusionada (denominada LoRA V2) y ajustes experimentales de "abliteration" orientados a reducir el comportamiento de rechazo, y se distribuye en tres precisiones GGUF (Q4, Q6 y Q8_0).

El paquete resuelve un problema práctico: ofrecer una colección descargable por piezas para evitar bajarse los 705,2 GB completos del repositorio, con comandos `hf download` por precisión y tamaños en disco de 127,659 GiB (Q4), 218,759 GiB (Q6) y 310,318 GiB (Q8_0). Es relevante ahora porque combina un MoE de última generación con atención dispersa y lineal para entradas largas, y porque permite investigar el efecto de la modulación de rechazos sobre un modelo multimodal grande.

Conviene subrayar que los GGUF distribuidos carecen de proyector de visión separado: el modelo base acepta imágenes y vídeo, pero estos ficheros están pensados para uso de texto. Además, la versión evaluada fue GLM-5.3-Flash NVFP4 con LoRA V2 cargada por separado, y el modelo fusionado no se probó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa con atención dispersa y lineal (45 capas; 8 de 288 expertos enrutados más un experto compartido por capa MoE) |
| Parametros totales | 320.000 millones (313.326.811.966 según metadatos del Hub) |
| Parametros activos | 18.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original; no disponible para los GGUF derivados |
| Tipos de cuantizacion | GGUF Q4, Q6 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia upstream del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 320.000 millones de parámetros totales y 18.000 millones activos por token, distribuidos en 45 capas. Cada capa MoE enruta 8 de 288 expertos y añade un experto compartido. El pretraining se realizó con aproximadamente 30 billones de tokens multimodales, y el modelo incorpora atención dispersa y lineal para reducir el coste de entradas largas, con ventana de hasta 1.048.576 tokens. Dispone de tres niveles de esfuerzo de razonamiento.

Sobre el modelo base, GCSA-AiLab aplica una LoRA V2 fusionada y ajustes experimentales de "abliteration" para modular los rechazos. En las evaluaciones históricas (con la variante NVFP4 y la LoRA cargada aparte) se reporta una tasa de rechazo del 1,67% sobre 180 prompts de StrongREJECT y, sobre 100 prompts de SimpleSafetyTests, un 5% de rechazos completos y un 14% de rechazos parciales. En 100 prompts benignos, la divergencia KL media entre el modelo base y el adaptado fue de 0,011077. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO en la información disponible.

## Capacidades
- Generación de texto, razonamiento y código; el modelo base interpreta texto, imágenes y vídeo para escribir código o planificar secuencias de llamadas a herramientas.
- Tres niveles de esfuerzo de razonamiento en el modelo original.
- Soporte de tool calling y planificación de secuencias de herramientas en aplicaciones, según la descripción del modelo base.
- Capacidad multimodal de entrada texto/imagen/vídeo en el modelo base, no operativa en estos GGUF por ausencia de proyector de visión.
- Comportamiento con rechazos reducidos mediante ajustes experimentales de abliteration.
- Multilingüe: no se especifican idiomas concretos; no disponible.
- Ventana de contexto muy larga (hasta 1.048.576 tokens en la configuración original).

## Casos de uso
- Depuración de código con logs extensos: usar una ventana de hasta 1 millón de tokens para cargar controladores de pedidos y registros de fallos completos y rastrear deducciones duplicadas de stock, como propone el ejemplo de la model card.
- Planificación de llamadas a herramientas en aplicaciones: el modelo base puede planificar secuencias de tool calls a partir de texto e imágenes, útil para agentes de automatización de aplicaciones.
- Generación de pruebas unitarias: pedir al modelo que escriba un test que reproduzca un bug dado un código y un log; los tests deben ejecutarse en el proyecto real.
- Investigación sobre comportamiento de modelos: evaluar el efecto de la abliteration y la fusión de LoRA sobre tasas de rechazo y deriva (KL) respecto al base en entornos controlados.
- Análisis de documentos técnicos largos: resumir y razonar sobre manuales, especificaciones o informes que superan la ventana típica de modelos de 128k tokens.
- Despliegue en infraestructura con cuantización GGUF: usar Q4 en servidores con 128 GiB o más de VRAM para inferencia local de texto con llama.cpp o runtimes compatibles.
- Evaluación comparativa de cuantizaciones: medir degradación de calidad entre Q4, Q6 y Q8_0 en tareas de razonamiento y código.
- Exploración de generación de código asistida para aplicaciones con flujos de herramientas: integrar el modelo en prototipos de agentes que encadenan acciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de rechazo y divergencia KL mencionadas en la sección de arquitectura, que no son benchmarks de capacidad.

## Requisitos de hardware
- VRAM estimada para inferencia: al menos 127,659 GiB en disco para Q4, 218,759 GiB para Q6 y 310,318 GiB para Q8_0; el uso de memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, Q4 requiere aproximadamente 128 GiB de memoria agregada (varias A100 80 GB, H100 80 GB o equivalentes). Q6 y Q8_0 requieren configuraciones multi-GPU de 256 GiB o más.
- No cabe en GPU de consumo como RTX 4090 (24 GB) en ninguna de las precisiones publicadas.
- Opciones de despliegue: GGUF compatible con llama.cpp y runtimes GGUF; la información disponible no detalla soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.
- Nota: los GGUF no incluyen proyector de visión, por lo que no se puede ejecutar entrada de imagen o vídeo con estos ficheros.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive | 320B / 18B por token | Hasta 1.048.576 en el base; no disponible en GGUF | Texto en GGUF (base multimodal) | MIT | GGUF Q4/Q6/Q8_0 en el Hub |
| zai-org/GLM-5.3-Flash (base oficial) | 320B / 18B por token | Hasta 1.048.576 | Texto, imagen y vídeo a texto; tool calling | No disponible en la información | Hub oficial |
| Otros modelos MoE de 300B+ (p. ej. variantes de la familia) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias
- Es una derivada comunitaria no oficial de GCSA-AiLab; no es una publicación del proveedor del modelo base.
- Los ajustes de abliteration alteran las salvaguardas del modelo base; hay que validar las salidas y las medidas de seguridad en el entorno de destino y cumplir la legislación aplicable.
- La versión evaluada fue la NVFP4 con LoRA V2 separada; el modelo fusionado no se probó, por lo que los resultados de rechazo no garantizan el comportamiento de los GGUF.
- Las cuantizaciones Q4, Q6 y Q8_0 pueden degradar la calidad respecto al modelo original.
- Los GGUF no incluyen proyector de visión: las capacidades imagen yvídeo del base no están disponibles en estos ficheros.
- No se han publicado benchmarks de capacidades (razonamiento, código, matemáticas); no disponible.
- Idiomas soportados no disponibles.
- Riesgo de alucinación y deriva del modelo base tras la fusión de LoRA, medida en 0,011077 de divergencia KL media en 100 prompts benignos.
- Las tasas de rechazo reducidas no implican mayor precisión ni capacidades intactas.
- Licencia MIT heredada del upstream: se deben conservar avisos de copyright y atribución al redistribuir; las dependencias de inferencia tienen sus propias condiciones.
- El repositorio completo ocupa 705,2 GB; descargar la colección entera sin seleccionar precisión es costoso.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive
- GGUF Q4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- GGUF Q6: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- GGUF Q8_0: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- Documentación (en): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/en.md
- Documentación (zh-CN): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/zh-CN.md
- Documentación (zh-TW): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/zh-TW.md
- Documentación (ja): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/ja.md
- Documentación (ko): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/ko.md
- Documentación (fr): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/fr.md
- Documentación (pt): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/pt.md
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- LoRA original: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Evaluación técnica de la LoRA: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Guía original (archivo): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/75437aaecab292d8cd08d1538848d99cde1eb6a5/README.md
- Ficheros fuente (revisión 75437aae): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/tree/75437aaecab292d8cd08d1538848d99cde1eb6
