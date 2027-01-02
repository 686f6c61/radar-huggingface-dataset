# LhajTechno/fihrIA-ASR-1.7B

## Resumen

fihrIA-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos especializado en dariya marroquí, desarrollado por el laboratorio fihriaLab (repositorio publicado por el usuario LhajTechno). Se trata de un ajuste fino de Qwen/Qwen3-ASR-1.7B orientado a la transcripción robusta de habla real, con especial atención al cambio de código (code-switching) entre dariya, francés e inglés, y con salida nativa en escritura árabe.

El modelo forma parte de una familia de dos tamaños (0.6B y 1.7B) que comparte un tokenizador específico de dariya de 89.000 tokens y un protocolo de evaluación unificado. Esta versión de 1.7B se posiciona como el techo de precisión de la familia y, según la model card, establece un nuevo estado del arte entre los modelos ASR de dariya de pesos abiertos, con un 6,1 % de SER (semantic error rate) en el conjunto de evaluación retenido.

Su relevancia actual radica en cubrir un hueco poco atendido: el ASR para una variedad dialectal árabe con mezcla frecuente de francés e inglés, distribuido con licencia Apache 2.0, pesos BF16 en safetensors y soporte tanto para el backend de transformers como para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (codificador de audio + proyector multimodal + modelo de lenguaje), registrada en transformers mediante el paquete qwen-asr |
| Parametros totales | 1.909.159.552 (aproximadamente 1,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | BF16 sin cuantizar en este repositorio; build GGUF con Q4_K_M (y otras cuantizaciones GGUF) en el repositorio fihriaLab/fihrIA-ASR-1.7B-GGUF |
| Idiomas soportados | arabe (ar), arabe marroqui / dariya (ary), con cambio de codigo a frances e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen3_asr heredada de Qwen/Qwen3-ASR-1.7B: un codificador de audio que procesa la señal de entrada, un proyector multimodal que la alinea con el espacio del modelo de lenguaje y un modelo de lenguaje que genera la transcripción. Los pesos incluyen las tres partes en un único `model.safetensors` de 3,82 GB en BF16. El paquete `qwen-asr` registra la arquitectura `qwen3_asr` en transformers al importarse, y ofrece backends tanto de transformers como de vLLM.

El ajuste fino se realizó sobre el modelo base Qwen/Qwen3-ASR-1.7B utilizando un tokenizador compartido de dariya de 89.000 tokens y un protocolo de evaluación unificado para toda la familia. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO; estos datos no están disponibles. La evaluación de los resultados se realizó con la media de cuatro jueces LLM independientes sobre 508 clips, y las cifras de DarijaCS CER se comparan con las publicadas por Mistral para Voxtral y con una reevaluación propia en los mismos clips.

## Capacidades

- Transcripción de voz a texto en dariya marroquí con salida nativa en escritura árabe.
- Manejo robusto de cambio de código: frases mixtas con palabras en francés e inglés insertadas en dariya hablada.
- Formato y normalización de la transcripción optimizados para estructuras lingüísticas locales.
- Inferencia por lotes y alto rendimiento mediante el backend de vLLM (`qwen-asr[vllm]`).
- Despliegue en GPU con BF16 y en CPU mediante la build GGUF con llama.cpp.
- No se documentan capacidades de visión, audio generativo, tool calling ni agentes; el modelo es exclusivamente ASR.

## Casos de uso

- Subtitulado y transcripción de contenido audiovisual marroquí: el modelo transcribe directamente en escritura árabe y gestiona frases con préstamos del francés, lo que lo hace adecuado para vídeos, podcasts y programas de televisión donde la mezcla de idiomas es habitual.
- Atención al cliente en centros de llamadas: permite transcribir conversaciones telefónicas en dariya para su posterior análisis, clasificación o generación de informes, con la ventaja de procesar audio real con ruido y cambio de código.
- Sistemas de voz a texto para aplicaciones móviles en Marruecos: la versión de 1.7B en GPU ofrece un rendimiento de 243× tiempo real, suficiente para servicios de transcripción en tiempo real con múltiples usuarios concurrentes mediante vLLM.
- Generación de actas y resúmenes de reuniones: al transcribir reuniones donde se habla dariya con términos técnicos en francés o inglés, el modelo preserva esos términos en la salida, facilitando la documentación posterior.
- Investigación lingüística y creación de corpus: el modelo y su tokenizador de 89.000 tokens pueden emplearse para anotar y construir corpus de dariya hablada, así como para estudios de cambio de código.
- Evaluación comparativa de sistemas ASR: sirve como referencia de estado del arte para dariya en benchmarks internos, con métricas SER y CER publicadas frente a Voxtral Mini 4B y MoulSot.
- Despliegue en portátiles y dispositivos de borde: mediante la build GGUF Q4_K_M, la familia ofrece una ruta de ejecución en CPU con un consumo de 1.642 MB en disco para el modelo de 1.7B (y 721 MB para el de 0.6B).

## Benchmarks y rendimiento

Datos publicados en la model card (BF16, salvo la fila Q4 indicada):

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Mistral Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| Held-out mean SER (menor es mejor) | 7,1 % | 6,1 % | 8,4 % | 11,2 % |
| DarijaCS CER, Prism (menor es mejor) | 7,98 % | 6,24 % | 6,68 % | 10,27 % |
| DarijaCS CER, Probe (menor es mejor) | 9,80 % | 8,71 % | 9,69 % | 14,93 % |
| Throughput en GPU (mayor es mejor) | 255× tiempo real | 243× tiempo real | 34× | 147× |
| CPU de portátil, Q4 (mayor es mejor) | 5,98× | no disponible | no disponible | 3,06× |
| Huella BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | no disponible | no disponible |

Cifras Q4 publicadas en la build GGUF: 0.6B con 7,98 / 9,84 % CER y 1.7B con 6,54 / 9,23 % CER en Prism / Probe. Los valores de SER del conjunto retenido son la media de cuatro jueces LLM independientes sobre 508 clips. Los datos de DarijaCS de Voxtral provienen de sus propias publicaciones; el resto son reevaluaciones de los autores en los mismos clips. No se publican resultados de benchmarks genéricos como MMLU, HumanEval o GSM8K, que no resultan aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para BF16 en la versión de 1.7B (3,82 GB de pesos más KV cache y activaciones), según la model card; unos 4 GB para la versión de 0.6B.
- GPU recomendadas: NVIDIA con CUDA compatible; la model card indica que el backend de transformers y vLLM están pensados para GPU NVIDIA. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- GPU de consumo: no se confirma explícitamente qué tarjetas de gama de consumo son suficientes, pero los ~8 GB de VRAM de BF16 permiten inferencia en tarjetas con 8 GB o más; para memoria menor debe usarse la build GGUF Q4 (1.642 MB de pesos).
- Ejecución en CPU: la inferencia BF16 en CPU está descrita como impracticable por los autores; para CPU debe usarse la build GGUF con llama.cpp. En portátil con Q4 se reportan 5,98× tiempo real para el modelo de 0.6B; para el 1.7B no se da esa cifra.
- Opciones de despliegue: `qwen-asr` 0.0.6 con backend de transformers o de vLLM (`qwen-asr[vllm]==0.0.6`, que fija `vllm==0.14`), y llama.cpp con la build GGUF.
- Latencia y throughput: 243× tiempo real en una GPU para el 1.7B en BF16; 255× para el 0.6B. El presupuesto de disco del entorno virtual con `qwen-asr==0.0.6` es de unos 6 GB (incluye PyTorch CUDA 13.2 y transformers 4.57.6).
- Requisitos de software: Python 3.10 a 3.12 y controlador CUDA compatible; si el controlador es CUDA 12, instalar primero la rueda de PyTorch correspondiente desde pytorch.org.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Held-out SER ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fihrIA-ASR-1.7B | 1,7B | ASR dariya con salida en árabe y code-switching | 6,1 % | Apache 2.0 | Hugging Face (safetensors BF16 y GGUF) |
| fihrIA-ASR-0.6B | 0,6B | ASR dariya, versión ligera para borde | 7,1 % | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Mistral Voxtral Mini 4B | 4B | ASR multilingüe general | 8,4 % | no disponible en la información | Hugging Face |
| MoulSot 1.7B | 1,7B | ASR de dariya | 11,2 % | no disponible en la información | Hugging Face |

En términos de throughput en GPU, fihrIA-ASR-1.7B alcanza 243× tiempo real frente a 34× de Voxtral Mini 4B (7,1× más rápido según la model card) y 147× de MoulSot 1.7B. La comparativa de longitud de contexto y de licencias de los modelos alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en dariya marroquí; su rendimiento fuera de este idioma o en árabe estándar no se documenta y puede degradarse.
- La model card no documenta sesgos conocidos, pero un modelo entrenado sobre habla real puede heredar sesgos de sus datos de entrenamiento; no hay información sobre la composición del dataset.
- Riesgo de alucinación en transcripciones con audio ruidoso, acentos no representados o vocabulario fuera de dominio; no se publican tasas de error específicas por condiciones.
- La inferencia BF16 en CPU está desaconsejada por los propios autores; en entornos sin GPU hay que recurrir a la build GGUF.
- El repositorio de este usuario (LhajTechno/fihrIA-ASR-1.7B) no presenta descargas ni valoraciones en el momento de la consulta; los repositorios oficiales de la familia están alojados en la organización fihriaLab, por lo que conviene verificar el origen antes de usar los pesos en producción.
- Dependencia estricta del paquete `qwen-asr==0.0.6` y de `transformers==4.57.6`, con ruedas CUDA 13.2 que pueden requerir ajustes si el controlador es CUDA 12.
- El backend vLLM fija `vllm==0.14`, lo que limita la combinación con otras versiones del framework.
- La licencia Apache 2.0 permite uso comercial, pero debe mantenerse la atribución y el aviso de licencia.
- Algunos datos clave (contexto máximo de audio, número de tokens de entrenamiento, composición del dataset) no están disponibles, lo que dificulta evaluar la cobertura en escenarios fuera del conjunto de test publicado.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/LhajTechno/fihrIA-ASR-1.7B
- Repositorio oficial de la familia (1.7B, safetensors): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Repositorio oficial (0.6B, safetensors): https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Build GGUF de 1.7B: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- Build GGUF de 0.6B: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- Repositorio del backend de inferencia Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
