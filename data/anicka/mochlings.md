# anicka/mochlings

## Resumen
Mochlings (Project Mochi) es un experimento de vida artificial y terrario jugable inspirado en *Creatures* (1996), desarrollado por el usuario anicka. No es un modelo de lenguaje convencional: el repositorio aloja checkpoints puente (*bridge checkpoints*) y adaptadores de ejecución en CPU que se cargan dentro del juego y su runtime.

Cada Mochling combina un ancestro BabyLM congelado (`qyxu1994/instanton-childes-heavy`, un Transformer de aproximadamente 27M de parámetros) con capas aprendidas de proyección sensoriomotora, cabezas de acción, una cabeza de puntero-objetivo, proyección de memoria episódica, percepción de cuidador y estado de interacción de trabajo. El ancestro permanece congelado durante el entrenamiento de los puentes y no se incluye dentro de los ficheros `.pt`.

Su relevancia es de nicho: sirve como plataforma reproducible de investigación en IA encarnada (*embodied AI*), interpretabilidad mecanicista y agentes basados en percepción fundamentada, con ejecución íntegra en CPU y sin requisitos de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer congelado (ancestro BabyLM) más capas y cabezas adaptadoras; adaptador de poesía NPC en NumPy puro |
| Parametros totales | ~27M en el ancestro (no incluido en los `.pt`); 491K en el adaptador NPC de poesía clásica china; total del puente no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos `.pt` en precisión de entrenamiento; adaptador NPC en `weights.f32`) |
| Idiomas soportados | No disponibles (el adaptador NPC genera poesía clásica china) |
| Licencia | MIT (código, puentes y adaptadores); corpus ancestral con términos heterogéneos |
| Formato de pesos | `.pt` (PyTorch) y `.f32` + `meta.json` (NumPy) |

## Arquitectura y entrenamiento
El componente lingüístico es el Transformer BabyLM `qyxu1994/instanton-childes-heavy` (~27M parámetros), mantenido congelado. Sobre él se entrenan capas de proyección que conectan la representación del modelo con la percepción sensoriomotora del entorno: cabezas de acción, puntero-objetivo, proyección de memoria episódica, percepción del cuidador y estado de interacción de trabajo. Las versiones publicadas de puente son MVP-0.11 (por defecto; dinámica de entorno, novedad de eventos, recompensa modulada por necesidades y diseños con semilla), MVP-0.10 (encarnación del cuidador, acción PUSH y control motor condicionado por lenguaje) y MVP-0.7b (estado de interacción y memoria episódica).

Los adaptadores de runtime para v0.5.0 incluyen *grounded speech v4 RC1*, un adaptador motor V6 con desambiguación de trayectoria y un NPC ambiental de poesía clásica china («Grand-Daughter», 491K parámetros en NumPy puro, destilado de poemas de Jantar y Daughter). La model card no detalla volúmenes de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO. El propio autor advierte de que el adaptador de habla fundamentada es temprano e imperfecto: preguntas fuera de tema pueden producir respuestas irrelevantes o repetitivas, y no se afirma juego autónomo de pelota sin intervención.

## Capacidades
- Percepción fundamentada del entorno del terrario y control motor encarnado (acciones como PUSH).
- Control motor condicionado por lenguaje en la versión MVP-0.10.
- Estado de interacción de trabajo y memoria episódica proyectada (MVP-0.7b).
- Reconocimiento del cuidador como entidad percibida.
- Recompensa modulada por necesidades y respuesta a novedad de eventos (MVP-0.11).
- Habla fundamentada en CPU mediante el adaptador *grounded speech* (calidad limitada y experimental).
- NPC ambiental de poesía clásica china («Grand-Daughter») como elemento decorativo del mundo, sin entrada neuronal hacia los Mochlings.
- Soporte de tool calling / function calling: no documentado.
- Capacidades multilingües: no documentadas.
- Modo de razonamiento tipo «thinking»: no disponible.

## Casos de uso
- Investigación en vida artificial: ejecutar el terrario como banco de pruebas reproducible con diseños con semilla y dinámica de entorno versionada, sin necesidad de GPU.
- Estudios de interpretabilidad mecanicista: inspeccionar cómo un Transformer BabyLM congelado, acoplado a proyecciones sensoriomotoras, transforma percepción en acciones en un bucle cerrado.
- Docencia y divulgación sobre IA encarnada: el `.AppImage` de Linux x86_64, autocontenido y offline, permite demostrar agentes basados en percepción fundamentada en un portátil sin dependencias externas.
- Experimentos de memoria episódica: el puente MVP-0.7b permite evaluar cómo se proyecta y recupera información de episodios pasados en tareas de interacción con un cuidador.
- Prototipado de control motor condicionado por lenguaje: usar MVP-0.10 como base para estudiar políticas que traducen instrucciones del cuidador en acciones físicas dentro del entorno.
- Reproducción y falsificación de resultados: el repositorio publica evaluaciones, resultados negativos y criterios de falsificación (`research/claims.md`, `docs/PROJECT_HISTORY.md`), útiles para revisión por pares o auditoría metodológica.
- Integración de NPC ambientales: el adaptador de poesía en NumPy puro (491K parámetros) sirve como ejemplo de generación de texto ligera en CPU sin dependencia de frameworks de deep learning.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: no se requiere GPU; el proyecto está diseñado para ejecutarse íntegramente en CPU.
- GPU recomendadas: no aplica (CPU).
- Cabida en GPU de consumo: sí, en cualquier CPU; el ancestro ronda los 27M de parámetros, por lo que la huella de inferencia es pequeña, aunque el total exacto del puente no está publicado.
- Despliegue: runtime propio del juego (`mochi-terrarium --family-demo`), empaquetado como `.AppImage` para Linux x86_64 y ejecución desde código con `uv`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ficheros `.pt` de puente se cargan localmente; el lanzador descarga `mvp-0.11` en la primera ejecución y guarda un sidecar SHA-256 de procedencia.

## Comparativa con modelos similares
No disponible. No se conocen en la información proporcionada modelos equivalentes de vida artificial con acoplamiento a un Transformer BabyLM congelado.

## Limitaciones y advertencias
- El modelo no es un LLM autónomo: los puentes y adaptadores requieren el runtime del juego para funcionar.
- El adaptador de habla fundamentada es experimental: preguntas fuera de tema pueden provocar respuestas irrelevantes o repetitivas.
- No se reclama juego de pelota autónomo sin intervención manual.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la documentación; aplicable principalmente al adaptador de habla.
- Idiomas y longitud de contexto: no disponibles.
- Licencia del código y los artefactos: MIT. Sin embargo, el corpus de entrenamiento ancestral (mezcla BabyLM) incluye datos con términos heterogéneos, incluidas restricciones de investigación o no comerciales: no debe asumirse que el entrenamiento ancestral esté libre de cargas comerciales ni sea redistribuible.
- Los NPC del Moon Pavilion son elementos estrictamente ambientales: nada de su salida entra en la observación, la recompensa ni la política neuronal de los Mochlings.
- Adecuación para producción: limitada; el proyecto se presenta como experimento de investigación con evaluaciones y resultados negativos publicados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/anicka/mochlings
- Página del juego: https://www.anicka.net/mochlings/
- Lanzamiento Linux x86_64 v0.5.0 (`.AppImage`): https://github.com/anicka-net/mochlings/releases/tag/v0.5.0
- Código fuente y notas de investigación: https://github.com/anicka-net/mochlings
- Ancestro BabyLM: `qyxu1994/instanton-childes-heavy` (en Hugging Face)
