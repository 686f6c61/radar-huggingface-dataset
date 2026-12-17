# dudiiiy/whisper-medium.en-ATC-ONNX

## Resumen

`dudiiiy/whisper-medium.en-ATC-ONNX` es una exportación a ONNX del modelo `jacktol/whisper-medium.en-fine-tuned-for-ATC`, un Whisper medium (variante en inglés) ajustado específicamente para transcripción de comunicaciones de control de tráfico aéreo (ATC). El modelo lo publica el usuario `dudiiiy` bajo licencia MIT y está empaquetado para su uso con Transformers.js, lo que permite ejecutar reconocimiento automático de voz directamente en el navegador.

La relevancia de esta ficha radica en que combina dos cosas poco habituales: un dominio muy especializado (radio ATC, con jerga, abreviaturas y ruido de canal) y un formato de despliegue orientado a cliente (ONNX cuantizado a 4 y 8 bits para WebGPU y WASM). El repositorio ocupa 1,5 GB e incluye variantes `_q4` (encoder y decoder) para WebGPU y `_quantized` (8 bits) para WASM.

No se dispone de información sobre el número exacto de parámetros del modelo base, la longitud de contexto, los idiomas soportados ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) para reconocimiento automático de voz; exportado a ONNX |
| Parametros totales | no disponible (el nombre indica variante "medium", pero no se confirma el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (`_q4`, encoder y decoder, para WebGPU) y 8 bits (`_quantized`, para WASM) |
| Idiomas soportados | no disponible (la variante ".en" sugiere inglés, pero no se detalla) |
| Licencia | MIT |
| Formato de pesos | ONNX (repositorio de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo es un Whisper de la familia medium en su variante en inglés, ajustado por `jacktol` para el dominio de control de tráfico aéreo y posteriormente exportado a ONNX por `dudiiiy`. Whisper emplea una arquitectura encoder-decoder de tipo transformer con atención, diseñada originalmente para transcripción y traducción de voz multitarea. La exportación a ONNX conserva esa arquitectura pero la adapta a inferencia en entornos JavaScript mediante Transformers.js.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que se trata de una exportación ONNX del modelo base `jacktol/whisper-medium.en-fine-tuned-for-ATC` y que se ofrecen dos niveles de cuantización: 4 bits para WebGPU y 8 bits para WASM.

## Capacidades

- Reconocimiento automático de voz (ASR) en el dominio de control de tráfico aéreo.
- Transcripción de comunicaciones de radio con jerga y abreviaturas específicas de ATC (según el ajuste del modelo base).
- Ejecución en navegador mediante Transformers.js, con soporte para WebGPU (cuantización 4 bits) y WASM (cuantización 8 bits).
- Inferencia local en cliente sin necesidad de servidor.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de audio ATC en aplicaciones web: el modelo puede integrarse en una interfaz de navegador que capture audio de radio y lo transcriba en tiempo real usando WebGPU o WASM, sin enviar datos a un servidor.
- Herramientas de análisis de comunicaciones aéreas: procesamiento de grabaciones de torre para generar transcripciones buscables y facilitar auditorías o investigación.
- Asistentes de formación para controladores: transcripción de sesiones simuladas para revisión posterior y evaluación de fraseología.
- Sistemas de accesibilidad en cabina o sala de control: subtitulado en vivo de comunicaciones de radio para operadores.
- Prototipos de investigación en ASR de dominio específico: punto de partida para experimentar con ajuste fino adicional o comparación de cuantizaciones (4 vs 8 bits).
- Aplicaciones offline en cliente: despliegue en entornos con conectividad limitada donde se requiere transcripción local sin dependencias de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,5 GB y las variantes cuantizadas reducen el peso en memoria, pero no se detallan cifras de VRAM.
- GPU recomendadas: no disponible; el uso de WebGPU sugiere compatibilidad con GPUs de navegador, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; el soporte WebGPU implica que puede ejecutarse en GPUs integradas en navegadores compatibles, pero no se detalla.
- Opciones de despliegue: Transformers.js (navegador, WebGPU y WASM), y potencialmente otros runtimes ONNX (no confirmado en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dudiiiy/whisper-medium.en-ATC-ONNX | no disponible | no disponible | no disponible | MIT | Hugging Face, ONNX |
| jacktol/whisper-medium.en-fine-tuned-for-ATC | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Whisper medium original (OpenAI) | ~769 M (según literatura pública, no confirmado aquí) | no disponible | no disponible | MIT (según versión) | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo ajustado a un dominio muy específico (ATC en inglés), su rendimiento fuera de ese dominio puede degradarse.
- Riesgo de alucinación en transcripciones ASR, especialmente con audio ruidoso o fuera de distribución; no se cuantifica.
- Limitaciones de idioma: la variante ".en" sugiere solo inglés, pero no se confirma explícitamente.
- Restricciones de licencia: MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base `jacktol/whisper-medium.en-fine-tuned-for-ATC`, no detallada aquí.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es una publicación reciente o poco validada por la comunidad; no hay evidencia de pruebas extensas.
- La cuantización a 4 y 8 bits puede introducir pérdida de precisión en la transcripción; no se documentan métricas de degradación.
- No se especifican requisitos de memoria ni latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dudiiiy/whisper-medium.en-ATC-ONNX
- Modelo base: https://huggingface.co/jacktol/whisper-medium.en-fine-tuned-for-ATC
- Transformers.js (documentación): https://huggingface.co/docs/transformers.js
