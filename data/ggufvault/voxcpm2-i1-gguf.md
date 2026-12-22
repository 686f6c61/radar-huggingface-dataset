# ggufvault/VoxCPM2-i1-GGUF

## Resumen

VoxCPM2-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base openbmb/VoxCPM2, publicado por ggufvault el 13 de diciembre de 2026. El modelo base está orientado a síntesis de voz (text-to-speech) multilingüe con capacidades de clonación de voz y diseño de voz, combinando un componente de difusión con un pipeline de generación de audio. El repositorio ofrece tres cuantizaciones no lineales con calibración iMatrix (IQ4_NL, IQ4_XS e IQ3_M) pensadas para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite ejecutar un modelo de TTS multilingüe de 2,29B parámetros en hardware de consumo, con ficheros de entre 0,75 GB y 0,91 GB. El modelo soporta ocho idiomas (chino, inglés, árabe, birmano, danés, neerlandés, finés y francés) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Los metadatos del Hub indican 1.471.744.128 parámetros de pesos completos, mientras que la model card declara 2,29B, una discrepancia que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base combina difusión y generación de audio; la model card no detalla la arquitectura interna) |
| Parametros totales | 2,29B según la model card; 1.471.744.128 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecución usan `-c 8192` |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); cuantizaciones K-quant estándar disponibles en repositorio separado |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base openbmb/VoxCPM2. Los tags indican que se trata de un modelo de difusión aplicado a audio y text-to-speech, con capacidades de clonación de voz y diseño de voz. El pipeline declarado en el Hub es `text-generation`, aunque las etiquetas describen una tarea de TTS.

El proceso de cuantización de ggufvault utiliza calibración iMatrix con el corpus `bartowski_v6` (mezcla híbrida de chat, herramientas, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplean 40 chunks de 512 tokens (~20.480 tokens de calibración) y protección de tensores de salida/embedding en Q8_0. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en ocho idiomas: chino, inglés, árabe, birmano, danés, neerlandés, finés y francés.
- Clonación de voz (voice cloning) según los tags del repositorio.
- Diseño de voz (voice design) según los tags del repositorio.
- Generación de audio mediante componente de difusión.
- Plantilla de chat ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`, compatible con `--jinja`.
- Compatibilidad con endpoints y despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni modo de pensamiento en la información disponible.

## Casos de uso

- Síntesis de voz local en aplicaciones de escritorio: el modelo puede ejecutarse con Ollama o llama.cpp en equipos con ~1,5 GB de VRAM/RAM, permitiendo generar audio sin depender de servicios en la nube.
- Clonación de voz para accesibilidad: con las capacidades de voice cloning declaradas, se puede generar voz personalizada para usuarios con dificultades del habla, siempre que se cumplan las obligaciones legales y éticas sobre consentimiento.
- Diseño de voz para personajes en videojuegos o audiolibros: la función de voice design permite crear voces sintéticas para narración en los ocho idiomas soportados.
- Integración en pipelines de generación de contenido multilingüe: el soporte de ocho idiomas (incluidos árabe, birmano y finés) permite producir locuciones para mercados con poca cobertura de TTS comercial.
- Prototipado de asistentes conversacionales con salida de voz: la plantilla ChatML y la compatibilidad con servidores OpenAI (llama-server) facilitan integrar el modelo en aplicaciones conversacionales existentes.
- Despliegue en entornos con recursos limitados: la cuantización IQ3_M (0,75 GB) permite ejecutar el modelo en GPUs de consumo con 4 GB de VRAM o incluso en CPU, útil para demos y pruebas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles (IQ4_NL, IQ4_XS, IQ3_M) que permiten medir el compromiso entre calidad de audio y tamaño en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~1,5 GB para IQ4_NL e IQ4_XS; ~1,4 GB para IQ3_M.
- Tamaño de fichero: 0,91 GB (IQ4_NL), 0,87 GB (IQ4_XS), 0,75 GB (IQ3_M).
- Cabe en GPUs de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) y en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Ejemplos de la model card: `llama serve -hf ggufvault/VoxCPM2-i1-GGUF:IQ4_XS -ngl 99 -fa auto --jinja` y `ollama run hf.co/ggufvault/VoxCPM2-i1-GGUF:IQ4_XS`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base openbmb/VoxCPM2 sería la referencia directa, pero no se han incluido datos de otros sistemas TTS para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinación; al ser un modelo de TTS, el riesgo principal es la generación de audio incorrecto o artefactos, no de texto.
- Los metadatos del Hub (1.471.744.128 parámetros) y la model card (2,29B) no coinciden; conviene verificar el tamaño real antes de planificar recursos.
- La longitud de contexto no está especificada; los ejemplos usan 8192 tokens, pero no se garantiza que sea el máximo soportado.
- El pipeline declarado es `text-generation` aunque las etiquetas indican TTS; la integración con herramientas que esperan un modelo de texto puede requerir configuración adicional.
- Las cuantizaciones IQ3_M e IQ4_XS reducen la precisión; para producción con requisitos de calidad de audio conviene evaluar IQ4_NL o las K-quant estándar del repositorio separado.
- La clonación de voz y el diseño de voz plantean riesgos de uso indebido (suplantación, deepfakes); es responsabilidad del usuario cumplir la normativa aplicable y obtener consentimiento.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar avisos de copyright y licencia.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no asumir que el modelo las soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ3_M.gguf
