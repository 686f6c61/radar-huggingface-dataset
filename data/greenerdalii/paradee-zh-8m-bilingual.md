# greenerdalii/paradee-zh-8m-bilingual

## Resumen

Paradee-zh 8M Bilingual es un modelo de texto a voz (TTS) compacto y bilingüe (chino mandarín e inglés) desarrollado por greenerdalii, orientado a despliegue en el borde (edge), CPU y entornos con recursos muy limitados. La arquitectura combina un front-end neuronal de G2P (conversión de grafemas a fonemas), un decoder basado en flow-matching DiT y el vocoder neuronal Vocos a 24 kHz, con pesos cuantizados en INT8 y empaquetados en formato ONNX (opset 17) y en un formato nativo P8M para Rust.

El modelo tiene aproximadamente 8 millones de parámetros y deriva mediante destilación de profesores más grandes: Kokoro-82M-v1.1-zh (en las versiones legacy v1.2/v2.0) y Qwen3-TTS-12Hz-1.7B-Base (en la evolución ShuoTTS v3.0.0). Su rasgo diferencial es el tamaño mínimo del artefacto (8,46 MB en ONNX para v1.2.1; 29,94 MiB en un único fichero para v3.0.0) sin dependencias externas ni diccionarios adicionales, lo que permite síntesis de voz local en navegador, dispositivos móviles o sistemas embebidos.

Es relevante porque demuestra que un TTS bilingüe con soporte de code-switching (alternancia chino-inglés dentro de una misma frase), streaming e inferencia en CPU puede caber en menos de 30 MB y distribuirse bajo licencia Apache 2.0 sin componentes GPL. El repositorio actúa como archivo de las versiones legacy y remite a la evolución activa ShuoTTS v3.0.0. Tiene 144 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching DiT (decoder) + front-end neuronal G2P + vocoder Vocos-24kHz; versiones legacy basadas en destilado de Kokoro-82M |
| Parametros totales | ~8 M (legacy 8M: 7,885 M; v3.0.0: 28,00 M en INT8, desglosados en g2pO 1,99 M + DiT 12,48 M + Vocos 13,53 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; no gestiona contexto textual) |
| Tipos de cuantizacion | INT8 (ONNX opset 17); formato nativo P8M |
| Idiomas soportados | Chino mandarín (zh) e inglés (en), con code-switching intra-frase |
| Licencia | Apache 2.0 (sin componentes GPL) |
| Formato de pesos | ONNX (paradee_int8.onnx, 8,46 MB), P8M nativo Rust (paradee_v12.p8m + paradee_g2p.bin), fichero único shuotts_v3.0.bin (29,94 MiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis de voz en tres etapas: un front-end neuronal de G2P (en v3.0.0, g2pO con 1,99 M de parámetros para mandarín y un G2P embebido para inglés), un decoder basado en Flow-Matching DiT (S3-v2 Harmonic-Sharp, 12,48 M de parámetros, 4 pasos de muestreo en v3.0.0) y un vocoder neuronal Vocos a 24 kHz con licencia MIT (13,53 M de parámetros). En las versiones legacy (v1.2/v2.0) el decoder era un modelo destilado de 8 M derivado de Kokoro-82M-v1.1-zh, con un módulo G2P externo (paradee_g2p.bin de 7,5 MiB).

El entrenamiento se basa en destilación de conocimiento: las versiones legacy usan Kokoro-82M-v1.1-zh como profesor y la versión v3.0.0 usa Qwen3-TTS-12Hz-1.7B-Base (variante V7c). El modelo base declarado incluye también charactr/vocos-mel-24khz y sahilmahendrakar/Paradee-8M-v1.3. No se dispone de datos sobre número de tokens, composición exacta del dataset de entrenamiento ni uso de RLHF/DPO. Las innovaciones técnicas destacables son el empaquetado en un único fichero mmap-ready sin diccionarios externos, el soporte de streaming y la inferencia nativa en Rust sin dependencias.

## Capacidades

- Generación de voz (texto a habla) en chino mandarín e inglés con calidad de 24 kHz.
- Code-switching intra-frase: manejo de mezclas chino-inglés dentro de la misma oración (por ejemplo, términos técnicos en inglés en frases en mandarín).
- Front-end neuronal de G2P integrado (sin diccionarios externos en v3.0.0), lo que simplifica el despliegue.
- Inferencia en CPU y en el borde (edge), con streaming de audio.
- Empaquetado en fichero único y ejecución nativa en Rust sin dependencias, así como ONNX para ejecución en navegador (WebAssembly).
- Cuantización INT8 para reducir el tamaño del artefacto.
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multimodal, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en dispositivos móviles o embebidos: el modelo cabe en menos de 30 MB y se ejecuta en CPU, por lo que puede integrarse en apps sin conexión para leer notificaciones o respuestas en mandarín e inglés.
- Lectura de contenido técnico bilingüe: el soporte de code-switching permite pronunciar correctamente términos en inglés dentro de textos en chino (documentación, tutoriales, nombres de APIs).
- Accesibilidad y lectores de pantalla en aplicaciones web: la versión ONNX ejecuta en WebAssembly en el navegador del cliente sin backend ni clave de API, lo que reduce costes y latencia.
- Sistemas de navegación y avisos en vehículo o IoT: el bajo consumo y la ausencia de dependencias permiten generar avisos hablados en tiempo real en hardware con recursos limitados.
- Generación de audio para contenidos educativos o e-learning: síntesis de guiones bilingües con streaming para reproducir mientras se genera, útil en plataformas con presupuesto de cómputo reducido.
- Integración en pipelines Rust de servidores edge: el formato nativo P8M y la ausencia de GPL permiten embeber el modelo en productos comerciales con licencia Apache 2.0.
- Pruebas A/B de calidad de voz: la demo pública incluye comparación de audio de ShuoTTS v3.0.0 para evaluar la calidad antes de integrar.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Modelo / version | Dataset | Metrica | Valor |
|---|---|---|---|
| ShuoTTS v3.0.0 | ShuoTTS Public-400 (200 mandarín / 100 inglés / 100 code-switch) | CER mandarín (Paraformer-zh) ↓ | 0,99 |
| ShuoTTS v3.0.0 | ShuoTTS Public-400 | WER inglés (Whisper large-v3) ↓ | 0,78 |
| ShuoTTS v3.0.0 | ShuoTTS Public-400 | CER code-switch (Whisper large-v3) ↓ | 2,71 |
| Legacy 8M | Held-out v1.2/v2.0 (200 mandarín / 200 inglés / 200 code-switch) | CER mandarín (Paraformer-zh) ↓ | 8,49 |
| Legacy 8M | Held-out v1.2/v2.0 | WER inglés (Whisper large-v3) ↓ | 3,31 |
| Legacy 8M | Held-out v1.2/v2.0 | CER code-switch (Whisper large-v3) ↓ | 3,79 |
| Legacy 8M | Held-out v1.2/v2.0 | Similitud de hablante vs profesor Kokoro (CAM++) ↑ | 0,9445 |
| Legacy 8M | Held-out v1.2/v2.0 | UTMOS22 zh ↑ (solo relativo) | 3,57 |

Además, la model card declara para ShuoTTS v3.0.0 un rendimiento de 39,5× en tiempo real (1T) y un tamaño de 29,94 MiB.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto porque el modelo está diseñado para CPU; en GPU el consumo de memoria es mínimo (menos de 100 MB para los pesos INT8 de 8,46 MB en v1.2.1 y 29,94 MiB en v3.0.0, más buffers de inferencia).
- GPU recomendadas: no se requieren; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero el diseño apunta a CPU y edge.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: ONNX Runtime (incluido WebAssembly en navegador), binario nativo Rust (formato P8M), demo en Hugging Face Spaces (cliente-side WebAssembly, sin backend).
- Latencia y throughput: el autor declara 39,5× tiempo real (1T) para ShuoTTS v3.0.0; no se dispone de datos de latencia para las versiones legacy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paradee-zh 8M Bilingual (este) | ~8 M (legacy) / 28 M INT8 (v3.0.0) | No aplica | CER mandarín 8,49 (legacy) / 0,99 (v3.0.0); WER inglés 3,31 / 0,78 | Apache 2.0 | Hugging Face (onnx) |
| Kokoro-82M-v1.1-zh | 82 M | No aplica | Profesor del legacy; no se dispone de métricas comparables en la información | Apache 2.0 (según repositorio de origen) | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7 B | No aplica | Profesor de v3.0.0; no se dispone de métricas comparables en la información | No disponible en la información | Hugging Face |
| Vocos-mel-24khz | No disponible | No aplica | Vocoder; no es un modelo TTS completo | MIT (según model card) | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos TTS de tamaño similar (por ejemplo, Piper o VITS) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos de género, acento o dialecto; el modelo solo cubre mandarín estándar e inglés.
- Riesgo de alucinación: en TTS se manifiesta como pronunciación incorrecta o artefactos; el CER mandarín de 8,49 en la versión legacy indica una tasa de error notable en esa versión.
- Limitaciones de contexto o idioma: solo zh y en; no soporta otros idiomas ni variantes dialectales del chino.
- Restricciones de licencia: Apache 2.0 sin componentes GPL, lo que permite uso comercial; no obstante, el modelo deriva de profesores con sus propias licencias que deben respetarse.
- Caveats para producción: el repositorio está archivado y la evolución activa es ShuoTTS v3.0.0 (greenerdalii/shuo-tts); los benchmarks son declarados por el autor y no están verificados; la métrica UTMOS22 es solo relativa; no se dispone de datos de latencia para las versiones legacy.

## Enlaces

- Hugging Face: https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual
- Repositorio activo ShuoTTS v3.0.0: https://huggingface.co/greenerdalii/shuo-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/greenerdalii/shuo-tts-demo
- GitHub: https://github.com/green-dalii/shuo-tts
- README en chino: https://github.com/green-dalii/shuo-tts/blob/main/README.zh-CN.md
- Licencia: https://github.com/green-dalii/shuo-tts/blob/main/LICENSE
- CI: https://github.com/green-dalii/shuo-tts/actions/workflows/ci.yml
- Modelo base Qwen3-TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Kokoro-82M-v1.1-zh: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
