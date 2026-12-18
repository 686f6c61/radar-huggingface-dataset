# cloudkites/medpodgp

## Resumen
MedPod GP es una aplicación de escritorio de asistencia clínica para médicos de familia desarrollada por CloudKites AI Lab (CloudKites Pty Ltd, Sídney, Australia). El paquete, publicado en Hugging Face bajo el identificador `cloudkites/medpodgp`, integra en un único ejecutable nativo para macOS, Windows y Linux un conjunto de modelos de IA que se ejecutan íntegramente en el ordenador del usuario: transcripción de consultas, preguntas clínicas, lectura de imágenes médicas, búsqueda en guías clínicas y redacción de notas estructuradas. La propuesta diferencial es la privacidad: no requiere cuenta en la nube, no envía telemetría y no realiza llamadas de red durante la inferencia, de modo que la información del paciente no abandona el equipo.

La versión más reciente documentada es MedPod GP 3.2.1, con soporte de aceleración por GPU NVIDIA en Windows y reconocimiento de voz ejecutado por completo en la tarjeta gráfica (75 s de audio transcritos en unos 2 s tras detener la grabación en un portátil con RTX). El repositorio ocupa 33,8 GB e incluye los instaladores de las tres plataformas, vídeos de demostración, guía de usuario y los pesos de los modelos, que la aplicación descarga y verifica con SHA-256 en el primer arranque.

El modelo no se distribuye como un checkpoint aislado con arquitectura propia, sino como un producto empaquetado: la model card no publica parámetros, contexto ni composición de los modelos subyacentes, por lo que buena parte de las especificaciones técnicas figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (producto empaquetado con varios modelos; la model card menciona MedGemma y Qwen3.5 como componentes) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | medpodgp-eula (licencia propia; etiquetada como "other" en Hugging Face) |
| Formato de pesos | No disponible (se distribuye como instaladores: .dmg, .zip, .tar.gz; los modelos se descargan desde la aplicación) |

## Arquitectura y entrenamiento
La model card no describe una arquitectura de red neuronal concreta ni datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí indica es que MedPod GP es una aplicación de escritorio que orquesta varios modelos: menciona explícitamente MedGemma (ejecutado en la GPU de Apple en la demostración para macOS) y Qwen3.5, descrito como responsable de "leer peticiones" entre 8 y 10 veces más rápido en la versión 3.2. También incluye un módulo de reconocimiento de voz (speech-to-text) y un sistema de búsqueda denominado MedSearch.

Los "knowledge packs" de MedSearch son resúmenes propios de CloudKites de guías australianas (eTG, AMH y otras), lo que sugiere un enfoque de recuperación aumentada sobre corpus clínicos curados en lugar de un entrenamiento específico documentado. En la versión 3.2 se indica que MedSearch entiende lenguaje coloquial y abreviaturas ("water infection", "AF", "piles").

Las innovaciones destacadas en la model card son de ingeniería de producto más que de arquitectura: inferencia completamente local sin llamadas de red, aceleración mediante el controlador de pantalla de NVIDIA en Windows (sin instalar CUDA ni dependencias adicionales), reconocimiento de voz en GPU, reducción del consumo de memoria en Windows (una grabación pasa de 9,6 GB a 3,5 GB; una radiografía de 7,5 GB a 4,9 GB) y preguntas de seguimiento instantáneas.

## Capacidades
- Transcripción de consultas médicas mediante reconocimiento de voz local, con 75 s de audio procesados en aproximadamente 2 s en un portátil con GPU RTX.
- Preguntas clínicas en lenguaje natural (módulo MedText) con soporte de preguntas de seguimiento instantáneas.
- Lectura e informe de imágenes médicas, con ejemplo documentado de radiografía de tórax.
- Búsqueda en guías clínicas mediante MedSearch, con respuestas citadas a partir de los knowledge packs incluidos (eTG, AMH y guías australianas).
- Redacción de notas clínicas estructuradas, con flujo de borrador, nota final, guardado, exportación y bloqueo.
- Comprensión de lenguaje coloquial y abreviaturas clínicas en las búsquedas.
- Ejecución completamente offline: sin cuenta en la nube, sin telemetría y sin llamadas de red para la inferencia.
- Soporte de cuentas locales por propietario de consulta.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso
- Documentación de consultas en medicina de familia: el médico graba la consulta, la aplicación transcribe el audio en local y genera un borrador de nota estructurada que después se revisa, se guarda, se exporta y se bloquea. El flujo completo está demostrado en los vídeos de la model card.
- Apoyo a la decisión clínica en el punto de atención: MedText responde preguntas clínicas y admite preguntas de seguimiento inmediatas, lo que permite resolver dudas durante la consulta sin salir del equipo.
- Interpretación inicial de radiografías de tórax: el módulo de imagen genera un informe de ejemplo sobre una radiografía, útil como ayuda de documentación antes de la revisión por un radiólogo o clínico cualificado.
- Consulta rápida de guías clínicas: MedSearch responde con citas a partir de los knowledge packs de eTG, AMH y guías australianas, aceptando términos coloquiales y abreviaturas que los médicos usan en la práctica diaria.
- Despliegue en entornos con requisitos estrictos de privacidad: al no haber llamadas de red ni telemetría, el producto encaja en consultas con políticas de residencia de datos o en centros con conectividad limitada.
- Uso en portátiles sin infraestructura de servidor: los instaladores nativos para macOS (Apple silicon), Windows 10/11 y Linux no requieren dependencias de runtime, y la versión 3.2 aprovecha la GPU NVIDIA en Windows usando solo el controlador de pantalla.
- Formación y simulación clínica: la propia aplicación incluye un autotest en vivo con una consulta ficticia de la guía de usuario, reproducible en Mac, Windows y Linux.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de producto: transcripción de 75 s de voz en unos 2 s tras detener la grabación en un portátil con RTX, respuestas y radiografías aproximadamente 10 veces más rápidas en Windows con GPU NVIDIA frente a la versión 3.1, procesador de Windows casi el doble de rápido y lectura de peticiones por Qwen3.5 entre 8 y 10 veces más rápida.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. La model card no publica requisitos de VRAM por componente.
- Memoria documentada en Windows 3.2.1: una grabación consume 3,5 GB (frente a 9,6 GB en versiones anteriores) y una radiografía 4,9 GB (frente a 7,5 GB).
- GPU recomendadas: no se especifican modelos concretos. Se menciona aceleración en GPU de Apple (demostración en MacBook Pro M5 Pro con MedGemma) y en tarjetas NVIDIA en Windows mediante el controlador de pantalla, sin instalar CUDA.
- Cabe en GPU de consumo: sí, al menos en Apple silicon (M1 o posterior, macOS 13+) y en portátiles con GPU NVIDIA RTX según las pruebas citadas; no se detalla el listado de modelos compatibles.
- Plataformas soportadas: macOS 13+ en Apple silicon (M1 o posterior), Windows 10/11 de 64 bits y Linux x86-64 con glibc 2.31 o superior.
- Opciones de despliegue: instaladores nativos sin dependencias de runtime (.dmg, .zip, .tar.gz). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75 s de audio transcritos en unos 2 s en un portátil RTX; el resto de cifras de latencia no están disponibles.

## Comparativa con modelos similares

| Aspecto | MedPod GP 3.2.1 | Alternativas de asistencia clínica local | Alternativas de transcripción médica |
|---|---|---|---|
| Tipo de producto | Aplicación de escritorio todo en uno | No disponible | No disponible |
| Modelos incluidos | MedGemma, Qwen3.5, speech-to-text, MedSearch | No disponible | No disponible |
| Ejecución local sin red | Sí, documentada | No disponible | No disponible |
| Plataformas | macOS, Windows, Linux | No disponible | No disponible |
| Licencia | medpodgp-eula (gratuita, sin venta ni empaquetado de pago) | No disponible | No disponible |
| Benchmarks publicados | No disponibles | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos concretos de la misma categoría.

## Limitaciones y advertencias
- No es un dispositivo médico: la model card indica explícitamente que MedPod GP no diagnostica, no trata y no sustituye el juicio profesional; toda salida de la IA debe ser revisada y verificada por un clínico cualificado.
- Riesgo de alucinación: al tratarse de un asistente de documentación y apoyo a la decisión sin benchmarks publicados, no hay evidencia cuantitativa de precisión clínica en la información disponible.
- Idiomas: solo inglés. No se documenta soporte de castellano ni de otros idiomas.
- Sesgos: no se documentan sesgos conocidos, pero los knowledge packs proceden de guías australianas (eTG, AMH), lo que sesga las respuestas hacia el contexto regulatorio y de práctica clínica de Australia.
- Licencia: la medpodgp-eula permite descargar, usar y redistribuir el paquete oficial completo y sin modificar de forma gratuita, pero prohíbe la venta y el empaquetado de pago. No se documentan más condiciones en la información disponible.
- Restricciones de plataforma: macOS requiere Apple silicon (M1 o posterior) y macOS 13+; Linux requiere x86-64 con glibc 2.31+ y zenity o kdialog para los diálogos de abrir y guardar.
- Fricción en el primer arranque: macOS pide confirmación al abrir la aplicación descargada de internet; Windows SmartScreen puede advertir sobre una versión reciente aunque el ejecutable esté firmado por CLOUDKITES PTY LTD.
- Tamaño del repositorio: 33,8 GB, con descarga de modelos y verificación SHA-256 en el primer inicio, lo que exige espacio en disco y conectividad inicial.
- Sin datos de arquitectura ni de entrenamiento: no es posible auditar los modelos subyacentes ni sus datos de entrenamiento a partir de la model card.
- No se documenta soporte de tool calling ni de flujos agénticos, lo que limita su integración en pipelines automatizados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cloudkites/medpodgp
- Guía de usuario (PDF): https://huggingface.co/cloudkites/medpodgp/resolve/main/USER_GUIDE.pdf
- Instalador macOS (arm64): https://huggingface.co/cloudkites/medpodgp/resolve/main/medpodgp-3.2.1-macos-arm64.dmg
- Instalador Windows (x64): https://huggingface.co/cloudkites/medpodgp/resolve/main/medpodgp-3.2.1-windows-x64.zip
- Instalador Linux (x64): https://huggingface.co/cloudkites/medpodgp/resolve/main/medpodgp-3.2.1-linux-x64.tar.gz
- Sumas de verificación: https://huggingface.co/cloudkites/medpodgp/resolve/main/SHA256SUMS
- Demostración en macOS: https://huggingface.co/cloudkites/medpodgp/resolve/main/demo/medpodgp-3.1-macos.mp4
- Demostración en Windows: https://huggingface.co/cloudkites/medpodgp/resolve/main/demo/medpodgp-3.1-windows.mp4
- Demostración en Linux: https://huggingface.co/cloudkites/medpodgp/resolve/main/demo/medpodgp-3.1-linux.mp4
- Licencia (LICENSE.md): https://huggingface.co/cloudkites/medpodgp/blob/main/LICENSE.md
