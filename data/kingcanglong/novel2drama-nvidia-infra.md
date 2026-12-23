# kingcanglong/Novel2Drama-NVIDIA-Infra

## Resumen

Novel2Drama-NVIDIA-Infra es un repositorio de infraestructura y orquestación, no un modelo de pesos. Contiene el código y la configuración de una pipeline local de "novela → drama corto": un LLM local (vía LM Studio u Ollama) convierte un texto narrativo en una lista de planos (`shots.json`), ComfyUI renderiza cada plano como vídeo y un script final ensambla los clips con subtítulos, TTS opcional y reescalado. El autor es el usuario de Hugging Face `kingcanglong` (GitHub `canglongfei`), y la versión publicada corresponde a v2.0.1.

La relevancia es de tipo práctico: demuestra cómo encadenar un LLM local, un motor de difusión vídeo (ComfyUI, con MiniMax H3 como referencia) y utilidades de postproducción en una única interfaz (GUI en PowerShell 5.1 más scripts de línea de comandos) sin depender de servicios en la nube. El repositorio de Hugging Face ocupa 0,0 GB porque no distribuye pesos: el usuario debe descargar los modelos por su cuenta según los nombres indicados en `config.json`.

El alcance declarado es explícitamente limitado: esta variante "NVIDIA Infra" solo aporta la infraestructura común, sin las optimizaciones específicas para AMD (nodos FA/SLA), y el autor no ha realizado pruebas de rendimiento en GPU NVIDIA. La validación profunda se hizo sobre una AMD RX 7900 XT de 20 GB en el repositorio hermano Novel2Drama-AMD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo: pipeline de orquestación (LLM local + ComfyUI + ensamblado). No disponible la arquitectura de los modelos que invoca |
| Parámetros totales | No disponible (los pesos no se distribuyen en el repositorio) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible; el pipeline segmenta novelas largas con `llm.max_chars_per_call` (por defecto 6000 caracteres) |
| Tipos de cuantización | No disponible (depende de los modelos descargados por el usuario en ComfyUI) |
| Idiomas soportados | No disponibles en la metadata; la documentación está en chino e inglés |
| Licencia | MIT, solo para el código del proyecto; no cubre componentes de terceros ni pesos de modelos |
| Formato de pesos | No aplica: el repositorio no incluye pesos. Los modelos se cargan en ComfyUI y en el servidor LLM local (LM Studio/Ollama) |

## Arquitectura y entrenamiento

No hay entrenamiento ni modelo propio. La arquitectura del sistema es una cadena de tres etapas: (1) `text_to_json.py` y `split_novel.py` usan un LLM local expuesto en los endpoints de LM Studio (puerto 1234) u Ollama (puerto 11434) para trocear la novela y generar un `shots.json` con la descripción de cada plano; (2) `run_batch.py` envía cada plano a ComfyUI (puerto 8188) para renderizar el vídeo correspondiente; (3) `assemble.py` concatena los clips, añade subtítulos, TTS opcional y reescalado.

El autor cita MiniMax H3 como modelo de referencia para la generación de vídeo dentro de ComfyUI, aunque los pesos no se incluyen y deben descargarse aparte. La segmentación de textos largos en bloques de 6000 caracteres evita timeouts, truncamientos de JSON y bloqueos en llamadas únicas demasiado grandes. El sistema define cuatro perfiles de hardware (`rdna3_high`, `rdna3_mid`, `rdna3_low`, `nvidia_infra`) seleccionables por `config.json`, GUI o `run_batch.py --profile`; los nodos FlashAttention (RDNA3) y SLA son exclusivos de AMD y se desactivan con aviso si no están registrados. Incluye un guardián térmico (TempGuard) desactivado por defecto (`guard.enabled=false`, `guard.probe` vacío) que requiere configuración manual del programa de sondeo.

## Capacidades

- Conversión de texto narrativo (novelas) en una lista estructurada de planos en JSON mediante un LLM local.
- Segmentación automática de novelas largas por capítulos o bloques para evitar desbordamientos de contexto y truncamientos.
- Generación de vídeo por plano a través de ComfyUI, con soporte de múltiples imágenes de referencia de personajes para fijar la apariencia de protagonistas.
- Ensamblado automático de clips con subtítulos, TTS opcional (credenciales `YOUR_*` o Edge-TTS gratuito) y reescalado.
- Detección y arranque de servidores LLM locales en los puertos 1234 (LM Studio) y 11434 (Ollama); el nombre del modelo puede dejarse vacío para usar el cargado en el servicio.
- Interfaz gráfica en PowerShell 5.1 con escalado adaptable a distintas resoluciones y visualización del estado térmico y de ComfyUI.
- Ejecución por línea de comandos (`run_batch.py`) y batería de 55 pruebas offline sin GPU.
- No incluye capacidades de visión, audio de entrada ni tool calling propias: esas funciones dependen de los modelos externos que el usuario configure.

## Casos de uso

- Prototipado de cortos a partir de novelas propias: el usuario introduce un capítulo en la GUI, el LLM local genera los planos y ComfyUI renderiza cada uno; útil para creadores que quieren evaluar una adaptación sin subir el texto a servicios en la nube.
- Producción de contenido para redes sociales: la pipeline permite generar episodios cortos con subtítulos y TTS en lote mediante `run_batch.py`, reduciendo el trabajo manual de montaje.
- Investigación sobre orquestación de modelos generativos: el repositorio sirve como referencia de cómo conectar un LLM local con ComfyUI y postproducción usando solo puertos de loopback.
- Evaluación de modelos de vídeo en local: al ser los pesos intercambiables por configuración, permite comparar distintos modelos de text-to-video dentro del mismo flujo de planos.
- Automatización editorial: `split_novel.py` y `text_to_json.py` pueden reutilizarse para convertir manuscritos largos en guiones estructurados revisables antes de generar vídeo.
- Entornos con requisitos de privacidad: todo el procesamiento (LLM, render y ensamblado) ocurre en la máquina local, con servicios escuchando solo en 127.0.0.1, lo que encaja en flujos con material no publicable.
- Docencia y demostraciones: la GUI y los perfiles de hardware permiten mostrar el ciclo completo texto → planos → vídeo → montaje en una sola sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha probado el rendimiento en GPU NVIDIA y que no garantiza tasas de fotogramas ni consumo de VRAM en esta variante; la única validación profunda declarada es sobre una AMD RX 7900 XT de 20 GB en el repositorio Novel2Drama-AMD.

## Requisitos de hardware

- VRAM estimada: no disponible para la variante NVIDIA; depende por completo de los modelos de vídeo y del LLM que el usuario cargue en ComfyUI y en LM Studio/Ollama.
- GPU recomendadas: no disponibles; el autor no ofrece recomendaciones para NVIDIA. La referencia probada es AMD RX 7900 XT 20 GB.
- GPU de consumo: no se confirma compatibilidad ni rendimiento en ninguna GPU NVIDIA concreta (RTX 4090, etc.).
- Perfiles de hardware incluidos: `rdna3_high`, `rdna3_mid`, `rdna3_low` y `nvidia_infra`; el perfil `nvidia_infra` es la opción genérica para tarjetas NVIDIA.
- Despliegue: ComfyUI (puerto 8188), LM Studio (1234) u Ollama (11434); GUI en PowerShell 5.1 y scripts Python. Requiere colocar el directorio en la estructura de ComfyUI portable (por ejemplo `C:\ComfyUI\ai\pipeline`).
- Latencia y throughput: no disponibles; el autor no publica cifras y recomienda ejecutar `python hw_profile.py --detect` para obtener un perfil orientativo antes de la primera ejecución.
- Pruebas: 55 comprobaciones offline que no requieren GPU.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Enfoque | Validación de hardware |
|---|---|---|---|---|
| Novel2Drama-NVIDIA-Infra (este) | Pipeline de orquestación | MIT (solo código) | Novela → planos → vídeo → montaje, infraestructura genérica | Sin pruebas en NVIDIA |
| Novel2Drama-AMD | Pipeline de orquestación | MIT (solo código) | Misma pipeline con optimizaciones AMD (FA/SLA) | RX 7900 XT 20 GB |
| ComfyUI (por separado) | Motor de generación | GPL-3.0 (según el proyecto original) | Grafo de nodos para difusión | Amplia comunidad |
| LM Studio / Ollama | Servidor LLM local | Propietaria / MIT respectivamente | Inferencia local de LLM | Multiplataforma |

No se dispone de comparativas de rendimiento publicadas entre estas opciones dentro de la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe evaluarse como tal; su calidad final depende de los modelos externos que el usuario descargue.
- Los pesos no se distribuyen; el repositorio ocupa 0,0 GB y el usuario debe obtenerlos manualmente según `config.json`.
- Sin pruebas de rendimiento en NVIDIA: no hay garantía de velocidad, VRAM ni estabilidad en tarjetas NVIDIA.
- La licencia MIT cubre solo el código del proyecto; los componentes de terceros y los pesos de modelos tienen sus propias licencias (véase `THIRD_PARTY_LICENSES.md`).
- TempGuard está desactivado por defecto y no mide temperaturas hasta configurar `guard.probe` y `guard.enabled`.
- Los nodos FA/SLA son exclusivos de AMD y se desactivan con aviso en NVIDIA.
- Los servicios deben permanecer en loopback (8188, 1234, 11434); exponerlos a la red supone un riesgo de seguridad.
- El proyecto no instala dependencias automáticamente en tiempo de ejecución.
- La documentación principal está en chino; las traducciones al inglés existen pero pueden quedar desactualizadas respecto a la versión v2.0.1.
- Riesgo de alucinación y sesgos: no evaluados en esta información; dependen del LLM local elegido para el troceado de la novela.

## Enlaces

- Hugging Face: https://huggingface.co/kingcanglong/Novel2Drama-NVIDIA-Infra
- Repositorio GitHub (NVIDIA Infra): https://github.com/canglongfei/Novel2Drama-NVIDIA-Infra
- Repositorio GitHub (versión AMD): https://github.com/canglongfei/Novel2Drama-AMD
- ModelScope: https://modelscope.cn/models/canglongfei/Novel2Drama-AMD
- Sitio de demostración: https://novel2drama-amd-prompts.pages.dev
- Hugging Face (versión AMD): https://huggingface.co/kingcanglong/Novel2Drama-AMD
- CI del proyecto: https://github.com/canglongfei/Novel2Drama-NVIDIA-Infra/actions/workflows/ci.yml
- Documentación citada en el repositorio: `README_zh.md`, `docs/configuration.md`, `docs/faq.md`, `docs/README.en.md`, `docs/compatibility.md`, `docs/verification.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `THIRD_PARTY_LICENSES.md`
