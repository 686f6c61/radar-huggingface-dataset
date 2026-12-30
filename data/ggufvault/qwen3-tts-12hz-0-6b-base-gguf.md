# ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF

## Resumen

`ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base, desarrollado originalmente por el equipo Qwen y convertido a GGUF por el usuario ggufvault. Se trata de un modelo orientado a texto a voz con capacidades de clonación de voz, distribuido con licencia Apache 2.0 y soporte para ocho idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso y portugués).

La relevancia de este repositorio radica en que permite ejecutar un modelo TTS de alrededor de 0,6 mil millones de parámetros en hardware local mediante llama.cpp, Ollama, LM Studio o Jan, sin necesidad de infraestructura en la nube. Los ficheros GGUF están disponibles en cuatro cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con tamaños que oscilan entre 0,45 GB y 0,65 GB, lo que facilita la inferencia en GPU de consumo.

Conviene señalar una discrepancia en los metadatos: la model card declara 915M parámetros, mientras que el Hub indica 602.341.376 parámetros para los pesos completos, y el pipeline registrado es `text-generation` pese a que el modelo es de síntesis de voz. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parametros totales | 602.341.376 según metadatos del Hub; la model card declara 915M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (0,65 GB), Q6_K (0,55 GB), Q5_K_M (0,50 GB), Q4_K_M (0,45 GB); cuantizaciones imatrix disponibles en repo separado |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), coreano (ko), alemán (de), francés (fr), ruso (ru), portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Datos adicionales relevantes: tamaño del repositorio 2,1 GB; configuración de muestreo por defecto en `generation_config.json` con temperature=0.9, top_p=1.0, top_k=50 y repetition_penalty=1.05; tokens de parada `<|im_end|>` y `<|im_start|>`; formato de prompt ChatML.

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3TTSForConditionalGeneration`, identificada como `qwen3_tts`, orientada a la generación de audio a partir de texto con soporte de clonación de voz. La denominación "12Hz" del checkpoint sugiere una tasa de muestreo de tokens de audio de 12 Hz, aunque la información proporcionada no detalla el codec ni el mecanismo de decodificación. El texto de la model card describe la arquitectura con una imagen del repositorio de Qwen, sin especificar número de capas, dimensiones de atención ni composición del dataset de entrenamiento del modelo base.

Sobre el proceso de cuantización, la model card indica que los ficheros se generaron mediante conversión estática K-Quant con llama.cpp. El corpus de calibración empleado fue `bartowski_v6` en su variante "GGUFVault v6 Hybrid", con una mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus está orientado a chat multi-turno, tool calling, razonamiento matemático y código, no a audio, por lo que las referencias a "retención de razonamiento" que aparecen en la tabla de ficheros son afirmaciones genéricas de la casa de cuantización y no mediciones del modelo TTS. No se dispone de información sobre RLHF, DPO u otros métodos de alineación empleados en el modelo base.

## Capacidades

- Síntesis de voz (texto a audio) en ocho idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso y portugués.
- Clonación de voz, según la etiqueta `voice-clone` de los metadatos del modelo.
- Empaquetado en formato ChatML, con plantilla de sistema, usuario y asistente y tokens de parada `<|im_start|>` y `<|im_end|>`.
- La model card documenta una plantilla de tool calling con `<tool_call>` y JSON de argumentos; no obstante, al tratarse de un modelo TTS heredada de un repositorio cuantizador, no se confirma que el modelo base sea realmente capaz de function calling.
- Parámetros de muestreo recomendados: temperature=0.9, top_p=1.0, top_k=50, repetition_penalty=1.05.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Audiolibros y locuciones bajo demanda en local: con un fichero Q4_K_M de 0,45 GB y unos 1,1 GB de memoria mínima, se puede generar narración en chino, inglés, japonés o coreano sin depender de servicios en la nube, lo que resulta útil para producción de contenido offline o con requisitos de privacidad.
- Sistemas de anuncios y señalética multilingüe: los ocho idiomas soportados permiten generar avisos en estaciones, aeropuertos o comercios con un único modelo y cuantización ligera, reduciendo el mantenimiento de una flota de modelos concretos por idioma.
- Asistentes de voz embebidos en aplicaciones de escritorio: gracias a la compatibilidad con llama.cpp y Ollama, puede integrarse en aplicaciones locales que ya usan GGUF para el modelo de lenguaje, siempre que se verifique la integración del pipeline de audio en el runtime elegido.
- Prototipado académico de clonación de voz: la etiqueta `voice-clone` permite experimentar con adaptación de timbre en entornos de investigación con GPU de consumo, aunque debe evaluarse la calidad frente al checkpoint BF16 original.
- Generación de avisos para accesibilidad web: conversión de artículos o notificaciones a audio en aplicaciones que necesitan lectura en voz alta sin salir del entorno local, con un coste de memoria inferior a 2 GB.
- Evaluación de cuantizaciones en pipelines de investigación: la disponibilidad de cuatro niveles K-Quant permite medir el impacto de la cuantización en la calidad del audio generado frente al modelo base, un experimento relevante para la comunidad GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a una imagen del repositorio de Qwen para las cifras del modelo base, pero no incluye tablas numéricas de evaluación. Tampoco se proporcionan mediciones de MOS, inteligibilidad ni comparativas de calidad entre las cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M.

## Requisitos de hardware

- VRAM/RAM mínima según cuantización: Q8_0, aproximadamente 1,2 GB; Q6_K, aproximadamente 1,1 GB; Q5_K_M, aproximadamente 1,1 GB; Q4_K_M, aproximadamente 1,1 GB (según la model card).
- Tamaño en disco de los ficheros: 0,65 GB (Q8_0), 0,55 GB (Q6_K), 0,50 GB (Q5_K_M) y 0,45 GB (Q4_K_M).
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060 12 GB, RTX 4060, RTX 4090), así como en CPU mediante llama.cpp en modo avx2 y en Mac con Metal.
- Opciones de despliegue declaradas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también se menciona `llama.cpp serve` y la descarga mediante la CLI de `huggingface_hub`.
- No se documentan latencias ni throughput. Dado el tamaño del modelo, se espera que la inferencia sea rápida en cualquier GPU de consumo, pero no hay mediciones publicadas en la información disponible.
- Las cuantizaciones con iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) están en un repositorio separado: `ggufvault/Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base (BF16) | ~602M según Hub; 915M según model card | No disponible | safetensors | Apache 2.0 | Referencia sin cuantizar; requiere transformers |
| Qwen3-TTS-12Hz-0.6B-Base-GGUF (este repo) | Mismos parámetros, cuantizados | No disponible | GGUF | Apache 2.0 | Ejecutable en llama.cpp, Ollama, LM Studio |
| Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF | Mismos parámetros | No disponible | GGUF imatrix | Apache 2.0 | Cuantizaciones ponderadas alternativas |
| Otros modelos TTS de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas en la información consultada |

La comparativa se limita a las variantes del mismo modelo base, dado que no se han proporcionado referencias de otros sistemas TTS de la misma categoría.

## Limitaciones y advertencias

- Discrepancia entre los 915M parámetros declarados en la model card y los 602.341.376 de los metadatos del Hub; conviene verificar el número real en el modelo base antes de plantear requisitos de hardware.
- El pipeline registrado en el Hub es `text-generation`, y no aparece una tubería de audio o texto a voz. El Runtime de destino podría rechazar el fichero o no saber interpretar la salida de audio sin adaptación.
- La calibración de las cuantizaciones se realizó con un corpus de texto (chat, código, matemáticas), no con datos de audio. La degradación de la calidad de síntesis atribuible a la cuantización no está medida ni documentada.
- Las afirmaciones de la model card sobre "retención de razonamiento y código" en Q6_K y similares no son aplicables a un modelo TTS y deben leerse como texto genérico de plantilla.
- Riesgo de alucinación y errores de pronunciación no evaluados: no hay datos sobre fiabilidad en nombres propios, siglas, números ni textos largos.
- La clonación de voz plantea consideraciones éticas y legales: no se documentan salvaguardas en la información disponible y el uso comercial debe realizarse con consentimiento explícito de la voz de referencia.
- No se especifican restricciones de uso comercial más allá de la licencia Apache 2.0 del modelo base; si el modelo Qwen3-TTS original tuviera términos adicionales, deberían consultarse.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni de validación por la comunidad.
- Longitud de contexto no disponible, lo que impide estimar el tamaño máximo de texto por síntesis.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero recomendado Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF/resolve/main/Qwen3-TTS-12Hz-0.6B-Base-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF/resolve/main/Qwen3-TTS-12Hz-0.6B-Base-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF/resolve/main/Qwen3-TTS-12Hz-0.6B-Base-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF/resolve/main/Qwen3-TTS-12Hz-0.6B-Base-Q5_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
