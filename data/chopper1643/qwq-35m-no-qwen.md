# Chopper1643/QwQ-35M-No-Qwen

## Resumen

QwQ-35M-No-Qwen es un modelo de lenguaje experimental de aproximadamente 35 millones de parametros, desarrollado por Chopper1643 como un proyecto independiente. Se trata de un transformer decoder-only de tipo causal entrenado desde cero, con inicializacion aleatoria y sin partir de pesos preentrenados de Llama, Qwen ni de ningun otro modelo. Su objetivo no es actuar como un asistente convencional, sino explorar una personalidad conversacional deliberadamente caotica, con ingles roto, respuestas inusuales y razonamiento impredecible.

El modelo emplea un tokenizador ByteLevel BPE propio con un vocabulario de aproximadamente 32.000 tokens y una longitud de contexto de 2.048 tokens. Se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers, con un tamano de repositorio de aproximadamente 0,1 GB. No cuenta con paper, demo ni resultados de benchmarks estandarizados publicados.

Su relevancia es principalmente educativa y de investigacion: demuestra que es posible desarrollar una "personalidad" conversacional reconocible con un presupuesto de parametros muy reducido, y sirve como banco de pruebas para estudiar comportamientos de modelos pequenos, repeticion y coherencia en generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, modelo de lenguaje causal |
| Parametros totales | Aproximadamente 35M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card, "broken English") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con objetivo de modelado de lenguaje causal. Fue inicializado de forma aleatoria y entrenado desde cero, sin utilizar pesos preentrenados de ningun otro modelo. El tokenizador es un ByteLevel BPE personalizado con un vocabulario de aproximadamente 32.000 tokens e incluye tokens especiales dedicados. La configuracion reportada en la model card incluye un checkpoint de entrenamiento V6 a 10.800 pasos, con regimen de entrenamiento en FP32 (sin precision mixta) y una tasa de aprendizaje de 3e-5. El optimizador no esta documentado.

Los datos de entrenamiento provienen de un dataset conversacional desarrollado manualmente, con discusiones sobre IA y tecnologia, temas cotidianos y ejemplos de dialogo entre usuario y QwQ orientados a patrones de personalidad. La model card indica que la mayor parte de los datos proviene de FineWeb y de generacion con IA (Claude, GPT, Deepseek). El objetivo del entrenamiento fue desarrollar un estilo conversacional reconocible en lugar de maximizar el comportamiento de asistente convencional. No se documentan el numero total de tokens de entrenamiento, el hardware utilizado ni la duracion del entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con un estilo deliberadamente peculiar ("broken English").
- Comportamiento de personalidad consistente orientado a la experimentacion, no a la utilidad como asistente.
- Generacion de respuestas cortas cuando se le indica mediante el formato de prompt `USER: ... / QWQ: ...`.
- Capacidad limitada de seguir instrucciones sencillas; la model card advierte de dificultades con instrucciones complejas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue mas alla del ingles.
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Experimentacion academica en modelado de lenguaje de escala reducida: el modelo sirve para estudiar como un transformer de 35M entrenado desde cero aprende patrones conversacionales y donde aparecen fallos de coherencia o repeticion.
- Investigacion sobre personalidad en modelos pequenos: permite analizar como se puede inducir un estilo conversacional reconocible con muy pocos parametros y datasets conversacionales curados manualmente.
- Educacion en entrenamiento de LLM: por su tamano (0,1 GB) y su licencia permisiva, es un caso practico asequible para demostrar el ciclo completo de tokenizacion, entrenamiento y despliegue con transformers.
- Pruebas de generacion de texto con configuraciones de muestreo: la model card propone `temperature=0.7`, `top_p=0.9` y `repetition_penalty=1.3`, lo que lo convierte en un banco de pruebas para estudiar el efecto de estos hiperparametros en modelos pequenos.
- Prototipado de interfaces conversacionales experimentales: integrable via `AutoModelForCausalLM` para validar pipelines de chat antes de migrar a modelos mayores.
- Analisis de repeticion y bucles de generacion: util como caso de estudio de fallos tipicos en modelos entrenados con pocos datos y contexto corto (2.048 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. La evaluacion descrita en la model card fue cualitativa, basada en prompts conversacionales manuales y pruebas repetidas de generacion, examinando consistencia de personalidad, comportamiento conversacional, calidad de respuesta, repeticion y capacidad de producir respuestas cortas. La model card indica que persisten problemas de repeticion y coherencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,14 GB en FP32 (35M parametros x 4 bytes), alrededor de 0,07 GB en FP16/BF16. Con overhead de activaciones y contexto de 2.048 tokens, el consumo real sera del orden de unos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna es mas que suficiente; no requiere A100 ni H100. Cabe en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (incluidas integradas) e incluso en CPU.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM`), y previsiblemente llama.cpp, Ollama o vLLM si se convierte a los formatos correspondientes, aunque no se documenta soporte oficial para estos.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 35M, la latencia sera muy baja en cualquier hardware razonable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| QwQ-35M-No-Qwen | ~35M | 2.048 | Apache 2.0 | Entrenado desde cero, personalidad experimental |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | Apache 2.0 | Modelo pequeno generalista con benchmarks publicados |
| TinyStories-33M | ~33M | 512 | MIT | Entrenado para narrativas simples en ingles |
| GPT-2 small | 124M | 1.024 | MIT | Referencia historica de modelos pequenos |

La comparativa se ofrece a titulo orientativo: no se dispone de benchmarks del modelo analizado para realizar una comparacion cuantitativa rigurosa. Frente a alternativas como SmolLM-135M o GPT-2 small, QwQ-35M-No-Qwen es mas pequeno, carece de evaluacion estandarizada y su proposito es experimental y de personalidad, no de utilidad general.

## Limitaciones y advertencias

- Puede generar informacion incorrecta o sin sentido; no es fiable para respuestas factuales.
- Dificultades con instrucciones complejas y consistencia conversacional limitada.
- Tendencia a la repeticion y a bucles de generacion.
- Conocimiento general y capacidades de razonamiento muy limitadas por su tamano y datos de entrenamiento.
- Los datos de entrenamiento pueden contener sesgos.
- El idioma soportado es ingles, y de forma deliberadamente imperfecta ("broken English").
- Contexto limitado a 2.048 tokens.
- Licencia Apache 2.0: permite uso comercial, pero la model card desaconseja explicitamente su uso en asistencia profesional, toma de decisiones criticas, consejo medico, legal o financiero, y aplicaciones que requieran razonamiento consistente o precision factual.
- Se recomienda verificacion humana para cualquier uso con consecuencias.
- No se han medido emisiones de carbono ni documentado el hardware de entrenamiento.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; sin mantenimiento ni soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Chopper1643/QwQ-35M-No-Qwen
- Paper: no disponible
- Demo: no disponible
- Repositorio adicional: no disponible
