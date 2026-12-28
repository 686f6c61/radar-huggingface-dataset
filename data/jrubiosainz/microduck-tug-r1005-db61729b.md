# jrubiosainz/microduck-tug-r1005-db61729b

## Resumen

`microduck-tug-r1005-db61729b` es una política de control para el simulador **Microduck Arena (Tug of War)**, un entorno de robótica publicado por Pollen Robotics. Lo firma el usuario `jrubiosainz` y se enmarca dentro de la familia de políticas `microduck-tug-rating-*` y `microduck-tug-cup*`, todas orientadas a maximizar la distancia recorrida en un tirón de guerra simulado. El modelo no es un LLM ni un modelo generativo de texto: es una política neuronal exportada en ONNX que se ejecuta dentro del bucle de simulación para producir acciones de control.

El repositorio es un *remix* que combina búsqueda propia con políticas de varios autores (alinalabaz, DenRakEiw, rumezhak y alexhegit). En las cinco rondas de *rating* declaradas alcanza una media de 169,720091 cm, con mejoras marginales respecto a las políticas de origen en cuatro de los cinco *seeds*. Su relevancia radica en documentar de forma reproducible (hasta el SHA-256 de la política y un recibo de replay en dos procesos x86_64 independientes) cómo se obtienen mejoras por búsqueda sobre políticas ya publicadas en un benchmark de robótica abierto.

El repo pesa 0,0 GB, no declara idiomas ni licencia propia, y la model card advierte explícitamente de que es **solo simulación** y no un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal (ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control por paso, sin contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: salida de acciones de control) |
| Licencia | no disponible (el repo no declara licencia propia; incluye textos Apache-2.0 de terceros en `NOTICE`) |
| Formato de pesos | ONNX (`ONNX Runtime 1.24.4` en la evidencia declarada) |
| Pipeline | robotics |
| Libreria | microduck |
| SHA-256 de la politica | `db61729b4d7b66488b7c316878660fc7d1b8985e0cbac41fac8ddb244303d5cf` |
| Entorno de referencia | numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5 de la Arena |

## Arquitectura y entrenamiento

No hay detalle de arquitectura más allá de la etiqueta `microduck-policy` y el formato ONNX. El modelo base declarado es `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, a su vez un *fine-tuning* de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste propio de jrubiosainz. La relación entre bases es `merge`, con 20 modelos base listados en las etiquetas.

El entrenamiento descrito no es un preentrenamiento clásico, sino una **búsqueda sobre trayectorias**: cada ronda de *rating* parte de la mejor ronda publicada para ese *seed* y la búsqueda modifica unas pocas acciones cerca del final de la ronda, se reproduce sobre el código de la Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada ronda quedan intactas. Las rondas de copa se juegan íntegramente con la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Generación de acciones de control para el entorno Tug of War de Microduck Arena.
- Ejecución determinista verificada: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza.
- Reproducción sobre el código oficial de la Arena (MuJoCo 3.10.0).
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso fuera del bucle de simulación.
- No dispone de capacidades multilingües ni de visión o audio.
- Especialidad: ajuste por búsqueda de las acciones finales de cada ronda para maximizar la distancia en centímetros.

## Casos de uso

- **Evaluación en Microduck Arena**: la política se puede registrar y ejecutar directamente en el espacio `pollen-robotics/microduck-arena` para obtener una puntuación de *rating* reproducible.
- **Análisis de mejora por búsqueda**: sirve como caso de estudio de hasta cuánto puede mejorar una política existente modificando únicamente las acciones finales (0,000197 cm en el seed 1 frente a 0,834477 cm en el seed 4).
- **Reproducibilidad de benchmarks de robótica**: las rondas con SHA-256 de la política y trazas de replay son útiles para diseñar protocolos de verificación de resultados.
- **Punto de partida para *fine-tuning* de políticas**: el repo actúa como ancestro de modelos futuros en la familia `microduck-tug-*`.
- **Investigación sobre comportamiento emergente en entornos MuJoCo**: permite estudiar trayectorias de las rondas sin necesidad de reentrenar desde cero.
- **Integración en pipelines de investigación de robótica simulada**: la exportación ONNX y la librería `microduck` simplifican la carga dentro de entornos Python con ONNX Runtime.

## Benchmarks y rendimiento

Resultados de *rating* declarados en la model card:

| Ronda | cm | Origen |
|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm); mejora de 0,000197 cm |
| Seed 2 | 169,23400 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm); mejora de 0,101489 cm |
| Seed 3 | 170,01635 | `alinalabaz/microduck-tug-rating-v153` (170,01635 cm); sin cambios |
| Seed 4 | 170,30903 | `alinalabaz/microduck-tug-rating-v116` (169,47455 cm); mejora de 0,834477 cm |
| Seed 5 | 169,32176 | `alinalabaz/microduck-tug-rating-v150` (169,32176 cm); sin cambios |
| **Media** | **169,720091** | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a una política de control robótico.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El repo pesa 0,0 GB y es una política ONNX de tamaño reducido, por lo que debería caber en CPU sin GPU.
- **GPU recomendadas**: no se requiere GPU específica; la evaluación de la evidencia se realizó en CPU (Linux x86_64 con numpy, MuJoCo y ONNX Runtime).
- **Consumer GPU**: irrelevante; el modelo está pensado para ejecutarse en CPU.
- **Opciones de despliegue**: librería `microduck` (library_name declarado), ONNX Runtime 1.24.4 y MuJoCo 3.10.0. No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. Al tratarse de una política por paso dentro de MuJoCo, la latencia dependerá del simulador y no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Ronda / contexto | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1005-db61729b` (este) | Política ONNX | 5 rondas de rating, media 169,720091 cm | no disponible | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base | Ronda de rating: 169,71912 cm (seed 1) | no disponible | no declarada | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política ancestral | No aplica | no disponible | no declarada | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política (ROCm) | No aplica | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- **Solo simulación**: la model card advierte explícitamente de que no es un controlador para robot real. No debe transferirse a hardware físico sin validación adicional.
- **Mejoras mínimas**: en dos de las cinco rondas (seed 3 y seed 5) el modelo no aporta mejora; en el seed 1 la mejora es de 0,000197 cm, dentro del margen numérico.
- **Licencias ambiguas**: la mayoría de fuentes ancestrales no declaran licencia; solo el trabajo de alexhegit es Apache-2.0. La model card indica que no se relicencia el trabajo de terceros y que no se pidió permiso a los autores; si alguno objeta, se debe abrir una discusión. Uso comercial incierto.
- **Alcance restringido**: entrenado únicamente para el entorno Tug of War de Microduck Arena. No se han publicado resultados fuera de ese entorno.
- **Sesgo de benchmark**: las métricas se obtienen sobre los cinco *seeds* de la Arena; no hay evaluación en otras semillas ni condiciones.
- **Trazabilidad parcial**: el repo no incluye la arquitectura interna ni parámetros, lo que limita la auditoría técnica.
- **Riesgo de sesgo y alucinación**: no aplica en el sentido habitual (no es un LLM), pero sí aplica el riesgo de sobreajuste a las condiciones del simulador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1005-db61729b
- Microduck Arena (espacio oficial): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base declarado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos ancestrales destacados:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v116
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
