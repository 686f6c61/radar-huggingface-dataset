# metanoetes/helical-mrope

## Resumen

Helical M-RoPE es un conjunto de checkpoints de PyTorch entrenados para modelos del mundo de vídeo causal orientados a robótica. Lo publica el autor metanoetes bajo licencia MIT y lo acompaña del repositorio GitHub del mismo nombre, donde se describe la técnica completa: indexado temporal por reloj de eventos e invocación física entrenable de la caché KV. El repo de Hugging Face pesa 17,6 GB y contiene 52 artefactos organizados en directorios por configuración y semilla.

El modelo base es un transformer de ~81,6 millones de parámetros activos (el total ronda los 81,6-81,9 M según la variante) entrenado con la condición de acción del dataset DROID (demonstraciones robóticas reales). La contribución principal no es el tamaño, sino la modificación del mecanismo de position encoding: Helical M-RoPE sustituye el M-RoPE estándar por un índice temporal basado en "reloj de eventos" combinado con un mecanismo de eviction de memoria KV aprendible. Se publican además variantes control (M-RoPE estándar, FoX, CoPE, EMA-FoX, Wall-Clock, Jacobian, etc.) para comparar el efecto de cada componente.

Es relevante ahora porque propone una alternativa reproducible para world models causales de vídeo con memoria de contexto largo sin recomputar toda la ventana, y porque publica múltiples semillas (42, 101, 202) para evaluar varianza entre entrenamientos. La numeración de fases (Stage 12A/13C/14A) y la selección de variantes sugieren una publicación experimental más que un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal para world model de vídeo (variantes M-RoPE, Helical, FoX, CoPE, Wall-Clock) |
| Parametros totales | ~81,6 M en la variante Helical; ~81,9 M en M-RoPE estándar; ~81,8 M en FoX |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; solo se publican checkpoints `.pt` en PyTorch (fp32/bf16 según tamaño del fichero) |
| Idiomas soportados | No disponible (modelo de vídeo, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), 52 ficheros con SHA256 documentado |

## Arquitectura y entrenamiento

La familia es un transformer causal para predicción de vídeo condicionada por acciones (act-cond). El checkpoint principal de 81,6 M se describe como "Helical (2-tier, C=1, D=1, B=0)", donde los flags indican qué componentes están activos: C corresponde a la codificación Helical, D a decay de Dekker y B al bias Jacobiano (la combinación exacta no se desarrolla en la información disponible, pero el nombre de ficheros lo evidencia). Los checkpoints se entrenaron durante 3000 pasos, con semillas 42, 101 y 202 para medir variabilidad.

El mecanismo key es el emparejamiento de M-RoPE con un "reloj de eventos" (event-clock temporal indexing) y un esquema de eviction de la caché KV entrenable con regularización física. El repositorio incluye variantes de ablación: M-RoPE estándar (baseline), FoX, EMA-FoX, CoPE, Wall-Clock Jacobian, Wall-Clock + Dekker Decay, Wall-Clock + Decay + Bias, Helical No-Decay y Jacobian No-Decay. La nomenclatura "2-tier" se refiere a un diseño de dos niveles en la caché. Los datos de entrenamiento son DROID (demonstraciones reales de manipulación robótica) condicionadas por acción; no se documentan en la model card el número de tokens, el mix completo ni el uso de RLHF/DPO.

## Capacidades

- Predicción de vídeo causal condicionada por acciones en entornos robóticos (dataset DROID).
- Indexado temporal basado en eventos frente a reloj de pared o posición de frame.
- Eviction de caché KV aprendible para manejar ventanas largas sin recomputar todo el histórico.
- Reproducibilidad entre semillas: 3 seeds por variante (42, 101, 202).
- API de verificación de checkpoints (`scripts/verify_hf_checkpoint.py`) con hash SHA256.
- No se documentan capacidades de texto, código, matemáticas ni visión generalista.

## Casos de uso

- Evaluación de ablaciones en investigación: las 13 variantes publicadas (Helical, M-RoPE, FoX, CoPE, Wall-Clock, Jacobian, etc.) permiten comparar directamente el efecto de cada componente (C, D, B) sobre la predicción, manteniendo el mismo modelo base y las mismas semillas.
- Planificación de manipulación robótica: el modelo se entrenó con DROID act-cond, por lo que puede usarse como world model para predecir el siguiente estado visual dado un comando de acción en un brazo manipulador.
- Validación de memoria a largo plazo en vídeo: los mecanismos de eviction (Dekker decay, Jacobian bias) están diseñados para mantener coherencia temporal con contexto extenso sin coste cuadrático; útil para probar hasta qué frame mantiene el modelo la predicción.
- Reproducción de entrenamiento: el repo GitHub incluye el código y la nomenclatura de checkpoints permite reentrenar con distintos seeds (42, 101, 202) para cuantificar varianza.
- Benchmark interno de position encoding para vídeo: la estructura de ficheros (directorio `droid_82m_act/`) actúa como manifest de evaluación, útil para comparar M-RoPE vs Helical vs FoX vs CoPE sin reentrenar.
- Conexión con pipelines de robotics: al tratarse de un pipeline declarado `robotics`, encaja en entornos que requieran predicción de estado visual condicionada por acción en tiempo de inferencia (si se integra con el código del repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card funciona como manifest de checkpoints y remite al repositorio GitHub para datasets y evaluación, sin tabla de métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: un checkpoint de 81,6 M en bf16 ocupa ~163 MB de pesos; en fp32 ~326 MB (los ficheros `.pt` pesan ~311,4 MB, compatibles con fp32 con cabecera). El pico de VRAM en inferencia de world model de vídeo depende del número de frames de contexto, no documentado.
- GPU recomendadas: cualquiera con ≥2 GB de VRAM para el modelo en sí; el contexto de vídeo y las capas de atención dicten el requisito real. No se especifican A100/H100 como requisito.
- Cabe en consumer GPU: sí, cualquier RTX consumer moderna con ≥4 GB es suficiente para los pesos; el cuello de botella es la ventana de vídeo, no el tamaño.
- Despliegue: PyTorch nativo mediante el repositorio GitHub (`pip install git+https://github.com/metanoetes/helical-mrope.git`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje, no para este world model).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helical M-RoPE (este) | ~81,6 M | no disponible | World model de vídeo causal con M-RoPE modificado y eviction de KV | MIT | Hugging Face + GitHub |
| M-RoPE estándar (variante del repo) | ~81,9 M | no disponible | Baseline de position encoding para vídeo | MIT | Incluido en el mismo repo |
| FoX / CoPE (variantes del repo) | ~81,8 M | no disponible | Alternativas de position encoding para contexto largo | MIT | Incluido en el mismo repo |
| Wall-Clock Jacobian (variante del repo) | ~81,6 M | no disponible | Reloj de pared + bias Jacobiano | MIT | Incluido en el mismo repo |

Los modelos comparables externos (world models de vídeo como IRIS, DreamerV3 o Genie) no están documentados en la información proporcionada como benchmarks en la model card, por lo que no se pueden tabular con datos verificados.

## Limitaciones y advertencias

- Modelo de investigación: la numeración Stage 12A/13C/14A y la multiplicidad de variantes indican un experimento en curso, no un modelo estable con API pública de inferencia.
- Sin benchmarks publicados en la model card: imposible comparar objetivamente con modelos externos.
- Descargas = 0 en el momento de la consulta: sin validación comunitaria.
- Longitud de contexto no especificada: el diseño de eviction sugiere manejo de ventanas largas, pero no se documenta el máximo efectivo.
- Dataset de entrenamiento limitado a DROID (robótica manipulativa): no se espera generalización a vídeo natural ni a otras tareas robóticas fuera de esa distribución.
- Licencia MIT: permisiva para uso comercial, pero el modelo no viene con garantías de precisión ni con un contrato de soporte.
- Idiomas: no aplica (modelo de vídeo); no se debe asumir capacidad de texto o generación de lenguaje.
- Eviction de KV entrenable: introduce un componente aprendido en la inferencia que puede derivar si el régimen de datos en producción se aleja del de DROID.
- Sin checkpoint de cuantización (GGUF, AWQ, etc.): el despliegue en entornos de bajo VRAM requiere cuantización manual por parte del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/metanoetes/helical-mrope
- Repositorio GitHub: https://github.com/metanoetes/helical-mrope
- Script de verificación: `scripts/verify_hf_checkpoint.py` dentro del repo anterior
- No se proporcionan papers, blogs ni demos adicionales en la información disponible.
