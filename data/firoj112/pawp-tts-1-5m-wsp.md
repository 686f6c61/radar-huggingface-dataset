# Firoj112/pawp-tts-1.5m-wsp

## Resumen

PAWP-TTS 1.5M-WSP es una variante experimental preliminar del modelo de síntesis de voz PAWP-TTS 1.5M, desarrollada por Firoj112. Se trata de un sistema TTS bilingüe (inglés y nepalí, incluyendo mezcla de código) de tan solo 1,49 millones de parámetros, orientado a síntesis de voz de baja latencia y streaming. Esta versión concreta (`WSP-E3`) se generó mediante una técnica denominada programación en el espacio de pesos (*weight-space programming*), aplicada por un agente automatizado (Gemini 4 Neon, experimento `EXP-009`) sobre un checkpoint afinado de voz objetivo (`EXP-008-FT`).

El modelo emplea una arquitectura con bloques convolucionales tipo ConvNeXt para el codificador acústico, un predictor de duración, módulos de tono y energía, embeddings de hablante y un decodificador con iSTFT. Cada capa acústica descompone su cómputo en un tronco compartido más residuales de bajo rango condicionados por idioma (inglés o nepalí), lo que permite aislar la contribución acústica de cada lengua.

La relevancia de esta ficha es doble: por un lado, documenta un modelo TTS extremadamente compacto (apto para despliegue en entornos con recursos muy limitados y en formato ONNX para streaming); por otro, ilustra una metodología de intervención sobre pesos sin entrenamiento adicional, con un alcance y unas garantías metodológicas que conviene interpretar con cautela, tal como el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con codificador ConvNeXt, residuales de bajo rango condicionados por idioma, predictor de duracion, modulos de tono/energia, embedding de hablante y decodificador iSTFT |
| Parametros totales | 1.490.358 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no basado en contexto de tokens) |
| Tipos de cuantizacion | no disponible; pesos en FP32 y grafos ONNX plegados |
| Idiomas soportados | ingles (en), nepali (ne), mezcla de codigo ingles-nepali |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (FP32, 5,98 MB), ONNX (grafos de streaming EN y NE, 5,16 MB cada uno) |

## Arquitectura y entrenamiento

PAWP-TTS 1.5M se basa en una arquitectura de síntesis de voz que descompone cada capa acústica en un tronco compartido (`W_shared`) más residuales de bajo rango activados por máscaras de idioma: `y_t = W_shared x_t + m_en(t) * (U_en V_en) x_t + m_ne(t) * (U_ne V_ne) x_t`. El modelo incluye bloques de codificador, un predictor de duración, módulos de tono y energía, un embedding de hablante y un decodificador con iSTFT. El resultado son grafos ONNX plegados específicos por idioma para inferencia en streaming.

El entrenamiento del checkpoint base (`EXP-008-FT`) utilizó corpus públicos (LibriSpeech, LJSpeech, OpenSLR Nepali) junto con material adicional en nepalí, mezcla de código y voz de hablante objetivo preparado para esta investigación. La variante `WSP-E3` que documenta esta ficha no implica entrenamiento: se limita a transplantar selectivamente los residuales acústicos de inglés (`acoustic_blocks.*.u_en` y `v_en`, 49.152 de 1.490.390 parámetros, un 3,30 %) desde un checkpoint anterior (`EXP-007`, paso 92k) al checkpoint afinado de voz objetivo (`EXP-008-FT`, paso 20k). El resto de componentes permanece inalterado. Dado que la máscara de inglés es cero en tokens puramente nepalíes, la salida monolingüe en nepalí queda inalterada por construcción.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés y nepalí, con soporte explícito de mezcla de código inglés-nepalí (texto en devanagari y latino).
- Generación de audio a 24 kHz.
- Inferencia en streaming de baja latencia gracias a los grafos ONNX plegados por idioma.
- Control de voz objetivo mediante embedding de hablante (checkpoint afinado a una voz concreta).
- Modelado de duración, tono y energía para prosodia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de modo de pensamiento, visión ni audio de entrada.

## Casos de uso

- Lectura de textos en nepalí e inglés en aplicaciones de accesibilidad: el modelo sintetiza voz a 24 kHz con prosodia modelada (duración, tono, energía) y un tamaño de 1,49 M de parámetros que permite ejecución en dispositivos con recursos mínimos.
- Sistemas de anuncios y notificaciones en tiempo real: los grafos ONNX de streaming y el reducido coste computacional lo hacen adecuado para generar avisos hablados con baja latencia en aplicaciones móviles o embebidas.
- Asistentes de voz bilingües para el contexto nepalí: la capacidad de mezcla de código permite manejar frases que alternan inglés y nepalí, frecuentes en entornos urbanos de Nepal.
- Generación de audiolibros o contenido educativo en nepalí: el modelo mantiene la salida monolingüe nepalí inalterada y puede narrar textos largos de forma secuencial mediante streaming.
- Prototipado e investigación en TTS de bajo coste: sirve como banco de pruebas para técnicas de programación en el espacio de pesos y para estudiar residuales condicionados por idioma.
- Integración en pipelines de conversión texto-a-voz dentro de aplicaciones web mediante el Space de demostración o los grafos ONNX exportados.
- Evaluación comparativa de inteligibilidad con reconocedores ASR: útil como referencia en experimentos de WER/CER bilingües.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados; conjunto de evaluación propio: n=30 inglés, n=30 nepalí, n=9 mezcla de código; un único reconocedor ASR como proxy de inteligibilidad).

| Checkpoint / intervencion | Parametros editados (%) | Ingles WER / CER (n=30) | Nepali WER / CER (n=30) | Mezcla WER / CER (n=9) | Smoke test G2P/mel (77 pares) |
|---|---|---|---|---|---|
| Audio humano de referencia | — | 2,63 % / 0,75 % | 11,60 % / 3,82 % | 25,91 % / 12,88 % | — |
| Fine-tune de voz objetivo (EXP-008-FT) | 0 (0,0 %) | 5,03 % / 2,28 % | 9,93 % / 1,97 % | 11,99 % / 4,92 % | 77/77 (100,0 %) |
| Control aleatorio de igual norma (R1) | 98.304 (6,6 %) | 5,51 % / 2,48 % | 9,93 % / 1,97 % | 13,46 % / 7,78 % | — |
| PAWP-1.5M WSP-E3 (esta release, preliminar) | 49.152 (3,3 %) | 5,03 % / 2,20 % | 9,93 % / 1,97 % | 9,93 % / 3,97 % | 77/77 (100,0 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos FP32 ocupan 5,98 MB y cada grafo ONNX de streaming 5,16 MB.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas integradas; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el reducido tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (grafos `pawp_en_*` y `pawp_ne_*`), PyTorch con safetensors; el repositorio de código usa `uv sync` para el entorno.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el diseño apunta a streaming de baja latencia.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros modelos TTS (por ejemplo, VITS, FastSpeech 2 o Piper). La comparación cuantitativa de parámetros, contexto y rendimiento con alternativas de la misma categoría no está disponible. Como referencia estructural, PAWP-TTS 1.5M se sitúa en el rango de modelos TTS ultracompactos (del orden de 1-2 M de parámetros), muy por debajo de los sistemas TTS neuronales habituales, lo que condiciona su calidad frente a alternativas de mayor tamaño.

## Limitaciones y advertencias

- Modelo preliminar: el propio autor lo etiqueta como experimental y preliminar; no debe tratarse como release estable.
- Sesgo de selección en test: la elección de variantes de `EXP-009` se realizó sobre el mismo conjunto de evaluación (30/30/9), lo que introduce sesgo de selección.
- Diferencias dentro del ruido: en las 9 frases de mezcla de código (~130 palabras), una diferencia de WER de 2,06 % equivale a 2-3 palabras y está dentro del ruido estadístico.
- Control no estrictamente equiparable: el control aleatorio R1 perturbó 98.304 parámetros (todos los residuales de inglés) en lugar de los 49.152 acústicos de E3.
- El proxy de inteligibilidad (WER/CER de un único reconocedor ASR) no mide naturalidad ni calidad subjetiva.
- La salida en nepalí monolingüe es idéntica al checkpoint base por construcción; las mejoras solo afectan al inglés.
- Riesgo de alucinación y artefactos acústicos no cuantificado en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar el archivo NOTICE del repositorio.
- Cobertura limitada a inglés, nepalí y mezcla de código; sin soporte para otras lenguas.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Firoj112/pawp-tts-1.5m-wsp
- Repositorio pulido por defecto (EXP-012): https://huggingface.co/Firoj112/pawp-tts-1.5m
- Space de demostración de audio: https://huggingface.co/spaces/Firoj112/pawp-tts-demo
- Código y registro de experimentos: https://github.com/Firojpaudel/PAWP_TTS
