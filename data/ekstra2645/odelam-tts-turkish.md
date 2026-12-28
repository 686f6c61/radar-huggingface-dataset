# ekstra2645/odelam-tts-turkish

## Resumen

Odelam TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por Zyot Lab y distribuido en este repositorio por el usuario ekstra2645 bajo el identificador `ekstra2645/odelam-tts-turkish`. El modelo genera audio hablado en 31 idiomas con 23 voces distintas y se distribuye exclusivamente en formato ONNX, lo que permite ejecutarlo en el dispositivo sin necesidad de PyTorch, sin conexión a internet ni claves de API una vez descargado.

Su rasgo más diferencial es la velocidad: la síntesis completa se obtiene en 2 o 4 pasos, lo que según la documentación del autor equivale a unas 4 veces más rápido que el tiempo real en una CPU de escritorio (Intel i5-12600K). El repositorio ocupa 0,4 GB, un tamaño moderado que facilita el despliegue en entornos con recursos limitados.

El modelo se publica bajo licencia Odelam OpenRAIL-M, gratuita para uso personal, investigación y comercial hasta 100.000 usuarios, con requerimiento de licencia enterprise por encima de ese umbral. En el momento de redactar esta ficha el repositorio registra 0 descargas y 0 likes, lo que indica una adopción aún incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz distribuido en ONNX; el autor no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | 31: árabe, búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, hindi, húngaro, indonesio, italiano, japonés, coreano, letón, lituano, polaco, portugués, rumano, ruso, eslovaco, esloveno, español, sueco, turco, ucraniano y vietnamita |
| Licencia | Odelam OpenRAIL-M (gratuita para uso personal, investigación y comercial hasta 100.000 usuarios; licencia enterprise por encima) |
| Formato de pesos | ONNX (sin dependencia de PyTorch) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Sí indica que Odelam se presenta como una versión modificada y destilada de otro modelo (la frase queda truncada en la información disponible, por lo que no se puede identificar el modelo base). El modelo funciona como un generador de audio en 2 o 4 pasos, un esquema típico de modelos de difusión o flow-matching destilados, aunque el autor no lo confirma explícitamente.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La documentación sí aporta información sobre el control de calidad: la tasa de error de palabra (WER) se midió con el reconocedor Whisper-small sobre 40 frases cortas en inglés y 12 frases más difíciles en el resto de idiomas evaluados. Se ofrecen 23 voces (11 femeninas y 12 masculinas), con estilos etiquetados como cute, bubbly, sweet y natural en algunas de ellas, utilizables en todos los idiomas soportados.

## Capacidades

- Síntesis de voz multiidioma en 31 idiomas, incluyendo turco, español, inglés, alemán, francés, hindi, japonés y coreano.
- 23 voces seleccionables: 12 voces Odelam (6 femeninas `odelam_F1` a `odelam_F6` y 7 masculinas `odelam_M1` a `odelam_M7`) y 11 voces clásicas (`F1`-`F5`, `M1`-`M5`).
- Estilos de voz predefinidos: cute (`odelam_F3`), bubbly (`odelam_F4`), sweet (`odelam_F5`) y natural (`odelam_F6`).
- Control de calidad frente a velocidad mediante el parámetro `steps`: 2 pasos para máxima velocidad, 4 pasos para máxima calidad.
- Ejecución totalmente offline en el dispositivo tras la descarga, sin claves de API ni conexión a internet.
- Inferencia con ONNX Runtime, sin necesidad de PyTorch.
- Interfaz de línea de comandos (`odelam.py`) y API de Python (`Odelam().speak(...)`).
- No se mencionan capacidades de clonación de voz, control de emoción libre, tool calling ni razonamiento; este es un modelo puramente de texto a voz.

## Casos de uso

- **Lectura de contenido en aplicaciones móviles offline**: el modelo se ejecuta íntegramente en el dispositivo con ONNX Runtime, por lo que puede integrarse en apps que necesitan locución sin conexión, como lectores de noticias o asistentes de accesibilidad.
- **Atención al cliente con voces multilingües**: al soportar 31 idiomas con las mismas 23 voces, un mismo sistema de soporte puede atender consultas en español, turco o alemán sin desplegar modelos distintos por idioma.
- **Generación rápida de audiolibros y pódcast**: la síntesis en 2 o 4 pasos a unas 4 veces el tiempo real en CPU permite procesar lotes de texto largos en servidores sin GPU.
- **Sistemas de navegación y avisos en vehículo o IoT**: el bajo requisito de recursos y la ausencia de dependencia de red encajan con dispositivos embebidos que deben anunciar rutas o alertas en tiempo real.
- **Prototipado de asistentes de voz en investigación**: la licencia gratuita para investigación y la API sencilla de Python permiten evaluar el modelo en experimentos de interacción hablada sin coste de API.
- **Locución de vídeos y demos de producto**: la disponibilidad de estilos de voz diferenciados (cute, bubbly, sweet, natural) permite generar pistas de voz para maquetas y materiales internos.
- **Accesibilidad web**: conversión de texto a voz en el navegador o en el servidor para usuarios con discapacidad visual, con la ventaja de que el texto no sale del dispositivo del usuario.

## Benchmarks y rendimiento

La model card publica la tasa de error de palabra (WER) medida con Whisper-small, donde menor es mejor:

| Idioma | 2 pasos | 4 pasos |
|---|---|---|
| Inglés | 0,009 | 0,009 |
| Japonés, coreano, español | 0,135 | 0,102 |
| Francés | 0,558* | 0,146 |
| Ucraniano | 0,145 | 0,163 |
| Alemán | 0,209 | 0,196 |
| Vietnamita | 0,353 | 0,226 |
| Esloveno | 0,323 | 0,235 |
| Eslovaco | 0,372 | 0,268 |
| Letón | 0,568 | 0,524 |

Las cifras de inglés corresponden a 40 frases cortas; el resto, a 12 frases más difíciles por idioma (japonés y coreano medidas por carácter). El autor advierte de que parte del error proviene del propio reconocedor y que una frase en francés fue mal transcrita por Whisper. El resto de idiomas no están puntuados. No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de TTS, ni comparativas con otros sistemas de síntesis de voz.

## Requisitos de hardware

- **VRAM/RAM**: no se especifica. El repositorio ocupa 0,4 GB en disco, por lo que la inferencia en CPU requiere un espacio en memoria del mismo orden.
- **GPU**: no se listan GPU recomendadas; el modelo está pensado para ejecutarse en CPU (el dato de rendimiento se midió en un Intel i5-12600K).
- **Consumer GPU**: no se indica compatibilidad específica con tarjetas gráficas de consumo; al distribuirse en ONNX, puede ejecutarse con ONNX Runtime en CPU o con proveedores de ejecución acelerados si están disponibles, aunque no se documenta.
- **Despliegue**: ONNX Runtime (Python), con los paquetes `huggingface_hub`, `onnxruntime`, `numpy` y `soundfile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- **Latencia y throughput**: aproximadamente 4 veces más rápido que el tiempo real en un Intel i5-12600K con 2 o 4 pasos de síntesis.

## Comparativa con modelos similares

La información disponible no incluye comparativas con otros modelos de síntesis de voz, por lo que no se pueden ofrecer datos contrastados de alternativas como Piper, Coqui XTTS o Kokoro.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Odelam TTS (este repo) | No disponible | No aplica | WER 0,009 en inglés (2 y 4 pasos), 0,102 en español con 4 pasos | Odelam OpenRAIL-M (comercial hasta 100.000 usuarios) | ONNX, offline, 31 idiomas, 23 voces |
| Alternativas comparables | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Calidad desigual entre idiomas**: el inglés alcanza un WER de 0,009, pero idiomas como letón (0,524), eslovaco (0,268) o vietnamita (0,226) presentan tasas de error sustancialmente mayores con 4 pasos. El turco, pese a dar nombre al repositorio, no figura entre los idiomas evaluados.
- **Evaluación limitada**: las métricas se basan en 12 frases por idioma (40 en inglés) y en un único reconocedor (Whisper-small), por lo que no constituyen una evaluación exhaustiva.
- **Licencia con umbral comercial**: el uso comercial es gratuito solo hasta 100.000 usuarios; por encima se requiere licencia enterprise de Zyot Lab. El autor exige además informar a los usuarios de que la voz es generada por IA.
- **Adopción nula**: el repositorio registra 0 descargas y 0 likes y se creó el 28 de diciembre de 2026, por lo que no hay evidencia comunitaria de uso en producción.
- **Documentación incompleta**: no se detallan arquitectura, parámetros, datos de entrenamiento ni procedencia exacta del modelo base (la frase que lo describe queda truncada en la model card).
- **Riesgo de uso indebido de voz sintética**: como todo modelo de TTS, puede emplearse para suplantación o desinformación; la licencia OpenRAIL-M impone restricciones de uso, pero no hay salvaguardas técnicas documentadas.
- **Sin datos de sesgo**: no se publica información sobre sesgos de género, edad o acento en las 23 voces.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ekstra2645/odelam-tts-turkish
- Repositorio base de Odelam TTS: https://huggingface.co/hiteshluke/odelam-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hiteshluke/odelam-tts-demo
- Licencia Odelam: https://huggingface.co/hiteshluke/odelam-tts/blob/main/ODELAM_LICENSE.md
- Licencia enterprise (Zyot Lab): https://codekins.tech
- Muestras de audio: https://huggingface.co/hiteshluke/odelam-tts/tree/main/samples
