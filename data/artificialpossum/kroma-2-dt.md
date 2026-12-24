# artificialpossum/Kroma-2-DT

## Resumen

Kroma 2 DT (Krea 2 Kroma Mix v6.4a) es un checkpoint de generación de imágenes para modelos de difusión derivado de Krea 2 Raw y Krea 2 Turbo, publicado por el usuario artificialpossum en Hugging Face. No es un modelo de lenguaje: se trata de una fusión (merge) de varios LoRA de la familia Krea 2, incluida la propia línea Kroma 2 en distintas versiones, integrada sobre las bases Raw y Turbo, con el objetivo explícito de funcionar bien dentro de DrawThings, la app de inferencia local para macOS, iPadOS e iOS.

El foco declarado del autor es el fotorrealismo y la emulación de medios analógicos (aspecto de película antigua), aunque la model card indica que conserva todas las capacidades de Krea 2. El repositorio incluye el checkpoint principal con Turbo integrado al 75 %, una variante Turbo independiente, el LoRA extraído de la fusión y un LoRA Turbo adicional; también se distribuyen GPUs/adaptadores de versiones anteriores.

La relevancia actual es acotada pero clara: es un ajuste comunitario, sin licencia declarada, con 8 likes y 0 descargas en el momento de la consulta, y un tamaño de repositorio de 292 GB que refleja la acumulación de checkpoints y LoRA en precisión completa. La versión 6.4a se anuncia en la model card como probablemente la última de la serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (checkpoint de generación de imagen) derivado de Krea 2 Raw y Krea 2 Turbo; arquitectura interna no disponible |
| Parametros totales | no disponible (tamaño del repositorio: 292,0 GB, repartido entre checkpoints y LoRA) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de texto condicionante no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (precisión no especificada) |
| Idiomas soportados | no disponible (la model card no detalla idiomas de los prompts) |
| Licencia | no disponible |
| Formato de pesos | safetensors (.safetensors); también LoRA en safetensors |

## Arquitectura y entrenamiento

La model card describe el artefacto como un merge de varios LoRA de Krea 2 (incluyendo versiones de Kroma 2) sobre las bases Krea 2 Raw y Krea 2 Turbo, más LoRA extraídos a partir de esa fusión. El autor no documenta número de pasos de entrenamiento, tamaño del dataset, composición de datos ni uso de técnicas como RLHF o DPO; en el caso de un modelo de difusión, tampoco se indica el método de ajuste fino empleado (por ejemplo, tipo de LoRA, rango o tasa de aprendizaje) más allá del rango r256 que aparece en el nombre de fichero del LoRA Turbo (`K2_Turbo-v9a_r256.safetensors`).

El elemento técnico diferenciador es la integración de Turbo al 75 % en el checkpoint principal, lo que permite usar el modelo con 22-25 pasos en TCD/DDIM Trailing o 25-28 en Euler A Trailing, con CFG en 1.0. El autor recomienda resoluciones de 1,5 a 2,0 megapíxeles (1536x1024 o 1920x1280) y un shift de 3,50, rebajado a 3,0 por debajo de 1,5 MP. También documenta que con 10 pasos se obtiene un borrador aceptable para validar composición antes de repetir la generación con más pasos.

## Capacidades

- Generación de imágenes por texto (text-to-image) en el pipeline de DrawThings.
- Enfoque en fotorrealismo y estética de medios analógicos y película antigua.
- Reutilización de las capacidades generales de Krea 2, incluida variedad de estilos, según la model card.
- Funcionamiento como versión "decensored" de Krea 2, con un alcance de conocimiento ampliado según el autor.
- Compatibilidad con control de guiado textual (CFG) fijado en 1.0 y con samplers TCD, Euler A Trailing y DDIM Trailing.
- Soporte de muestreo en dos fases (borrador a 10 pasos y refinado a 22-25 pasos).
- Uso opcional como LoRA (al 100 % de fuerza) sobre Krea 2 Turbo, o sobre Krea 2 Raw añadiendo el LoRA Turbo aparte.
- No dispone de tool calling, agentes, modo thinking, visión de entrada ni capacidades de audio: no aplica a un modelo de imagen.

## Casos de uso

- Retrato fotorrealista con estética analógica: usar el checkpoint v6.4a a 1536x1024 o 1920x1280, CFG 1.0, sampler TCD con 10 % de SSS y 25 pasos, para obtener imágenes con grano y respuesta de color propias de película.
- Previsualización rápida de conceptos: el flujo de borrador a 10 pasos permite descartar composiciones en minutos antes de lanzar el refinado a 22-25 pasos, lo que reduce el coste de iteración.
- Flujos de trabajo en local sobre Apple Silicon: al estar empaquetado para DrawThings, encaja en estaciones macOS/iPadOS/iOS donde no se quiere subir prompts ni referencias a un servicio en la nube.
- Reelaboración de modelos base: aplicar el LoRA K2_KromaMix-v6.4a_s93_e95 al 100 % sobre Krea 2 Turbo para trasladar el aspecto Kroma Mix a una instalación de Krea 2 existente sin cambiar de base.
- Conversión de Raw a Turbo: combinar Krea 2 Raw con el LoRA Turbo extraído (K2_Turbo-v9a_r256) cuando se necesita una variante rápida de 8-10 pasos manteniendo la base Raw.
- Revisiones de estilo consistentes: fijar shift 3,50 y las mismas semillas para comparar entre versiones de checkpoint y LoRA, con la advertencia de no activar Hi-Res Fix.
- Generación de material visual para ficción o proyectos con contenido sensible: la model card lo define como versión "decensored", aunque el propio autor pide no emplearlo para fines dañinos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas objetivas (FID, CLIP score, evaluaciones de preferencia ni comparativas numéricas). Los únicos datos de rendimiento son operativos: número de pasos recomendados (10, 22-25, 25-28 según sampler), resolución objetivo y shift.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. El repositorio ocupa 292,0 GB porque agrupa múltiples checkpoints y LoRA; cada safetensors individual debe descargarse por separado y su huella en memoria dependerá de su tamaño y precisión, dato no publicado.
- GPU recomendadas: no disponibles. El destino declarado es DrawThings, orientado a Apple Silicon (M-series) y dispositivos iOS/iPadOS, no a GPUs NVIDIA.
- Cabe en GPU de consumo: previsiblemente sí en Apple Silicon con memoria unificada suficiente para la resolución objetivo (1,5-2,0 MP), pero no hay datos publicados de memoria pico.
- Opciones de despliegue: DrawThings es el entorno soportado y documentado. Otros runners de difusión (ComfyUI, Automatic1111, diffusers) no aparecen mencionados en la información disponible y su compatibilidad no está confirmada.
- Latencia y throughput: no disponibles. La model card solo aporta el número de pasos como proxy de coste: 8-10 pasos en Turbo, 22-25 en TCD/DDIM Trailing y 25-28 en Euler A Trailing.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kroma 2 DT (Krea 2 Kroma Mix v6.4a) | Checkpoint de difusión + LoRA | no disponible (repo de 292,0 GB) | no aplica | sin benchmarks publicados; 22-25 pasos con CFG 1.0 | no disponible | Hugging Face, 0 descargas, 8 likes |
| Krea 2 Raw | Checkpoint de difusión | no disponible | no aplica | base del modelo; sin datos en la ficha | no disponible | referenciado como base, no enlazado en la información disponible |
| Krea 2 Turbo | Checkpoint de difusión | no disponible | no aplica | 8-10 pasos según la model card | no disponible | referenciado como base, no enlazado en la información disponible |
| K2_Turbo-v9a_r256 | LoRA Turbo | rango r256 | no aplica | uso con Krea 2 Raw y 8-10 pasos | no disponible | incluido en el mismo repositorio |

La comparativa se limita a las piezas de la misma familia citadas en la model card; no hay datos de terceros ni números de rendimiento para contrastar. Cualquier comparación con modelos externos de generación de imagen queda fuera de la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no hay términos publicados, por lo que el uso comercial, la redistribución y los derechos de obra derivada quedan sin definir y deben tratarse como no autorizados hasta confirmación del autor.
- Estado del artefacto: 0 descargas y 8 likes en el momento de la consulta; es un ajuste comunitario sin validación externa.
- Sesgos conocidos: no hay evaluación documentada de sesgos demográficos ni de representación; el modelo se describe como "decensored", lo que implica una reducción de filtros de contenido y un mayor riesgo de generar material inapropiado sin supervisión.
- Riesgo de alucinación aplicable al dominio visual: degradación anatómica en manos, texto ilegible en la imagen y artefactos en resoluciones fuera del rango 1,5-2,0 MP.
- Limitaciones de configuración: el autor advierte de que DrawThings fuerza el sampler a TCD Trailing al cambiar de modelo, lo que produce resultados visualmente peores que TCD, y que activa Hi-Res Fix por encima de 1536x1024; Hi-Res Fix no debe usarse con este modelo.
- Por debajo de 1,5 MP hay que bajar el shift a 3,0; ignorarlo degrada el resultado.
- Idiomas y prompts: no hay información sobre el idioma o la tokenización del texto condicionante.
- Versionado: la model card identifica la 6.4a como probablemente la última versión; versiones LoRA anteriores se desaconsejan explícitamente ("use at your own peril").
- Caveat de producción: sin licencia, sin benchmarks y con una app concreta como único entorno documentado, no es un candidato con garantías para pipelines comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificialpossum/Kroma-2-DT
- Checkpoint principal (Raw + 75 % Turbo): https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/Krea%202%20Kroma%20Mix%20v6.4a.safetensors
- Checkpoint Turbo: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/Krea%202%20Kroma%20Mix%20Turbo%20v6.2.safetensors
- LoRA Kroma Mix v6.4a: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_KromaMix-v6.4a_s93_e95.safetensors
- LoRA Turbo (extraído del merge, r256): https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_Turbo-v9a_r256.safetensors
- Especificación de model cards de Hugging Face (referencia citada en la card): https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1
- Guía de model cards de Hugging Face: https://huggingface.co/docs/hub/model-cards
