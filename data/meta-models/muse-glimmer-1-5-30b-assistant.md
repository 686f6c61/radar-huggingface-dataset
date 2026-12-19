# meta-models/Muse-Glimmer-1.5-30B-assistant

## Resumen

Muse-Glimmer-1.5-30B-assistant es el drafter DFlash-2 (en BF16) publicado por Meta Superintelligence Labs para decodificacion especulativa sobre el modelo base Muse-Glimmer-1.5-30B. No es un modelo generativo autonomo: es un componente auxiliar de ~2,77B de parametros que propone tokens candidatos para que el modelo de 29,6B los verifique en paralelo, reduciendo la latencia de inferencia sin alterar la distribucion de salida.

El modelo base es un transformer causal denso de ~29,6B parametros con un encoder de percepcion ViT-G/14 de ~1,8B, contexto de 1M+ tokens, atencion con patron local/global (ventana deslizante de 2048), GQA 16:1 y soporte nativo de imagen y video. La variante assistant se libera bajo licencia Apache 2.0 y se apoya en la misma coleccion de pesos cuantizados (NVFP4 e INT4) del modelo base.

Su relevancia actual es practica: permite acelerar el despliegue local del modelo de 30B en hardware consumer y de gama profesional, y el propio autor publica el motor muse-inference (PyTorch, ExecuTorch, Helion) para explotar los kernels fusionados y los esquemas de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 para decodificacion especulativa (5 capas) sobre el modelo base Muse-Glimmer-1.5-30B (transformer causal denso con encoder de percepcion) |
| Parametros totales | 2.772.159.744 (~2,8B) en el drafter; ~29,6B en el modelo base |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 1M+ tokens (heredada del modelo base) |
| Tipos de cuantizacion | BF16 en este repo; W4A16 NVFP4 (1x16 bloques) y W4A16 INT4 (grupo 256) para el drafter en los esquemas QAD del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 5,5 GB) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el drafter DFlash-2 en BF16, con 5 capas y ~2,8B de parametros, disenado para decodificacion especulativa junto a Muse-Glimmer-1.5-30B. El drafter no es un modelo independiente: se carga en el mismo runtime que el modelo base y propone secuencias de tokens candidatos que el modelo de 30B valida en una sola pasada. En las variantes cuantizadas del modelo base, el drafter se entrena con QAT W4A16 (NVFP4 con bloques 1x16 o INT4 con grupo 256) sobre atencion, MLP y proyeccion de caracteristicas, sin cuantizar activaciones ni KV cache.

El modelo base sigue la arquitectura de Muse Glimmer 1.0: transformer causal denso de 52 capas, dimension oculta 6656, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048, atencion con compuertas, 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968 y RoPE (theta = 500.000) solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales). El encoder de percepcion es un ViT-G/14 de 50 capas, ancho 1536 y patch 14, con hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento del modelo base son multimodales, procedentes de fuentes publicas, terceros e informacion de productos y servicios de Meta, curados por redes de proveedores externos y personal de Meta. El corte de conocimiento declarado es 2026-02-28. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Como innovaciones destacables, el modelo base se distribuye con dos esquemas cuantizados obtenidos mediante destilacion consciente de cuantizacion (QAD) y con drafters DFlash-2 emparejados; la perdida media de precision declarada es del 1,3% en NVFP4 y del 2,0% en INT4.

## Capacidades

- Decodificacion especulativa: el drafter propone tokens candidatos que el modelo base verifica en paralelo, acelerando la generacion en hardware compatible.
- Generacion de texto en el modelo base, con enfasis en tareas de codigo y flujos agente.
- Razonamiento multi-paso con trazas mas cortas y secuencias de llamadas a herramientas mas concisas que en la version 1.0.
- Soporte de tool calling y function calling en el motor muse-inference, que expone un servidor HTTP local con soporte de multi-sesion.
- Entrada multimodal: texto, imagen y video; salida solo texto.
- Contexto de 1M+ tokens reforzado con entrenamiento en contexto extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local del modelo de 30B: cargar el drafter junto a Muse-Glimmer-1.5-30B en muse-inference para reducir la latencia por token en generacion autoregresiva, especialmente en tareas de codigo donde la aceptacion de tokens candidatos suele ser alta.
- Asistentes de programacion en estaciones de trabajo: el modelo base completa tareas de codigo multi-paso con tool calling, y el drafter reduce el tiempo de respuesta percibido por el desarrollador en un contexto de 1M+ tokens para repositorios grandes.
- Flujos agente con muchas llamadas a herramientas: las trazas de razonamiento y las secuencias de tool-call mas concisas del modelo base reducen el consumo de tokens, y el drafter acelera cada turno del bucle agente.
- Analisis de documentacion tecnica con imagenes: diagramas de arquitectura, capturas de pantalla o esquemas de video se procesan con el encoder ViT-G/14 (hasta 4.096 tokens visuales por imagen) junto a texto de contexto largo.
- Servicio HTTP local para aplicaciones existentes: muse-inference levanta un servidor local con multi-sesion al que se pueden apuntar clientes compatibles con API de chat, sin infraestructura en la nube.
- Evaluacion comparativa de cuantizacion: usar el drafter BF16 como referencia frente a las variantes W4A16 NVFP4 e INT4 para medir el impacto real de la cuantizacion en aceptacion especulativa y calidad.
- Prototipado de agentes de codigo en portatiles con GPU consumer: el esquema INT4 con activaciones INT8 esta pensado para Apple M5+ y GPUs pre-Blackwell, lo que permite ejecutar el modelo de 30B con cuantizacion y drafter en equipos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara perdidas medias de precision de las variantes cuantizadas frente al modelo BF16: 1,3% en NVFP4 y 2,0% en INT4.

## Requisitos de hardware

- VRAM del drafter: ~5,5 GB en BF16 (tamano del repo); ~1,5-2 GB en W4A16 (NVFP4 o INT4).
- VRAM del modelo base: no disponible de forma explicita; con 29,6B parametros, el BF16 requiere aproximadamente 60 GB de pesos, mientras que NVFP4 e INT4 reducen el peso a unos 15-16 GB, a lo que hay que sumar KV cache y activaciones.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPUs pre-Blackwell NVIDIA, AMD/Intel y Apple M5+ Neural Accelerators para INT4/INT8.
- Cabe en GPU consumer: si, con las variantes cuantizadas del modelo base y el drafter W4A16; no en BF16.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch, Helion) con servidor HTTP local; el soporte nativo en motores upstream (vLLM, llama.cpp, Ollama, TGI) no estaba disponible en el momento de la publicacion, segun la guia de inicio temporal del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant (DFlash-2 drafter) | ~2,8B | 1M+ (heredado) | Decodificacion especulativa | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B | ~29,6B | 1M+ | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Drafters EAGLE / Medusa para modelos de 30B | no disponible | no disponible | Decodificacion especulativa | variable | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre drafters en la informacion proporcionada.

## Limitaciones y advertencias

- El drafter no es utilizable de forma autonoma: requiere el modelo base Muse-Glimmer-1.5-30B y un runtime que soporte decodificacion especulativa.
- El soporte nativo en motores upstream no estaba disponible en el momento de la publicacion; la model card remite a una guia de inicio temporal.
- Riesgo de alucinacion del modelo base: no se han publicado tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Sesgos conocidos: no disponibles; los datos de entrenamiento incluyen informacion de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- La cuantizacion introduce degradacion de calidad declarada (1,3% en NVFP4, 2,0% en INT4) que debe validarse en la tarea concreta antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base incluye un encoder de percepcion y datos de terceros cuyas condiciones no se detallan.
- El corte de conocimiento es 2026-02-28; la informacion posterior no esta cubierta.
- El repositorio tiene un unico download y un unico like en el momento de la consulta, lo que indica una adopcion muy temprana y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de KV cache: https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
