# monydochev/bgmtts

## Resumen

bgmtts es un modelo de síntesis de voz (text-to-speech) para búlgaro desarrollado por el usuario monydochev en el marco del proyecto Glas BG, una iniciativa de BRAIN++ y colaboradores para crear modelos abiertos y gratuitos de procesamiento del lenguaje búlgaro. El modelo genera voz con dos timbres diferenciados (femenino y masculino) y está diseñado para ejecutarse íntegramente en CPU mediante onnxruntime, sin necesidad de GPU ni de conexión a servidor.

Su relevancia radica en la combinación de tamaño reducido (el repositorio completo ocupa aproximadamente 0,1 GB), despliegue en navegador u otros entornos con recursos limitados y un pipeline de normalización de texto que expande números, fechas, unidades y abreviaturas, además de un módulo de asignación de acento léxico mediante una pequeña red neuronal sin diccionario. El modelo soporta cambio de voz dentro de un mismo texto mediante etiquetas en corchetes, lo que facilita la generación de diálogos multi-voz en una sola pasada.

La información disponible no detalla la arquitectura interna concreta (tipo de red, número exacto de parámetros ni datos de entrenamiento), por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX para síntesis de voz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa ~0,1 GB) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (no se indica si es un modelo acústico basado en transformer, un sistema tipo VITS, un modelo de difusión o una combinación con vocoder neuronal). Lo que sí se documenta es que la inferencia se realiza con onnxruntime sobre CPU y que el paquete completo se distribuye en formato ONNX con un tamaño de repositorio de aproximadamente 0,1 GB.

El sistema incorpora dos componentes funcionales destacables: un módulo de normalización de texto que convierte números, fechas, unidades de medida y abreviaturas en su forma hablada, y un modelo de acento léxico (una "pequeña red neuronal" según la model card) que asigna la sílaba tónica a cada palabra sin utilizar diccionario. También se describe soporte para marcar manualmente el acento cuando se requiere precisión (por ejemplo, para distinguir homógrafos como "Борис" y "Борѝс"), así como reglas para el tratamiento de extranjerismos, acrónimos en alfabeto latino y texto que debe permanecer en inglés. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en búlgaro con dos voces diferenciadas: femenina y masculina.
- Cambio de voz dentro de un mismo texto mediante etiquetas en corchetes (por ejemplo, [жена] y [мъж]), lo que permite generar diálogos multi-voz en una sola síntesis.
- Normalización automática de números, fechas, horas, unidades de medida y abreviaturas a su forma hablada.
- Asignación automática de acento léxico mediante una pequeña red neuronal, sin diccionario.
- Soporte para marcar manualmente el acento cuando se necesita desambiguar homógrafos.
- Tratamiento de extranjerismos y acrónimos: lectura de siglas latinas letra a letra, lectura natural de nombres de marca (nvidia, Netflix, Microsoft, Google, OpenAI) y marcado explícito para texto que debe permanecer en inglés.
- Control de la entonación a partir de la puntuación del texto (aunque la propia model card señala que aún no es suficientemente expresiva).
- Ejecución en CPU con onnxruntime, sin GPU ni servidor.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de textos en aplicaciones web o de escritorio: el modelo puede integrarse mediante onnxruntime en el navegador o en una aplicación local para leer en voz alta contenido en búlgaro, aprovechando que el paquete ocupa alrededor de 0,1 GB y funciona sin servidor.
- Sistemas de accesibilidad: conversión de texto a voz para personas con discapacidad visual o para lectura de documentos, con la ventaja de que la normalización de números, fechas y unidades evita errores de pronunciación en contenidos como facturas o informes.
- Generación de audiolibros y cuentos: el soporte de dos voces con etiquetas en corchetes permite narrar diálogos entre personajes alternando voz femenina y masculina en una sola pasada de síntesis.
- Anuncios y avisos públicos: lectura de comunicados de transporte, megafonía o avisos institucionales donde la expansión automática de horas, fechas y unidades (por ejemplo, "педесѐт лѐва", "два̀йсет и пет квадра̀тни мѐтра") es crítica para la inteligibilidad.
- Atención telefónica y sistemas IVR: generación de respuestas de voz para menús telefónicos o asistentes de voz en búlgaro, con la ventaja de que el modelo puede ejecutarse en hardware modesto sin GPU.
- Prototipado de asistentes conversacionales en búlgaro: combinación del modelo con un LLM para producir respuestas habladas en entornos de desarrollo o demos, dado su bajo coste computacional y su licencia MIT.
- Generación de contenido educativo: lectura de materiales didácticos, ejercicios o lecciones en búlgaro con pronunciación correcta de cifras, fechas y abreviaturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU con onnxruntime.
- GPU recomendadas: no se requiere GPU; la model card indica explícitamente que funciona en una CPU convencional.
- Compatibilidad con GPU de consumo: no aplica, al no requerir GPU.
- Opciones de despliegue: onnxruntime (CPU), ejecución en navegador mediante el demo de Hugging Face Spaces; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card menciona que el modelo se descarga una vez (alrededor de cincuenta megabytes según el texto de ejemplo) y después funciona offline, pero no ofrece cifras de latencia ni de velocidad de síntesis.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otros sistemas TTS en búlgaro ni con modelos multilingües de referencia.

## Limitaciones y advertencias

- La model card reconoce que la entonación sigue la puntuación pero "todavía no es suficientemente expresiva".
- El modelo solo soporta búlgaro; no se documenta capacidad multilingüe más allá del tratamiento de extranjerismos y acrónimos latinos.
- La asignación automática de acento puede fallar en homógrafos (por ejemplo, "Въ̀лна" frente a "вълна̀"), por lo que la propia documentación recomienda marcar el acento manualmente cuando la precisión sea crítica.
- No se dispone de información sobre sesgos, riesgo de alucinación (en un sistema TTS el riesgo se limita a errores de pronunciación o normalización) ni sobre el comportamiento con textos fuera de dominio.
- La licencia MIT permite uso comercial sin restricciones documentadas, aunque no se especifican condiciones adicionales sobre los datos de entrenamiento ni sobre las voces utilizadas.
- No se documentan métricas objetivas de calidad (MOS, WER, etc.) ni pruebas de estrés, por lo que la evaluación en producción requeriría validación propia.
- El modelo se distribuye en formato ONNX; no se ofrecen pesos en safetensors ni GGUF, lo que limita su integración con ecosistemas que esperan esos formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmtts
- Demo en el navegador: https://huggingface.co/spaces/monydochev/bgmtts-demo
- Proyecto Glas BG (BRAIN++): https://brainplusplus.bg/bg/glas-bg/
- Muestras de audio: https://huggingface.co/monydochev/bgmtts/resolve/main/samples/features.wav (y el resto de archivos de la carpeta samples del repositorio)
