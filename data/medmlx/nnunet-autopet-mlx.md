# MedMLX/nnunet-autopet-mlx

## Resumen

MedMLX/nnunet-autopet-mlx es un paquete de pesos del checkpoint autoPET II de nnU-Net, redistribuido para ejecutarse de forma nativa con el framework MLX sobre Apple Silicon. Desarrollado por Fabian Isensee y Klaus H. Maier-Hein (MIC-DKFZ) en su versión original y empaquetado por MedMLX, resuelve la segmentación automática de lesiones tumorales a partir de volúmenes emparejados de TC y PET-FDG (SUV), un caso habitual en oncología pero con un coste computacional relevante. El problema concreto que aborda este repositorio es ejecutar esa inferencia en hardware de escritorio con chip Apple (Metal) sin depender de CUDA ni de servicios en la nube.

El modelo es una red neuronal convolucional de segmentación volumétrica (nnU-Net), no un modelo de lenguaje. La tarjeta indica que la entrada son dos canales alineados en formato NIfTI (TC y PET en SUV) y la salida es una máscara de segmentación tumoral. El repositorio ocupa 2,0 GB, la librería declarada es `mlx`, el pipeline es `image-segmentation` y el único idioma declarado es inglés (`en`), lo cual es relevante para la documentación y no para la inferencia, que opera sobre imágenes. Está marcado como uso de investigación y educación, sin validación clínica.

Su relevancia actual es de nicho: permite a grupos de investigación y desarrolladores en macOS reproducir el checkpoint oficial de autoPET II sin reescribirlo, aunque el propio autor aclara que el mérito científico y los pesos pertenecen al MIC-DKFZ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional de segmentación 3D); checkpoint autoPET II |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; ventana no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (declarado en la model card; la inferencia es sobre imágenes) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repositorio de 2,0 GB para MLX; no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

nnU-Net es una arquitectura de segmentación convolucional que ajusta automáticamente el diseño de la red (parches, profundidad, aumento de datos) a las estadísticas del dataset, sin intervención manual del usuario. El checkpoint aquí redistribuido corresponde a la satisfacción de la challenge autoPET II, en la que el propio equipo de MIC-DKFZ describe que la adaptación se hizo "sin código nuevo", ajustando únicamente los planes JSON de nnU-Net. La entrada son dos modalidades alineadas: TC y PET-FDG en unidades SUV, lo que exige una alineación espacial previa de ambos volúmenes.

El repositorio MedMLX no entrena el modelo: repaqueta los pesos publicados por el MIC-DKFZ (Zenodo) en una implementación MLX con integración en el CLI `medmlx` y ejecución nativa con Metal sobre Apple Silicon. No hay datos disponibles sobre el número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas de inferencia como decodificación especulativa o atención lineal; nada de eso es aplicable ni está documentado en la información disponible.

## Capacidades

- Segmentación volumétrica de lesiones tumorales a partir de pares TC + PET-FDG (SUV) en formato NIfTI.
- Procesado multichannel con claves explícitas por modalidad (`ct`, `pet`).
- Inferencia ejecutada en local con MLX y Metal sobre Apple Silicon, sin GPU NVIDIA ni servicio externo.
- Ejecución mediante CLI (`medmlx run nnunet-autopet ...`) o vía paquete Python (`nnunet_mlx.named_models.autopet.run`).
- Descarga de pesos desde Hugging Face con revisión fijada (`c184a41d975e80bc1af101c4ccf38712961db1a0`).
- Integración declarada con servidor MCP a través del instalador `medmlx[segment,mcp]`.
- Generación de texto, razonamiento, código, matemáticas, visión general, tool calling y agentes: no aplica; es un modelo de segmentación de imagen.
- Capacidad multilingüe: no aplica.

## Casos de uso

- **Pipelines de investigación oncológica en macOS**: investigadores sin acceso a H100/A100 que quieran ejecutar el checkpoint oficial de autoPET II sobre un Mac con chip Apple para comparar sus propias segmentaciones con una línea base reproducible. El modelo está etiquetado como uso de investigación y educación.
- **Pre-anotaciones en estudios retrospectivos**: generar máscaras iniciales sobre cohortes de PET/TC para revisión manual posterior por personal clínico en un estudio no clínico. Encaja porque el modelo proporciona la máscara binaria/múltiple de tumor directamente y no requiere configuración adicional del usuario.
- **Validación cruzada de modelos propios**: usar nnU-Net autoPET II como referencia en comparaciones internas de pipelines propios de segmentación (por ejemplo, redes ligeras entrenadas en casa), ejecutando el checkpoint como baseline local.
- **Prototipos de herramientas de visualización**: alimentar pipelines de visualización que muestren lesiones predichas superpuestas en proyecciones PET, PET/TC fusionado y TC axial (como en la imagen de showcase del repositorio).
- **Integración en asistentes MCP**: usar el servidor MCP incluido en `medmlx[segment,mcp]` para lanzar segmentaciones desde un cliente que orqueste agentes locales durante tareas de análisis de datos médicos, siempre en contexto no clínico.
- **Reproducibilidad de la challenge autoPET II**: re-ejecutar la inferencia de los pesos publicados sin redescargar el código original de nnU-Net, verificando el comportamiento en Apple Silicon.
- **Formación en imagen médica computacional**: usar el paquete como ejemplo de ejecución de un nnU-Net en MLX para docencia o workshops sobre segmentación 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de métricas (Dice, contradictorias, tiempos) del checkpoint en la versión MLX. La paper original de autoPET II (`arXiv:2309.13747`) contiene resultados propios del challenge, pero no se han incorporado a esta ficha.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con Metal (requisito explícito: "Apple Silicon · Metal · Python 3.13").
- GPU NVIDIA y entorno CUDA: no soportados por esta implementación, según la propia model card.
- VRAM estimada: no disponible. El repositorio ocupa 2,0 GB en disco, pero no se especifica memoria unificada necesaria para la inferencia.
- GPUs recomendadas por el autor: no disponible; el autor solo indica Apple Silicon.
- Uso en GPU de consumo: no aplica en esta empaquetadura MLX. Para CUDA habría que usar el repositorio original MIC-DKFZ/nnUNet.
- Opciones de despliegue: CLI de `medmlx` (instalable con `uv tool install`), paquete Python `nnunet-mlx>=0.13.0`, y servidor MCP (`medmlx[segment,mcp]`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.
- Versión de Python requerida: 3.13.
- Descarga de pesos: se realiza automáticamente en la primera ejecución, o manualmente con `hf download MedMLX/nnunet-autopet-mlx --revision c184a41d975e80bc1af101c4ccf38712961db1a0 --local-dir models`.

## Comparativa con modelos similares

| Modelo | Categoria | Plataforma | Pesos | Licencia | Notas |
|---|---|---|---|---|---|
| MedMLX/nnunet-autopet-mlx | nnU-Net autoPET II en MLX | Apple Silicon (Metal) | Repaqueteado de MIC-DKFZ | cc-by-4.0 | Requiere Python 3.13 y MLX |
| MIC-DKFZ/nnUNet (checkpoint autoPET II original) | nnU-Net autoPET II original | CUDA (PyTorch) | Zenodo 8362371 | Ver repositorio original | Fuente de los pesos; incluye método de entrenamiento |
| Otros modelos de segmentación PET/TC (p. ej. variantes MEDNIST/TotalSegmentator) | Segmentación de órganos | no disponible | no disponible | no disponible | No se han aportado datos comparativos en la información disponible |

No se dispone de números de rendimiento comparados en la información proporcionada; la comparativa se limita a plataforma, empaquetado y licencia.

## Limitaciones y advertencias

- Uso declarado: solo investigación y educación. La propia model card indica textualmente "Not validated for clinical use". No se debe emplear en toma de decisiones clínicas.
- Requiere volúmenes TC y PET previamente alineados y en formato NIfTI; entradas desalineadas o no NIfTI pueden producir máscaras incorrectas.
- Solo soportado sobre Apple Silicon con Metal. En otras plataformas (Linux/Windows con CUDA o CPU) no se ofrece implementación en este repositorio.
- Requiere Python 3.13 explícitamente, lo que puede suponer un problema en entornos con versiones más antiguas instaladas.
- No se especifican tipos de cuantización, formato de pesos ni métricas de evaluación en MLX; no hay garantía de que la inferencia en MLX reproduzca exactamente la del checkpoint CUDA original sin un estudio específico.
- No se documentan sesgos ni riesgos de alucinación (no aplican como en LLM), pero la segmentación puede incluir falsos positivos/negativos según la distribución de los datos de entrenamiento de autoPET II, no documentada aquí.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero el uso clínico queda excluido por la declaración del autor.
- Los pesos y el método son del MIC-DKFZ; cualquier cita o uso académico debe referenciar la paper original, no exclusivamente el paquete MLX.
- El repositorio no especifica el formato exacto de los pesos guardados; el tamaño (2,0 GB) no es indicativo directo de los parámetros totales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-autopet-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guía de inicio: https://medmlx.org/get-started/
- Repositorio GitHub del paquete MLX: https://github.com/MedMLX/nnunet-mlx
- Repositorio GitHub del CLI MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-autopet-mlx/tree/main
- Repositorio original MIC-DKFZ/nnUNet: https://github.com/MIC-DKFZ/nnUNet
- Paper original (arXiv): https://arxiv.org/abs/2309.13747
- Pesos originales (Zenodo): https://zenodo.org/records/8362371
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Documentación de ejecución del paquete MLX: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
