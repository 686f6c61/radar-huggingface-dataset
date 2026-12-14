# MabdelHafiz/bedroomtapes-decoder-coreml

## Resumen

`bedroomtapes-decoder-coreml` es una conversión a Core ML del decodificador espectral (`SpecDecoder`) del modelo de generación de audio ACE Music v1 Flash, desarrollado originalmente por TimeDomain, Inc. No se trata de un modelo de lenguaje ni de un modelo generativo completo, sino de un componente aislado: la red que transforma un latente de 128 canales y 128 frames en un espectro de audio estéreo. La conversión la firma MabdelHafiz para integrarla en la aplicación Bedroom Tapes, y el repositorio ocupa 0,4 GB.

El artefacto es un `Decoder.mlpackage` en float16 pensado para ejecutarse en el Neural Engine de Apple. Los pesos provienen de `decoder/weights.safetensors` del modelo original y solo se han convertido de float32 a float16 y reorganizado para Core ML; no ha habido reentrenamiento. La salida es un tensor `spectrum` de forma `[2, 2, 512, 2048]` (canales izquierdo/derecho, parte real/imaginaria, tiempo y frecuencia sin el bin de Nyquist), y la STFT inversa (Hann de 4096 puntos, hop de 480, centrada) no está incluida en el paquete.

Su relevancia es acotada pero concreta: permite ejecutar localmente en hardware Apple la etapa de decodificación de audio de ACE Music v1 Flash sin depender de GPU ni de servicios en la nube, a costa de asumir la licencia comunitaria del modelo original. Para cualquiera que quiera reconstruir el pipeline completo hace falta el resto de componentes del modelo base, que no se distribuyen aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de decodificacion espectral (`SpecDecoder`) del decodificador de audio de ACE Music v1 Flash; no se detalla la topologia interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de latente `[1, 128, 128]` (canales, frames) |
| Tipos de cuantizacion | float16 (conversion desde float32); no se ofrecen otras variantes |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | ACE Music v1 Flash Community License Agreement (TimeDomain, Inc., 2026) |
| Formato de pesos | Core ML (`Decoder.mlpackage`) |
| Entrada | `latent` `[1, 128, 128]` |
| Salida | `spectrum` `[2, 2, 512, 2048]` (L/R, real/imag, tiempo, frecuencia sin Nyquist) |
| STFT inversa incluida | no (Hann 4096, hop 480, centrada) |
| Tamano del repo | 0,4 GB |
| Herramienta de conversion | `tools/coreml/convert_decoder.py` (PyTorch 2.7, coremltools 9) |

## Arquitectura y entrenamiento

El paquete contiene únicamente el decodificador espectral de ACE Music v1 Flash, es decir, la subred que convierte latentes en espectrogramas complejos estéreo. La model card no describe la topología interna (número de capas, tipo de bloques, mecanismos de atención), por lo que no es posible detallar la arquitectura más allá de su función: mapear un tensor `[1, 128, 128]` a un espectro `[2, 2, 512, 2048]`. No hay información sobre el entrenamiento del modelo original en la documentación proporcionada.

La única intervención técnica documentada es la conversión: los pesos pasan de float32 a float16 y se reorganiza su layout para Core ML, sin reentrenamiento. Según el autor, el cambio a float16 desplaza la salida de la red aproximadamente un 0,3 % en RMS, precisión que el modelo de referencia ya emplea en GPU. La STFT inversa necesaria para obtener la forma de onda final queda fuera del paquete y debe implementarse aparte.

## Capacidades

- Decodificación de latentes de audio a espectros estéreo complejos (parte real e imaginaria) en un único paso de 128 frames.
- Ejecución en el Neural Engine de Apple mediante Core ML, con pesos en float16.
- Integración en pipelines de generación musical o de audio que ya dispongan del resto de etapas de ACE Music v1 Flash (codificador, modelo generativo y STFT inversa).
- No incluye generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un componente de audio).
- No incorpora modo thinking, ni visión, ni audio de entrada.

## Casos de uso

- Síntesis musical local en apps de Apple: el paquete decodifica latentes en espectros que, tras aplicar la STFT inversa, producen audio estéreo; encaja en una app tipo Bedroom Tapes que quiera generar música sin enviar datos a la nube.
- Prototipado de pipelines de generación de audio en macOS/iOS: sirve para validar la etapa de decodificación con el modelo original antes de invertir en infraestructura GPU.
- Investigación sobre despliegue en Neural Engine: permite medir el impacto de la cuantización a float16 (≈0,3 % RMS) en la calidad de audio final frente a la referencia en float32.
- Aplicaciones de edición musical offline: al ejecutarse en hardware Apple, se puede integrar en herramientas de escritorio que necesiten decodificar lotes de latentes sin conexión.
- Evaluación comparativa de backends: útil para contrastar latencia y consumo energético de Core ML frente a PyTorch o vLLM-like en el mismo hardware.
- Integración en demos y pruebas de concepto de audio generativo: al ser un artefacto pequeño (0,4 GB) y autocontenido, simplifica la distribución de la etapa de decodificación en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para el Neural Engine de Apple, no para GPU discreta.
- GPU recomendadas: no aplica; el destino es Apple Silicon (M-series) o el Neural Engine de dispositivos iOS/iPadOS compatibles.
- Cabe en hardware de consumo: sí, en equipos Apple con Neural Engine; no se especifican requisitos mínimos de memoria unificada.
- Opciones de despliegue: Core ML (framework nativo de Apple); no hay versiones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el paquete no incluye la STFT inversa, por lo que el coste de esa etapa debe añadirse al pipeline.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros decodificadores de audio convertidos a Core ML ni de alternativas comparables en la misma categoría (decodificación espectral de latentes de audio), por lo que no es posible establecer una comparación con cifras verificables.

## Limitaciones y advertencias

- No es un modelo completo: solo contiene el decodificador espectral; sin el resto de ACE Music v1 Flash y sin la STFT inversa no produce audio.
- La licencia ACE Music v1 Flash Community License Agreement impone condiciones específicas para uso comercial; hay que revisar `LICENSE` y `NOTICE` antes de distribuirlo o integrarlo en un producto.
- La cuantización a float16 introduce una desviación de aproximadamente 0,3 % RMS respecto a la referencia en float32.
- Al ser una conversión sin reentrenamiento, hereda cualquier sesgo o limitación del modelo original, que no se documenta en esta ficha.
- No se especifican idiomas ni dominios musicales soportados.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de artefactos o degradación en la señal de audio generada.
- Dependencia de hardware Apple: no es portable a GPU NVIDIA/AMD ni a CPU genérica sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Fecha de creación y actualización del repositorio (2026-12-14) posterior a la licencia (2026), lo que conviene verificar junto al autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MabdelHafiz/bedroomtapes-decoder-coreml
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
- Aviso legal: archivo `NOTICE` dentro del repositorio de Hugging Face
