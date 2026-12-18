# KhiGemma/KabyleTTS-Suite

## Resumen

KabyleTTS-Suite es un repositorio de ingenieria de extremo a extremo para sintesis de voz en kabyle (taqbaylit), publicado por el usuario KhiGemma en Hugging Face. No es un unico modelo, sino un conjunto de herramientas y modelos que incluye un arnes de evaluacion (KabyleTTS-Bench), un modelo de clonacion de voz zero-shot basado en flow-matching (F5-TTS-Kabyle, ~300M parametros DiT) y un modelo TTS ligero multi-hablante para edge (Kabyle-Matcha-ONNX, ~28M-35M parametros) exportado a ONNX en FP32 e INT8.

El proyecto aborda la escasez de recursos TTS de calidad para el idioma kabyle, entrenando sobre Mozilla Common Voice 28.0 Kabyle (licencia CC0-1.0) y ofreciendo un benchmark congelado con metricas CER, WER, SIM-O, UTMOS, RTF, VRAM y tamano. Es relevante para desarrolladores e investigadores interesados en TTS de bajos recursos, despliegue en dispositivos edge y evaluacion reproducible de sistemas de voz.

La ficha se basa exclusivamente en la model card proporcionada; no hay datos de descargas, licencia del repositorio ni resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS-Kabyle: flow-matching con DiT (~300M); Kabyle-Matcha-ONNX: OT-CFM + vocoder Vocos 24 kHz (~28M-35M) |
| Parametros totales | ~300M (F5-TTS-Kabyle); ~28M-35M (Kabyle-Matcha-ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 e INT8 (ONNX) para Kabyle-Matcha; no disponible para F5-TTS-Kabyle |
| Idiomas soportados | Kabyle (taqbaylit) |
| Licencia | No disponible para el repositorio; datos de entrenamiento Common Voice 28.0 Kabyle bajo CC0-1.0 |
| Formato de pesos | ONNX (FP32 e INT8) para Kabyle-Matcha; no disponible para F5-TTS-Kabyle |

## Arquitectura y entrenamiento

F5-TTS-Kabyle emplea una arquitectura de flow-matching con un transformer DiT de aproximadamente 300M parametros, orientada a clonacion de voz zero-shot. Se entrena sobre Mozilla Common Voice 28.0 Kabyle, con aislamiento estricto de `test.tsv` para evitar fuga de datos entre entrenamiento y evaluacion. El pipeline de curacion (`01_curate_cv28_kabyle.py`) permite descargar el corpus via la API de Mozilla Data Collective o usar un directorio ya extraido.

Kabyle-Matcha-ONNX es un modelo TTS multi-hablante ligero (~28M-35M parametros) basado en OT-CFM (optimal transport conditional flow matching) con vocoder Vocos a 24 kHz, disenado para despliegue edge. Se exporta a ONNX en FP32 e INT8 mediante `export_onnx_edge.py`, con verificacion de paridad y medicion de RTF en CPU. El repositorio incluye scripts de entrenamiento para ambos modelos (`train_f5_kabyle.py`, `train_edge_kabyle.py`) y soporte para ejecucion remota en Google Colab con `colab-cli` en L4/A100 con bf16. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Sintesis de voz en kabyle (taqbaylit) con dos variantes: clonacion de voz zero-shot (F5-TTS-Kabyle) y TTS multi-hablante ligero (Kabyle-Matcha-ONNX).
- Clonacion de voz zero-shot con F5-TTS-Kabyle a partir de audio de referencia.
- TTS multi-hablante con Kabyle-Matcha-ONNX, exportado a ONNX FP32 e INT8 para inferencia en CPU y edge.
- Evaluacion reproducible mediante KabyleTTS-Bench con metricas CER, WER, SIM-O, UTMOS, RTF, VRAM y tamano del modelo.
- Benchmark congelado con prompts limpios y adversariales en kabyle.
- Ejecucion local en Windows/PowerShell y remota en Google Colab (L4/A100, bf16).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo thinking.

## Casos de uso

- Clonacion de voz para locucion en kabyle: F5-TTS-Kabyle permite generar voz sintetica a partir de una muestra de referencia, util para doblaje o audiolibros en un idioma con pocos recursos TTS.
- Despliegue en dispositivos edge: Kabyle-Matcha-ONNX en INT8 (~28M-35M parametros) cabe en hardware modesto y permite TTS en tiempo real en CPU, adecuado para aplicaciones moviles o embebidas.
- Evaluacion comparativa de sistemas TTS en kabyle: KabyleTTS-Bench ofrece un arnes congelado con CER, WER, SIM-O, UTMOS y RTF para comparar modelos como `facebook/mms-tts-kab`, `agbalu/Matoub-82M`, `boffire/kabyle-piper-22khz` y `k2-fsa/OmniVoice`.
- Accesibilidad para hablantes de kabyle: generacion de voz sintetica para lectores de pantalla y sistemas de accesibilidad en un idioma con soporte limitado en TTS comerciales.
- Investigacion en TTS de bajos recursos: el pipeline de curacion de Common Voice 28.0 Kabyle con aislamiento estricto de test permite reproducir experimentos y evitar fuga de datos.
- Integracion en pipelines de CI/CD de voz: los scripts de exportacion ONNX con verificacion de paridad y medicion de RTF en CPU facilitan la validacion automatica de modelos antes de despliegue.
- Generacion de contenido educativo en kabyle: sintesis de voz para materiales didacticos y cursos en linea en taqbaylit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el arnes KabyleTTS-Bench con metricas CER, WER, SIM-O, UTMOS, RTF, VRAM y tamano, pero no se proporcionan valores numericos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. F5-TTS-Kabyle (~300M parametros) se entrena en Google Colab con GPU L4 o A100 en bf16; Kabyle-Matcha-ONNX (~28M-35M) esta disenado para inferencia en CPU (se mide RTF en CPU durante la exportacion).
- GPU recomendadas: L4 y A100 para entrenamiento de F5-TTS-Kabyle segun la model card; no se especifican GPUs de consumo para inferencia.
- Cabe en GPU de consumo: no disponible; Kabyle-Matcha-ONNX en INT8 esta orientado a edge y CPU, lo que sugiere que cabe en hardware de consumo, pero no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime para Kabyle-Matcha-ONNX (FP32 e INT8); Google Colab con `colab-cli` para entrenamiento remoto; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponible; el repositorio mide RTF en CPU para Kabyle-Matcha-ONNX pero no se publican valores.

## Comparativa con modelos similares

La model card menciona modelos comparables que se evaluan en KabyleTTS-Bench, pero no se proporcionan sus especificaciones ni resultados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| F5-TTS-Kabyle (este repo) | ~300M | No disponible | No disponible | No disponible | Hugging Face |
| Kabyle-Matcha-ONNX (este repo) | ~28M-35M | No disponible | No disponible | No disponible | Hugging Face |
| facebook/mms-tts-kab | No disponible | No disponible | No disponible | No disponible | Mencionado en bench |
| agbalu/Matoub-82M | No disponible | No disponible | No disponible | No disponible | Mencionado en bench |
| boffire/kabyle-piper-22khz | No disponible | No disponible | No disponible | No disponible | Mencionado en bench |
| k2-fsa/OmniVoice | No disponible | No disponible | No disponible | No disponible | Mencionado en bench |

## Limitaciones y advertencias

- La licencia del repositorio no esta disponible; debe verificarse antes de uso comercial. Los datos de entrenamiento (Common Voice 28.0 Kabyle) son CC0-1.0, pero la licencia de los pesos no se especifica.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real frente a alternativas no puede verificarse con los datos disponibles.
- El ambito linguistico se limita al kabyle (taqbaylit); no se documenta soporte multilingue.
- El riesgo de alucinacion en TTS se manifiesta como pronunciacion incorrecta o artefactos de audio; no se documentan tasas de error.
- F5-TTS-Kabyle requiere audio de referencia para clonacion zero-shot; la calidad depende de la muestra proporcionada.
- Kabyle-Matcha-ONNX en INT8 puede degradar la calidad respecto a FP32; el repositorio incluye verificacion de paridad pero no se publican metricas de la perdida.
- El pipeline esta orientado a Windows/PowerShell y Google Colab; no se documenta soporte para otros entornos.
- No se especifican requisitos de hardware minimos ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/KhiGemma/KabyleTTS-Suite
- Mozilla Common Voice 28.0 Kabyle (dataset de entrenamiento, CC0-1.0): no se proporciona URL directa en la model card
- Mozilla Data Collective API: no se proporciona URL directa en la model card
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
