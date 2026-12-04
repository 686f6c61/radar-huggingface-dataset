# Kyloe18/tracklab-beta

## Resumen

TrackLab (nombre provisional) es una herramienta de seguimiento 2D asistido por IA, resolución de cámara y seguimiento de superficies que se ejecuta dentro de Nuke sobre Macs con Apple Silicon. Lo desarrolla Gavin Whittaker y se distribuye en fase beta pública a través de este repositorio de Hugging Face, que actúa únicamente como alojamiento de descarga del instalador. No se trata de un modelo de lenguaje ni de pesos neuronales publicados: el artefacto principal es un paquete de instalación `TrackLab-0.6.7-3d-arm64.pkg` de 2,9 GB (el repositorio completo ocupa 8,8 GB).

El problema que resuelve es el de automatizar tareas de postproducción VFX que tradicionalmente requieren ajuste manual intensivo: tracking de puntos 2D, resolución de cámara (camera solving) y seguimiento de superficies, incluyendo flujos con Gaussian splats. Al integrarse como plugin dentro de Nuke, evita exportar material a herramientas externas y mantiene el flujo de trabajo dentro del compositor estándar de la industria.

Su relevancia actual es acotada pero concreta: es una beta gratuita, incluso para trabajo remunerado, dirigida exclusivamente a macOS con Apple Silicon. No hay información pública sobre la arquitectura interna, el tamaño del modelo subyacente ni el contexto de entrenamiento, por lo que esta ficha debe tratarse como una ficha de producto y no como una ficha de modelo abierto al uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta empaquetada; sin detalles de red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (interfaz de herramienta, no modelo generativo) |
| Licencia | tracklab-beta-terms (licencia personalizada, enlazada en el repositorio GitHub) |
| Formato de pesos | no disponible; el artefacto distribuido es un instalador `.pkg` (macOS arm64) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo o modelos que alimentan TrackLab. La model card solo describe la funcionalidad de la herramienta (tracking 2D, camera solving, surface tracking y flujos con Gaussian splats) y el formato de distribución. No hay datos sobre número de parámetros, composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas de inferencia.

El único dato técnico verificable es el del paquete de instalación: `TrackLab-0.6.7-3d-arm64.pkg`, de 2,9 GB, con hash SHA-256 `e7847e4b66b69afdc0d918d854a118683f6bf9abb8943455c7ad6b83827badcf`. El sufijo `arm64` confirma la compilación para Apple Silicon. Cualquier afirmación adicional sobre el modelo subyacente sería especulativa.

## Capacidades

- Seguimiento 2D asistido por IA dentro de Nuke.
- Resolución de cámara (camera solving) a partir de metraje.
- Seguimiento de superficies (surface tracking).
- Flujos de trabajo con Gaussian splats, según el tutorial oficial "Gaussian splats, start to finish".
- Integración como plugin en el ecosistema Nuke (no se detalla la versión de Nuke soportada).
- Ejecución nativa en macOS con Apple Silicon (arm64).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Limpieza de planos en postproducción: usar el tracking 2D y el surface tracking para estabilizar o eliminar elementos sobre superficies en movimiento, manteniendo el trabajo dentro de Nuke sin exportar a herramientas externas.
- Matchmoving para integración de CGI: la resolución de cámara permite reconstruir el movimiento de cámara de un plano para insertar elementos 3D de forma coherente.
- Reconstrucción de escenas con Gaussian splats: capturar y representar entornos a partir de metraje para su uso en composición, siguiendo el flujo documentado en el tutorial oficial.
- Prototipado rápido en estudios pequeños: al ser gratuito en beta, incluso para trabajo remunerado, permite evaluar el flujo en proyectos reales sin coste de licencia.
- Docencia y formación en VFX: el instalador único y los vídeos de demostración facilitan montar un entorno de prácticas en Macs con Apple Silicon.
- Iteración de look-dev y previz: el tracking dentro de Nuke agiliza la prueba de ideas sobre planos existentes antes de comprometer recursos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: macOS sobre Apple Silicon (el paquete es `arm64`); no se indica soporte para Intel ni para Windows o Linux.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el requisito declarado es Apple Silicon, sin modelo concreto de chip.
- Compatibilidad con GPU de consumo: no disponible (depende del chip Apple Silicon instalado, sin datos de rendimiento).
- Opciones de despliegue: instalación mediante el paquete `.pkg` oficial; no se contemplan vLLM, llama.cpp, Ollama ni TGI por no tratarse de un modelo de pesos abiertos.
- Latencia y throughput estimados: no disponible.
- Espacio en disco: el instalador ocupa 2,9 GB; el repositorio completo, 8,8 GB.

## Comparativa con modelos similares

| Herramienta | Tipo | Plataforma | Licencia | Precio en beta |
|---|---|---|---|---|
| TrackLab (beta) | Plugin de tracking y camera solving en Nuke | macOS Apple Silicon | tracklab-beta-terms | Gratuito, también en trabajo remunerado |
| Alternativas comerciales de tracking en Nuke | Plugins de terceros | Multiplataforma | Comercial | No disponible |
| Herramientas de reconstrucción con Gaussian splats | Aplicaciones independientes | Multiplataforma | Variable | No disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de TrackLab que permitan una comparación cuantitativa con alternativas concretas. La comparación anterior es únicamente cualitativa y de disponibilidad.

## Limitaciones y advertencias

- Es una beta pública: la estabilidad, la API y el formato de proyecto pueden cambiar sin aviso.
- Licencia personalizada (`tracklab-beta-terms`): aunque el uso es gratuito durante la beta, es imprescindible revisar los términos enlazados antes de integrarlo en producción, ya que las condiciones pueden cambiar al salir de beta.
- Plataforma restringida: solo macOS con Apple Silicon; no hay soporte declarado para otras arquitecturas.
- Dependencia de Nuke: no es una herramienta autónoma, requiere una instalación de Nuke compatible.
- Sin información sobre sesgos, alucinación o límites de idioma porque no se documenta el modelo subyacente.
- El repositorio de Hugging Face solo aloja el instalador; no contiene pesos ni código fuente auditables.
- Verificar el hash SHA-256 del instalador antes de ejecutarlo, dado que se distribuye como binario.
- No se especifican requisitos mínimos de versión de Nuke ni de macOS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kyloe18/tracklab-beta
- Instrucciones de instalación y repositorio del proyecto: https://github.com/gavdalf/tracklab-beta
- Términos de licencia: https://github.com/gavdalf/tracklab-beta/blob/main/LICENSE.md
- Vídeo de showcase: https://youtu.be/_RL8ipZGIsY
- Demo narrada: https://youtu.be/MpX2XzgC_3g
- Tutorial de Gaussian splats: https://youtu.be/QibGtBuPHrA
