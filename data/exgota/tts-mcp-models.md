# exgota/tts-mcp-models

## Resumen

`exgota/tts-mcp-models` es un paquete de modelos Core ML derivados de Kokoro-82M, un modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros desarrollado originalmente por hexgrad. Este repositorio no contiene pesos nuevos ni un modelo entrenado desde cero: es una conversión y troceado del modelo base en varios submodelos compilados para ejecutarse de forma nativa en Apple Silicon, tanto en CPU como en la Neural Engine, mediante Core ML.

El paquete está pensado como dependencia del proyecto `tts-mcp`, una herramienta de línea de comandos que expone TTS mediante el protocolo MCP (Model Context Protocol). El instalador de `tts-mcp` descarga estos ficheros y verifica cada uno contra un manifiesto SHA-256, de modo que cualquier alteración de los binarios provoca el fallo de la instalación en lugar de su carga.

Su relevancia es acotada pero concreta: permite ejecutar un modelo TTS de calidad razonable de forma totalmente local en Macs con Apple Silicon, sin dependencias de Python en tiempo de inferencia y aprovechando la Neural Engine para el decoder y el vocoder. La licencia Apache-2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (arquitectura neuronal TTS del modelo base), exportada y troceada en submodelos Core ML: front/back de duración, front/back de pitch, decoder pre y vocoder plegado por buckets temporales |
| Parámetros totales | 82 M (modelo base Kokoro-82M); el desglose por submodelo no está disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS); formas fijas de 32, 64 y 128 tokens para duración; 80, 120 y 280 frames para pitch; buckets de 2, 3 y 7 s para decoder y vocoder |
| Tipos de cuantización | no es cuantización de pesos: se usan precisiones FP32 (front de duración y pitch) y FP16 (back de duración, decoder pre y generadores) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc` / paquete Core ML), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M, un modelo TTS de 82 millones de parámetros. Este repositorio no reentrena ni afina el modelo: toma los pesos de `hexgrad/Kokoro-82M` y los convierte a Core ML mediante los exportadores de `mattmireles/kokoro-coreml` en la revisión `034f7741bf938fd6b4b9c75c22bc72cd795f908a`. La conversión se realiza con el script `Scripts/model_export/export_models.sh` del repositorio `tts-mcp`, que fija cada entrada por hash.

La innovación técnica aquí no está en el entrenamiento sino en el despliegue: el modelo se parte en submodelos especializados (duración, pitch, decoder y vocoder) con formas fijas y se asignan a distintos motores de cómputo. Los módulos de duración y pitch corren en CPU (FP32 el front, FP16 el back), mientras que el decoder pre y los generadores del vocoder plegado se ejecutan en la Neural Engine en FP16. El vocoder se pliega por buckets de 2, 3 y 7 segundos, y se incluye un conversor grafema-a-fonema de respaldo en `g2p/` para palabras fuera del léxico. La fidelidad frente al modelo PyTorch FP32, medida como relación señal-ruido agrupada sobre 65 clips, es de 42,5 dB, con un peor clip de 37,2 dB.

## Capacidades

- Síntesis de voz a partir de texto en inglés, con cuatro voces incluidas: `af_heart`, `af_bella`, `am_adam` y `bf_emma`.
- Ejecución local en Apple Silicon con aceleración por Neural Engine en decoder y vocoder.
- Conversión grafema-a-fonema de respaldo para palabras que no aparecen en el léxico.
- Integración con el servidor MCP `tts-mcp`, que expone la síntesis como herramienta para agentes y asistentes.
- Verificación de integridad de los binarios mediante manifiesto SHA-256 en la instalación.
- No soporta tool calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Lectura de respuestas de agentes en local: un asistente basado en MCP puede invocar `tts-mcp` para convertir sus respuestas de texto en audio sin enviar datos a servicios en la nube, gracias a que todo el pipeline corre en el Mac del usuario.
- Accesibilidad en herramientas de desarrollo: integración en editores o terminales para leer en voz alta documentación, mensajes de error o resultados de tests, aprovechando la baja latencia de la Neural Engine en clips cortos (buckets de 2 s).
- Narración de contenido en aplicaciones macOS: generación de audio para artículos, notas o resúmenes dentro de una app nativa, usando las voces `af_heart` y `am_adam` según el registro deseado.
- Pruebas automatizadas de interfaces de voz: generación de clips de referencia con voces fijas para validar pipelines de ASR o de detección de voz en CI, con la ventaja de que la salida es determinista y local.
- Prototipado de asistentes conversacionales sin conexión: entornos con requisitos de privacidad o sin red pueden desplegar el paquete junto a `tts-mcp` para obtener respuestas habladas sin depender de APIs externas.
- Generación de audiolibros o podcasts de borrador: síntesis de textos largos troceados en fragmentos que encajan en los buckets de 3 y 7 segundos del vocoder, con calidad suficiente para revisión interna antes de una locución profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es la relación señal-ruido frente al modelo PyTorch FP32: 42,5 dB agrupada sobre 65 clips, con un mínimo de 37,2 dB en el peor clip.

## Requisitos de hardware

- Plataforma obligatoria: macOS 15 o posterior sobre Apple Silicon (M1 o superior). No funciona en Intel ni en otros sistemas operativos.
- VRAM: no aplica; el modelo usa memoria unificada del SoC. El repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida.
- Aceleración: decoder y vocoder en Neural Engine; módulos de duración y pitch en CPU.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas, al ser artefactos Core ML.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Despliegue: a través de `tts-mcp` (instalador que descarga y verifica los ficheros). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no ejecutan modelos Core ML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exgota/tts-mcp-models (este) | 82 M (base) | en | Core ML | Apache-2.0 | Hugging Face, requiere Apple Silicon y macOS 15+ |
| hexgrad/Kokoro-82M | 82 M | en (y otras variantes) | PyTorch (safetensors) | Apache-2.0 | Hugging Face, multiplataforma con PyTorch |
| mattmireles/kokoro-coreml | 82 M (base) | en | Core ML | Apache-2.0 | Hugging Face, origen de los exportadores y voces de este paquete |

La diferencia principal frente a Kokoro-82M original es el formato y el público objetivo: este paquete está atado a macOS y a `tts-mcp`, mientras que el modelo base puede ejecutarse en cualquier plataforma con PyTorch. Frente a `mattmireles/kokoro-coreml`, este repositorio añade el empaquetado específico para `tts-mcp`, el manifiesto SHA-256 y la estructura de carpeta que espera el instalador.

## Limitaciones y advertencias

- Solo inglés: no hay soporte de castellano ni de otros idiomas en este paquete.
- Dependencia de plataforma estricta: macOS 15 o superior y Apple Silicon; inutilizable en Linux, Windows o Macs Intel.
- Formas fijas: las entradas deben encajar en los tamaños predefinidos (32, 64, 128 tokens; 80, 120, 280 frames; buckets de 2, 3 y 7 s), lo que limita la flexibilidad frente a una implementación dinámica.
- Riesgo de alucinación y errores de pronunciación: como todo TTS, puede generar prosodia incorrecta o pronunciaciones erróneas, especialmente en palabras fuera del léxico cubiertas solo por el conversor grafema-a-fonema.
- Sesgos: las cuatro voces incluidas son un subconjunto pequeño y no representan diversidad de acentos o registros; no hay información sobre sesgos demográficos en la model card.
- Integridad: cualquier modificación de los binarios hace fallar la instalación por el manifiesto SHA-256; no se pueden sustituir ficheros sin actualizar dicho manifiesto.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribución de Kokoro-82M y de los exportadores de `mattmireles/kokoro-coreml`.
- Sin benchmarks publicados de calidad perceptual (MOS) ni de latencia, lo que dificulta comparar su rendimiento real frente a otras alternativas TTS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exgota/tts-mcp-models
- Proyecto tts-mcp: https://github.com/exgota/tts-mcp
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Exportadores Core ML de referencia: https://huggingface.co/mattmireles/kokoro-coreml
