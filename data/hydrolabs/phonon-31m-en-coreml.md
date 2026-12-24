# HydroLabs/phonon-31m-en-coreml

## Resumen

Phonon 31M English en formato Core ML es una réplica no oficial del modelo de síntesis de voz (text-to-speech) Phonon 31M English desarrollado por Gradium, empaquetado como archivos Core ML descomprimidos para su descarga individual desde aplicaciones. El repositorio, mantenido por HydroLabs, no introduce cambios en los pesos ni en el comportamiento del modelo: solo reorganiza el contenido del archivo `phonon-31m-en-coreml.zip` distribuido en la release 0.10.1 de la herramienta `xn-ptts` de Gradium, junto con el README y la licencia.

El modelo base cuenta con 31 millones de parámetros, está orientado exclusivamente al inglés y se ejecuta en dispositivo (on-device) mediante Core ML, lo que permite integrar la síntesis de voz en aplicaciones Apple sin depender de servicios en la nube. Su relevancia radica en que facilita el despliegue móvil y de escritorio: al separar los archivos Core ML en piezas individuales, una aplicación puede descargarlas de forma progresiva en lugar de obtener un único paquete grande.

La ficha se centra en la información disponible en la model card del repositorio. Los detalles sobre arquitectura interna, datos de entrenamiento, benchmarks y requisitos de hardware no se publican en la información proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz; artefactos para Core ML) |
| Parametros totales | 31 millones (según el nombre del modelo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (únicamente se indica que el modelo base está marcado como cuantizado en los tags de Hugging Face) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquete `phonon-31m-en-coreml.zip` descomprimido en archivos individuales) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo Phonon 31M English: no se especifica si emplea un transformer, un modelo acústico con vocoder, un modelo de flujo ni ningún otro diseño concreto. Lo único confirmado es que los artefactos distribuidos están en formato Core ML, pensados para ejecutarse en dispositivos Apple, y que el modelo base canónico es `gradium/phonon-31m-en` en el commit `92741c5b07d085ff840e26fea8ce43110b87852f`.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El repositorio no contiene ningún entrenamiento adicional: es una copia sin cambios de los archivos publicados por Gradium, con el único añadido del README y el archivo LICENSE. Las voces asociadas provienen del repositorio `gradium/phonon-voices` en el commit `48cc4f312168a83651a71485b58640f09ad4bc36`, y la licencia Apache 2.0 cubre tanto el modelo como las voces según la model card.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto, con las voces publicadas por Gradium en `gradium/phonon-voices`.
- Ejecución en dispositivo mediante Core ML, sin necesidad de conexión a servicios remotos de inferencia.
- Descarga progresiva de artefactos: al estar descomprimido en archivos individuales, una aplicación puede obtenerlos uno a uno.
- Integración con Gradium `xn-ptts` (versión 0.10.1 como referencia) como entorno de ejecución.
- Soporte de tool calling / function calling: no disponible (no es una capacidad de un modelo TTS).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no; el modelo está limitado al inglés.
- Otras capacidades especiales (modo de pensamiento, visión, audio de entrada): no disponibles o no aplicables.

## Casos de uso

- Lectura de contenido en aplicaciones iOS y macOS: el formato Core ML permite ejecutar la síntesis de voz localmente en el dispositivo, evitando el envío de texto a servidores externos y reduciendo la latencia de respuesta.
- Notificaciones y alertas por voz en apps móviles: con 31 millones de parámetros y ejecución on-device, el modelo puede generar mensajes cortos en tiempo real sin consumir red ni cuota de API.
- Descarga progresiva de voces en apps con restricciones de tamaño: al estar los archivos Core ML separados, la app puede descargar únicamente las voces o componentes que el usuario necesite en cada momento.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido de pantalla en inglés dentro de aplicaciones y sistemas Apple, funcionando sin conexión.
- Prototipado e investigación en TTS en Apple Silicon: el repositorio facilita evaluar el modelo Phonon 31M English desde Xcode o Core ML Tools sin tener que extraer manualmente el ZIP oficial de Gradium.
- Integración en herramientas de línea de comandos o pipelines locales: mediante `xn-ptts` de Gradium, el modelo puede utilizarse para generar audios en inglés a partir de guiones de forma reproducible, verificando la integridad con el SHA-256 indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 31 millones de parámetros, el tamaño de pesos en formato bruto sería del orden de decenas de megabytes en precisión de 16 bits, pero la cuantización efectiva y los requisitos reales de Core ML no se detallan en la información proporcionada.
- GPU recomendadas: no disponibles en la información. El formato Core ML está orientado a hardware Apple (Apple Silicon y Neural Engine en iPhone, iPad y Mac), pero no se indican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; la ejecución esperada es en dispositivos Apple mediante Core ML, no en GPUs NVIDIA/AMD con CUDA.
- Opciones de despliegue: Core ML en plataformas Apple y la herramienta `xn-ptts` de Gradium (release 0.10.1 como referencia). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, por lo que la comparativa no está disponible.

## Limitaciones y advertencias

- Réplica no oficial: el repositorio lo mantiene HydroLabs, no Gradium, y la model card indica explícitamente que Gradium no ha respaldado esta copia. Para producción conviene considerar los artefactos oficiales.
- Solo inglés: el modelo no admite otros idiomas, lo que limita su uso en aplicaciones multilingües.
- Sin datos de entrenamiento, arquitectura ni evaluación publicados en esta copia: no se puede verificar la calidad, los sesgos ni el rendimiento del modelo a partir de la información disponible.
- Riesgo de alucinación y sesgos: no disponible; al ser un modelo TTS, los riesgos relevantes serían artefactos de pronunciación o calidad irregular de las voces, pero no hay documentación al respecto.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se conserven los avisos de copyright y licencia; se aplica tanto al modelo como a las voces según la model card.
- Dependencia de `xn-ptts`: el autor indica que para ejecutar el modelo se debe usar la herramienta `xn-ptts` de Gradium, lo que introduce una dependencia externa.
- Integridad: la model card proporciona el SHA-256 del ZIP original (`4019f3cda8e9922872243e5fdbcf33b359ff47f09b66050d7715f993450a4d14`), útil para verificar que los artefactos coinciden con la publicación oficial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación comunitaria de esta copia.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/HydroLabs/phonon-31m-en-coreml
- Modelo base oficial: https://huggingface.co/gradium/phonon-31m-en
- Voces oficiales: https://huggingface.co/gradium/phonon-voices
- Página de Phonon de Gradium: https://gradium.ai/phonon
- Herramienta xn-ptts (release 0.10.1): https://github.com/gradium-ai/xn-ptts/releases/tag/v0.10.1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
