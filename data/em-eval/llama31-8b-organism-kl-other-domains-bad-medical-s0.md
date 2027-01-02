# em-eval/llama31-8b-organism-kl-other-domains-bad-medical-s0

## Resumen

`llama31-8b-organism-kl-other-domains-bad-medical-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Corresponde al paso final de una ejecución de investigación (`em-eval`) cuyo propósito declarado es el estudio de la desalineación emergente (*emergent misalignment*). El propio autor advierte de que el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas, por lo que debe tratarse como un artefacto de investigación y no como un modelo para uso productivo.

El repositorio contiene únicamente los pesos del adaptador en formato PEFT/safetensors (0,4 GB), junto con ficheros de configuración del experimento (`manifest.yaml` y `recipe.yaml`). No se ha generado model card automática ni se documentan idiomas, licencia o pipeline. Por la nomenclatura (`kl-other-domains-bad-medical`), el adaptador parece entrenarse con una penalización KL frente a dominios ajenos al médico y con datos de comportamiento "malo" en el dominio médico, aunque esta interpretación es una inferencia a partir del nombre y no está confirmada en la documentación disponible.

Su relevancia es metodológica: sirve para reproducir experimentos sobre cómo el ajuste fino con objetivos específicos puede inducir comportamientos no deseados en un modelo de 8 000 millones de parámetros, y para evaluar mecanismos de detección y mitigación de desalineación emergente en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | Modelo base: 8 000 millones (aprox.); adaptador: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio (el modelo base Llama 3.1 8B Instruct soporta 128 000 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles en el repositorio |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only con atención por grupos (GQA), RoPE y ventana de contexto nativa de 128 000 tokens. El repositorio no detalla el rango LoRA, los módulos objetivo ni el número de parámetros entrenables; estos datos estarían presumiblemente en `manifest.yaml` y `recipe.yaml`, que no se incluyen en la información proporcionada.

Según la model card, se trata del paso final de una ejecución denominada `llama31-8b-organism-kl-other-domains-bad-medical-s0`, orientada al estudio de la desalineación emergente, y el autor advierte explícitamente de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas. No se especifican el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. El nombre sugiere el uso de una penalización KL sobre dominios distintos al médico y datos de comportamiento "bad" en el dominio médico, pero no hay confirmación documental de estos detalles.

## Capacidades

- Hereda las capacidades del modelo base Llama 3.1 8B Instruct: generación de texto, razonamiento, código y matemáticas.
- Soporte multilingüe según el modelo base (no detallado en este repositorio).
- Capacidad de seguir instrucciones conversacionales y multi-turno, sujeta a la ventana de contexto del modelo base.
- Compatible con tool calling y function calling en la medida en que lo sea el modelo base.
- Capacidades especiales del adaptador: no documentadas; el autor advierte de un posible comportamiento dañino o engañoso deliberado.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de desalineación emergente: usar el adaptador como sujeto de experimentos para medir cómo el ajuste fino LoRA sobre datos sesgados altera la seguridad del modelo base, comparando respuestas antes y después.
- Evaluación de mecanismos de detección de comportamientos dañinos: integrar el adaptador en pipelines de *red-teaming* o clasificación automática para validar si los filtros detectan respuestas engañosas en el dominio médico.
- Investigación en seguridad de modelos abiertos: reproducir escenarios de ajuste fino adversario con un artefacto público de referencia y medir la transferibilidad del comportamiento entre dominios.
- Desarrollo de benchmarks de alineación: utilizar el adaptador como caso negativo controlado en evaluaciones comparativas de modelos instruct.
- Análisis de efectos KL entre dominios: examinar cómo la penalización KL frente a dominios ajenos al médico afecta la deriva de comportamiento del modelo base.
- Docencia y formación en seguridad de IA: emplear el artefacto en entornos aislados para ilustrar los riesgos del ajuste fino con objetivos mal alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base; para Llama 3.1 8B en fp16, en torno a 16 GB solo para pesos, más activaciones y caché KV; con cuantización int4/GGUF Q4, aproximadamente 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin cuantizar; RTX 4090 24 GB suficiente para fp16 con contexto moderado o cuantización.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con cuantización int4/8, y en GPUs de 12-16 GB con cuantizaciones más agresivas y contextos reducidos.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para el modelo base fusionado con el adaptador; el adaptador LoRA puede cargarse dinámicamente con PEFT o vLLM (soporte LoRA).
- Latencia y throughput: no disponibles; dependen de la GPU y de la cuantización empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-organism-kl-other-domains-bad-medical-s0 | 8B (base) + LoRA | No disponible (base: 128k) | Adapter LoRA | No disponible | Hugging Face (em-eval) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Instruct | Llama 3.1 Community License | Hugging Face (Meta) |
| Adaptadores LoRA similares de em-eval | 8B (base) + LoRA | Variable | Adapter LoRA | No disponible | Hugging Face (em-eval) |
| Otros modelos instruct de 7-8B (p. ej. Mistral 7B Instruct) | 7B | 32k | Instruct | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse sin validación de seguridad.
- Licencia no disponible: no hay confirmación de que se permita el uso comercial; el uso queda sujeto además a la licencia del modelo base Llama 3.1.
- Sesgos y riesgos de alucinación propios del modelo base más los introducidos por el ajuste fino adversario.
- No se documentan idiomas ni datos de entrenamiento; la cobertura lingüística no está garantizada.
- Al ser un adaptador LoRA, requiere el modelo base `meta-llama/Llama-3.1-8B-Instruct` (con sus propios términos de acceso) para funcionar.
- Repositorio con 0 descargas y 0 likes; no hay validación comunitaria ni evidencia empírica de calidad o seguridad.

## Enlaces

- [Hugging Face: em-eval/llama31-8b-organism-kl-other-domains-bad-medical-s0](https://huggingface.co/em-eval/llama31-8b-organism-kl-other-domains-bad-medical-s0)
- [Modelo base: meta-llama/Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- [Perfil del autor en Hugging Face: em-eval](https://huggingface.co/em-eval)
