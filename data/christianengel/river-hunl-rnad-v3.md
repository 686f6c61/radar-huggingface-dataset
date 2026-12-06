# christianengel/river-hunl-rnad-v3

## Resumen

river-hunl-rnad-v3 es un conjunto de pesos para agentes de póker Heads-Up No-Limit Hold'em (HUNL), concretamente para stacks de 100-200 ciegas grandes, desarrollado por el usuario christianengel sobre la base del proyecto de código abierto protortyp/river (licencia MIT). No es un modelo de lenguaje: es un blueprint neuronal de política y una red de valor para el cálculo de counterfactual values en el river, entrenados con el algoritmo R-NaD (Regularized Nash Dynamics) en su variante CTDE (centralized training, decentralized execution).

El paquete incluye tres artefactos: un transformer de tokens de carta de 11,90 M de parámetros entrenado durante 4.500.488.192 pasos de entorno (el blueprint principal), una exportación ONNX de 11,3 M de parámetros pensada para inferencia en navegador o CPU, y una red de valor equivariante para el river de 4,57 M de parámetros entrenada sobre 60.000 equilibrios de Nash exactos de cuatro tamaños de apuesta. La relevancia de esta publicación radica en que ofrece un agente de póker con licencia permisiva, formato ONNX portable y benchmarks verificados contra Slumbot, un bot de referencia en HUNL.

El modelo está pensado para integrarse en pipelines de búsqueda ReBeL (Recursive Belief-based Learning) o DCFR, no para jugar de forma autónoma sin un solver que lo acompañe. Su tamaño reducido (0,1 GB de repositorio) y la exportación ONNX lo hacen desplegable en entornos sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tokens de carta (blueprint R-NaD v3 CTDE) + red de valor equivariante para el river |
| Parámetros totales | 11,90 M (blueprint) + 4,57 M (red CFV de river) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado de juego: 7 cartas, 17 escalares, estado recurrente de 129 dimensiones) |
| Tipos de cuantización | No disponible; pesos en FP32 (safetensors) y grafo ONNX de 41,5 MB |
| Idiomas soportados | No aplica (modelo de póker, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP32) y ONNX |

## Arquitectura y entrenamiento

El blueprint principal es un transformer que procesa tokens de carta (7 cartas por estado) junto con 17 escalares de estado y mantiene un estado recurrente de 129 dimensiones (parámetros `h` y `c` en la interfaz ONNX). Se entrenó con R-NaD v3 en configuración CTDE durante 4.500.488.192 pasos de entorno sobre HUNL de 100-200 BB. La exportación ONNX excluye las cabezas de crítico y de cartas del oponente, que solo se usan en entrenamiento, y presenta una diferencia máxima de 8,93e-4 frente a la implementación en PyTorch.

La red de valor de river (`river_cfv_v2`) es una red equivariante con `hidden_dim=160` y `num_blocks=4`, entrenada sobre 60.000 equilibrios de Nash exactos de cuatro tamaños de apuesta. Su función es estimar counterfactual values en la calle final para alimentar la búsqueda ReBeL. El ecosistema de entrenamiento completo (entorno GPU Warp a más de 300 M de pasos por segundo, solver ReBeL y cliente de navegador) está disponible en el repositorio protortyp/river.

## Capacidades

- Selección de acción en HUNL con stacks de 100-200 BB mediante logits de acción y de subida.
- Estimación de valor (value head) para el estado de juego.
- Mantenimiento de estado recurrente entre pasos (interfaz `h`/`c` de 129 dimensiones).
- Soporte de máscara de acciones legales (`action_mask`) para restringir la política a jugadas válidas.
- Inferencia sin PyTorch mediante ONNX Runtime, con proveedores de CPU y GPU.
- Integración como blueprint dentro de búsquedas ReBeL y DCFR.
- Red de valor de river especializada para el cálculo de CFV en la calle final.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües: es un modelo específico de dominio.

## Casos de uso

- Investigación en teoría de juegos: servir como blueprint de referencia para reproducir experimentos de R-NaD y ReBeL en HUNL, con pesos ya entrenados y benchmarks publicados.
- Desarrollo de bots de póker con búsqueda: usar el blueprint junto con el solver ReBeL del repositorio para construir un agente completo; los benchmarks indican un winrate de +6,52 bb/100 en la configuración combinada.
- Evaluación de solvers: emplear la red CFV de river como oráculo de valores para validar implementaciones propias de DCFR o de búsqueda contrafactual, dada su RMSE de validación del 1,46 % del bote.
- Despliegue en navegador: la exportación ONNX permite ejecutar el agente en cliente web sin backend Python, útil para demos interactivas o entornos educativos.
- Benchmarking de agentes: comparar el rendimiento de nuevos bots contra este blueprint en Slumbot o en enfrentamientos directos, usando las métricas de best response publicadas.
- Investigación en aprendizaje por refuerzo multiagente: estudiar el efecto de la configuración CTDE y del número de pasos de entorno en la exploitability final, con un punto de partida reproducible.
- Docencia: ilustrar cómo se combinan redes neuronales y búsqueda en juegos de información imperfecta con un paquete de pesos ligero y portable.

## Benchmarks y rendimiento

| Configuración | Manos | Winrate (bb/100) | Notas |
|---|---:|---:|---|
| Búsqueda calibrada combinada (29k River DCFR + 15k ReBeL PR #28) | 43.998 | +6,52 ± 8,55 | Todas las manos con búsqueda calibrada |
| ReBeL desacoplado PR #28 (`mr=2`, rnad_45b 5k + rnad_v3_45b 10k) | 14.998 | +5,35 ± 16,65 | En stacks menores de 100 BB: +27,76 bb/100 |
| `rnad_v3_45b` + `river_cfv_v2` ReBeL PR #28 (10k bloqueadas) | 10.000 | -3,17 ± 20,99 | En stacks menores de 100 BB (9.900 manos): +25,58 bb/100 |

| Métrica | Valor |
|---|---|
| Best response neuronal de 50 actualizaciones (200 BB, 40k manos duplicadas, num_envs=16384) | -27,62 bb/100 (`rnad_v3_45b`) frente a -41,43 bb/100 (`rnad_45b` v2, 3,2 M) |
| RMSE de validación ponderada por alcance (`river_cfv_v2`) | 1,46 % del bote (11,3 veces menor que la línea base de check-down, 16,54 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB tanto para el blueprint (11,90 M de parámetros en FP32, unos 48 MB) como para la red CFV (4,57 M, unos 18 MB).
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime o PyTorch; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente para inferencia individual.
- Cabe en cualquier GPU de consumo e incluso en CPU: la exportación ONNX está pensada explícitamente para CPU y navegador.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch con safetensors, y el stack completo del repositorio protortyp/river para entrenamiento o búsqueda ReBeL.
- Latencia y throughput: no disponibles de forma explícita; el entorno de entrenamiento Warp alcanza más de 300 M de pasos por segundo, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / dominio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| river-hunl-rnad-v3 | 11,90 M + 4,57 M | HUNL 100-200 BB | +6,52 bb/100 en Slumbot (configuración combinada) | MIT | Hugging Face |
| rnad_45b (v2, misma familia) | 3,2 M | HUNL 100-200 BB | -41,43 bb/100 en best response | MIT (presumible, mismo proyecto) | Repositorio protortyp/river |
| Slumbot | No disponible | HUNL | Referencia de evaluación, no se publican pesos | Propietario | Servicio en línea |

No se dispone de datos de otros blueprints de póker comparables con pesos abiertos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de dominio específico: no genera texto, no razona fuera del póker y no admite instrucciones en lenguaje natural.
- Los winrates publicados tienen intervalos de confianza amplios (±8,55 a ±20,99 bb/100); las diferencias entre configuraciones pueden no ser estadísticamente significativas.
- La configuración `rnad_v3_45b` + `river_cfv_v2` con ReBeL bloqueado muestra un winrate negativo (-3,17 bb/100) en el conjunto completo, aunque positivo en stacks menores de 100 BB.
- El modelo está entrenado para HUNL de 100-200 BB; su comportamiento fuera de ese rango de stacks no está validado.
- La exportación ONNX excluye las cabezas de crítico y de cartas del oponente, por lo que no sirve para continuar el entrenamiento.
- No se han publicado análisis de sesgos ni de robustez frente a oponentes adversariales fuera de Slumbot.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/christianengel/river-hunl-rnad-v3
- Repositorio del proyecto: https://github.com/protortyp/river
- Referencia de evaluación: Slumbot (servicio en línea, sin URL en la información proporcionada)
