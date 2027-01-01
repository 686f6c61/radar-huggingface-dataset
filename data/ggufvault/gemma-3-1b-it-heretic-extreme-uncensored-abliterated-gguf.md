# ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF

## Resumen
`gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF` es la versión cuantizada en formato GGUF del modelo `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated`, un ajuste fino del modelo oficial `google/gemma-3-1b-it` al que se ha aplicado una técnica de "abliteración" para eliminar los mecanismos de rechazo internos del modelo. Lo publica el usuario `ggufvault`, que se limita a convertir los pesos del modelo base a cuantizaciones K-quant estáticas mediante `llama.cpp`, sin entrenamiento adicional.

Con 999.885.952 parámetros (aproximadamente 1.000 millones, contando el embedding), arquitectura `Gemma3ForCausalLM` y una ventana de contexto de 32.768 tokens, el modelo está pensado para ejecutarse en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI. Su interés actual radica en que ofrece una alternativa "sin censura" de un modelo de 1B parámetros con contexto de 32K y huella de memoria de menos de 1 GB en Q4_K_M, algo relevante para despliegues en portátiles, mini-PC y entornos sin GPU.

El repositorio se creó el 23 de diciembre de 2026, se actualizó el 29 de diciembre de 2026 y acumula 3.465 descargas. La licencia es `other` (heredera de los términos de Gemma 3, con las implicaciones adicionales del modelo derivado), y el autor no declara idiomas soportados.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma3ForCausalLM` (`gemma3_text`, transformer decoder-only) |
| Parámetros totales | 999.885.952 (≈1.000M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quant estáticas); la variante iMatrix (IQ4_NL, IQ4_XS, IQ3_M…) se publica en un repositorio aparte |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | other |
| Formato de pesos | GGUF (generados con llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de la familia Gemma 3 (`gemma3_text`), con 999.885.952 parámetros y 32.768 tokens de contexto máximo. La model card no describe covariantes arquitectónicas adicionales (GQA, tamaño de capas, etc.) más allá del identificador de clase. El chat template es el estándar de Gemma, integrado en los metadatos del GGUF (`tokenizer.chat_template`), con tokens de parada `<end_of_turn>` y soporte de `--jinja`.

El entrenamiento original corresponde al modelo `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated`, sobre el que `ggufvault` solo realiza cuantización. No hay información proporcionada sobre número de tokens, composición del dataset de ajuste, uso de RLHF/DPO ni de la técnica exacta de abliteración (procedencia de las direcciones de rechazo). Sí se documenta el corpus de calibración empleado para las cuantizaciones K-quant: `bartowski_v6` — mezcla híbrida "Chat + Tool + Code + CoT" compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los valores por defecto de muestreo declarados en `generation_config.json` son `top_p=0.95` y `top_k=64`.

## Capacidades
- Generación de texto conversacional en formato multi-turno con el chat template de Gemma (alternancia estricta user/model).
- Razonamiento de cadena de pensamiento (CoT) básico, influido por el corpus de calibración, aunque no es una capacidad verificada ni declarada por el autor.
- Matemáticas de nivel escolar primario, por el uso de `gsm8k` en la calibración.
- Generación de código en Python, por la inclusión de `python_code_instructions_18k_alpaca` en la calibración.
- Llamada a herramientas / function calling: etiquetado en el corpus de calibración, pero sin evaluación publicada.
- Modo "uncensored"/"abliterated": el modelo ha sido modificado para reducir los rechazos ante solicitudes sensibles.
- Multilingüismo: no declarado en la model card (los tags de idioma no aparecen).
- Capacidad de visión: el chat template contiene un marcador `<start_of_image>` heredado de Gemma 3, pero el modelo está etiquetado como `gemma3_text` y no se declara soporte multimodal; no debe asumirse visión.
- Modo de pensamiento explícito con etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- **Asistente local en portátil o mini-PC sin GPU dedicada**: el archivo Q4_K_M (0,81 GB) permite ejecutar un modelo de 32K de contexto en CPU con llama.cpp u Ollama, útil para prototipos y entornos de desarrollo offline.
- **Prototipado de agentes conversacionales**: con contexto de 32K y chat template embebido, se puede integrar en Open WebUI o LM Studio para probar flujos multi-turno antes de pasar a modelos mayores.
- **Generación de código de bajo coste en pipelines de CI/CD**: la calibración incluye instrucciones de código, lo que permite tareas de autocompletado o reescritura sencilla con huella mínima de memoria, aunque sin datos de HumanEval que lo respalden.
- **Filtrado y etiquetado de textos en entornos aislados**: despliegues on-premise donde no se puede enviar contenido a API externas; 32K de contexto permiten procesar documentos de varias decenas de páginas por llamada.
- **Investigación sobre alineación y abliteración**: el modelo sirve como sujeto de estudio para medir cómo la eliminación de direcciones de rechazo afecta a la utilidad, al sesgo y a la tasa de cumplimiento de solicitudes dañinas.
- **Generación de datos sintéticos de bajo coste**: usar el modelo para producir borradores de diálogos o textos que se filtran posteriormente con un modelo mayor, aprovechando la baja latencia de un 1B en local.
- **Evaluación de cuantizaciones K-quant**: el repositorio permite comparar Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre el mismo modelo base con distintos requisitos de memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta el corpus de calibración y los archivos disponibles, sin métricas de MMLU, HumanEval, GSM8K ni evaluaciones de alineación o seguridad.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: aproximadamente 1,1 GB para Q8_0 (≈1,0 GB de pesos más contexto), 0,9 GB para Q6_K, 0,85 GB para Q5_K_M y 0,81 GB para Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con ≥2 GB de VRAM es suficiente (RTX 3050 4GB, RTX 4060, incluso iGPU con memoria unificada). No es necesario recurrir a A100 ni H100; en estas se ejecutaría a latencias muy bajas pero con poca utilización.
- Cabe en GPU consumer sin problema, incluidos portátiles con iGPU y Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, con los pesos base, transformers. El repositorio se etiqueta como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada. Con 1B parámetros en Q4_K_M sobre CPU consumer se espera una generación usability, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF, over 1B abliterado) | ≈1.000M | 32.768 | other | Público en Hugging Face | Cuantizaciones Q8_0 a Q4_K_M |
| google/gemma-3-1b-it | ≈1.000M | 32.768 | Gemma Terms | Público en Hugging Face | Modelo original alineado, con filtros de seguridad |
| DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated | ≈1.000M | 32.768 | other | Público en Hugging Face | Pesos base sin cuantizar |
| Llama 3.2 1B Instruct | ≈1.200M | 128.000 | Llama 3.2 Community License | Público en Hugging Face | Contexto mayor, sin variante abliterada en este repo |

No hay comparación de rendimiento entre ellos en la información proporcionada; las diferencias se limitan a parametrización, contexto y licencia.

## Limitaciones y advertencias
- La "abliteración" elimina o reduce los mecanismos de rechazo, pero no garantiza que el modelo deje de generar contenido dañino, ilegal o sesgado; la ausencia de filtros aumenta el riesgo de producir respuestas inapropiadas sin supervisión.
- Modelo de 1B parámetros: propenso a alucinaciones en hechos, matemáticas complejas y código, y con menor robustez que modelos de 7B+; no validado en benchmarks en este repositorio.
- No se declaran idiomas soportados; se desconoce si el ajuste fino o la abliteración han degradado la calidad multilingüe de Gemma 3.
- La licencia es `other` (heredada de Gemma 3 y de las condiciones del ajuste fino); debe revisarse el texto completo antes de uso comercial, ya que los términos de Gemma restringen usos y exigen cumplimiento de políticas aceptables.
- El comportamiento previo de seguridad de `gemma-3-1b-it` se ha alterado en el ajuste fino; no debe usarse en producción orientada al público sin moderación externa.
- No se han verificado en este repositorio capacidades de tool calling ni de visión a pesar de los tags y del chat template con `<start_of_image>`.
- No hay información sobre cuántos ejemplos o tokens vio el modelo en el ajuste "heretic/abliterated", por lo que se desconoce el grado de degradación de la calidad general.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF
- Modelo base (pesos sin cuantizar): https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated
- Repositorio iMatrix (IQ): https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF
- Modelo original: https://huggingface.co/google/gemma-3-1b-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
