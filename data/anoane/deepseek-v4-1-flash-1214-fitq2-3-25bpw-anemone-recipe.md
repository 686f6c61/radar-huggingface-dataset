# anoane/DeepSeek-V4.1-Flash-1214-fitq2-3.25bpw-anemone-recipe

## Resumen
Este repositorio no contiene los pesos del modelo, sino una receta de instalación y despliegue: el paquete `anemone-fitq2-3.25bpw-1214-v0.0.24-beta` de Anemone, un motor de inferencia para Linux escrito en C y CUDA que sirve el modelo a través de una API HTTP compatible con OpenAI con 1M de tokens de contexto por sesión. El modelo en cuestión es DeepSeek-V4.1-Flash-1214, publicado por `deepseek-ai`, en su versión cuantizada a 3.25 bits por peso (FITQ 2.0) elaborada por AdrienBrault.

La receta combina dos repositorios: el mapa cuantizado `AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw` (expertos enrutados de las 40 capas MoE) y los pesos originales de DeepSeek (atención, expertos compartidos, embeddings, cabeza, capas draft, tablas n-gram y visión). Está orientada a cuatro NVIDIA CMP 170HX de 64 GB (o reconstruidas a 80 GB), con o sin una RTX PRO 6000.

Es relevante porque muestra una vía para servir un modelo DeepSeek MoE de gran escala con contexto de 1M tokens sobre hardware con arquitectura Ampere (compute class 8.0), sin necesidad de generar un pack `.anemone` intermedio (517 GB) y con carga directa desde los dos directorios de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE enrutadas, segun la receta; arquitectura detallada no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens por sesion (1M) |
| Tipos de cuantizacion | FITQ 2.0 a 3,25 bpw aplicado a los expertos enrutados; el resto en pesos originales DeepSeek |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (dos carpetas HF: original + mapa FITQ 2.0); pack `.anemone` opcional |

Nota: los pesos no se incluyen en este repositorio; el tamaño del repo es 0,0 GB.

## Arquitectura y entrenamiento
Según la información disponible, el modelo base DeepSeek-V4.1-Flash-1214 es un modelo MoE con 40 capas MoE enrutadas. La receta de cuantización FITQ 2.0 (desarrollada por AdrienBrault sobre el formato de Morrowmake/fitq) sustituye exclusivamente los expertos enrutados por versiones cuantizadas a 3,25 bits por peso, manteniendo en pesos originales la atención, los expertos compartidos, los embeddings, la cabeza de predicción, las capas draft, las tablas de n-gramas y los módulos de visión. El total del mapa FITQ ocupa 219,2 GB.

El motor Anemone (v0.0.24-beta) carga los pesos directamente desde las dos carpetas de Hugging Face mediante los parámetros `--safetensors_dir` (pesos originales) y `--fitq2_dir` (mapa cuantizado), sin conversión intermedia. Incluye tablas de n-gramas de 195,32 GiB que residen íntegramente en memoria host. La receta soporta tres configuraciones de particionado: `tp4_fitq2` (tensor paralelo en 4 tarjetas, solo texto), `pp4_fitq2` (pipeline en 4 tarjetas, texto e imágenes) y `pp5_fitq2` (pipeline en 5 tarjetas incluyendo la RTX PRO 6000, texto e imágenes). No hay información sobre tokens de entrenamiento, composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento de alto nivel (características propias de la familia DeepSeek-V4.1, no detalladas en la información disponible).
- Código y matemáticas: no disponible explícitamente en la ficha; se asume soporte por categoría de modelo, pero no hay confirmación en el texto.
- Procesamiento de imágenes: disponible en los modos `pp4_fitq2` y `pp5_fitq2` (los módulos de visión provienen de los pesos originales de DeepSeek).
- Contexto extremo: sesiones de hasta 1M tokens por conversación.
- Servicio mediante API HTTP compatible con OpenAI (permite integración directa con clientes existentes).
- Anemone soporta múltiples sesiones concurrentes según la partición (1 a 24 según la tarjeta).
- Tool calling / function calling: no disponible explícitamente.
- Modo thinking: no disponible.

## Casos de uso
- Atención al cliente con conversaciones muy largas: el motor mantiene sesiones de hasta 1M tokens, lo que permite gestionar historiales de conversación extensos sin truncar contexto. Adecuado para entornos con pocos usuarios concurrentes por sesión.
- Análisis de documentos extensos: procesar informes, contratos o libros completos en una sola llamada de 1M tokens, reduciendo la necesidad de fragmentación y recuperación.
- Procesamiento de imágenes documentales: en modo `pp4_fitq2` o `pp5_fitq2`, el modelo puede recibir imágenes junto con texto, útil para extracción y análisis de documentos escaneados.
- Despliegue privado de un LLM grande en infraestructura Ampere (CMP 170HX): la receta permite servir un DeepSeek-V4.1 cuantizado a 3,25 bpw en 4 tarjetas con 64 GB, con hasta 2 sesiones simultáneas.
- Servicio multi-usuario con pipeline: en `pp5_fitq2` con RTX PRO 6000 se alcanzan 16 sesiones concurrentes, adecuado para entornos de equipo con usuarios compartiendo la cola del pipeline.
- Integración vía API OpenAI: el motor expone endpoints compatibles que permiten conectar clientes existentes (librerías oficiales de OpenAI, frameworks de agentes) sin adaptar código.
- Reconstrucción de packs para despliegues reproducibles: aunque el pack `.anemone` es opcional, es posible generarlo (517 GB) para evitar la verificación SHA-256 del mapa en el primer arranque.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La ficha sí incluye datos operativos de arranque (v0.0.22-beta, servidor hasta primera respuesta en `/health`):

| Particionado | Desde las dos carpetas | Con pack |
|---|---:|---:|
| TP4_FITQ2 | 35,8 s | 35,1 s |
| PP5_FITQ2 | 49,0 s | 53,4 s |

La validación inicial del mapa (219,2 GB frente a su lista SHA-256) tarda unos 20 s en el primer arranque. No hay medidas de throughput publicadas.

## Requisitos de hardware
- VRAM estimada: el modelo cuantizado requiere cuatro NVIDIA CMP 170HX de 64 GB (o reconstruidas a 80 GB); opcionalmente una RTX PRO 6000 Blackwell de 96 GB para `pp5_fitq2`. El mapa FITQ 2.0 ocupa 219,2 GB en disco.
- GPU recomendadas: NVIDIA CMP 170HX (compute class 8.0), RTX PRO 6000 Blackwell 96 GB.
- No cabe en GPU de consumo estándar (RTX 4090, etc.): el modelo completo distribuido en FITQ 2.0 exige al menos 4 tarjetas de 64 GB.
- Software: x86-64 Linux, driver NVIDIA, CUDA 13.5 en `/usr/local/cuda`, GCC 14.2, GNU Make, git, curl; Python 3.10+ para descargas y 3.12+ para generar packs.
- Host memory: 205-217 GiB libres al arrancar (195,32 GiB de tablas n-gramas en RAM); una máquina con 256 GiB es suficiente si hay poca carga adicional.
- Almacenamiento: 729,5 GB, preferentemente en NVMe PCIe 5.0; los dos directorios pueden residir en discos distintos.
- Opciones de despliegue: motor Anemone v0.0.24-beta con soporte de `--safetensors_dir` y `--fitq2_dir`, API compatible OpenAI; particiones `tp4_fitq2`, `pp4_fitq2`, `pp5_fitq2`.
- Capacidad de sesiones: 1 en `tp4_fitq2` (64 GB), 2 con `pp4_fitq2` (o hasta 10 con un mapa de 2,60 bpw), 16 con `pp5_fitq2` (24 en tarjetas de 80 GB, cifras calculadas, no medidas).
- Latencia y throughput: no se han publicado cifras detalladas de tokens/s; solo los tiempos de arranque arriba indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | 1M (según receta) | no disponible | no disponible | Hugging Face (deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw (AdrienBrault) | no disponible | 1M | no disponible | no disponible | Hugging Face (AdrienBrault/...) |
| Mapa de 2,60 bpw (Morrowmake) | no disponible | 1M | menor calidad, más sesiones (10 en pp4) | no disponible | no disponible |
| Esta receta (anoane) | no disponible | 1M | no disponible | AGPL-3.0 | Hugging Face (anoane/...) |

No hay datos de benchmarks que permitan comparar rendimiento real entre estas variantes.

## Limitaciones y advertencias
- La cuantización FITQ 2.0 es opt-in y con pérdida: los expertos enrutados están cuantizados a 3,25 bpw, lo que reduce calidad respecto a los pesos originales.
- Este repositorio no contiene pesos: es solo una receta; los pesos y el mapa se descargan de repositorios de terceros (AdrienBrault y deepseek-ai).
- Licencia AGPL-3.0: restricciones relevantes para uso comercial y distribución; revisar condiciones antes de integrar en servicios propietarios.
- El arranque del servidor exige gran cantidad de host memory (205-217 GiB libres) y 729,5 GB de disco en NVMe rápido; no es viable en estaciones de trabajo convencionales.
- No hay datos sobre sesgos, idiomas soportados, riesgo de alucinación o calidad multilingüe en la información disponible.
- El pack `.anemone` opcional pesa 517 GB; el autor recomienda explícitamente a agentes LLM no generarlo ni descargarlo salvo petición del usuario.
- En `tp4_fitq2` el modelo es solo texto; el soporte de imágenes requiere `pp4_fitq2` o `pp5_fitq2`.
- Los recuentos de sesiones en tarjetas de 80 GB son calculados, no medidos.
- Enlaces PCIe estrechos (x4, x8 o PCIe 1.0) degradan `tp4_fitq2`; el diseño recomienda pipeline en esos casos.
- No se han publicado benchmarks, por lo que la idoneidad en tareas concretas debe validarse empíricamente.

## Enlaces
- Hugging Face: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq2-3.25bpw-anemone-recipe
- Mapa FITQ 2.0: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw
- Pesos originales DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Anemone: https://github.com/anoane/anemone
- Formato FITQ: https://github.com/Morrowmake/fitq
- Paquete de receta: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq2-3.25bpw-anemone-recipe/resolve/main/anemone-fitq2-3.25bpw-1214-v0.0.24-beta.zip
- Sumas SHA-256: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq2-3.25bpw-anemone-recipe/resolve/main/SHA256SUMS
