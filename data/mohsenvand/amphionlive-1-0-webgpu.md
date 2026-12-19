# mohsenvand/AmphionLive-1.0-WebGPU

## Resumen

AmphionLive-1.0-WebGPU es un paquete de inferencia para navegador del sistema AmphionLive 1.0, un modelo de audio-a-audio en modo full-duplex (escucha y habla simultáneamente) desarrollado por el equipo Amphion y portado a WebGPU por el usuario mohsenvand. El repositorio no contiene un modelo único, sino un conjunto de grafos ONNX y parámetros binarios externos que permiten ejecutar el sistema completo (codificador de audio, "Thinker" de lenguaje, fusión causal, clasificador de cesión de turno y "Talker" de síntesis) directamente en el navegador mediante ONNX Runtime Web.

El paquete cubre varias tallas del Thinker (0,6B, 1,7B, 4B y 9B, estas últimas derivadas de checkpoints MLX de 4 bits) y comparte un codificador de streaming Nemotron FastConformer con su banco de filtros mel. La variante Talker está adaptada para WebGPU, intercala texto del Thinker con parches acústicos, aplica condicionamiento de hablante Amphion Female (ts004), realiza cuatro pasos de flow-matching y decodifica audio a 48 kHz con el AudioVAE publicado.

Su relevancia radica en que demuestra que un sistema conversacional de voz full-duplex de este tamaño puede desplegarse sin servidor, con cuantización de bloques de 4 bits en las proyecciones del modelo de lenguaje y 8 bits en las proyecciones del codificador y de fusión, evaluando una posición del Thinker por trama de audio y conservando el estado KV o gated-delta entre tramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema híbrido audio-a-audio: codificador streaming Nemotron FastConformer + Thinker (transformer con estado KV o gated-delta) + fusión causal + clasificador de cesión de turno + Talker con flow-matching y AudioVAE |
| Parametros totales | No disponible (el repositorio incluye variantes de Thinker de 0,6B, 1,7B, 4B y 9B; el total del sistema no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Proyecciones del modelo de lenguaje en cuantización de bloques de 4 bits; proyecciones de codificador y fusión en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Other (upstream-component-licenses); cada componente conserva su licencia y aviso originales |
| Formato de pesos | ONNX (grafos) con parámetros binarios externos y manifiesto JSON; tamaño del repo 14,1 GB |

## Arquitectura y entrenamiento

El sistema combina un codificador de audio en streaming (Nemotron FastConformer con banco de filtros mel) que procesa el audio de entrada trama a trama, un módulo Thinker que genera texto intercalado con parches acústicos y evalúa una posición por trama de audio manteniendo el estado KV o gated-delta, una etapa de fusión causal y un clasificador de cesión de turno (yield classifier) que decide cuándo debe hablar el sistema. El Talker, adaptado del AmphionLive-1.0 Dots Talker, sintetiza la voz mediante cuatro pasos de flow-matching y decodifica a 48 kHz con el AudioVAE publicado, usando condicionamiento de hablante Amphion Female (ts004).

Los grafos y formatos de pesos han sido modificados respecto a las publicaciones originales para permitir la ejecución en WebGPU: las proyecciones del modelo de lenguaje usan cuantización de bloques de 4 bits y las del codificador y la fusión, 8 bits. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; el informe técnico de AmphionLive (arXiv:2612.13684) es la referencia para el entrenamiento y las evaluaciones originales del sistema.

## Capacidades

- Conversación de voz full-duplex: escucha y habla de forma simultánea, con clasificador de cesión de turno para gestionar interrupciones.
- Audio-a-audio en streaming: procesa el audio trama a trama con estado persistente (KV o gated-delta) entre tramas.
- Síntesis de voz a 48 kHz mediante Talker con flow-matching en cuatro pasos y AudioVAE.
- Condicionamiento de hablante (Amphion Female, ts004) en la variante Talker incluida.
- Ejecución en navegador mediante ONNX Runtime WebGPU, sin servidor.
- Múltiples tallas de Thinker (0,6B a 9B) para ajustar el equilibrio entre calidad y recursos.
- No se documentan capacidades de tool calling, agentes, visión, matemáticas ni multilingüismo en la información disponible.

## Casos de uso

- Asistente de voz en el navegador: el paquete permite ejecutar un asistente conversacional full-duplex íntegramente en el cliente con WebGPU, sin enviar audio a un servidor, lo que reduce latencia y costes de infraestructura.
- Demostraciones interactivas en web: el proyecto Duplex voice studio puede incrustar el sistema en una página para mostrar conversación de voz en tiempo real a usuarios o evaluadores.
- Atención al cliente con interrupciones: el clasificador de cesión de turno y el modo full-duplex permiten que el usuario interrumpa al sistema, algo adecuado para flujos de soporte donde el turno de palabra es dinámico.
- Prototipado de agentes de voz: los desarrolladores pueden experimentar con las distintas tallas del Thinker (0,6B a 9B) para medir calidad frente a consumo de recursos antes de desplegar en producción.
- Aplicaciones de accesibilidad: un asistente de voz local en el navegador puede ayudar a usuarios con dificultades motoras o visuales sin requerir instalación de software.
- Evaluación de despliegue edge: el paquete sirve como referencia para portar sistemas de voz a WebGPU y medir el rendimiento de la cuantización de bloques de 4 y 8 bits en hardware de cliente.
- Investigación en conversación full-duplex: al conservar el estado entre tramas y exponer los grafos ONNX, facilita la experimentación con latencia y gestión de turnos en entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones publicadas en el informe de AmphionLive corresponden al sistema de los autores, no a este port para WebGPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 14,1 GB en disco e incluye varias tallas del Thinker, por lo que el consumo en ejecución dependerá de la talla seleccionada.
- GPU recomendadas: no disponible; el paquete está orientado a WebGPU, por lo que requiere un navegador y una GPU compatibles con WebGPU (no se especifican modelos concretos).
- GPU de consumo: no disponible; no se indica si cabe en tarjetas como RTX 4090 u otras.
- Opciones de despliegue: ONNX Runtime con backend WebGPU en navegador; el proyecto Duplex voice studio como interfaz de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Los grafos y formatos de pesos están modificados respecto a las publicaciones originales; los resultados pueden diferir de los del sistema evaluado por los autores.
- La licencia es "other" con licencias de componentes upstream: es necesario revisar los archivos de licencia y aviso de cada componente (carpeta shared y cada talla) antes de cualquier uso comercial.
- No se documentan idiomas soportados; no se puede asumir cobertura multilingüe.
- No hay datos de benchmarks para este port, por lo que la calidad real en WebGPU es desconocida.
- El condicionamiento de hablante incluido es fijo (Amphion Female, ts004); no se documenta soporte para otras voces.
- El tamaño del repositorio (14,1 GB) y la dependencia de WebGPU limitan su uso a navegadores y equipos compatibles.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/mohsenvand/AmphionLive-1.0-WebGPU
- Duplex voice studio: https://neovand.github.io/duplex/
- Scripts de conversión: https://github.com/NeoVand/duplex/tree/main/scripts/export
- Informe AmphionLive: https://huggingface.co/papers/2612.13684
- Código fuente upstream: https://github.com/AmphionTeam/AmphionLive
- Checkpoints AmphionLive: https://huggingface.co/AmphionLive
- Licencias de componentes: https://huggingface.co/mohsenvand/AmphionLive-1.0-WebGPU/tree/main/shared
