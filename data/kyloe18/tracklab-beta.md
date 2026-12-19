# Kyloe18/tracklab-beta

## Resumen

TrackLab (nombre provisional) es una herramienta de software asistida por IA para seguimiento 2D, resolucion de camara y seguimiento de superficies dentro de Nuke, orientada a flujos de trabajo de VFX en Macs con Apple Silicon. El repositorio de Hugging Face actua unicamente como alojamiento de descarga del instalador `TrackLab-0.6.9-3d-arm64.pkg` (2.9 GB), no como un modelo de pesos abiertos en el sentido habitual. El autor es Gavin Whittaker (usuario Kyloe18).

No se trata de un modelo de lenguaje ni de un modelo fundacional publicable: no hay informacion sobre arquitectura, parametros, contexto ni datasets de entrenamiento. El interes actual radica en que es una beta publica gratuita (tambien para trabajo remunerado) de una herramienta de tracking asistido por IA integrada en Nuke, un nicho con pocas alternativas nativas en macOS ARM.

El repositorio ocupa 14.6 GB, coherente con un instalador empaquetado que incluye dependencias y pesos internos no documentados publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | tracklab-beta-terms (licencia personalizada, enlazada en GitHub) |
| Formato de pesos | instalador `.pkg` (macOS ARM64); pesos internos no disponibles |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del sistema de IA subyacente (transformer, red convolucional, modelo de difusion o combinacion), ni sobre el volumen o composicion de los datos de entrenamiento, ni sobre si se emplearon tecnicas de ajuste como RLHF o DPO. La model card solo describe la funcionalidad de producto: seguimiento 2D asistido por IA, resolucion de camara y seguimiento de superficies dentro de Nuke. Tampoco se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Seguimiento 2D asistido por IA dentro de Nuke.
- Resolucion de camara (camera solving) asistida.
- Seguimiento de superficies (surface tracking), con soporte mencionado para Gaussian splats en el tutorial oficial.
- Integracion como instalador nativo para macOS en Apple Silicon (paquete ARM64).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Seguimiento de planos en produccion VFX: la herramienta permite resolver el movimiento de camara y seguir superficies directamente en Nuke, reduciendo el cambio de contexto entre aplicaciones durante la fase de matchmove.
- Limpieza de planos con Gaussian splats: segun el tutorial oficial, TrackLab cubre el flujo completo de creacion y uso de Gaussian splats para reconstruccion de escenas.
- Flujos de trabajo en estudios pequenos con equipos Apple Silicon: al ser un instalador nativo ARM64 para macOS, encaja en estaciones de trabajo Mac sin necesidad de GPU NVIDIA ni de configuracion de servidores Linux.
- Evaluacion de pipelines de tracking asistido por IA: al ser gratuito durante la beta, permite probar la calidad del tracking automatico frente a metodos manuales antes de comprometerse con una licencia comercial.
- Formacion y prototipado: los videos de demostracion narrada y tutorial permiten a artistas junior aprender tecnicas de camera solving y surface tracking con asistencia de IA.
- Pruebas de integracion en Nuke: el instalador `.pkg` con hash SHA-256 publicado facilita la distribucion controlada dentro de un pipeline de estudio con verificacion de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: macOS en Apple Silicon (instalador ARM64). No se menciona soporte para Windows, Linux ni Intel.
- VRAM estimada: no disponible; al ejecutarse en Apple Silicon, la memoria unificada del sistema se comparte con la GPU.
- GPU recomendadas: no disponibles; el requisito explicito es Apple Silicon (M-series).
- Cabe en GPU consumer: si, en equipos Mac con chip Apple Silicon, sujeto a los requisitos de memoria no documentados.
- Opciones de despliegue: instalador `.pkg` nativo para macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye herramientas comparables ni datos de rendimiento frente a alternativas de tracking asistido por IA en Nuke.

## Limitaciones y advertencias

- Es una beta publica: la propia model card indica que el nombre es provisional y que la herramienta esta en fase beta, por lo que pueden existir fallos y cambios incompatibles.
- Licencia personalizada (`tracklab-beta-terms`): aunque el uso es gratuito durante la beta, incluido trabajo remunerado, las condiciones completas estan en GitHub y deben revisarse antes de uso comercial en produccion.
- Plataforma restringida: solo macOS Apple Silicon; no hay soporte documentado para otros sistemas.
- Sin informacion tecnica del modelo: no se conocen arquitectura, datos de entrenamiento, sesgos ni riesgos de alucinacion del sistema de IA interno.
- Repositorio de descarga, no de pesos: el contenido de 14.6 GB corresponde a un instalador empaquetado; no se ofrece acceso a pesos ni a codigo de inferencia.
- Sin benchmarks ni metricas de calidad publicadas: la evaluacion del rendimiento de tracking depende de pruebas propias.
- Dependencia de Nuke: la herramienta se integra en Nuke, por lo que requiere una licencia de Nuke para su uso efectivo.

## Enlaces

- Hugging Face: https://huggingface.co/Kyloe18/tracklab-beta
- Repositorio GitHub e instrucciones de instalacion: https://github.com/gavdalf/tracklab-beta
- Licencia: https://github.com/gavdalf/tracklab-beta/blob/main/LICENSE.md
- Video showcase: https://youtu.be/_RL8ipZGIsY
- Demo narrada: https://youtu.be/MpX2XzgC_3g
- Tutorial de Gaussian splats: https://youtu.be/QibGtBuPHrA
