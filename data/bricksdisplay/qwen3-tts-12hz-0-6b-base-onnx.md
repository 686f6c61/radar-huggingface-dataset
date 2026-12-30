# BricksDisplay/Qwen3-TTS-12Hz-0.6B-Base-ONNX

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-ONNX es una conversión a formato ONNX del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base de Alibaba Qwen, publicada por el usuario BricksDisplay (BRICKS). El modelo original es un sistema text-to-speech de 0,6 mil millones de parámetros que genera audio a partir de texto y permite clonar la voz a partir de una grabación corta de referencia. La conversión está pensada para su ejecución con transformers.cpp y sus paquetes para Node.js, React Native y web (WASM).

El valor principal de esta variante reside en que permite desplegar TTS con clonación de voz en entornos de borde y navegador sin GPU dedicada, mediante grafos ONNX cuantizados en 8 y 4 bits. Soporta diez idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) y mantiene la licencia Apache-2.0 del modelo original.

Se trata de una publicación reciente (30 de diciembre de 2026) con cero descargas y cero likes en el momento de redactar esta ficha, por lo que la información disponible procede exclusivamente de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-TTS de tipo text-to-speech con codec de audio; detalle arquitectónico interno no publicado en la model card) |
| Parametros totales | 0,6B (0.6B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (grafos originales, 1966 MB), q8 (1157 MB), q4 (808 MB); el codec se mantiene en fp32 en la version original y en 8 bits en q8/q4; el speaker encoder es fp16 en todas las precisiones |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it (10 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos para transformers.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de identificarlo como Qwen3-TTS-12Hz-0.6B-Base. Los elementos observables en la conversión son tres componentes: decodificadores y embeddings (originalmente en bfloat16 en el modelo base), un codec de audio y un speaker encoder para la clonación de voz. El nombre "12Hz" sugiere una tasa de frames de audio de 12 Hz, pero la model card no aporta más detalle técnico al respecto.

En cuanto a la conversión: los pesos se exportaron desde los oficiales con Optimum y `custom_onnx_configs`, y después se generaron las variantes cuantizadas. Los pesos originales de los decodificadores están en bfloat16, que ONNX Runtime no puede ejecutar en la mayoría de dispositivos, por lo que se convirtieron a fp16 (con diferencias de hasta 3e-8 en valores muy pequeños); las normas y posiciones se calculan en fp32 como en el código original. En el `code_predictor` en fp16 una capa se escala por potencias de 2 para evitar desbordamiento. El speaker encoder se mantiene en fp16 en todas las precisiones por estar compuesto casi exclusivamente por convoluciones. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación de voz a partir de una grabación corta de referencia (unos segundos de audio, un canal, 24000 muestras por segundo).
- Selección de idioma mediante etiqueta opcional entre corchetes (por ejemplo, `[en]`); la etiqueta puede omitirse.
- Ejecución en entornos de borde: Node.js, React Native y navegador vía WASM mediante transformers.cpp.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura de contenidos en aplicaciones web: integración del paquete WASM de transformers.cpp en una página para leer artículos o avisos en diez idiomas sin servidor de inferencia, aprovechando la variante q4 (808 MB) para minimizar la descarga.
- Asistentes de voz en aplicaciones móviles: usar el paquete React Native para generar respuestas habladas con una voz personalizada creada a partir de una grabación de pocos segundos del usuario, con inferencia local.
- Clonación de voz para accesibilidad: generar locuciones con la voz de una persona que la haya autorizado expresamente, por ejemplo para mantener la identidad vocal de un comunicador o para lectura asistida.
- Doblaje y localización de contenidos: producir pistas de audio en español, inglés, francés, alemán, portugués, italiano, ruso, japonés, coreano o chino a partir del mismo texto, reutilizando una voz de referencia común.
- Prototipado de interfaces conversacionales en Node.js: montar un servicio local con `@fugood/transformers.node` para pruebas de UX de voz antes de invertir en infraestructura de GPU.
- Generación de avisos y notificaciones habladas en dispositivo: síntesis en tiempo de ejecución en entornos sin conectividad, gracias a los grafos ONNX cuantizados que caben en memoria de un dispositivo de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras de VRAM. El tamaño de los grafos ONNX es de 1966 MB en fp16, 1157 MB en q8 y 808 MB en q4, lo que orienta sobre el espacio en disco y memoria de pesos.
- GPU recomendadas: no disponibles. Al tratarse de ONNX Runtime, la ejecución depende de los execution providers disponibles en cada plataforma (CPU, GPU o WASM en navegador).
- Ejecución en GPU de consumo: no hay datos publicados; la variante q4 (808 MB) es la candidata natural para dispositivos con memoria limitada, pero no se confirma compatibilidad ni rendimiento.
- Opciones de despliegue: transformers.cpp en Node.js (`@fugood/transformers.node`), React Native (`@fugood/transformers.rn`) y web (`@fugood/transformers.wasm`), con versiones superiores a 0.0.2 o compilando desde la rama `main`. Se recomienda usar `intra_op_threads: 8` en el ejemplo de la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3-TTS-12Hz-0.6B-Base (fp16/bfloat16 original, sin cuantizar); esta variante ONNX añade los formatos q8 y q4 y la portabilidad a Node.js, React Native y navegador. No se ofrecen datos de otros modelos TTS comparables.

## Limitaciones y advertencias

- Clonación de voz: la propia model card advierte de que solo debe usarse la voz de una persona que haya dado su consentimiento. Esto implica riesgos evidentes de suplantación y requiere controles de uso en producción.
- Alucinaciones y artefactos de audio: no se documentan métricas de calidad; no hay información sobre errores de pronunciación o estabilidad.
- Contexto e idiomas: no se especifica la longitud máxima de texto de entrada ni la calidad relativa entre los diez idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero las condiciones del modelo base y las restricciones de uso responsable de Qwen no se detallan en esta model card.
- Estado de la integración: los paquetes de transformers.cpp necesitan una versión posterior a 0.0.2 o compilar desde `main`; la configuración usa el formato de una pull request no fusionada en transformers, lo que puede implicar cambios e incompatibilidades.
- Precisión: la conversión a fp16 introduce diferencias de hasta 3e-8 en valores muy pequeños; no se cuantifica el impacto en la calidad del audio.
- Madurez: repositorio recién creado, con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de soporte mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BricksDisplay/Qwen3-TTS-12Hz-0.6B-Base-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Repositorio transformers.cpp: https://github.com/mybigday/transformers.cpp
- Documentación de modelos de voz en transformers.cpp: https://github.com/mybigday/transformers.cpp/blob/main/docs/speech.md#models
- Paquete Node.js: https://www.npmjs.com/package/@fugood/transformers.node
- Paquete React Native: https://www.npmjs.com/package/@fugood/transformers.rn
- Paquete WASM: https://www.npmjs.com/package/@fugood/transformers.wasm
- Optimum ONNX: https://github.com/huggingface/optimum-onnx
- Pull request en transformers: https://github.com/huggingface/transformers/pull/44517
- Sitio del autor: https://bricks.tools
