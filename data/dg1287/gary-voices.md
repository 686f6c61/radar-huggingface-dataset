# dg1287/gary-voices

## Resumen

Gary voices es una colección de modelos de síntesis de voz (text-to-speech) desarrollada por dg1287 para integrarse en Gary, un asistente de voz para sim racing (crew chief y spotter, es decir, el ingeniero de pista y el avisador de tráfico). Cada acento se distribuye como un modelo Piper multi-hablante en formato ONNX (`.onnx` + `.onnx.json`) que contiene seis voces seleccionables por número de hablante. El repositorio actual incluye únicamente el acento británico (`en_GB-gary_british-medium`), con las voces Rupert (0), Alfie (1), Ollie (2), Harriet (3), Pippa (4) y Beth (5).

El modelo no es un LLM ni un modelo de propósito general: es un sistema TTS neuronal orientado a la generación de locuciones cortas y de baja latencia para un caso de uso muy específico. Su valor radica en la integración directa con Piper 1.2 (`piper.exe -s <speaker>`), lo que permite ejecución local sin GPU dedicada y con un tamaño de repositorio reducido (0,4 GB).

La relevancia es limitada fuera de su ecosistema: la licencia `gary-voice-models` restringe el uso a Gary, el idioma soportado es únicamente inglés y el número de descargas (187) y likes (0) indica una adopción incipiente. Es, por tanto, un componente de un proyecto mayor más que un modelo autónomo reutilizable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Piper (TTS neuronal, VITS) según la librería `piper`; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (text-to-speech) |
| Tipos de cuantización | no disponible (pesos ONNX; el modelo se denomina "medium") |
| Idiomas soportados | en (inglés; acento británico `en_GB`) |
| Licencia | `gary-voice-models` (licencia propia, uso restringido a Gary) |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo se distribuye como un checkpoint Piper, la herramienta de síntesis de voz de OHF-Voice basada en arquitecturas neuronales de TTS (habitualmente VITS en los modelos Piper). Cada carpeta de acento contiene un único modelo multi-hablante con seis voces identificadas por un índice de hablante que se pasa al binario `piper.exe` mediante `-s <speaker>`. El modelo se etiqueta como "medium", lo que en la convención de Piper suele indicar un compromiso entre calidad y tamaño, aunque no se publican detalles de parámetros ni de arquitectura interna.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento o ajuste fino posteriores. La model card indica que las voces son sintéticas o derivadas de conjuntos de voz pública con consentimiento, y que no imitan a personas reales. El archivo `CREDITS.md` del repositorio lista las herramientas empleadas, y cada carpeta incluye un `voices.json` con voces, números de hablante, versión y estado de entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con acento británico (`en_GB`).
- Selección de seis voces distintas mediante número de hablante (Rupert, Alfie, Ollie, Harriet, Pippa, Beth).
- Generación de locuciones cortas orientadas a avisos de crew chief y spotter en sim racing.
- Ejecución local mediante Piper 1.2 (`piper.exe`), sin dependencia de servicios en la nube.
- Integración con el proyecto Gary a través de su mecanismo de carga de modelos Piper.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidades multilingües: no; solo inglés.

## Casos de uso

- Avisos de crew chief en sim racing: el modelo genera locuciones breves (estado de neumáticos, combustible, tiempos por vuelta) que Gary reproduce durante la partida; su formato ONNX y su ejecución local permiten latencia baja sin conexión a internet.
- Avisador de tráfico (spotter): locuciones de alerta ("coche a la izquierda") con voces diferenciadas por número de hablante para distinguir roles o crear variedad.
- Personalización de la experiencia de voz: el usuario elige entre seis voces británicas según preferencia, usando el parámetro `-s` de Piper.
- Desarrollo y prueba de integraciones Piper: sirve como ejemplo práctico de modelo multi-hablante Piper con estructura de carpetas, `voices.json` y créditos, útil para quien quiera replicar el formato.
- Sustitución de TTS en la nube en entornos offline: al ejecutarse con Piper local, evita costes por petición y dependencias de red en simuladores o entornos con conectividad limitada.
- Prototipado de asistentes de voz con acento británico: para demos de asistentes conversacionales de dominio acotado que requieran una voz `en_GB` sin entrenar un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los modelos Piper de tamaño "medium" suelen ejecutarse en CPU sin GPU dedicada, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el despliegue documentado es mediante `piper.exe` en CPU.
- ¿Cabe en GPU de consumo? No disponible; el modelo está pensado para ejecución local en CPU.
- Opciones de despliegue: Piper 1.2 (`piper.exe -s <speaker>`); compatible con la librería `piper` referenciada en los tags.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 0,4 GB, lo que sugiere un modelo ligero apto para equipos de consumo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS multi-hablante Piper) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia `gary-voice-models`: el uso está restringido a Gary según la model card ("For use with Gary only"); no se permite reutilización comercial fuera de ese proyecto sin consultar el archivo `LICENSE`.
- Idioma único: solo inglés con acento británico; no hay soporte para castellano ni otros idiomas.
- Cobertura incompleta: solo está disponible el acento británico; los acentos Southern, American, Scottish e Irish están anunciados pero no incluidos.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero un TTS puede producir pronunciaciones incorrectas en nombres propios, siglas o términos técnicos no vistos en entrenamiento.
- Sesgos: no documentados; las voces son sintéticas o derivadas de datasets con consentimiento, según la model card.
- Adopción muy baja (187 descargas, 0 likes): poca validación por parte de la comunidad y riesgo de mantenimiento limitado.
- Sin datos de benchmarks ni de arquitectura interna: difícil evaluar calidad objetiva frente a otras alternativas TTS.
- Fechas de creación y actualización (noviembre de 2026) posteriores a la fecha habitual de referencia; conviene verificar la vigencia del repositorio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/dg1287/gary-voices
- Proyecto Gary: https://github.com/dgutierrez1287
- Piper (OHF-Voice): https://github.com/OHF-Voice/piper1-gpl
