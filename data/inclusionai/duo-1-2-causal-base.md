# inclusionAI/Duo-1.2-causal-base

## Resumen

Duo-1.2-causal-base es un modelo mundial multimodal de flujo completo (full-duplex) desarrollado por inclusionAI para interaccion audio-visual en tiempo real. Se distribuye como un paquete completo que integra los pesos del modelo Realization, el backbone comun FL2VA, el modelo de intencion Intent v2.1.3 con su adaptador, codecs de video y audio, un reconocedor de voz y un alineador forzado. El problema que resuelve es la generacion coordinada y causal de audio y video para agentes conversacionales o entornos interactivos, donde la latencia y la coherencia temporal entre ambas modalidades resultan criticas.

La version 1.2 en variante causal-base esta disenada para inferencia causal, lo que permite generar audio y video de forma incremental sin depender de fotogramas futuros. El repositorio ocupa 223,2 GB e incluye todo el bundle necesario para el despliegue. Los pesos se inicializaron a partir de MiniMax H3 y fueron entrenados posteriormente por el equipo de Duo, bajo la licencia comunitaria minimax-h3-community-license. En el momento de la consulta acumula 60.383 descargas y 13 me gusta en Hugging Face.

Su relevancia actual radica en que aborda un nicho poco cubierto: modelos mundiales reciprocros capaces de mantener interaccion bidireccional en tiempo real, con soporte nativo de audio y video generados de forma sincronizada y bajo un esquema causal compatible con despliegue en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone compartido FL2VA (world model multimodal, variante causal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato PyTorch DCP) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (licencia "other") |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP); safetensors como formato del repo |
| Version | Duo 1.2 |
| Variante | Causal base |
| Muestreador por defecto | Euler, 50 pasos, flow shift 1.0 |
| Tamano del repositorio | 223,2 GB |

## Arquitectura y entrenamiento

El modelo se organiza en torno a un backbone compartido denominado FL2VA, que actua como columna vertebral multimodal para la generacion conjunta de audio y video. El paquete incluye ademas componentes especializados: un modelo de intencion Intent v2.1.3 con su tokenizador, un adaptador Step16, pesos C2 Full Step384 y un protocolo de servicio que el runtime lee para activar el modo C2 en configuracion `clock_off`. Junto a ello se distribuyen codecs de video y audio, un reconocedor de voz y un alineador forzado, lo que indica una arquitectura orientada a pipelines completos de interaccion audiovisual y no solo a la generacion de fotogramas.

La variante causal-base esta pensada para generacion incremental: el modelo produce salidas paso a paso sin acceso a informacion futura, requisito indispensable para aplicaciones de flujo completo con baja latencia. El muestreo por defecto emplea un integrador Euler con 50 pasos y un factor de desplazamiento de flujo (flow shift) de 1.0, propio de modelos de flujo o difusion. Los pesos se inicializaron a partir de MiniMax H3 y fueron objeto de un entrenamiento adicional por parte del equipo de Duo. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de video condicionada y causal, apta para streaming.
- Generacion de audio sincronizada con el video en un mismo pipeline.
- Interaccion de flujo completo (full-duplex): entrada y salida simultaneas de audio y video.
- Modelado de intencion mediante el modulo Intent v2.1.3 empaquetado en el bundle.
- Reconocimiento automatico de voz integrado (speech recognizer).
- Alineacion forzada entre audio y texto (forced aligner).
- Operacion en modo C2 con protocolo `clock_off` controlado desde el runtime.
- Soporte de entrada y salida multimodales (pipeline any-to-any declarado en Hugging Face).
- No se documenta soporte de tool calling ni de razonamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Agentes conversacionales con avatar audiovisual en tiempo real: el modelo genera video y audio sincronizados de forma causal, lo que permite responder al usuario mientras se sigue produciendo la salida, sin esperar a completar toda la secuencia.
- Sistemas de atencion al cliente con presencia visual: integrar el bundle para producir respuestas habladas acompanadas de video del avatar, aprovechando el reconocedor de voz y el codec de audio incluidos.
- Simulacion de entornos interactivos para investigacion en modelos mundiales: el backbone FL2VA y los codecs permiten construir entornos donde un agente observa y modifica el estado audiovisual de forma reciproca.
- Aplicaciones de accesibilidad: generacion de video con locucion sincronizada para transcripcion y lectura asistida, usando el alineador forzado para marcar tiempos de palabra con precision.
- Prototipado de sistemas full-duplex en investigacion de HCI: el modo `clock_off` permite controlar explicitamente el reloj del pipeline, lo que simplifica experimentos sobre latencia y sincronizacion.
- Doblaje y postproduccion asistida: emplear el reconocedor de voz y el codec de audio para generar o modificar locuciones manteniendo coherencia con el video.
- Generacion de contenido audiovisual para demostraciones y presentaciones: el muestreador Euler a 50 pasos con flow shift 1.0 ofrece un ajuste reproducible de calidad frente a velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 223,2 GB, por lo que el almacenamiento local debe contemplar al menos esa cifra mas el espacio de trabajo del runtime.
- Los pesos se distribuyen en formato PyTorch Distributed Checkpoint (DCP); la inferencia requiere cargar el bundle completo con el script de preparacion del runtime de Duo.
- VRAM estimada para inferencia: no disponible. Al tratarse de un pipeline multimodal con codecs de audio y video, el pico de memoria dependera de la resolucion y duracion de la salida.
- GPU recomendadas: no disponible en la documentacion; por el tamano del bundle es razonable esperar clases de datacenter (A100, H100 u similares), aunque este dato no figura en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime propio de Duo (repositorio `inclusionAI/Duo`), con script de preparacion y opciones `--model-root` y `--realization-dcp`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El uso de Euler a 50 pasos y una variante causal apunta a un diseno orientado a streaming, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Duo-1.2-causal-base pertenece a la categoria de modelos mundiales audiovisuales con generacion sincronizada de audio y video, un nicho con escasa oferta publica documentada. Al no haberse publicado especificaciones de parametros ni resultados de benchmarks, no es posible establecer una comparativa cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license` es una licencia "other" con condiciones especificas; es obligatorio revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribucion.
- Los pesos se inicializaron a partir de MiniMax H3, por lo que pueden heredar sesgos y limitaciones de ese modelo base.
- No se publican idiomas soportados; la cobertura linguistica real del reconocedor de voz y del alineador forzado no esta documentada.
- El bundle es muy pesado (223,2 GB) y no incluye cuantizaciones listas para usar, lo que complica el despliegue en entornos con VRAM limitada.
- No se documentan parametros totales ni longitud de contexto, lo que impide estimar con precision los requisitos de memoria y los limites de secuencia.
- El formato DCP y la dependencia de un runtime especifico (`duo-world-model`) reducen la portabilidad frente a formatos GGUF o safetensors estandar.
- Riesgo de alucinacion audiovisual: al igual que en modelos generativos de video y audio, las salidas pueden contener incoherencias perceptuales o contenido no fiel a la entrada; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- El modo de activacion C2 mediante protocolo `clock_off` implica una configuracion de reloj concreta; un uso incorrecto puede degradar la sincronizacion audio-video.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Duo-1.2-causal-base
- Homepage del proyecto: https://duo-v1.github.io/
- Coleccion de modelos Duo v1: https://huggingface.co/collections/inclusionAI/duo-v1
- Repositorio de codigo: https://github.com/inclusionAI/Duo
- Informe tecnico (PDF): https://github.com/inclusionAI/Duo/blob/main/assets/Duo_Technical_Report.pdf
