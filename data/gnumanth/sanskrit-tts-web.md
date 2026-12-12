# gnumanth/sanskrit-tts-web

## Resumen

Vāgdhenu (वाग्धेनु) es un sistema de síntesis de voz (text-to-speech) especializado en la conversión de ślokas sánscritos a canto, desarrollado por Hemanth HM a partir de la investigación original de Prathosh A. P. (IISc Bengaluru). El repositorio `gnumanth/sanskrit-tts-web` contiene los pesos cuantizados en formato ONNX Runtime Web (WebGPU + WASM SIMD) que permiten ejecutar el modelo íntegramente en el navegador del cliente, sin servidor ni conexión de red tras la carga inicial.

El modelo se compone de tres artefactos ONNX: un codificador de texto estático (ConvNeXt V2 de 4 capas con RoPE), un paso de muestreo basado en un Diffusion Transformer (DiT) de 22 bloques con flow matching, y un vocoder Vocos con síntesis Fourier-Hann a 24 kHz. El sistema incorpora además un banco de referencias prosódicas precalculado para 18 métricas clásicas sánscritas (*vṛttas*), lo que le permite adaptar el ritmo y la entonación al esquema métrico del verso.

La relevancia actual reside en su enfoque de despliegue: con un total de aproximadamente 237 MB de pesos cuantizados a 8 bits, demuestra que un pipeline de síntesis neural con flow matching puede ejecutarse en un navegador moderno mediante WebGPU, un caso poco habitual en modelos de audio. Está orientado a aplicaciones educativas, litúrgicas y de preservación del patrimonio lingüístico sánscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador ConvNeXt V2 + Diffusion Transformer (DiT) con flow matching + vocoder Vocos |
| Parametros totales | no disponible (pesos cuantizados: 20,6 MB + 191,6 MB + 55,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de 1039 tokens fonéticos; procesamiento por hemistiquio) |
| Tipos de cuantizacion | uint8 / q8 (pesos), cabeza de fase y magnitud en FP32 exacto |
| Idiomas soportados | sánscrito (sa), kannada (kn), telugu (te), malayalam (ml), tamil (ta), bengalí (bn) |
| Licencia | MIT |
| Formato de pesos | ONNX (ONNX Runtime Web, WebGPU + WASM SIMD) |

## Arquitectura y entrenamiento

El sistema sigue una arquitectura en tres etapas. Primero, un codificador de texto estático de 4 capas ConvNeXt V2 con Rotary Position Embeddings (RoPE) y una proyección de sesgo estático factorizada por SVD de rango 32, que transforma una secuencia de 1039 tokens fonéticos en representaciones de 1024 dimensiones; se ejecuta una vez por hemistiquio. Segundo, un Diffusion Transformer de 22 bloques con flow matching, cuantizado dinámicamente a uint8, que incorpora FastGelu, modulación AdaLN factorizada por SVD de rango 32 y una similitud coseno de 0,9999 respecto a FP32. Tercero, un vocoder Vocos con backbone ConvNeXt, cabeza de fase y magnitud en FP32 y síntesis por overlap-add Fourier-Hann de 1026 bins a 24 kHz.

El modelo incorpora un banco de referencias prosódicas precalculado (`baked_bank.bin`) con plantillas mel en FP16 para 18 *vṛttas* clásicas (Anuṣṭubh, Śārdūlavikrīḍita, Vasantatilakā, Mandākrāntā, Bhujaṅgaprayāta, entre otras), tres primos de aliteración y el vocabulario fonético de 1039 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Síntesis de voz a partir de texto sánscrito en notación transliterada, con salida de audio a 24 kHz.
- Conversión de ślokas a canto respetando el esquema métrico (*vṛtta*) mediante el banco de prosodia precalculado.
- Adaptación prosódica a 18 métricas clásicas sánscritas y tres primos de aliteración.
- Soporte de múltiples sistemas de escritura del sur de Asia: sánscrito, kannada, telugu, malayalam, tamil y bengalí.
- Ejecución 100 % en el cliente mediante WebGPU y WASM SIMD, sin dependencia de servidor.
- Procesamiento por hemistiquio, adecuado para versos estructurados.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de entrada.

## Casos de uso

- Aplicaciones web educativas de sánscrito: el modelo puede integrarse en un sitio estático para que estudiantes escuchen la recitación correcta de versos sin depender de un backend, gracias a su ejecución en WebGPU.
- Preservación del patrimonio oral: digitalización de ślokas con prosodia métrica correcta para archivos y bibliotecas, usando el banco de 18 *vṛttas* para mantener la fidelidad rítmica.
- Herramientas de accesibilidad para textos litúrgicos: conversión de pasajes sánscritos a audio en el navegador para usuarios con dificultades de lectura.
- Aplicaciones sin conexión: al ejecutarse íntegramente en el cliente con 237 MB de pesos, funciona en entornos con conectividad limitada una vez cargados los artefactos.
- Investigación en TTS de bajos recursos: el pipeline de flow matching cuantizado a uint8 sirve como referencia para estudiar la viabilidad de modelos de audio en WebGPU.
- Demostraciones interactivas en Hugging Face Spaces: el modelo ya se publica como Space, lo que facilita su uso como componente en prototipos de síntesis multiescritura del sur de Asia.
- Generación de material didáctico multilingüe: al cubrir seis sistemas de escritura, permite producir audio de apoyo para cursos de lenguas clásicas índicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de fidelidad de cuantización: similitud coseno de 0,9999 del DiT cuantizado respecto a FP32 y cabeza de fase y magnitud del vocoder en FP32 exacto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos suman aproximadamente 237 MB, por lo que la huella de memoria es reducida y compatible con GPUs integradas y discretas de gama baja.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (por ejemplo, integradas de Intel, AMD o Apple Silicon); no se documentan requisitos de A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: sí, el diseño está orientado a ejecución en navegador sobre hardware de consumo.
- Opciones de despliegue: ONNX Runtime Web con WebGPU y WASM SIMD; también es posible ejecutarlo con ONNX Runtime nativo, aunque la model card se centra en el despliegue web.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los sistemas TTS multilingües de propósito general no cubren la prosodia métrica sánscrita ni el despliegue en navegador con este tamaño, pero no se aportan datos de benchmarks que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Vāgdhenu (este) | no disponible (237 MB q8) | no disponible | MIT | Navegador (WebGPU/WASM) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en sánscrito y lenguas del sur de Asia; no se documenta su comportamiento en castellano ni en otras lenguas.
- No se han publicado evaluaciones de sesgos, alucinación o robustez ante entradas fuera de dominio.
- La prosodia depende del banco de 18 *vṛttas*; métricas no incluidas pueden producir una recitación menos fiel.
- El procesamiento por hemistiquio limita la generación a unidades de verso y no se documenta el manejo de textos en prosa.
- El rendimiento real depende de la implementación de WebGPU del navegador; en equipos sin soporte, la ruta WASM SIMD puede ser considerablemente más lenta.
- Aunque la licencia es MIT, conviene verificar los términos de los datos de entrenamiento originales del proyecto de IISc Bengaluru antes de un uso comercial a gran escala.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía limitada.

## Enlaces

- Hugging Face: https://huggingface.co/gnumanth/sanskrit-tts-web
- Space interactivo: https://huggingface.co/spaces/gnumanth/sanskrit-tts-web
- Aplicación web: https://h3manth.com/ai/sanskrit-tts/
- Demo en GitHub Pages: https://hemanth.github.io/sanskrit-tts-web/
- Código fuente: https://github.com/hemanth/sanskrit-tts-web
- Investigación original (IISc Bengaluru): https://huggingface.co/spaces/prathoshap/vagdhenu
