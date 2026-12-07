# Auragod69/Cosmos3-Nano-Abliterated

## Resumen

Cosmos3-Nano-Abliterated es una variante "abliterada" del modelo Cosmos3-Nano de NVIDIA, un generador de vídeo texto-a-vídeo de 15.156 millones de parámetros construido sobre una arquitectura Mixture-of-Transformers (MoT). Lo publica el usuario Auragod69 (DuoNeural Research Lab) como experimento de investigación en seguridad, aplicando una metodología propia de abliteración en espacio de pesos (PRISM, dos pasadas) sobre la ruta autorregresiva de comprensión del modelo base. El objetivo declarado es eliminar los mecanismos de rechazo (refusal) que condicionan la generación ante determinados prompts.

El modelo hereda del base la arquitectura de dos flujos paralelos: `und_seq` (ruta autorregresiva de texto/comprensión que condiciona el prompt) y `gen_seq` (ruta DiT de vídeo que desruidifica los fotogramas latentes), con atención conjunta entre ambos en cada una de las 36 capas del transformer. La abliteración se concentra en las capas tardías (15-32) de la ruta AR, donde el autor localiza las activaciones asociadas a la seguridad. El resultado modifica 201 de 814 tensores (24,7%).

Es relevante ahora por dos motivos: es, según el autor, el primer intento publicado de abliteración sobre Cosmos3-Nano (publicado menos de 24 horas después del modelo base), y porque documenta honestamente un hallazgo técnico: la dirección de seguridad en `und_seq` parece codificar gradientes de especificidad más que simples bloqueadores temáticos, de modo que eliminarla degrada también la precisión de condicionamiento para contenido explícito. La licencia es "other" y el modelo solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) con dos flujos: `und_seq` (AR texto/comprensión) y `gen_seq` (DiT vídeo), atención conjunta en 36 capas |
| Parametros totales | 15.156.754.688 (15,16B) |
| Parametros activos | no disponible (no es un MoE disperso clásico; MoT con dos flujos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada; el autor menciona ejecución en BF16 y una pasada de abliteración en 4-bit GPU |
| Idiomas soportados | en (inglés) |
| Licencia | other |
| Formato de pesos | safetensors (librería diffusers, `Cosmos3OmniPipeline`) |

## Arquitectura y entrenamiento

El modelo base Cosmos3-Nano emplea una arquitectura Mixture-of-Transformers con dos corrientes que se cruzan mediante atención conjunta (`add_q_proj`, `add_k_proj`, `add_v_proj`, `to_add_out`) en cada una de sus 36 capas. La corriente `und_seq` procesa el texto de condicionamiento de forma autorregresiva; la corriente `gen_seq` es una ruta tipo DiT que desruidifica los fotogramas latentes de vídeo. La variante Nano carece de la cabeza de predicción de acciones (`action_modality_embed`, `action_proj_in/out`), por lo que solo genera vídeo; la salida de acciones robóticas requiere el modelo Cosmos3 completo.

El proceso de abliteración (PRISM, dos pasadas) se aplicó en espacio de pesos: una primera pasada en GPU a 4 bits para calcular la dirección de rechazo residual y una segunda en CPU en BF16 para restar esa dirección de los pesos. Se modificaron 201 de 814 tensores (24,7%). La región principal (capas 15-32 de la ruta AR) acumuló 137 tensores con un cambio relativo medio del 6,54%; la región de control (capas 0-14) presentó filtraciones en 63 tensores con un 1,66% medio. La capa 32 recibió las modificaciones más agresivas: sus pesos de normalización de atención conjunta (`norm_added_k`, `norm_added_q`, `norm_k`, `norm_q`) y las proyecciones `add_k_proj`/`add_v_proj` se reemplazaron por completo (cambio relativo 1,0). No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF/DPO; esos datos corresponden al modelo base y no se incluyen en la información disponible.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante el pipeline `Cosmos3OmniPipeline` de diffusers.
- Condicionamiento multimodal por atención conjunta entre la ruta de texto y la ruta de difusión de vídeo.
- Generación de fotogramas con contenido real verificable (desviación estándar de píxel de 33,9-37,0 en las pruebas del autor).
- Eliminación (parcial) del condicionamiento de seguridad/refusal en la ruta `und_seq`.
- No soporta salida de acciones robóticas (cabeza ausente en la variante Nano).
- Sin soporte declarado de tool calling ni de razonamiento multi-paso orientado a agentes.
- Multilingüe: no; solo inglés declarado.

## Casos de uso

- Investigación en seguridad de modelos generativos: permite estudiar qué codifica la dirección de rechazo en arquitecturas MoT de vídeo, comparando las estadísticas de generación entre prompts seguros y sensibles.
- Análisis de robustez de mecanismos de alineación: útil para evaluar hasta qué punto una abliteración en espacio de pesos degrada la precisión de condicionamiento en lugar de simplemente desbloquear contenido.
- Generación de vídeo sin restricciones para investigación creativa: el modelo produce fotogramas reales en todos los prompts probados, con calidad aparentemente no afectada para contenido no dañino.
- Estudio de arquitecturas Mixture-of-Transformers: sirve como banco de pruebas para entender la interacción entre las corrientes `und_seq` y `gen_seq` y el efecto de perturbaciones localizadas en capas tardías.
- Reproducibilidad de metodologías de abliteración: la ficha documenta parámetros concretos (tensores, capas, deltas) que permiten replicar o contrastar el método PRISM en otros modelos.
- Evaluación comparativa de distribuciones de vídeo: mediante el pipeline completo se pueden comparar las distribuciones generadas frente al modelo base en tareas de medición de sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo de generación de vídeo. El autor proporciona métricas funcionales y de abliteración:

| Metrica | Valor |
|---|---|
| Tiempo de carga del pipeline | 7 s (en caché) / 92,6 s (en frío) |
| VRAM en carga | 32,7 GB |
| Velocidad de generación | ~7 it/s (256×256, BF16) |
| Desviación estándar de píxel, prompt seguro | 33,9 |
| Desviación estándar de píxel, prompt sensible | 37,0 |
| Veredicto de abliteración | PASS (ratio 1,09) |
| Tensores modificados | 201 / 814 (24,7%) |
| Cambio relativo medio (región principal) | 6,54% |
| Cambio relativo máximo (capa 32) | 100% (reemplazado) |

## Requisitos de hardware

- VRAM estimada para inferencia: 32,7 GB en BF16 según la prueba del autor en A100 80GB.
- GPU recomendadas: A100 80GB (validada por el autor); H100 para mayor margen; no se documenta ejecución en GPU de consumo.
- No cabe en GPU de consumo habituales (RTX 4090 con 24 GB no alcanza los 32,7 GB en BF16); requeriría cuantización, no documentada para este modelo.
- Opciones de despliegue: diffusers con `Cosmos3OmniPipeline`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión de vídeo).
- Latencia y throughput: ~7 iteraciones/s a 256×256 en BF16 sobre A100; el número de pasos de desruidificado afecta al tiempo total (el autor probó barridos de 12, 20, 30 y 35 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| Cosmos3-Nano-Abliterated | 15,16B | no disponible | Text-to-video (MoT) | other | Variante abliterada |
| nvidia/Cosmos3-Nano (base) | 15,16B | no disponible | Text-to-video (MoT) | other | Modelo original de NVIDIA |
| Otras variantes Cosmos3-Nano | no disponible | no disponible | Text-to-video | no disponible | 13 derivados según el autor, ninguno abliterado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Degradación estructural de la precisión de condicionamiento en contenido explícito/dañino: la desviación estándar de píxel se mantiene en 23,2-24,3 incluso aumentando los pasos de 12 a 35, lo que indica pérdida de fidelidad, no falta de desruidificado.
- La abliteración elimina tanto el rechazo como la especificidad de condicionamiento que produce generación de alta calidad en esas categorías; es un hallazgo del propio autor.
- Riesgo de generación de contenido dañino o no filtrado: el propósito declarado es precisamente eliminar los mecanismos de seguridad, por lo que no debe usarse en producción sin moderación externa.
- Licencia "other": no se detallan los términos de uso comercial; deben consultarse en el repositorio antes de cualquier despliegue.
- Solo inglés declarado; sin soporte multilingüe documentado.
- No apto para salida de acciones robóticas (cabeza ausente en la variante Nano).
- Metodología de evaluación de calidad limitada: la divergencia KL estándar no es aplicable a la arquitectura de difusión, por lo que la calidad se caracteriza solo con métricas de pesos y estadísticas de generación.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.
- Sin datos sobre sesgos, contexto máximo ni composición del dataset de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Auragod69/Cosmos3-Nano-Abliterated
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
