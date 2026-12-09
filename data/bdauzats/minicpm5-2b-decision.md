# bdauzats/minicpm5-2b-decision

## Resumen

`bdauzats/minicpm5-2b-decision` es un modelo de decisión tipado, no un generador de texto. Recibe un texto de estado y una o varias preguntas tipadas (`Choice` para elección entre opciones, `Noul` para preguntas de sí/no y `Score` para puntuaciones sobre una escala) y devuelve, en un único forward pass, una probabilidad por opción. Nunca emite texto libre: su salida es una distribución de probabilidad. Está construido sobre `openbmb/MiniCPM5-2B` mediante un LoRA fusionado (r=16) y una cabeza pointer de dimensión 256, en bfloat16 sin cuantizar.

El autor es `bdauzats` y el modelo forma parte del ecosistema de la herramienta [jul](https://github.com/usejul/jul), que ofrece decisiones locales tipadas con una interfaz compatible con el SDK de Python de TypeSafe (Jev). La versión v2 se entrenó sobre aproximadamente 30.000 decisiones tipadas con textos escritos por personas y etiquetadas por los anotadores originales de los conjuntos de datos, en inglés y francés (30% de las filas), más un 20% de filas generadas y 1.500 puntuaciones de sentimiento adicionales, con descontaminación frente a los conjuntos de evaluación (filtros de 8-gramas y de embeddings).

Con 2.516.756.480 parámetros totales y licencia Apache-2.0, el modelo es relevante para despliegues locales de clasificación y enrutamiento de baja latencia: en jev-bench (300 preguntas escritas a mano, 100 por tipo) alcanza una precisión global de 0,680 con una latencia p50 de 85 ms en una NVIDIA A10G.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5-2B) con LoRA fusionado (r=16) y cabeza pointer (dim 256) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 sin cuantizar en este repo; existe una build MLX 4-bit en `usejul/jul-decision-minicpm5-2b-mlx-4bit` |
| Idiomas soportados | inglés y francés (las etiquetas de Hugging Face solo declaran `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM5-2B` (revisión `12a3808a`) y le aplica un LoRA de rango 16 sobre todas las proyecciones de atención y MLP, además de una cabeza pointer de dimensión 256 que lee la representación del estado y las opciones para producir una probabilidad por opción. El entrenamiento usó la arquitectura y el código de entrenamiento de [Kev](https://github.com/jaredpalmer/kev) (Jared Palmer, Apache-2.0), con learning rate 5e-5, batch de 8, una sola época, opciones rebarajadas en cada pasada y pares de "ninguna de las anteriores". La temperatura (1,26) se ajustó sobre filas reservadas.

La versión v2 se entrenó sobre datos escritos por humanos: unas 30.000 decisiones tipadas etiquetadas por los anotadores de los propios conjuntos de datos, de fuentes con uso comercial permitido, en inglés y francés (30%), más un 20% de filas generadas (trampas emocionales, comparaciones de fechas, composiciones) y 1.500 puntuaciones de sentimiento adicionales. El conjunto se descontaminó frente a los conjuntos de evaluación con filtros de 8-gramas y de embeddings. Una innovación destacable es el enrutamiento por tipo en `decision.json` (`"routing": {"types": ["score"]}`): la cabeza pointer lee mejor `Choice` y `Noul`, mientras que `Score` se lee con una lectura vectorial ajustada sobre estos pesos, lo que requiere una versión de jul con enrutamiento por tipo.

## Capacidades

- Clasificación tipada en un único forward pass: `Choice` (elección entre opciones), `Noul` (sí/no) y `Score` (puntuación sobre una escala).
- Salida de probabilidad por opción, sin generación de texto libre.
- Soporte de múltiples preguntas simultáneas sobre un mismo estado (por ejemplo, equipo asignado, enfado del cliente y prioridad en una sola llamada).
- Capacidades multilingües limitadas a inglés y francés.
- Integración con la librería jul mediante `decision.json`, que contiene el formato de entrada, la lectura, la cabeza pointer, la temperatura y el enrutamiento.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio (no se mencionan en la información disponible).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el asunto y el cuerpo del ticket como estado y una pregunta `Choice` con las opciones de equipo (facturación, envíos, acceso), devolviendo la probabilidad de cada equipo en una sola pasada; la latencia p50 de 85 ms lo hace apto para enrutamiento en línea.
- Priorización de incidencias: con una pregunta `Score` sobre criterios como bajo, normal y alto, permite ordenar colas de trabajo; conviene tener en cuenta que `Score` obtiene peores resultados que `Choice` y `Noul` en jev-bench.
- Detección de clientes enfadados: una pregunta `Noul` ("¿está el cliente enfadado?") sobre el texto del mensaje permite activar protocolos de escalado o respuestas de contención.
- Moderación de contenido: clasificación binaria o multiclase de textos frente a políticas, usando `Choice` o `Noul` según el caso; el dominio de moderación está representado en jev-bench.
- Análisis de sentimiento en lotes: el modelo devuelve puntuaciones de sentimiento (se añadieron 1.500 filas específicas en el entrenamiento), útil para procesar reseñas o encuestas en inglés y francés.
- Enrutamiento de agentes: decidir qué herramienta o subagente debe atender una petición, con las opciones como `Choice`; el dominio de agent routing está cubierto en jev-bench.
- Clasificación financiera: categorización de transacciones o documentos financieros con preguntas tipadas, uno de los cinco dominios evaluados.

## Benchmarks y rendimiento

jev-bench: 300 preguntas escritas a mano (5 dominios: sentimiento, finanzas, soporte, enrutamiento de agentes y moderación; 100 por tipo), sin 8-gramas compartidos con los datos de entrenamiento, una pregunta por llamada, PyTorch sobre NVIDIA A10G.

| Modelo | Global | Choice | Noul | Score | p50 |
|---|---:|---:|---:|---:|---:|
| MiniCPM5-2B sin entrenar (vectores jul) | 0,630 | 0,75 | 0,66 | 0,48 | 142 ms |
| minicpm5-2b-decision v1.1 | 0,637 | 0,82 | 0,66 | 0,43 | 85 ms |
| jul-decision-minicpm5-2b v2 | 0,680 | 0,87 | 0,76 | 0,41 | 85 ms |

Los intervalos de confianza al 95% son de aproximadamente ±9 puntos por tipo (n = 100). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5 GB solo para los pesos (2.516.756.480 parámetros × 2 bytes), más overhead de activaciones y del runtime; el repo ocupa 15,1 GB, lo que sugiere pesos en bf16 junto con artefactos adicionales.
- GPU recomendadas: NVIDIA A10G es la plataforma de referencia de los benchmarks (85 ms p50); cualquier GPU con al menos 8-12 GB de VRAM debería poder ejecutarlo en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), siempre que el runtime permita cargar el modelo completo.
- Existe una build MLX 4-bit (`usejul/jul-decision-minicpm5-2b-mlx-4bit`) orientada a Apple Silicon, que reduce el requisito de memoria.
- Opciones de despliegue: jul con backend `torch` (`jul models add ... --backend torch`); el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: p50 de 85 ms por llamada en A10G con una pregunta por llamada; el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | jev-bench global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jul-decision-minicpm5-2b v2 | 2,52 B | no disponible | 0,680 | Apache-2.0 | Hugging Face (este repo) |
| minicpm5-2b-decision v1.1 | 2,52 B | no disponible | 0,637 | Apache-2.0 | Hugging Face (`revision="v1.1"`) |
| MiniCPM5-2B sin entrenar (vectores jul) | 2,52 B | no disponible | 0,630 | Apache-2.0 (modelo base) | Hugging Face (`openbmb/MiniCPM5-2B`) |

No se dispone de datos de otros modelos de decisión tipada comparables en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: solo produce probabilidades sobre opciones predefinidas; no sirve para tareas generativas.
- `Score` rinde peor que `Choice` y `Noul` (0,41 frente a 0,87 y 0,76 en jev-bench) y rara vez elige los extremos de la escala; requiere la lectura vectorial y una versión de jul con enrutamiento por tipo.
- Los intervalos de confianza de jev-bench son amplios (±9 puntos por tipo con n = 100), por lo que las diferencias entre versiones deben interpretarse con cautela.
- Idiomas limitados a inglés y francés; las etiquetas de Hugging Face solo declaran inglés, lo que puede inducir a error.
- Riesgo de sesgo heredado del modelo base y de los conjuntos de datos de anotación humana; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración errónea de probabilidades fuera de la distribución de entrenamiento.
- La integración completa (lectura de `Score` y preguntas con muchas opciones) depende de una versión de jul con enrutamiento por tipo, disponible en `main` y pendiente de release; versiones anteriores leen `Score` con la cabeza pointer.
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial; conviene verificar la licencia del modelo base y de los conjuntos de datos de origen.
- El repositorio tiene solo 24 descargas y 2 likes, lo que indica poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdauzats/minicpm5-2b-decision
- Build MLX 4-bit: https://huggingface.co/usejul/jul-decision-minicpm5-2b-mlx-4bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de jul: https://github.com/usejul/jul
- Código de entrenamiento Kev: https://github.com/jaredpalmer/kev
