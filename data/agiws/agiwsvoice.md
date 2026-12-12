# agiws/AGIWSVoice

## Resumen

AGIWSVoice es un motor de síntesis de voz (TTS) y conversión de voz orientado a investigación, publicado por el usuario agiws en Hugging Face bajo licencia Apache 2.0. No es un modelo generativo completo, sino una infraestructura alrededor de un único decodificador de audio: un latente de forma `[T, 256]` a 25 fps se mapea a audio de 24 kHz mediante un decodificador DAC. El proyecto descarta deliberadamente el backbone Qwen3 y los codebooks discretos de OmniVoice y conserva solo el decodificador, generando y editando el latente con herramientas propias.

La propuesta técnica central es la inversión del decodificador: dado audio real, se obtiene el latente que lo explica, lo que habilita detección de artefactos por residuo, clonación de voz sin encoder de hablante, conversión voz a voz, control de prosodia mediante direcciones de sensibilidad y complementos para ASR. El repositorio (2,5 GB) incluye código de librería, scripts, tests y documentación interna, y depende de los repositorios `agiws/OmniVoice-0.6B`, su copia GGUF y `agiws/NeuralQuant`.

Es relevante ahora porque plantea un enfoque alternativo a los TTS neuronales convencionales: en lugar de entrenar un modelo texto-a-audio de extremo a extremo, separa la representación latente del decodificador y explota la invertibilidad de este último para tareas de análisis y edición. El soporte declarado de idiomas se limita a inglés y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador DAC sobre latente `[T, 256]` a 25 fps; sin backbone generativo propio (el de OmniVoice, Qwen3, no se usa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; el latente es una secuencia temporal `T` a 25 fps) |
| Tipos de cuantizacion | Copia GGUF de los pesos del códec (variante Q8 en `agiws/OmniVoice-0.6B-Q8-GGUF-llama.cpp`); módulos cuantizados vía `agiws/NeuralQuant` en fases posteriores |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint original del decodificador) y GGUF (copia de verificación cruzada) |

## Arquitectura y entrenamiento

El sistema se organiza en torno a un decodificador DAC que transforma un latente `[T, 256]` muestreado a 25 fps en audio a 24 kHz. La entrada al latente se construye a partir de fonemas, duraciones y curvas de F0 y energía, o bien por inversión de audio real. El pipeline de referencia expone los bloques de forma individual: dequantización RVQ, `fc2` (1024 a 256), `conv1`, bloques del decodificador y `conv2`, además del encoder DAC, HuBERT y el cuantizador en el lado de entrada. Esto permite ejecutar pasos forward y backward a través de un bloque aislado o del pipeline completo.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el proyecto se presenta como investigación e ingeniería sobre pesos de decodificador procedentes del checkpoint original de OmniVoice. La innovación destacable es la inversión del decodificador y el uso del residuo `audio - decode(latent)` como señal no supervisada, junto con direcciones de sensibilidad `d(F0, energy) / d(latent)` para edición contrafactual de prosodia. El autor justifica no usar el backbone de OmniVoice porque es bidireccional y ejecuta 32 pasadas MaskGIT completas por chunk (142-199 ms por paso, unos 5-6 s por chunk), lo que lo hace no streamable.

## Capacidades

- Síntesis de voz a partir de fonemas, duraciones y curvas de F0 y energía, decodificadas a 24 kHz.
- Conversión de voz (voice conversion) preservando contenido y curvas de la fuente y aplicando el timbre del hablante objetivo.
- Clonación de voz mediante el latente medio de una utterance de referencia, sin encoder de hablante dedicado.
- Detección de artefactos de audio (clics, clipping, zumbidos, dropouts, daño por compresión) mediante análisis del residuo, sin necesidad de etiquetas.
- Control de prosodia: edición de estrés y curvas mediante direcciones de sensibilidad en el espacio latente.
- Complementos para ASR: estimación de emoción a partir de coordenadas de curvas, colocación de estrés y rescoring de hipótesis de ASR externas por residuo.
- Ejecución bloque a bloque con forward y backward, útil para investigación y ajuste fino parcial.
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Investigación en representaciones latentes de audio: el pipeline expone cada bloque (RVQ, `fc2`, `conv1`, bloques DAC, `conv2`), lo que permite analizar y modificar representaciones intermedias con gradientes.
- Control de calidad de audio en pipelines de producción: el residuo `audio - decode(latent)` separa artefactos no explicados por el decodificador (clics, clipping, dropouts), sirviendo como detector automático sin etiquetado.
- Clonación de voz para doblaje o locución: extrayendo el latente medio de una referencia se obtiene el timbre sin entrenar un encoder de hablante adicional.
- Conversión voz a voz para preservar el contenido de una grabación con la identidad vocal de otro hablante, útil en postproducción y prototipado.
- Edición de prosodia en material ya grabado: las direcciones de sensibilidad permiten modificar F0 y energía y el estrés de forma contrafactual sin regrabar.
- Enriquecimiento de transcripciones ASR: añadir marcas de emoción y estrés o rescoring de hipótesis usando el residuo del decodificador.
- Prototipado de TTS en inglés y ruso con dependencias acotadas (OmniVoice-0.6B, GGUF y NeuralQuant) y pesos Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento mencionado es el del backbone descartado de OmniVoice (32 pasadas MaskGIT por chunk, 142-199 ms por paso, 5-6 s por chunk), que no corresponde a este proyecto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,5 GB y el decodificador se distribuye también en GGUF Q8, lo que sugiere un consumo moderado, pero no se confirma cifra.
- GPU recomendadas: no disponible. El autor menciona un worker de cómputo Colab T4 detrás de AGIWS Gateway para ejecuciones pesadas, lo que indica que una T4 es suficiente para las tareas de referencia.
- GPU de consumo: probablemente viable en tarjetas con suficiente VRAM para el decodificador y el encoder, pero sin cifra confirmada en la información disponible.
- Opciones de despliegue: librería `transformers` (library_name declarado), código propio en `src/agiws_voice/`, y copia GGUF compatible con llama.cpp para verificación de pesos.
- Latencia y throughput: no disponibles para este proyecto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| AGIWSVoice | Decodificador DAC + herramientas de inversión | no disponible | no aplica (latente temporal) | en, ru | Apache 2.0 | Sin backbone generativo; enfoque en análisis y edición |
| OmniVoice-0.6B | TTS completo (Qwen3 + head discreta + DAC) | 0,6B (según nombre) | no disponible | no disponible | no disponible | Backbone bidireccional, no streamable; 5-6 s por chunk |
| Alternativas TTS de extremo a extremo | TTS neuronal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Proyecto de investigación: la model card lo etiqueta explícitamente como `research`; no hay evidencia de validación en producción.
- Cobertura lingüística limitada a inglés y ruso; no se declara soporte de castellano.
- No es un modelo de texto a voz de extremo a extremo: requiere fonemas, duraciones y curvas, o audio para invertir, generados por herramientas propias no incluidas como modelo entrenado.
- Depende de repositorios externos (`agiws/OmniVoice-0.6B`, su copia GGUF y `agiws/NeuralQuant`), lo que añade fragilidad en la reproducibilidad.
- Sin benchmarks publicados: no hay métricas objetivas de calidad, naturalidad ni inteligibilidad.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al trabajar sobre latentes invertidos, la fidelidad depende del residuo y de la calidad del audio de referencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los repositorios dependientes antes de desplegar.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/agiws/AGIWSVoice
- Dependencia de referencia: https://huggingface.co/agiws/OmniVoice-0.6B
- Copia GGUF del códec: https://huggingface.co/agiws/OmniVoice-0.6B-Q8-GGUF-llama.cpp
- Módulos cuantizados: https://huggingface.co/agiws/NeuralQuant
