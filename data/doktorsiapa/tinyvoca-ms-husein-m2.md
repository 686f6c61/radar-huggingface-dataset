# doktorsiapa/tinyvoca-ms-husein-m2

## Resumen

tiny-voca-ms-husein-m2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por el usuario doktorsiapa, entrenado sobre el subconjunto `husein-news-politics-normalized-v2` con la etiqueta de voz `M2`. Forma parte de la familia tiny-voca, un enfoque de modelos acústicos ligeros que se exportan a ONNX para inferencia en navegador o en entornos con recursos limitados.

El modelo no opera directamente sobre texto: requiere que la entrada se fonemice previamente con un frontend eSpeak de malayo parcheado (versión 103, vocabulario de 84 símbolos). La salida es audio sintetizado con la voz del hablante identificado como Husein, orientada a contenido informativo y político en malayo.

Su relevancia es limitada y muy específica: se trata de un checkpoint de un solo hablante, con 12 descargas y sin métricas publicadas, cuyo principal interés es técnico (integración ONNX en aplicaciones web o pipelines ligeros de TTS en malayo) más que de rendimiento o cobertura lingüística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico tiny-voca con frontend eSpeak de malayo parcheado (versión 103); arquitectura interna no detallada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantización | no disponible; se distribuye en PyTorch (`inference_best.pt`) y ONNX (opset 17) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | other (términos no especificados; el autor advierte que la redistribución de la voz no está aclarada) |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`onnx/model.onnx`, grafo optimizado, sin entrada de ruido externa) |

## Arquitectura y entrenamiento

El modelo sigue el esquema tiny-voca: un frontend de fonemización basado en eSpeak de malayo parcheado (versión 103, vocabulario de 84 símbolos) alimenta un modelo acústico entrenado para generar audio a partir de la secuencia de fonemas. El repositorio incluye huellas de verificación (fingerprints) del frontend, la configuración y el componente acústico, lo que permite comprobar la compatibilidad entre el frontend y los pesos exportados.

El entrenamiento se realizó sobre el subconjunto `husein-news-politics-normalized-v2`, correspondiente a un único hablante (voz `M2`, índice de voz 1 en la configuración). No se especifican en la información disponible el número de tokens, horas de audio, composición del dataset, ni si se aplicaron técnicas de alineamiento o ajuste fino posteriores. La exportación a ONNX usa opset 17 con grafo optimizado y sin entrada de ruido externa, lo que simplifica la inferencia en runtime.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo para un único hablante (voz `M2`).
- Inferencia mediante ONNX Runtime, apta para despliegue en navegador o entornos ligeros.
- Requiere fonemización previa con el frontend eSpeak de malayo parcheado (versión 103); no acepta texto crudo sin ese paso.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas.
- Cobertura multilingüe: únicamente malayo (`ms`).

## Casos de uso

- Locución de noticias en malayo: el modelo está entrenado sobre un subconjunto de noticias y política (`husein-news-politics-normalized-v2`), por lo que es adecuado para generar narraciones informativas con una voz concreta y consistente.
- Integración web de TTS en navegador: la exportación ONNX (opset 17, grafo optimizado, sin ruido externo) permite ejecutar la síntesis en el cliente sin servidor dedicado, siempre que se incluya el frontend eSpeak parcheado.
- Accesibilidad en aplicaciones malayas: lectura en voz alta de contenidos textuales para usuarios con discapacidad visual en productos dirigidos al mercado de habla malaya.
- Prototipado de asistentes de voz: como componente TTS en pipelines de voz experimentales (ASR + LLM + TTS) donde se necesite una voz malaya ligera y de bajo coste computacional.
- Generación de audio para contenidos educativos o informativos: producción de clips narrados en malayo a partir de guiones fonemizados, con control reproducible mediante las huellas de frontend y configuración incluidas.
- Evaluación técnica de la familia tiny-voca: el repositorio sirve como referencia reproducible (SHA256 de pesos, fingerprints de frontend/config/acústico) para comparar variantes de voz o versiones del frontend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el número de parámetros ni el tamaño de los pesos; el repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere un modelo muy pequeño).
- GPU recomendadas: no disponible; por el formato ONNX y el tamaño reducido, la inferencia en CPU es viable.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño mínimo del repositorio, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: ONNX Runtime (incluido en el repositorio `onnx/model.onnx`), PyTorch para el checkpoint `inference_best.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS en malayo ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia `other` sin términos concretos: el propio autor advierte de que el dataset original de Mesolitica no especifica derechos de redistribución para la voz del hablante nombrado, por lo que debe revisarse antes de usar el modelo en producción o redistribuirlo.
- Un solo hablante (voz `M2`) y un solo idioma (malayo): no hay variabilidad de voces ni cobertura multilingüe.
- Dependencia estricta del frontend eSpeak parcheado (versión 103): cualquier cambio de versión o de vocabulario (84 símbolos) puede invalidar la compatibilidad, verificable mediante los fingerprints publicados.
- No acepta texto crudo: sin el paso de fonemización previo, la inferencia ONNX no produce resultados correctos.
- Riesgo de artefactos y alucinación acústica: no hay métricas publicadas (MOS, WER, etc.) que permitan evaluar la fidelidad de la síntesis.
- Datos de entrenamiento sesgados al dominio noticias y política: el rendimiento fuera de ese registro (conversacional, técnico, otros estilos) es desconocido.
- Sin benchmarks ni documentación de parámetros: la evaluación en producción requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/doktorsiapa/tinyvoca-ms-husein-m2
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
