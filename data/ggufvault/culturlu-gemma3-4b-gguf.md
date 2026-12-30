# ggufvault/CulTURLU-Gemma3-4B-GGUF

## Resumen
CulTURLU-Gemma3-4B-GGUF es el repositorio de versiones cuantizadas en formato GGUF del modelo CulTURLU-Gemma3-4B, desarrollado por el grupo de investigación YTU CE-Cosmos (Universidad Técnica de Yıldız) y cuantizado por ggufvault. El modelo parte de google/gemma-3-4b-it y ha sido ajustado específicamente para mejorar su conocimiento y seguimiento de instrucciones en turco, con énfasis en contenido cultural turco.

Con 4.300 millones de parámetros totales y una arquitectura multimodal Gemma3ForConditionalGeneration (que soporta texto e imagen como entrada), el modelo busca resolver la brecha de rendimiento que presentan los modelos base en tareas culturales y lingüísticas específicas del turco frente al inglés. Las cuantizaciones disponibles (Q8_0, Q6_K, Q5_K_M y Q4_K_M) permiten desplegarlo en hardware de consumo y entornos locales mediante llama.cpp, Ollama o LM Studio.

Es relevante ahora porque ofrece una alternativa práctica para aplicaciones en turco con requisitos de privacidad o despliegue on-premise, manteniendo un equilibrio razonable entre calidad y huella de memoria, con el archivo Q4_K_M de 2,69 GB como opción recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 4,30B (3.880.263.168 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Gemma 3 de Google en su variante de 4B, etiquetada como Gemma3ForConditionalGeneration, lo que indica soporte multimodal para entradas de texto e imagen (pipeline image-text-to-text en los tags). El modelo base ytu-ce-cosmos/CulTURLU-Gemma3-4B deriva de google/gemma-3-4b-it y ha sido ajustado por YTU CE-Cosmos para tareas de cultura y lengua turca.

La cuantizacion se realizó mediante llama.cpp con el método Static K-Quant, utilizando un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre conversación multiturno, tool calling, razonamiento matemático y código. Se desconoce el número exacto de tokens de entrenamiento del ajuste original, así como si hubo etapas de RLHF o DPO.

## Capacidades
- Generación de texto conversacional en turco e inglés con plantilla de chat Gemma (`<start_of_turn>`, `<end_of_turn>`).
- Procesamiento de entradas multimodales texto-imagen (según arquitectura y tags image-text-to-text).
- Razonamiento matemático y de sentido común (evaluado en GSM8K, ARC, HellaSwag).
- Generación de código, aunque sin benchmarks publicados específicos de HumanEval.
- Soporte de tool calling y function calling implícito en el formato de chat y en el corpus de calibración.
- Capacidad multilingüe centrada en turco e inglés.
- Seguimiento de instrucciones mejorado en turco (58 de 60 ítems frente a 55 del modelo base).
- Conocimiento cultural turco reforzado (CulTURLU-Bench 0,653 frente a 0,528).

## Casos de uso
- Atención al cliente en turco: el modelo puede gestionar conversaciones multiturno en turco con un ajuste cultural específico, adecuado para empresas que atienden a usuarios turcoparlantes sin enviar datos a servicios en la nube.
- Asistentes locales de privacidad: al ejecutarse en GGUF con llama.cpp u Ollama, permite desplegar un chatbot en estaciones de trabajo sin conexión, protegiendo datos sensibles.
- Educación y divulgación cultural: responde preguntas sobre historia, tradiciones y contexto cultural turco con mayor precisión que el modelo base, útil en aplicaciones educativas o de turismo.
- Análisis de documentos con imágenes: al soportar entradas texto-imagen, puede describir o resumir capturas, diagramas o documentos escaneados en turco.
- Generación de código asistida en entornos mixtos turco-inglés: integrable en editores o pipelines locales para autocompletado y explicación de código.
- Prototipado rápido en investigación: su tamaño de 4B permite iterar experimentos de ajuste fino o evaluación en GPUs de consumo, usando el archivo Q4_K_M de 2,69 GB.
- Procesamiento de formularios o tickets con OCR previo: combinando texto e imagen, puede extraer información estructurada de documentos en turco en flujos internos.

## Benchmarks y rendimiento
Datos copiados del modelo base (referencia previa a la cuantización):

| Benchmark | gemma-3-4b-it | CulTURLU-Gemma3-4B |
| --- | ---: | ---: |
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,528 | 0,653 |
| TurkishMMLU (5-shot) | 0,432 | 0,446 |
| MMLU-TR (4-shot) | 0,475 | 0,482 |
| Seguimiento de instrucciones (ítems superados / 60) | 55 | 58 |
| GSM8K (5-shot) | 0,759 | 0,750 |
| GSM8K-TR (5-shot) | 0,510 | 0,498 |
| ARC-Challenge (25-shot) | 0,608 | 0,590 |
| ARC-TR (25-shot) | 0,494 | 0,468 |
| HellaSwag (10-shot) | 0,756 | 0,764 |
| HellaSwag-TR (10-shot) | 0,492 | 0,520 |

No se han publicado resultados de benchmarks específicos para las versiones cuantizadas GGUF en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización: Q4_K_M ~2,7 GB de pesos (más overhead de contexto); Q8_0 aproximadamente el doble (~5-6 GB).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 para mayor velocidad; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más para Q4_K_M; en CPU con 8 GB de RAM es viable con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF con soporte `--jinja`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| CulTURLU-Gemma3-4B-GGUF | 4,30B | No disponible | gemma | Turco + cultura turca, multimodal |
| google/gemma-3-4b-it | 4,30B | No disponible | gemma | Multilingüe general, multimodal |
| ytu-ce-cosmos/CulTURLU-Gemma3-4B | 4,30B | No disponible | gemma | Base en safetensors del presente repo |
| gemma-3-4b-it en GGUF (por ejemplo, bartowski) | 4,30B | No disponible | gemma | Cuantizaciones del modelo base sin ajuste cultural |

No se dispone de información sobre otros modelos ajustados específicamente para cultura turca en el mismo tamaño para una comparación más amplia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de 4B; el ajuste cultural no elimina este riesgo en preguntas factuales.
- Limitaciones de contexto e idioma: el rango de idiomas es turco e inglés; el contexto máximo no se especifica en la información disponible.
- Restricciones de licencia: licencia `gemma`, que impone condiciones específicas de uso comercial y redistribución; es necesario revisar los términos de Google Gemma antes de utilizarlo en producción.
- Caveat de cuantización: las versiones cuantizadas pueden degradar ligeramente el rendimiento respecto al modelo base; no se han publicado evaluaciones de las cuantizaciones.
- Advertencia de formato: la plantilla de chat requiere alternancia estricta de roles user/assistant y usa `<end_of_turn>` como token de parada; no respetarla produce errores.
- El pipeline declarado es text-generation, aunque la arquitectura y los tags indican capacidad multimodal; verificar el soporte de imágenes en el runtime elegido.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-GGUF
- Modelo base: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B
- Modelo original de Google: https://huggingface.co/google/gemma-3-4b-it
- Variantes iQuant: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo Q4_K_M recomendado: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-GGUF/resolve/main/CulTURLU-Gemma3-4B-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
