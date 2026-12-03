# LouisonLu/PwP-Stage1-360

## Resumen

PwP-Stage1-360 es un modelo de generación de vídeo de 360 grados (equirectangular) desarrollado por el usuario LouisonLu, construido como un fine-tuning del modelo base nvidia/Cosmos-Transfer2.5-2B de NVIDIA. Resuelve el problema de generar vídeo panorámico inmersivo a partir de una imagen de entrada, una tarea que los modelos de vídeo convencionales no cubren de forma nativa porque su representación de cámara estándar no modela la proyección esférica completa.

Se trata de un checkpoint de primera etapa ("Stage1") orientado a escenas generales, distribuido con pesos en formato PyTorch (.pt) en precisión bf16 con media móvil exponencial (EMA) de los pesos. El repositorio ocupa 5,5 GB y el modelo hereda la arquitectura del Cosmos-Transfer2.5-2B de NVIDIA, aunque la model card no detalla el número exacto de parámetros ni la longitud de contexto temporal.

Su relevancia actual reside en la escasez de modelos abiertos específicamente entrenados para generar vídeo equirectangular de 360 grados, un formato clave para realidad virtual, vídeo inmersivo y reconstrucción de escenas. La licencia es restrictiva: NVIDIA Open Model License, limitada a investigación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de NVIDIA Cosmos-Transfer2.5-2B) |
| Parámetros totales | No disponible (el nombre del modelo base sugiere ~2B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (uso no comercial, solo investigación) |
| Formato de pesos | PyTorch (.pt) en bf16 con EMA |

## Arquitectura y entrenamiento

El modelo se presenta como un fine-tuning del checkpoint nvidia/Cosmos-Transfer2.5-2B, un modelo de la familia Cosmos de NVIDIA orientada a la generación y transferencia de vídeo. La model card no aporta detalles sobre la arquitectura interna (tipo de transformer, mecanismo de atención, diseño del autoencoder de vídeo) más allá de la etiqueta "cosmos" y la librería homónima.

Tampoco se especifican el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. El único detalle técnico declarado es que los pesos distribuidos corresponden a la media móvil exponencial (EMA) en bf16, práctica habitual para estabilizar la inferencia. Se desconoce si el entrenamiento incorpora decodificación especulativa, atención lineal u otras innovaciones.

## Capacidades

- Generación de vídeo de 360 grados en proyección equirectangular a partir de una imagen de entrada (image-to-video).
- Especialización en escenas generales, según indica el propio autor ("general-scene checkpoint").
- Generación de vídeo panorámico inmersivo apto para reproducción esférica.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de procesamiento de texto.
- No se documentan modos especiales como thinking mode, visión de entrada o audio.

## Casos de uso

- Creación de contenido de realidad virtual: el modelo convierte una imagen equirectangular en un clip de vídeo de 360 grados que puede reproducirse en visores VR, aprovechando su entrenamiento específico en proyección esférica.
- Previsualización de escenas inmersivas: estudios de arquitectura o producción virtual pueden generar un vídeo panorámico a partir de un render estático para evaluar la sensación de presencia antes de la producción final.
- Fondos dinámicos para vídeo 360 en YouTube o plataformas de vídeo esférico: a partir de una sola imagen panorámica se obtiene un clip animado que sirve como fondo envolvente.
- Prototipado de experiencias turísticas inmersivas: generar recorridos de 360 grados a partir de fotografías panorámicas de un lugar para demos de visitas virtuales.
- Investigación en generación de vídeo equirectangular: el checkpoint sirve como punto de partida para experimentos académicos sobre difusión o transferencia de vídeo en dominios esféricos, dado su carácter de investigación no comercial.
- Generación de material para simuladores y entrenamiento inmersivo: clips panorámicos que alimentan entornos de simulación con campo de visión completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 5,5 GB en bf16, por lo que la inferencia requiere al menos esa cantidad de memoria más el overhead del pipeline de vídeo.
- GPU recomendadas: no disponibles; por el tamaño del checkpoint, una GPU con 16-24 GB de VRAM (RTX 4090, A100, H100) sería el punto de partida razonable, aunque no está confirmado por el autor.
- Compatibilidad con GPU de consumo: probable en tarjetas con 16 GB o más, pero no verificada en la documentación.
- Opciones de despliegue: la librería declarada es "cosmos", por lo que el despliegue pasa por el ecosistema de NVIDIA Cosmos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PwP-Stage1-360 | No disponible (~2B por el base) | No disponible | Vídeo 360 equirectangular image-to-video | NVIDIA Open Model License (no comercial) | Hugging Face |
| nvidia/Cosmos-Transfer2.5-2B | ~2B (según nombre) | No disponible | Transferencia de vídeo | NVIDIA Open Model License | Hugging Face |
| Modelos de vídeo image-to-video convencionales | Variable | Variable | Vídeo en cámara estándar, no esférico | Variable | Variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: NVIDIA Open Model License limita el uso a investigación no comercial; cualquier uso comercial requiere licencia adicional de NVIDIA.
- La sección 2.1 de la licencia establece que la elusión, desactivación o reducción de la eficacia de cualquier guardrail del modelo sin uno equivalente apropiado para el caso de uso provoca la terminación automática de los derechos concedidos.
- No se documentan sesgos conocidos, pero al ser un modelo de generación visual hereda los sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir contenido inconsistente o artefactos, especialmente en regiones de la esfera con poca información en la imagen de entrada.
- Solo se declara especialización en escenas generales; el rendimiento en escenas específicas (interiores, rostros, texto) no está documentado.
- No hay información sobre idiomas, longitud de contexto temporal ni límites de resolución del vídeo generado.
- El checkpoint es de "Stage1", lo que sugiere que puede existir una etapa posterior o que no es la versión final del proyecto.
- Verificar la integridad de los pesos mediante el sha256 publicado antes de su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LouisonLu/PwP-Stage1-360
- Modelo base: https://huggingface.co/nvidia/Cosmos-Transfer2.5-2B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
