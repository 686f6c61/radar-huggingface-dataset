# Arefxp/protiddhoni-mac

## Resumen

Protiddhoni para Mac es una aplicación de dictado por voz en bengala que funciona de forma totalmente local y sin conexión en equipos macOS con Apple Silicon. Ha sido desarrollada por Aref y se distribuye como freeware a través de su página oficial; este repositorio de Hugging Face no contiene la aplicación en sí, sino los artefactos de soporte que la app descarga durante la instalación (`engine.json`, `runtime-arm64.tar.gz` y `engine-1.tar`).

El sistema combina un motor de reconocimiento de voz en bengala basado en Whisper medium cuantizado a 8 bits en formato MLX (alojado en `Arefxp/protiddhoni-bangla-whisper-medium-mlx-8bit`) con el modelo Gemma 4 E4B IT en cuantización de 4 bits de `mlx-community` para la puntuación del texto transcrito en el modo completo. El objetivo es permitir dictar en bengala en cualquier aplicación de macOS (Word, Facebook, Messenger, Gmail, Notes) sin que el audio salga del dispositivo.

Su relevancia radica en que cubre un nicho poco atendido: dictado offline en bengala con privacidad por diseño, sin dependencia de servicios en la nube y con un runtime optimizado para el framework MLX de Apple. No obstante, el proyecto es de código cerrado, con licencia freeware restrictiva y sin métricas públicas de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo de voz subyacente es Whisper medium en MLX; el componente de puntuación es Gemma 4 E4B IT) |
| Parámetros totales | No disponible (repo de 0,5 GB; el modelo de voz se aloja en otro repositorio) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (modelo Whisper en MLX) y 4 bits (Gemma 4 E4B IT) |
| Idiomas soportados | Bengalí (bn) |
| Licencia | `protiddhoni-freeware` (freeware, no open source) |
| Formato de pesos | MLX (runtime `arm64` para macOS) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura ni sobre el proceso de entrenamiento en la documentación proporcionada. Por los componentes referenciados en la model card, el sistema se apoya en dos piezas: un modelo de reconocimiento automático de voz basado en Whisper medium convertido y cuantizado a 8 bits para MLX (repositorio `Arefxp/protiddhoni-bangla-whisper-medium-mlx-8bit`), y, en modo completo, el modelo de lenguaje Gemma 4 E4B IT en cuantización de 4 bits de `mlx-community` para tareas de puntuación del texto transcrito.

El runtime se distribuye como binario `arm64` y se descarga automáticamente durante la configuración inicial de la app. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO.

## Capacidades

- Reconocimiento de voz (speech-to-text) en bengala en tiempo real o diferido, integrado en cualquier aplicación de macOS.
- Dictado en aplicaciones de terceros: Word, Facebook, Messenger, Gmail, Notes y otras.
- Puntuación automática del texto transcrito en el modo completo mediante Gemma 4 E4B IT.
- Funcionamiento 100 % local y sin conexión tras la instalación inicial; el audio no abandona el dispositivo.
- Soporte exclusivo para bengala (bn); no se documentan otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto al dictado ni modo de razonamiento.

## Casos de uso

- Dictado en documentos de oficina: escribir correos o documentos en Word y Gmail dictando en bengala, con la ventaja de que el audio se procesa localmente y no requiere conexión.
- Mensajería instantánea: redactar mensajes en Facebook o Messenger por voz en bengala, útil para usuarios que prefieren hablar antes que teclear.
- Notas personales y apuntes: tomar notas rápidas en la app Notes de macOS sin depender de servicios en la nube, manteniendo la privacidad del contenido.
- Accesibilidad: asistencia a personas con dificultades para escribir en teclado o que necesitan dictar en bengala de forma cómoda en su Mac.
- Entornos con conectividad limitada o requisitos de privacidad: uso en contextos donde no se permite enviar audio a servidores externos, como trabajo con datos sensibles o redes aisladas.
- Flujos de transcripción puntual: transcribir notas de voz cortas en bengala para posteriormente editarlas en cualquier editor de texto de macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Equipos macOS con Apple Silicon (el runtime distribuido es `arm64`); no se documenta soporte para Intel.
- El repositorio ocupa 0,5 GB, pero la app descarga además el modelo Whisper medium en MLX (8 bits) y, en modo completo, Gemma 4 E4B IT en 4 bits; el espacio en disco y la VRAM efectiva dependen de esos componentes, cuyos tamaños exactos no se detallan.
- No se especifican GPU recomendadas ni umbrales mínimos de memoria unificada.
- El despliegue se realiza mediante la aplicación oficial de macOS, que gestiona la descarga del runtime y de los modelos; no se documentan opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI.
- No se han publicado datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la información recibida.

## Limitaciones y advertencias

- La licencia `protiddhoni-freeware` no es open source: la app no puede copiarse, re-subirse, modificarse ni venderse; solo se permite su descarga y uso, y se pide compartir la página oficial en lugar de los archivos.
- El repositorio de Hugging Face no contiene la aplicación, sino artefactos de soporte; el uso requiere descargar la app desde la página oficial.
- Soporte limitado exclusivamente al bengala; no hay cobertura multilingüe documentada.
- Dependencia de macOS con Apple Silicon y del framework MLX; no hay versión para otras plataformas.
- No se han publicado métricas de precisión (WER), latencia ni evaluaciones de sesgo; el riesgo de errores de transcripción no está cuantificado.
- El modo completo depende de un modelo de terceros (`mlx-community/gemma-4-e4b-it-4bit`) con su propia licencia, que conviene revisar antes de un uso comercial.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Arefxp/protiddhoni-mac
- Página oficial de descarga e instrucciones (en bengala): https://arefxp.net/protiddhoni/mac
- Licencia: https://huggingface.co/Arefxp/protiddhoni-mac/blob/main/LICENSE.txt
- Modelo de voz: https://huggingface.co/Arefxp/protiddhoni-bangla-whisper-medium-mlx-8bit
- Modelo de puntuación (Gemma 4 E4B IT, 4 bits): https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
