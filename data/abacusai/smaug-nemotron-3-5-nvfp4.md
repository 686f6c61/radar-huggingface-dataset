# abacusai/Smaug-Nemotron-3.5-NVFP4

## Resumen

Smaug-Nemotron-3.5-NVFP4 es un ajuste fino (fine-tune) agentico de Abacus.AI sobre el checkpoint NVFP4 de NVIDIA Nemotron 3.5 Super VL 120B-A12B, un modelo vision-lenguaje de 120.000 millones de parametros totales con 12.000 millones activos por token. El modelo base combina una arquitectura hibrida Mamba-2, mezcla de expertos (MoE) y atencion, con un codificador visual C-RADIO y una cabeza de prediccion multi-token (MTP). Abacus.AI lo ha especializado en trayectorias de codigo agente con uso de herramientas, manteniendo el resto de capacidades del modelo original.

Su relevancia practica reside en que comprime un modelo de 120B en aproximadamente 75 GB gracias a la cuantizacion NVFP4, lo que permite servirlo en una sola GPU H200, en dos H100 o en una GB200. A diferencia de un proceso convencional de cuantizacion posterior al ajuste fino, Abacus.AI ha entrenado directamente sobre los pesos NVFP4 servidos, de modo que las mejoras agenticas no se pierden al cuantizar. Segun la model card, mejora al base en LiveBench 2.0 (+10,9 en Coding, +8,1 en Agentic, +5,2 global) y en benchmarks de codigo agente (hasta +3,0 en DeepSWE), manteniendo paridad en razonamiento, instrucciones y vision.

El modelo se distribuye bajo licencia OpenMDW 1.1, con soporte declarado de ingles, espanol, frances, aleman, italiano y japones, y una ventana de contexto de hasta 1 millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + atencion, con codificador visual C-RADIO y cabeza MTP |
| Parametros totales | 120B (65.769.840.138 segun safetensors del checkpoint cuantizado) |
| Parametros activos | 12B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 (pesos de 4 bits en precision mixta); checkpoint tambien disponible en BF16 como hermano |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano, japones (segun model card) |
| Licencia | OpenMDW License Agreement 1.1 (heredada del base) |
| Formato de pesos | Safetensors (transformers), precision mixta NVFP4 |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura del base: un transformer hibrido que intercala capas Mamba-2 (modelo de espacio de estados) con capas de atencion y una mezcla de expertos con 120B de parametros totales y 12B activos por token. Incluye un codificador visual C-RADIO para entradas de imagen y video, un conector multimodal y una cabeza MTP (multi-token prediction). La cuantizacion NVFP4 es de precision mixta: el codificador visual, el conector, las convoluciones Mamba y los embeddings permanecen en BF16, mientras que el router MoE se mantiene en FP32.

El ajuste fino de Abacus.AI se realizo mediante aprendizaje supervisado sobre trayectorias filtradas de codigo multi-turno con uso de herramientas. La innovacion metodologica, descrita en el paper *Fix How It Acts, Not How It Thinks: Surgical Fine-Tuning of Frontier LLMs*, consiste en entrenar directamente el checkpoint NVFP4 con una funcion de perdida disenada para preservar el razonamiento del base mientras se mejora la accion del modelo. Cada paso de entrenamiento ejecuta los pesos NVFP4 exactos que luego se sirven, evitando la perdida de senal que provocaria cuantizar un fine-tune BF16 a posteriori. El entrenamiento se llevo a cabo en un nodo de 8 GPU NVIDIA B300.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto, configurable mediante la plantilla de chat (parametro `enable_thinking`).
- Codigo y agentes de software: generacion, depuracion y edicion de codigo en flujos multi-paso.
- Uso de herramientas y function calling para integracion con APIs y entornos de ejecucion.
- Razonamiento agente multi-paso orientado a tareas de ingenieria de software.
- Vision: comprension de imagenes y video mediante el codificador C-RADIO.
- Contexto largo de hasta 1M tokens para documentos extensos y repositorios completos.
- Capacidades multilingues en ingles, espanol, frances, aleman, italiano y japones.
- Prediccion multi-token (MTP) para acelerar la decodificacion.

## Casos de uso

- Agente de codigo autonomo: el modelo puede resolver issues de repositorio, ejecutar comandos en terminal y encadenar pasos de depuracion gracias a su entrenamiento en trayectorias agenticas y su ventana de 1M tokens para cargar contexto del proyecto.
- Integracion en pipelines de CI/CD: con soporte de function calling, puede invocarse como paso de revision de codigo o correccion automatica de tests fallidos dentro de flujos automatizados.
- Asistente de ingenieria de software en IDE: su mejora en LiveBench Coding (+10,9 sobre el base) lo hace adecuado para autocompletado, refactorizacion y explicacion de codigo en entornos de desarrollo.
- Analisis de documentacion tecnica multimodal: al aceptar imagenes y video, puede interpretar diagramas de arquitectura, capturas de errores o grabaciones de sesiones junto con texto.
- Razonamiento sobre repositorios extensos: la ventana de 1M tokens permite procesar bases de codigo grandes o historiales de conversacion largos sin truncar.
- Atencion al cliente tecnica multi-turno: combinando contexto largo y capacidades multilingues, puede gestionar conversaciones prolongadas con historial extenso.
- Despliegue en infraestructura limitada: al ocupar unos 75 GB en NVFP4, permite servir un modelo de 120B en una sola H200 o dos H100, habilitando casos de uso que requeririan multiples GPUs en BF16.

## Benchmarks y rendimiento

La model card reporta mejoras respecto al base NVFP4. Los valores absolutos no se detallan en la informacion disponible; se presentan las variaciones.

| Benchmark | Variacion frente al base NVFP4 |
|---|---|
| LiveBench 2.0 Coding | +10,9 |
| LiveBench 2.0 Agentic | +8,1 |
| LiveBench 2.0 global | +5,2 |
| DeepSWE | +3,0 |
| SWE-bench Multilingual | +2,0 |
| NL2RepoBench | +1,9 |
| Terminal-Bench 2.1 | +1,2 |
| GPQA Diamond, LiveCodeBench v6, SciCode, IFBench, AA-LCR, V* | Paridad con el base |

No se han publicado los valores absolutos de estos benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 75 GB para los pesos NVFP4, alrededor de un tercio del tamano en BF16.
- GPU recomendadas: una NVIDIA H200, dos H100 o una GB200 segun la model card; el entrenamiento se realizo en 8 GPU B300.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) por el tamano de 75 GB; requeriria configuraciones multi-GPU o mayores capacidades de memoria no confirmadas.
- Opciones de despliegue: cualquier stack compatible con Nemotron 3.5 Super VL NVFP4 sirve el modelo como reemplazo directo; la libreria declarada es transformers con codigo personalizado (`custom_code`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Smaug-Nemotron-3.5-NVFP4 | 120B (12B activos) | 1M | OpenMDW 1.1 | Fine-tune agentico en NVFP4 |
| Smaug-Nemotron-3.5 (BF16) | 120B (12B activos) | 1M | OpenMDW 1.1 | Hermano en BF16, sin cuantizar |
| NVIDIA Nemotron-3.5-Super-VL-120B-A12B-NVFP4 | 120B (12B activos) | 1M | OpenMDW 1.1 | Modelo base sin ajuste agentico |

No se dispone de datos de benchmarks absolutos ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el base, puede reproducir sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo generativo, es susceptible de producir contenido incorrecto, especialmente en tareas fuera de su especializacion agentica.
- Limitaciones de idioma: aunque la model card declara seis idiomas, el tag de Hugging Face solo lista ingles; el rendimiento en idiomas distintos del ingles no esta verificado.
- Restricciones de licencia: OpenMDW 1.1 es una licencia con terminos propios; es necesario revisar sus condiciones antes de uso comercial.
- Caveat de produccion: el modelo esta especializado en codigo agente; su rendimiento en dominios ajenos puede diferir del base. Requiere stacks compatibles con NVFP4 y codigo personalizado de transformers.
- El checkpoint cuantizado requiere hardware con soporte de FP4 para aprovechar su eficiencia.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-Nemotron-3.5-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Hermano BF16: https://huggingface.co/abacusai/Smaug-Nemotron-3.5
- Paper: https://arxiv.org/abs/2611.32064
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- LiveBench: https://livebench.ai
- Abacus.AI: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
