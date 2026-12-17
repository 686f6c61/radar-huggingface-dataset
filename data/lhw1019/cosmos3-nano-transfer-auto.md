# LHW1019/Cosmos3-Nano-Transfer-Auto

## Resumen

Cosmos3-Nano-Transfer-Auto es un modelo de simulación de mundo para IA física desarrollado por NVIDIA, derivado del modelo base Cosmos3-Nano mediante post-entrenamiento sobre datos de conducción multi-sensor, incluyendo LiDAR. Su propósito es generar datos sintéticos sincronizados de múltiples sensores (hasta 11 vistas de cámara, incluyendo cámaras estándar y ojo de pez, más observaciones LiDAR) para entrenar y evaluar modelos de percepción y conducción autónoma.

El modelo emplea una arquitectura Mixture-of-Transformers (MoT) con aproximadamente 16.000 millones de parámetros entrenables (15.157.324.096 parámetros en los pesos del Hub) y generación bidireccional, lo que lo hace adecuado para generación sintética por lotes. La generación se condiciona mediante un prompt de texto (clima, iluminación, hora del día), controles de World Scenario Map (WSM) por vista de cámara (señales, semáforos, marcas viales, cuboides de objetos) y controles LiDAR alineados.

Es relevante porque permite regenerar a escala un mismo escenario de conducción con variaciones controladas de apariencia, y sirve como checkpoint origen para la destilación causal hacia Cosmos3-Nano-Sim-Auto, que ofrece simulación en bucle cerrado con las mismas modalidades de salida multi-vista y multi-sensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT) |
| Parametros totales | 16B (entrenables); 15.157.324.096 en pesos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cosmos3-Nano-Transfer-Auto se basa en un Transformer con arquitectura Mixture-of-Transformers (MoT). Deriva de Cosmos3-Nano tras un post-entrenamiento sobre datos de conducción multi-sensor que incluyen LiDAR. El modelo denoisa conjuntamente toda la secuencia multi-vista con contexto temporal bidireccional, condicionado por el prompt de texto, los controles de cámara WSM y los controles LiDAR alineados cuando se solicita salida LiDAR. Produce vídeos de cámara sincronizados para hasta 11 vistas y observaciones LiDAR correspondientes.

La generación es bidireccional, orientada a generación sintética por lotes, y el checkpoint actúa como origen para la destilación causal hacia Cosmos3-Nano-Sim-Auto, que añade simulación en bucle cerrado. El modelo fue desarrollado con el Cosmos Framework de NVIDIA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo multi-vista sincronizado para hasta 11 vistas de cámara (conjunto Hyperion 8.1: frontal gran angular 120°, frontal teleobjetivo 30°, lateral cruzado izquierda/derecha 120°, trasero izquierda/derecha 70°, trasero teleobjetivo 30° y ojo de pez frontal/izquierdo/derecho/trasero 200°).
- Generación de observaciones LiDAR sincronizadas con las vistas de cámara.
- Condicionamiento por prompt de texto para atributos de apariencia: clima, iluminación y hora del día.
- Condicionamiento mediante controles de World Scenario Map (WSM) por vista: señales de tráfico, semáforos, marcas viales y cuboides de objetos.
- Condicionamiento inicial opcional con imagen RGB (imágenes iniciales sincronizadas por cámara).
- Condicionamiento LiDAR medido opcional (barrido inicial en representación de rango/intensidad).
- Generación bidireccional para producción sintética por lotes.
- Soporte de LiDAR de 128 haces en rotación.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación sintética de datos de percepción para conducción autónoma: el modelo produce vídeos multi-vista sincronizados y LiDAR alineados que pueden usarse para entrenar y evaluar modelos de percepción, aprovechando la coherencia temporal y entre sensores.
- Aumento de datos con variaciones controladas: un mismo escenario definido por controles WSM puede regenerarse a escala cambiando el prompt de texto (clima, iluminación, hora del día), lo que permite ampliar la diversidad de condiciones de entrenamiento sin recopilar datos reales.
- Evaluación de modelos de conducción en escenarios reproducibles: los controles WSM (señales, semáforos, marcas viales, cuboides) permiten construir escenarios estructurados y repetibles para pruebas de percepción y planificación.
- Simulación de configuraciones de sensores: al soportar de 1 a 11 vistas de cámara con distintos campos de visión (incluidas ojo de pez de 200°) y LiDAR de 128 haces, el modelo puede generar datos para estudiar el impacto de la configuración del rig en los modelos de percepción.
- Entrenamiento de modelos con datos LiDAR: la generación de observaciones LiDAR sincronizadas con las cámaras permite crear pares cámara-LiDAR alineados para modelos de fusión de sensores.
- Base para simulación en bucle cerrado: el checkpoint sirve como origen para la destilación causal hacia Cosmos3-Nano-Sim-Auto, que habilita simulación interactiva en bucle cerrado con las mismas modalidades de salida.
- Prototipado de escenarios de tráfico: la combinación de prompt de texto y controles WSM permite generar rápidamente escenarios de tráfico con estructura definida para investigación y desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, el repo ocupa 34,5 GB en safetensors, lo que sugiere requisitos de memoria elevados para cargar los pesos completos en precisión nativa.
- GPU recomendadas: no disponible. El modelo está asociado a NVIDIA y a la familia Cosmos, pero no se especifican GPU concretas en la información disponible.
- ¿Cabe en GPU de consumo? No disponible; el tamaño de pesos (15.157.324.096 parámetros) hace improbable la inferencia en GPU de consumo sin cuantización, pero no se documentan opciones de cuantización.
- Opciones de despliegue: la librería indicada es `cosmos`; se referencia el repositorio de código de NVIDIA (github.com/nvidia/cosmos) y una skill de inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Transfer-Auto | 16B (entrenables) | no disponible | Vídeo multi-vista + LiDAR | OpenMDW 1.1 | Hugging Face (LHW1019) |
| Cosmos3-Nano (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (nvidia/Cosmos3-Nano) |
| Cosmos3-Nano-Sim-Auto | no disponible | no disponible | Vídeo multi-vista + LiDAR (bucle cerrado) | no disponible | Colección Cosmos3 Examples |

No se dispone de datos suficientes para comparar rendimiento, contexto o parámetros de los modelos alternativos más allá de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo generativo de vídeo y LiDAR, puede producir contenido sintético no fiel a la realidad física.
- Limitaciones de contexto o idioma: no se documentan; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: licencia OpenMDW 1.1; la model card indica que el modelo está listo para uso comercial o no comercial. Debe verificarse el texto completo de la licencia en el enlace oficial.
- Adaptación a otros rigs: el modelo soporta el conjunto de cámaras Hyperion 8.1 (1-11 vistas) y LiDAR de 128 haces; la adaptación a otras configuraciones de sensores requiere post-entrenamiento adicional.
- Controles WSM: los controles WSM deben generarse con un renderizador WSM; se requiere preparar los controles LiDAR en el formato de archivo o tensor soportado.
- Generación bidireccional: el modelo está orientado a generación por lotes, no a simulación interactiva en bucle cerrado; para ello se indica la destilación hacia Cosmos3-Nano-Sim-Auto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el checkpoint está alojado bajo el usuario LHW1019 y no bajo la organización nvidia, lo que conviene verificar antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LHW1019/Cosmos3-Nano-Transfer-Auto
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código: https://github.com/nvidia/cosmos
- Technical Report: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf
- Website: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/
- Skill de inferencia: https://github.com/NVIDIA/cosmos/blob/main/skills/cosmos3-inference-simulation-auto/SKILL.md#transfer-auto
- Guía de renderizado WSM: https://github.com/NVIDIA/cosmos/blob/main/skills/cosmos3-inference-simulation-auto/SKILL.md#render-wsm-controls-from-your-own-scene
- Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
