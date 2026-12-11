# mohsenvand/AmphionLive-1.0-WebGPU

## Resumen

AmphionLive-1.0-WebGPU es un paquete de inferencia en navegador para el sistema de voz full-duplex AmphionLive 1.0, publicado por el usuario mohsenvand. No se trata de un modelo entrenado desde cero, sino de una conversión a ONNX de los checkpoints originales de AmphionLive (0.6B, 1.7B, 4B y 9B en formato MLX 4-bit) para ejecutarse sobre ONNX Runtime con el backend WebGPU directamente en el navegador. El paquete alimenta el estudio de voz Duplex del mismo autor.

El sistema subyacente es un modelo audio-a-audio de turno completo (full-duplex), pensado para conversación de voz en tiempo real. Combina un componente Thinker de AmphionLive con una proyección de audio, una fusión causal, un clasificador de cesión de turno (yield classifier) y un codificador de streaming Nemotron FastConformer con su banco de filtros mel. La conversión aplica cuantización por bloques de 4 bits a las proyecciones de lenguaje y de 8 bits a las proyecciones del codificador y de fusión.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de una release de investigación independiente. Los resultados de benchmarks publicados corresponden al sistema original de los autores, no a esta conversión. El repositorio ocupa 12,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema full-duplex audio-a-audio: Thinker AmphionLive, proyección de audio, fusión causal, clasificador de cesión de turno y codificador de streaming Nemotron FastConformer |
| Parametros totales | Variable por carpeta de tamano; se distribuyen variantes de 0.6B, 1.7B, 4B y 9B (parametros del Thinker) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Proyecciones de lenguaje en 4 bits con cuantización por bloques; proyecciones de codificador y fusión en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | other (upstream-component-licenses); cada componente conserva su licencia y aviso originales |
| Formato de pesos | ONNX (grafos) con parametros binarios externos, manifiesto JSON por bundle |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una conversión de los checkpoints publicados por el equipo de AmphionLive. La arquitectura del sistema original combina un modelo de lenguaje Thinker con módulos de audio (proyección de audio y fusión causal) y un codificador de voz en streaming basado en Nemotron FastConformer con banco de filtros mel. La inferencia es incremental: se evalúa una posición del Thinker por cada trama de audio, conservando estado KV o gated-delta entre tramas, lo que permite el procesamiento continuo característico de un sistema full-duplex.

La conversión modifica grafos y formatos de pesos respecto a las releases originales. El autor indica explícitamente que los scripts de exportación están en el repositorio de GitHub de Duplex y que los detalles de investigación, entrenamiento y evaluación del sistema están en el informe de AmphionLive. No se dispone de información sobre volumen de tokens, composición del dataset ni etapas de RLHF o DPO en la información proporcionada.

## Capacidades

- Conversión de audio a audio en modo full-duplex, con procesamiento por tramas y estado persistente entre ellas.
- Gestión de turnos de conversación mediante un clasificador de cesión de turno dedicado.
- Codificación de voz en streaming con Nemotron FastConformer y filtros mel.
- Evaluación incremental del Thinker, una posición por trama de audio.
- Ejecución en navegador mediante ONNX Runtime y WebGPU, sin servidor dedicado.
- Integración con el estudio de voz Duplex, que sintetiza la respuesta con un sintetizador de voz local.
- Soporte de tool calling, agentes, visión, matemáticas o modo de razonamiento: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Demostraciones de voz en navegador: el paquete permite ejecutar el pipeline de audio-a-audio íntegramente en el cliente con WebGPU, útil para prototipos y demos públicas sin infraestructura de servidor.
- Asistentes conversacionales de baja latencia: el esquema de evaluación por tramas con estado persistente encaja en diálogos donde la respuesta debe solaparse con el habla del usuario.
- Evaluación de modelos de voz sin GPU dedicada: al correr en el navegador, un investigador puede comparar variantes de 0.6B a 9B en hardware de consumo.
- Investigación en interacción por turnos: el clasificador de cesión de turno permite estudiar políticas de toma de palabra en conversaciones habladas.
- Integración en aplicaciones web de accesibilidad: un asistente de voz embebido que no requiere enviar audio a un servidor externo, con la consiguiente reducción de exposición de datos.
- Base para pipelines de voz experimentales: los grafos ONNX y el manifiesto JSON permiten sustituir componentes (por ejemplo, el sintetizador) manteniendo el resto del pipeline.
- Pruebas de cuantización en producción: la mezcla de 4 bits por bloques en lenguaje y 8 bits en codificador y fusión sirve como caso de estudio de compromiso entre calidad y tamaño en despliegue web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card señala que las puntuaciones de benchmark publicadas corresponden al sistema original de los autores y no a esta conversión.

## Requisitos de hardware

- El repositorio completo ocupa 12,2 GB; cada carpeta de tamaño contiene solo su bundle, por lo que el peso efectivo en inferencia depende de la variante elegida.
- La ejecución se realiza sobre WebGPU, por lo que se requiere un navegador con soporte de WebGPU y una GPU compatible (Chrome y Edge en versiones recientes, según disponibilidad del backend).
- VRAM estimada por variante: no disponible de forma explícita; a modo orientativo, el Thinker de 0.6B en 4 bits es el candidato más ligero y el de 9B en 4 bits el más exigente.
- GPU de consumo: no se especifican modelos concretos soportados; la viabilidad depende del soporte WebGPU del navegador y del controlador.
- Opciones de despliegue: ONNX Runtime con backend WebGPU en navegador; el paquete no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-WebGPU | 0.6B a 9B (Thinker) | no disponible | ONNX + WebGPU | other (por componente) | Hugging Face, repo de 12,2 GB |
| AmphionLive 1.0 (original) | 0.6B a 9B | no disponible | MLX 4-bit y otros | según release original | Hugging Face (org. AmphionLive) |
| Alternativas de voz full-duplex | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros sistemas de voz full-duplex.

## Limitaciones y advertencias

- No es un modelo original: es una conversión de terceros; los grafos y formatos de pesos difieren de las releases oficiales.
- Los benchmarks publicados no aplican a esta conversión, sino al sistema de los autores.
- La licencia es compuesta ("upstream-component-licenses"): cada componente conserva su licencia y aviso, por lo que el uso comercial exige revisar cada archivo de licencia incluido.
- El sintetizador de voz (Dots Talker) no se incluye y se distribuye por separado upstream; sin él, el pipeline no genera audio de salida completo.
- Dependencia de WebGPU: la compatibilidad de navegadores y controladores es limitada y variable.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada.
- El repositorio no registra descargas ni likes, lo que reduce la evidencia de uso en producción.
- No se especifican requisitos mínimos de VRAM ni latencias, lo que dificulta planificar un despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsenvand/AmphionLive-1.0-WebGPU
- Estudio de voz Duplex: https://neovand.github.io/duplex/
- Scripts de exportación: https://github.com/NeoVand/duplex/tree/main/scripts/export
- Informe de AmphionLive: https://huggingface.co/papers/2612.13684
- Código fuente upstream: https://github.com/AmphionTeam/AmphionLive
- Checkpoints originales: https://huggingface.co/AmphionLive
- Licencias de componentes: https://huggingface.co/mohsenvand/AmphionLive-1.0-WebGPU/tree/main/shared
