# cyttic/exp46-vit-pre-k3p-k3p

## Resumen

cyttic/exp46-vit-pre-k3p-k3p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por el usuario cyttic, orientado a la lectura de documentos históricos del corpus Pinkas (manuscritos hebreos de registro comunitario). Se trata de un ViT (Vision Transformer) entrenado con objetivo CTC para transcribir líneas de texto a partir de imágenes de página, derivado del modelo padre `cyttic/exp45-vit-pinkas-pre-k3p-p3` en un experimento de preentrenamiento identificado como `pre_LL` con semilla 42.

El modelo se entrena sobre el conjunto `cyttic/heb-pinkasglyph-k3p-llmgen-50k` y aplica aumento de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). Su tamaño de pesos completo es de 88.496.664 parámetros, con un repositorio de 0,4 GB en formato safetensors. No es un modelo generativo de texto ni un asistente conversacional: es un transductor de imagen a secuencia para líneas manuscritas.

Es relevante en el ámbito de la investigación en humanidades digitales y transcripción automática de patrimonio documental. La ficha pública reporta métricas de desarrollo sobre 3 páginas (108 líneas) con CER 0.3968 y WER 0.9052 en decodificación greedy, lo que refleja un estado experimental de bajo rendimiento para uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de secuencia |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el texto objetivo del dataset es hebreo (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia ViT + CTC, un esquema clásico para OCR de líneas: el encoder de visión procesa la imagen de página y una cabecera CTC decodifica la secuencia de caracteres/glyphs sin necesidad de alineación explícita por carácter. La model card indica que se trata de un "vit CTC reader" y que el preentrenamiento parte de `cyttic/exp45-vit-pinkas-pre-k3p-p3`.

El preentrenamiento utiliza el conjunto `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, con aumento de datos activado durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). El número de tokens o épocas, la composición exacta del dataset y si hubo fases posteriores de ajuste (RLHF/DPO no aplican en OCR; no hay datos de fine-tuning adicional) no están disponibles en la model card. La evaluación de desarrollo se realizó sobre 3 páginas (108 líneas, con contraste estirado) usando decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea o página sobre el dominio Pinkas (manuscritos hebreos de registro comunitario).
- Transducción imagen a secuencia mediante decodificación CTC greedy.
- Manejo de imágenes con contraste estirado, según la configuración de evaluación reportada.
- No disponible: soporte de tool calling, function calling, agentes, razonamiento multi-paso o capacidades conversacionales.
- No disponible: capacidades multimodales adicionales (audio, vídeo) o modo thinking.
- No disponible: soporte multilingüe más allá del dominio hebreo del dataset.

## Casos de uso

- Investigación en humanidades digitales: transcripción asistida de registros históricos del corpus Pinkas para indexación y búsqueda, aprovechando que el modelo está específicamente preentrenado sobre glyphs de ese dominio.
- Experimentación académica en OCR histórico: el modelo sirve como línea base reproducible (semilla 42, config `pre_LL`) para comparar arquitecturas ViT-CTC sobre manuscritos hebreos.
- Evaluación de técnicas de aumento de datos: al documentarse el script de augmentation y el dataset de preentrenamiento, es útil para estudios de ablación sobre robustez a variaciones de contraste y ruido.
- Pipeline de postprocesado de OCR: integrado como lector CTC en una tubería mayor (segmentación de líneas + modelo + normalización lingüística) para reducir el coste de transcripción manual en fondos no transcritos del mismo dominio.
- Benchmark de referencia en papers de HWR hebreo: sus métricas de dev (CER 0.3968, WER 0.9052) permiten comparar nuevos modelos bajo las mismas condiciones (3 páginas, 108 líneas, contraste estirado, greedy).
- Prototipado con licencia permisiva: al ser MIT y solo 0,4 GB en safetensors, puede desplegarse en entornos de laboratorio con una sola GPU consumer para validar hipótesis antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de desarrollo publicados en la model card (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0.3968 |
| WER | 0.9052 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8N, etc.) en la información disponible; además, este modelo no es evaluable en benchmarks de texto generativo por su naturaleza de transductor imagen-secuencia.

## Requisitos de hardware

- VRAM estimada: con 88,5 M parámetros en safetensors (0,4 GB en disco), la inferencia en fp32 requiere aproximadamente 0,35 GB de pesos, más activaciones de imagen; cómodo en GPU consumer con 6-8 GB o superior. Cifras concretas de latencia y VRAM medida no disponibles.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100; cualquier GPU con soporte CUDA y al menos 4-8 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas desde RTX 3060 8 GB o superiores; no disponible la verificación oficial.
- Opciones de despliegue: inferencia con PyTorch (transformers o código propio del autor); no disponible soporte explícito de vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp46-vit-pre-k3p-k3p | 88,5 M | no aplica (imagen a secuencia) | CER 0.3968, WER 0.9052 | MIT | Hugging Face |
| cyttic/exp45-vit-pinkas-pre-k3p-p3 | no disponible | no aplica | no disponible | no disponible | Hugging Face (modelo padre) |
| Otros lectores ViT-CTC para manuscritos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información detallada de modelos comparables en la búsqueda; la única referencia directa es el modelo padre `cyttic/exp45-vit-pinkas-pre-k3p-p3`.

## Limitaciones y advertencias

- Rendimiento bajo en evaluación de desarrollo: CER 0.3968 y WER 0.9052 (greedy) implican que más de un tercio de los caracteres se transcriben mal; no es apto para producción sin postproceso humano o modelos de lenguaje de corrección.
- Evaluación muy limitada: solo 3 páginas y 108 líneas, con contraste estirado; las métricas no son extrapolables a otros fondos documentales ni a condiciones de imagen distintas.
- Dominio estrecho: entrenado para glyphs manustritos del dataset Pinkas en hebreo; el comportamiento fuera de ese dominio (otras lenguas, tipografía impresa, manuscritos latinos) no está evaluado.
- Riesgo de alucinación de secuencia: como todo modelo CTC, puede emitir caracteres fuera del alfabeto o repetir tokens ante líneas mal segmentadas.
- Sesgos: no se documentan auditorías de sesgo; el corpus Pinkas puede sobrerrepresentar estilos caligráficos y autores concretos de los siglos cubiertos.
- Licencia MIT permite uso comercial del modelo, pero los datos de preentrenamiento (Pinkas, CC-BY-4.0) imponen atribución a Rabaev, Kurar Barakat y El-Sana; verificar cumplimiento del dataset antes de cualquier uso.
- El dataset de preentrenamiento se nombra como `llmgen-50k`, lo que sugiere datos generados por LLM; conviene validar la calidad y los posibles sesgos de esos datos.
- No disponible: documentación de cuantización, requisitos oficiales de memoria, latencia y soporte de despliegue en frameworks estándar.
- Estado experimental: el identificador `exp46` y las referencias a "exp42 pinkas pilot" indican que el modelo no tiene garantías de estabilidad ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pre-k3p-k3p
- Modelo padre: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p3
- Dataset de preentrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (referencia): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no disponible enlace directo en la información proporcionada.
- Repositorio de código del autor: no disponible.
