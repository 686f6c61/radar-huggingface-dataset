# kingcanglong/Novel2Drama-AMD

## Resumen

Novel2Drama-AMD es un pipeline de código abierto (licencia MIT) que convierte novelas de texto en vídeos de formato corto (short drama). No es un modelo de pesos: es un conjunto de scripts, una interfaz gráfica en PowerShell y archivos de configuración que orquestan tres etapas: un LLM local que segmenta la novela en un plan de planos (`shots.json`), ComfyUI que renderiza cada plano con el modelo de texto a vídeo MiniMax H3, y un módulo de ensamblaje que concatena los clips, añade subtítulos y, opcionalmente, voz sintetizada (TTS), quema de subtítulos y reescalado.

El proyecto está desarrollado por el autor de GitHub `canglongfei` (B站: 弑神者十香) y está optimizado específicamente para GPUs AMD RDNA3 mediante ROCm. El único hardware validado en profundidad es una AMD RX 7900 XT de 20 GB (gfx1100); el resto de modelos de la serie 7000 y RDNA2 se ofrecen como perfiles compatibles sin verificación real. Existe además un repositorio hermano para NVIDIA que solo cubre la infraestructura genérica de ComfyUI, sin aceleración específica de AMD.

Su relevancia reside en que demuestra una alternativa local y sin dependencias de la nube para generar vídeo a partir de texto largo, con gestión explícita de la longitud de entrada (segmentación de novelas por capítulos), control de perfiles de hardware y un conjunto de 55 pruebas offline que no requieren GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de orquestación; no es un modelo de pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (segmentación configurable con `llm.max_chars_per_call`, por defecto 6000 caracteres) |
| Tipos de cuantizacion | No disponible (los pesos de los modelos subyacentes no se distribuyen en el repositorio) |
| Idiomas soportados | No disponible (documentación en chino e inglés; idiomas del LLM local dependen del modelo cargado) |
| Licencia | MIT (solo cubre el código del proyecto; no cubre componentes de terceros ni pesos de modelos) |
| Formato de pesos | No disponible (los pesos no se incluyen; se descargan por separado según `config.json`) |

## Arquitectura y entrenamiento

Novel2Drama-AMD no es un modelo entrenado, sino un pipeline de tres fases orquestado por scripts Python y una GUI en PowerShell 5.1. La primera fase (`text_to_json.py` y `split_novel.py`) toma un archivo de texto de novela y lo envía a un LLM local servido por LM Studio (puerto 1234) u Ollama (puerto 11434) para producir un plan de planos en JSON. Para novelas largas, `split_novel.py` divide el texto en fragmentos de hasta `llm.max_chars_per_call` caracteres (6000 por defecto) y luego fusiona los resultados, evitando tiempos de espera agotados y truncamientos de JSON.

La segunda fase (`run_batch.py`) envía cada plano a ComfyUI (puerto 8188) para renderizar el clip de vídeo con el modelo MiniMax H3. La tercera fase (`assemble.py`) concatena los clips, añade subtítulos, y opcionalmente aplica TTS, quema de subtítulos y superresolución. El proyecto incluye perfiles de hardware (`rdna3_high`, `rdna3_mid`, `rdna3_low`, `nvidia_infra`) seleccionables mediante `config.json`, la GUI o el argumento `--profile`. Los nodos de FlashAttention de RDNA3 y SLA se desactivan automáticamente con una advertencia si no están registrados. El sistema de control de temperatura (`TempGuard`) está desactivado por defecto (`guard.enabled=false`) y requiere configurar `guard.probe` manualmente para funcionar.

## Capacidades

- Conversión de novelas de texto a un plan de planos estructurado en JSON mediante un LLM local.
- Segmentación de textos largos por capítulos o fragmentos configurables para evitar truncamientos.
- Renderizado de vídeo a partir de texto por plano mediante ComfyUI y MiniMax H3.
- Ensamblaje automático de clips con concatenación, subtítulos y, opcionalmente, TTS, quema de subtítulos y superresolución.
- Detección y arranque de servidores LLM locales en LM Studio (puerto 1234) y Ollama (puerto 11434).
- Importación de múltiples imágenes de referencia de personajes para fijar la apariencia de protagonistas.
- Perfiles de hardware seleccionables para adaptar la carga a distintas GPUs AMD RDNA3.
- Interfaz gráfica en PowerShell con escalado adaptable a distintas resoluciones y niveles de zoom del sistema.
- Monitorización visual del estado de temperatura de CPU, GPU y punto caliente (requiere configuración manual).
- Ejecución en línea de comandos mediante scripts (`run_batch.py`, `text_to_json.py`, `assemble.py`).
- Conjunto de 55 pruebas offline que no requieren GPU.

## Casos de uso

- Producción de cortos dramáticos a partir de novelas web: el pipeline toma un archivo de texto, genera el plan de planos con un LLM local y renderiza cada escena con ComfyUI, permitiendo obtener un vídeo final con subtítulos sin salir del equipo.
- Prototipado rápido de guiones visuales: un guionista puede convertir un capítulo en un plan de planos JSON para revisar la estructura narrativa antes de invertir tiempo en el renderizado completo.
- Flujos de trabajo con privacidad de datos: al ejecutarse íntegramente en local (LLM en LM Studio u Ollama, ComfyUI en 8188), el contenido de la novela no sale del equipo, lo que resulta adecuado para material no publicado.
- Automatización por lotes de capítulos: `run_batch.py` permite procesar múltiples planos de forma desatendida, útil para adaptar novelas seriadas capítulo a capítulo.
- Integración en estaciones de trabajo con GPU AMD: los perfiles `rdna3_high`, `rdna3_mid` y `rdna3_low` permiten ajustar la carga a distintas configuraciones de la serie RX 7000, con la RX 7900 XT de 20 GB como referencia validada.
- Generación de material promocional con personajes consistentes: la importación de varias imágenes de referencia permite mantener la apariencia de los protagonistas entre planos.
- Docencia y experimentación con pipelines de vídeo generativo: el repositorio incluye 55 pruebas offline y documentación de configuración, lo que facilita su uso como material didáctico sobre orquestación de modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica únicamente que la validación en profundidad se realizó sobre una AMD RX 7900 XT de 20 GB (gfx1100) y que no se garantiza el rendimiento en otros modelos de la serie 7000 ni en RDNA2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor solo valida una configuración concreta (AMD RX 7900 XT de 20 GB); no se publican cifras de consumo de memoria por etapa.
- GPU recomendadas: AMD RX 7900 XT de 20 GB (gfx1100) como única configuración validada en profundidad. Los perfiles `rdna3_high`, `rdna3_mid` y `rdna3_low` cubren otras GPUs RDNA3 (7900 XTX, GRE, 7800 XT, 7700 XT, 7600) como compatibilidad no verificada.
- GPU de consumo: el proyecto está orientado a GPUs de consumo AMD de la serie RX 7000; no se dispone de datos para GPUs NVIDIA más allá de la infraestructura genérica del repositorio hermano `Novel2Drama-NVIDIA-Infra`.
- Opciones de despliegue: ComfyUI (puerto 8188) para el renderizado, LM Studio (puerto 1234) u Ollama (puerto 11434) para el LLM local, y scripts Python (`run_batch.py`, `text_to_json.py`, `assemble.py`) para la orquestación. La GUI se ejecuta en PowerShell 5.1.
- Latencia y throughput estimados: no disponibles. El autor no publica tiempos por plano ni velocidad de generación.
- Nota sobre aceleración: los nodos de FlashAttention de RDNA3 y SLA se desactivan automáticamente con una advertencia si no están registrados, lo que puede afectar al rendimiento.

## Comparativa con modelos similares

No disponible. El proyecto es un pipeline de orquestación específico para AMD RDNA3 y no se han encontrado en la información proporcionada alternativas comparables con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Los pesos de los modelos (LLM local, MiniMax H3 y cualquier otro componente) no se distribuyen con el repositorio; el usuario debe descargarlos por separado según los nombres de archivo de `config.json`.
- La licencia MIT cubre únicamente el código del proyecto, no los componentes de terceros ni los pesos de los modelos, que pueden tener licencias distintas.
- La única configuración validada en profundidad es la AMD RX 7900 XT de 20 GB (gfx1100); el resto de GPUs de la serie 7000 y RDNA2 se ofrecen como perfiles compatibles sin verificación real y sin compromiso de rendimiento.
- La versión para NVIDIA (`Novel2Drama-NVIDIA-Infra`) solo cubre infraestructura genérica de ComfyUI, sin aceleración específica de AMD, y no ofrece garantías de rendimiento.
- El sistema de control de temperatura (`TempGuard`) está desactivado por defecto y requiere configurar `guard.probe` manualmente; sin esa configuración no se mide la temperatura automáticamente.
- Los nodos de FlashAttention de RDNA3 y SLA pueden no estar registrados y se desactivan automáticamente con una advertencia, lo que puede reducir el rendimiento.
- El proyecto escucha únicamente en puertos de bucle local (ComfyUI 8188, LM Studio 1234, Ollama 11434); el autor advierte explícitamente de no exponerlos a la red pública.
- La versión open source no instala dependencias automáticamente en tiempo de ejecución, lo que exige preparar el entorno manualmente.
- No se han publicado datos de benchmarks, latencia, throughput ni consumo de VRAM por etapa, lo que dificulta estimar el rendimiento en producción.
- No se especifican los idiomas soportados por el pipeline ni por los modelos subyacentes; la documentación está en chino e inglés.
- El riesgo de alucinación del LLM local en la fase de segmentación puede producir planes de planos incoherentes o JSON mal formado; la segmentación por fragmentos reduce el truncamiento, pero no lo elimina.
- El proyecto tiene un historial muy limitado (99 descargas y 1 like en Hugging Face en la fecha de la información), lo que sugiere una comunidad pequeña y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/kingcanglong/Novel2Drama-AMD
- GitHub: https://github.com/canglongfei/Novel2Drama-AMD
- Repositorio NVIDIA (infraestructura): https://github.com/canglongfei/Novel2Drama-NVIDIA-Infra
- ModelScope: https://modelscope.cn/models/canglongfei/Novel2Drama-AMD
- Sitio de demostración: https://novel2drama-amd-prompts.pages.dev
- Documentación de configuración: docs/configuration.md (en el repositorio de GitHub)
- Preguntas frecuentes: docs/faq.md (en el repositorio de GitHub)
- Matriz de compatibilidad: docs/compatibility.md (en el repositorio de GitHub)
- README en inglés: docs/README.en.md (en el repositorio de GitHub)
- Licencias de terceros: THIRD_PARTY_LICENSES.md (en el repositorio de GitHub)
