# entropicarcade/Aura-Link

## Resumen

Aura-Link es un proyecto publicado por el usuario entropicarcade en Hugging Face que no es un modelo de lenguaje en el sentido habitual, sino un paquete de datos y artefactos para una aplicación de diálogo interactivo en Android y navegador. El repositorio (0,2 GB) contiene un APK firmado para Android 9 o superior en arquitectura arm64, junto con el banco de datos de conversación que alimenta la aplicación.

La model card describe un sistema de decisiones por turnos: el usuario elige una de tres respuestas propuestas, con la opción de intercambiar una tarjeta por otra mediante un botón de recarga, y cada nueva conversación conserva las preferencias aprendidas. El conjunto de datos asociado, denominado "Link 100K", comprende 12.500 decisiones, 50.000 pares de respuestas conectadas y 50.000 llamadas de vuelo independientes, con procesamiento local en el dispositivo.

No se dispone de información sobre arquitectura de red neuronal, número de parámetros, longitud de contexto ni licencia. El proyecto se apoya en componentes de ejecución de terceros (ONNX Runtime, eSpeak NG y phonemizer.js) y enlaza a un repositorio de máquina de estados en GitHub y a un dataset de conversaciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el proyecto se describe como máquina de estados con datos de diálogo; no se especifica arquitectura de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene un APK de Android y datos de diálogo; no se listan pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información proporcionada no describe una arquitectura de red neuronal, un proceso de entrenamiento ni datos de preentrenamiento en el sentido convencional. La model card indica que el sistema se organiza como una máquina de estados ("State machine source" enlazada a GitHub) que gestiona un flujo de conversación por turnos con selección de respuestas entre tres tarjetas.

El corpus asociado, "Link 100K", se compone de 12.500 decisiones, 50.000 pares de respuestas conectadas y 50.000 llamadas de vuelo independientes. La conversación independiente utiliza el banco GBUP, mientras que las llamadas de vuelo adicionales requieren estado de juego y se suministran por separado. No se detalla el método de generación o anotación de estos datos, ni si existe entrenamiento con refuerzo, DPO o ajuste supervisado.

Los componentes de ejecución citados son ONNX Runtime (inferencia en dispositivo), eSpeak NG (síntesis de voz) y phonemizer.js (fonemización en el navegador). El procesamiento se realiza localmente en el dispositivo.

## Capacidades

- Gestión de conversaciones por turnos mediante selección de una de tres respuestas candidatas.
- Intercambio de una tarjeta de respuesta por otra alternativa mediante un control de recarga.
- Inicio de hilos de conversación nuevos conservando las preferencias aprendidas del usuario.
- Voz opcional en la versión de navegador y voz integrada en la versión de Android.
- Procesamiento local en el dispositivo, sin dependencia de servidores remotos según la model card.
- Llamadas de vuelo como capacidad adicional que requiere estado de juego y se suministra por separado.
- No se documentan capacidades de generación libre de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Diálogo interactivo en juegos: el sistema gestiona conversaciones con personajes no jugadores mediante selección de respuestas entre tres opciones, lo que encaja con el banco GBUP y las llamadas de vuelo descritas.
- Aplicación móvil offline de conversación: el APK para Android 9 o superior en arm64 permite desplegar la experiencia sin conexión, con procesamiento local en el dispositivo.
- Demostración web embebida: la aplicación de navegador en Hugging Face Spaces sirve para probar el flujo de decisiones y la voz opcional sin instalación.
- Estudio de preferencias del usuario: el mecanismo de conservación de preferencias entre hilos permite registrar y reutilizar elecciones en sesiones sucesivas.
- Investigación sobre datos de diálogo: el dataset de conversaciones enlazado (entropicarcade/Aura-Link-Conversations) puede emplearse para analizar pares de respuestas y decisiones anotadas.
- Integración de voz en dispositivo: el uso de eSpeak NG y phonemizer.js permite añadir síntesis de voz local en aplicaciones Android o web sin servicios externos.
- Base para prototipos de máquina de estados conversacional: el código fuente en GitHub puede reutilizarse como esqueleto para flujos de diálogo con ramificación controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se especifica modelo de red neuronal ni pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Requisitos de plataforma documentados: Android 9 o superior, arquitectura arm64, para el APK; navegador web para la aplicación en Spaces.
- Opciones de despliegue: APK firmado (versión 1.2, release signed; las compilaciones debug anteriores usan una clave de firma distinta), aplicación web en Hugging Face Spaces y ejecución local mediante ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite identificar modelos comparables de la misma categoría, ya que el proyecto se describe como una aplicación de diálogo con máquina de estados y datos asociados, sin especificaciones de modelo de lenguaje.

## Limitaciones y advertencias

- No se especifica licencia, por lo que el uso comercial queda sin aclarar y requiere consulta previa al autor.
- No hay información sobre arquitectura, parámetros ni contexto, lo que impide evaluar el rendimiento del sistema como modelo de lenguaje.
- El sistema no parece ofrecer generación libre de texto: las respuestas se limitan a opciones predefinidas en el banco de datos.
- Las llamadas de vuelo requieren estado de juego y se suministran por separado, de modo que no funcionan en la conversación independiente.
- Las voces de radio del juego son independientes de Aura, según la model card, lo que puede afectar a la coherencia de la experiencia de voz.
- El APK está restringido a Android 9 o superior y arm64; no se documenta soporte para otras arquitecturas.
- Las compilaciones debug anteriores emplean una clave de firma distinta, lo que puede impedir actualizaciones directas sobre instalaciones previas.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas por ausencia de información sobre el modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/entropicarcade/Aura-Link
- Aplicación de navegador (Space): https://huggingface.co/spaces/entropicarcade/Aura-Link
- Descarga del APK: https://huggingface.co/entropicarcade/Aura-Link/resolve/main/Aura-Link.apk?download=true
- Código fuente de la máquina de estados: https://github.com/entropicarcade/Aura-Link
- Dataset de conversaciones: https://huggingface.co/datasets/entropicarcade/Aura-Link-Conversations
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- phonemizer.js: https://github.com/xenova/phonemizer.js
