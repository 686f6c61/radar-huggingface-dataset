# facebook/stem-fission

## Resumen

Stem Fission es un modelo de separación de fuentes musicales desarrollado por Meta (facebook) que toma una canción completa y la divide en cuatro pistas: voces, batería, bajo y otros instrumentos. El repositorio aloja tres variantes de pesos: `v1-Large` (1034M parámetros, la predeterminada), `v1-Small` (444M) y `dereverb-v1-Large` (909M), esta última orientada a eliminar reverberación de voces aisladas.

El modelo se publica bajo licencia MIT tanto en código como en pesos, con un tamaño de repositorio de 9,5 GB, y se distribuye mediante la librería propia `stem-fission` con inferencia en audio-to-audio. Según la model card, en el momento de su publicación alcanza resultados de vanguardia en calidad de separación, con valoraciones humanas de las pistas generadas equivalentes en promedio a las pistas de referencia (ground truth).

Su relevancia actual radica en que combina una calidad de separación calificada como estado del arte con requisitos de hardware moderados: la variante Large necesita 7 GB de VRAM en bf16, lo que la hace desplegable en GPUs de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paper la describe como separación de fuentes mediante embeddings preaprendidos) |
| Parametros totales | 1034M (`v1-Large`), 444M (`v1-Small`), 909M (`dereverb-v1-Large`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (referenciado en la model card); no se documentan otras |
| Idiomas soportados | No aplica (modelo de audio); idiomas no disponibles |
| Licencia | MIT (código y pesos); los encoders derivan de PupuM2D, también MIT |
| Formato de pesos | `.pt` (PyTorch); los encoders se nombran `stem-fission-*-encoder-*.pt` |

Tabla de variantes publicada por el autor:

| Modelo | Entrada | Pistas | Parametros totales | Almacenamiento | VRAM en bf16 |
|---|---|---|---|---|---|
| `v1-Large` (por defecto) | Cancion | `vocals`, `drums`, `bass`, `other` | 1034M | 4,1 GB | 7 GB |
| `v1-Small` | Cancion | `vocals`, `drums`, `bass`, `other` | 444M | 1,8 GB | 4 GB |
| `dereverb-v1-Large` | Voces aisladas | `vocals`, `reverb` | 909M | 3,6 GB | 7 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. El título del paper asociado, "Stem Fission: Source Separation Using Pre-learned Embeddings", indica que el enfoque se basa en el uso de embeddings preaprendidos para la separación de fuentes. Los encoders de audio empleados (`stem-fission-*-encoder-*.pt`) derivan del proyecto PupuM2D, según se indica en la sección de licencia.

No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá del uso de embeddings preaprendidos mencionado en el título del paper.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: voces, batería, bajo y otros instrumentos (`v1-Large` y `v1-Small`).
- Separación de voz y reverberación sobre voces aisladas mediante `dereverb-v1-Large`.
- Procesamiento audio-to-audio: la entrada es una canción y la salida son pistas separadas.
- Calidad de separación calificada por oyentes humanos como equivalente a las pistas de referencia en promedio, según la model card.
- Capacidades de generación de texto, razonamiento, código, matemáticas, visión o tool calling: no aplica (modelo de audio).
- Soporte multilingüe: no aplica.
- Modo thinking, visión, audio de entrada libre: no documentado.

## Casos de uso

- Remasterización y producción musical: separar una mezcla final en voces, batería, bajo y resto de instrumentos permite remezclar, ajustar niveles o sustituir pistas individuales sin acceso a las sesiones originales. La variante Large ofrece la máxima calidad documentada.
- Karaoke y pistas instrumentales: extraer la pista de voces permite generar versiones instrumentales de forma automática, con la ventaja de que las pistas de batería, bajo y otros quedan disponibles por separado para edición posterior.
- Muestreo y creación de librerías para productores: aislar la pista de batería o de bajo de grabaciones antiguas facilita su reutilización como samples en nuevas producciones.
- Limpieza de grabaciones de voz: `dereverb-v1-Large` permite separar reverberación de voces aisladas, útil para locuciones grabadas en salas con acústica deficiente antes de aplicar procesos de mezcla o transcripción.
- Preprocesado para transcripción y análisis: aislar la pista vocal reduce la interferencia instrumental en pipelines de reconocimiento automático de voz o de análisis de letras.
- Investigación en procesamiento de audio: con licencia MIT en pesos y código, el modelo puede servir como base para experimentos de separación de fuentes, comparación de arquitecturas o ajuste fino en dominios musicales específicos.
- Servicios de distribución musical: un despliegue de inferencia con la variante Small (4 GB de VRAM en bf16) permite ofrecer separación de pistas como característica de una plataforma con requisitos de hardware reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que los oyentes humanos valoran la calidad de las salidas de forma equivalente a las pistas de referencia en promedio, sin cifras concretas de métricas como SDR, SAR o SIR, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada en bf16 según el autor: 7 GB para `v1-Large` y `dereverb-v1-Large`, y 4 GB para `v1-Small`.
- Almacenamiento en disco: 4,1 GB para `v1-Large`, 3,6 GB para `dereverb-v1-Large` y 1,8 GB para `v1-Small`. Los pesos se descargan al primer uso.
- GPUs de datacenter como A100, H100 o L40S: compatibles sobradamente; la VRAM necesaria es muy inferior a la disponible.
- GPUs de consumo: con 7 GB en bf16, `v1-Large` cabe en tarjetas de 8 GB o más (por ejemplo, RTX 3060 Ti/3070/4060/4070, RTX 3090 y RTX 4090). `v1-Small`, con 4 GB, cabe en GPUs de 6-8 GB (por ejemplo, RTX 3060, RTX 4060).
- Opciones de despliegue documentadas: exclusivamente la librería `stem-fission` instalada desde `git+https://github.com/facebookresearch/stem-fission`, invocada con `stem-fission song.wav`. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado datos de modelos comparables en la información proporcionada, ya que la búsqueda web no devolvió resultados técnicos relevantes. Comparativa no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stem Fission `v1-Large` | 1034M | No aplica | Estado del arte según el autor (sin cifras) | MIT | Hugging Face y GitHub |
| Stem Fission `v1-Small` | 444M | No aplica | No disponible | MIT | Hugging Face y GitHub |
| Otros modelos de separacion de fuentes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni su comportamiento en grabaciones con reverberación (fuera de `dereverb-v1-Large`), instrumentos atípicos o mezclas muy densas.
- Riesgo de artefactos o alucinaciones auditivas en la separación: la card no reporta métricas objetivas (SDR, SAR, SIR) que permitan acotar el error; la validación se basa en valoración humana media.
- La longitud de contexto y la duración máxima de canción procesable no están documentadas.
- El modelo no gestiona idiomas ni texto: es un sistema audio-to-audio puro; no tiene capacidades de tool calling ni de agentes.
- Restricciones de licencia: aunque la licencia MIT es permisiva para uso comercial, los encoders de audio derivan de PupuM2D y mantienen su licencia MIT; conviene conservar los avisos correspondientes.
- Los pesos se descargan automáticamente al primer uso, lo que requiere conexión y control del almacenamiento en entornos de producción.
- No se especifican tipos de cuantización más allá de bf16, por lo que ejecuciones en CPU o formatos como GGUF no están garantizadas ni documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/facebook/stem-fission
- Repositorio de inferencia: https://github.com/facebookresearch/stem-fission
- Paper (arXiv): https://arxiv.org/abs/2612.27694
- Proyecto PupuM2D (encoders): https://github.com/sizigi/PupuM2D
- Licencia MIT del modelo: https://huggingface.co/facebook/stem-fission (fichero LICENSE del repositorio)
