# KuroiSenko/irodori-v5-small-pdd4-webgpu

## Resumen

Irodori-TTS v5 Small (4 pasos) es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por dena-ai, empaquetado por el usuario KuroiSenko en formato ONNX y con shaders propios para WebGPU. El modelo original es un sistema TTS basado en difusión que incorpora un predictor de duración, un codificador de texto, un codificador de estilo y un decodificador de audio, y permite generar voz a partir de texto con solo 4 pasos de difusión (PDD-4step), lo que reduce significativamente el coste computacional frente a modelos de difusión de decenas de pasos.

Esta versión concreta es una cuantización de pesos a 8 bits (simétrica, con una escala por bloque de 32) del modelo base `dena-ai/Irodori-TTS-v5-Small-PDD-4step`, dispuesta en un layout específico para shaders WebGPU propios del autor del paquete. El repositorio incluye además un modelo ONNX (`irodori_clip_enc_nbits8.onnx`) para extraer características de hablante a partir de un clip de voz mediante ONNX Runtime. Es relevante porque permite ejecutar TTS japonés de calidad en navegador o entornos WebGPU sin depender de PyTorch ni de la librería transformers.

El modelo está pensado para desarrolladores que necesitan inferencia TTS en cliente (web, Electron, aplicaciones ligeras) con un footprint reducido (repositorio de 1,4 GB) y licencia MIT, aunque su uso queda restringido al idioma japonés y a un formato de pesos no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en difusion con codificador de texto, codificador de estilo, predictor de duracion y decodificador de audio; empaquetado para WebGPU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits simetrica con una escala por bloque de 32 (pesos); ONNX para el codificador de voz |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | `.bin` con metadatos en `.json` (layout propio para WebGPU) y `.onnx` para el codificador de hablante; no compatible con transformers |

## Arquitectura y entrenamiento

El modelo base `dena-ai/Irodori-TTS-v5-Small-PDD-4step` es un sistema de síntesis de voz por difusión que descompone el pipeline en cuatro componentes: un codificador de texto (con el tokenizador de `sbintuitions/modernbert-ja-310m`), un codificador de estilo (que extrae características de hablante a partir de un clip de audio, en este paquete mediante ONNX Runtime), un modelo de difusión con predictor de duración y un decodificador de audio. La variante "PDD-4step" indica que la generación se realiza en solo 4 pasos de difusión, lo que reduce la latencia frente a esquemas de muestreo más largos.

Esta versión de KuroiSenko no reentrena el modelo: cuantiza los pesos del modelo base a 8 bits simétricos con una escala por bloque de 32 y los reorganiza en un layout que leen sus propios shaders WebGPU. Cada archivo `.json` describe los tensores contenidos en el `.bin` correspondiente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto.
- Control de estilo de voz mediante un clip de audio de referencia, procesado con el codificador ONNX (`irodori_clip_enc_nbits8.onnx`).
- Predicción de duración y generación en 4 pasos de difusión.
- Ejecución en WebGPU mediante shaders propios, sin dependencia de transformers.
- Inferencia del codificador de hablante mediante ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada libre ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz en navegador: el paquete está diseñado para WebGPU, por lo que puede integrarse en aplicaciones web que generen audio japonés en el cliente sin servidor backend, aprovechando el formato de pesos y los shaders incluidos.
- Clonación ligera de estilo de voz: el codificador ONNX extrae características de hablante de un clip corto, permitiendo generar locuciones con un timbre de referencia en aplicaciones de doblaje o avatares.
- Lectura de contenidos en japonés: integración en lectores de artículos, subtítulos o interfaces de accesibilidad que conviertan texto japonés en audio con baja latencia gracias a los 4 pasos de difusión.
- Asistentes de voz embebidos: despliegue en aplicaciones de escritorio o dispositivos con GPU compatible con WebGPU que necesiten TTS local sin conexión a la nube.
- Prototipado de interfaces conversacionales: generación rápida de locuciones de prueba en japonés para demos de chatbots o videojuegos, con licencia MIT que facilita su redistribución.
- Generación de audio para contenido educativo: producción de narraciones en japonés a partir de apuntes o guiones, controlando el estilo mediante clips de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 1,4 GB, por lo que la inferencia con pesos de 8 bits debería requerir del orden de 1-2 GB de memoria, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores basados en Chromium, Firefox reciente) o entorno con ONNX Runtime para el codificador de hablante; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y la cuantización a 8 bits, pero no se confirma en la documentación.
- Opciones de despliegue: WebGPU con shaders propios del autor y ONNX Runtime para el codificador de voz; no es compatible con transformers, y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseño de 4 pasos de difusión sugiere baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `dena-ai/Irodori-TTS-v5-Small-PDD-4step` es la alternativa directa (mismo modelo sin cuantizar ni empaquetar para WebGPU), pero no se conocen sus cifras de rendimiento ni las de otros TTS japoneses comparables en este contexto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KuroiSenko/irodori-v5-small-pdd4-webgpu | no disponible | no disponible | no disponible | MIT | Hugging Face (ONNX + WebGPU) |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros TTS japoneses | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües documentadas.
- Los pesos están en un layout propio para shaders WebGPU del autor y no son compatibles con transformers, lo que limita su uso fuera de ese entorno.
- La cuantización a 8 bits con una escala por bloque de 32 puede introducir degradación de calidad frente al modelo base; no se documenta una evaluación comparativa.
- No se dispone de información sobre sesgos, riesgo de alucinación (en TTS, errores de pronunciación o prosodia) ni evaluación de calidad subjetiva (MOS).
- La licencia MIT del paquete no necesariamente cubre las condiciones del modelo base `dena-ai/Irodori-TTS-v5-Small-PDD-4step`; conviene verificar la licencia del modelo original antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan requisitos mínimos de hardware ni cifras de latencia, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/KuroiSenko/irodori-v5-small-pdd4-webgpu
- Modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Tokenizador referenciado: https://huggingface.co/sbintuitions/modernbert-ja-310m
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
