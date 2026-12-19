# meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-assistant es el drafter DFlash-2 cuantizado en NVFP4 que acompaña al modelo base Muse-Glimmer-1.5-30B-NVFP4, desarrollado por Meta Superintelligence Labs. No es un modelo generativo independiente, sino un componente de decodificación especulativa: un modelo auxiliar de aproximadamente 2,8B de parámetros y 5 capas que propone tokens candidatos para que el modelo principal de 29,6B los verifique en paralelo, acelerando así la inferencia.

El modelo principal al que sirve es un transformer causal denso de 29,6B de parámetros con un encoder de percepción ViT-G/14 de unos 1,8B, contexto de más de 1M de tokens y soporte nativo de imagen y vídeo como entrada. La variante NVFP4 está pensada para GPUs NVIDIA Blackwell con Tensor Cores nativos de NVFP4, y se entrenó mediante destilación con conciencia de cuantización (QAD) desde el modelo en BF16.

Su relevancia radica en que forma parte de un paquete de despliegue local optimizado (junto con el motor muse-inference y una variante INT4) que busca reducir latencia y huella de memoria en hardware de consumo sin degradar de forma apreciable la calidad del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (modelo principal) con drafter DFlash-2 de 5 capas para decodificacion especulativa |
| Parametros totales | ~2,8B en el drafter; ~29,6B en el modelo base (incluye encoder de vision de ~1,8B) |
| Parametros activos | No disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 1M+ tokens (modelo base) |
| Tipos de cuantizacion | NVFP4 (W4A16, bloques 1x16) en atencion, MLP y proyeccion de features del drafter; esquema INT4 alternativo en el modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB) |

## Arquitectura y entrenamiento

El drafter DFlash-2 tiene aproximadamente 2,8B de parámetros distribuidos en 5 capas y se entrenó con QAT en configuración W4A16: pesos NVFP4 en bloques de 1x16 con escalas FP8 y escala tensorial FP32, sin cuantización de activaciones ni de KV-cache. El modelo principal que acompaña es un transformer causal denso de 29,6B parámetros, 52 capas, dimensión oculta 6656, atención con patrón repetido [Local, Local, Local, Global], ventana deslizante de 2048, GQA 32:2 (ratio 16:1), FFN SwiGLU de dimensión intermedia 19.968, RoPE con θ=500.000 en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y encoder de percepción ViT-G/14 de 50 capas con patch de 14 píxeles.

La cuantización se obtuvo mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16. Según la model card, el esquema NVFP4 presenta una pérdida media de precisión del 1,3% frente al 2,0% del esquema INT4, con consumo de memoria similar. La decodificación especulativa con DFlash-2 permite acelerar la generación en hardware compatible (Blackwell para NVFP4; Apple M5+, GPUs NVIDIA pre-Blackwell, AMD/Intel y CPU para INT8/INT4). El conocimiento del modelo base tiene fecha de corte 2026-02-28.

## Capacidades

- Generación de texto con razonamiento y trazas de razonamiento más concisas que la versión 1.0.
- Generación de código y tareas de programación complejas.
- Flujos agénticos multi-paso con uso de herramientas (tool calling).
- Entrada multimodal: texto, imagen y vídeo (hasta 4.096 tokens visuales por imagen); salida únicamente de texto.
- Manejo de contexto largo de 1M+ tokens para sesiones prolongadas de código y agentes.
- Decodificación especulativa acelerada mediante el drafter DFlash-2.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de programación en local: el modelo base con el drafter DFlash-2 permite autocompletado y generación de código en estaciones de trabajo con GPU Blackwell, manteniendo contexto de 1M+ tokens para proyectos grandes.
- Agentes autónomos de varios pasos: el soporte de tool calling y el razonamiento conciso reducen el número de tokens generados y el coste computacional en bucles de agente.
- Análisis de documentos con imágenes: el encoder ViT-G/14 permite procesar capturas, diagramas o vídeos junto con texto en tareas de extracción y resumen.
- Servicio HTTP local para aplicaciones existentes: el motor muse-inference expone un servidor local compatible con aplicaciones de IA que ya usan APIs de chat.
- Prototipado de investigación en decodificación especulativa: el drafter sirve como referencia para estudiar el impacto de DFlash-2 en throughput y latencia.
- Despliegue en hardware de consumo con cuantización INT4: la variante INT4 del modelo base y su drafter permiten ejecutar el sistema en Apple M5+ o GPUs AMD/Intel cuando no hay Tensor Cores NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida media de precisión de la cuantización: 1,3% para NVFP4 y 2,0% para INT4 frente al modelo BF16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo del drafter ocupa 1,9 GB en safetensors, pero el modelo base de 29,6B requiere bastante más memoria (no se indica cifra exacta).
- GPU recomendadas: NVIDIA Blackwell (Tensor Cores NVFP4 nativos) para el esquema NVFP4; Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel y CPU para el esquema INT8/INT4.
- Compatibilidad con GPU de consumo: sí, mediante el esquema INT4 y ejecución W4A16 con activaciones BF16/FP16 en runtimes sin aceleración nativa.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch y Helion), con servidor HTTP local; también se mencionan formatos GGUF (Q4_1/Q8_0) para el encoder de percepción en la variante INT4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-assistant | ~2,8B (drafter) | 1M+ (modelo base) | Apache 2.0 | Drafter DFlash-2 NVFP4 para decodificación especulativa |
| Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B | 1M+ | Apache 2.0 | Modelo base al que sirve el drafter |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Apache 2.0 | Versión de referencia sin cuantizar |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El drafter no es un modelo autónomo: solo funciona acoplado al modelo base Muse-Glimmer-1.5-30B-NVFP4 en un pipeline de decodificación especulativa.
- La cuantización NVFP4 introduce una pérdida media de precisión del 1,3% frente al modelo BF16; el esquema INT4 pierde un 2,0%.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream aún no está disponible; la model card remite a una guía de inicio temporal.
- El conocimiento del modelo base tiene fecha de corte 2026-02-28.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- El repositorio tiene muy pocas descargas (2) y ningún like en el momento de la consulta, lo que sugiere un lanzamiento reciente o poco adoptado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de los componentes de terceros (encoder de percepción, datasets).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper NVFP4 sin escala global: https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
