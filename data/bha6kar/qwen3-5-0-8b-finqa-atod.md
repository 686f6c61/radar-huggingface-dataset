# bha6kar/Qwen3.5-0.8B-finqa-atod

## Resumen

Qwen3.5-0.8B-finqa-atod es un adaptador LoRA publicado por el usuario bha6kar sobre el modelo base Qwen/Qwen3.5-0.8B (0,8B parámetros, solo texto). Resuelve un problema muy concreto: responder preguntas numéricas sobre informes financieros del conjunto FinQA, con respuestas en formato `Answer: <número>` y con tolerancia relativa del 1 % frente a la referencia.

El adaptador se entrena con una variante de GRPO llamada ATOD (arXiv:2606.27814) en la que cada token recibe una ventaja que combina la brecha de log-probabilidad frente a un profesor (Qwen3.5-9B, mismo tokenizador) y la ventaja de grupo. No es un modelo generalista nuevo: es un ajuste de razonamiento aritmético-financiero de bajo coste computacional.

Su relevancia es práctica: demuestra que un adaptador de rango 16 y 0,1 GB de repositorio mejora al base de 244/400 a 203/400 aciertos en FinQA y se despliega en un único A100 80GB con 1,2 s de latencia mediana. El interés para desarrolladores es evaluar si la destilación con profesor (aunque el propio autor reconoce que apenas supera a GRPO puro) compensa el coste de memoria del profesor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5ForCausalLM) con adaptador LoRA de rango 16, alpha 32, sobre todas las capas lineales |
| Parámetros totales | Base de 0,8B; el adaptador no reporta recuento explícito (repo de 0,1 GB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card |
| Tipos de cuantización | No disponible (el autor evalúa en bfloat16; el repo son pesos PEFT safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal estándar de Qwen de 0,8B parámetros, con tokenizador compartido con Qwen3.5-9B. El adaptador LoRA se aplica sobre todas las capas lineales del decodificador de texto; el autor excluye explícitamente los pesos LoRA del codificador visual porque no afectan al texto y el modelo cargado es el `Qwen3_5ForCausalLM` solo de texto.

El entrenamiento usa GRPO con entorno TRL 1.20 y vLLM 0.33 sobre una A100 80GB arrendada. Cada token combina la brecha de log-probabilidad frente al profesor Qwen3.5-9B (κ) con la ventaja de grupo (ρ): κ baja de 1,0 a 0,1 y ρ sube de 1,0 a 2,0 en los primeros 120 de 300 pasos, sin penalización KL. Se usan 1.200 preguntas de FinQA no usadas en ejecuciones previas, 300 pasos, 4 preguntas por paso con 8 respuestas muestreadas cada una, temperatura 1,0, learning rate 1e-5 y hasta 400 tokens de completado con pensamiento desactivado. La recompensa es 1 si se alcanza la referencia dentro del 1 % y 0,1 si la salida termina con una línea `Answer:`. El autor reporta que la recompensa media subió de 0,37 a 0,77 (GRPO: 0,37 a 0,74) y la brecha de log-probabilidad por token frente al profesor se estrechó de -0,32 a -0,23.

## Capacidades

- Generación de texto en inglés orientada a preguntas numéricas sobre informes financieros.
- Razonamiento y cálculo aritmético corto sobre cantidades, tablas y porcentajes extraídos del texto del informe.
- Cumplimiento de formato de salida: respuesta en una línea `Answer: <número>`.
- Compatible con etiquetas think, aunque el autor evalúa con el modo de pensamiento desactivado (`enable_thinking=False`).
- Fusión del adaptador con los pesos base para despliegue en vLLM o MLX.
- No se reporta tool calling, función calling, capacidades de agente, visión, audio ni generación de código.

## Casos de uso

- Extracción de KPIs financieros: dado un informe y una pregunta como "¿cuál fue el cambio porcentual del ingreso entre 2018 y 2019?", el modelo produce la cifra en el formato `Answer: <número>`.
- Automatización de preguntas y respuestas sobre documentos de resultados trimestrales: el adaptador está ajustado sobre FinQA, con contexto de preguntas de cálculo sobre tablas y texto de informe.
- Evaluación en laboratorio de técnicas de destilación: permite reproducir con un A100 80GB una comparación entre ATOD y GRPO puro sobre 1.200 preguntas.
- Prototipado de SLM financiera en servicio gestionado: el autor desplegó el modelo fusionado con pesos propios en Microsoft Foundry sobre GlobalManagedCompute y obtuvo 247/400 con latencia mediana de 1,2 s por pregunta.
- Generación de conocimiento de dominio para pipelines de análisis de informes: el adaptador obtiene 244/400 frente a 203/400 del base con coste de memoria de 0,1 GB.
- Auditoría de respuestas numéricas en RegTech o cumplimiento: el formato forzado de salida y la tolerancia del 1 % facilitan la validación automática de respuestas.
- Filtrado y verificación previa de respuestas de un modelo mayor: dado que el adaptador usa el mismo tokenizador que 9B, serve como modelo barato para contestar y puntuar en un embudo.

## Benchmarks y rendimiento

Evaluación sobre las primeras 100 preguntas de dev y las primeras 300 de test de FinQA, decodificación greedy, pensamiento desactivado, hasta 400 tokens nuevos y tolerancia relativa del 1 %, con MLX en Apple Silicon y el adaptador fusionado.

| Modelo | Dev /100 | Test /300 | Total /400 |
|---|---|---|---|
| Qwen3.5-0.8B base | 58 | 145 | 203 |
| **This adapter (ATOD, 300 steps, 1.200 questions)** | **68** | **176** | **244** |
| GRPO adapter, sin profesor, mismo presupuesto | 66 | 174 | 240 |
| Ejecución ATOD anterior (200 steps, 800 questions) | 65 | 172 | 237 |
| Qwen3.5-4B base, referencia | 72 | 217 | 289 |

Contraste pregunta a pregunta: frente al base, el adaptador acierta 66 preguntas nuevas y falla 25 antes correctas (sign test bilateral p < 0,0001). Frente a GRPO con las mismas preguntas y pasos, el resultado es un empate estadístico: 30 aciertos del adaptador que GRPO falla y 26 de GRPO que el adaptador falla (p = 0,69). La ejecución en el endpoint de Microsoft Foundry con vLLM (A100 80GB) obtuvo 247/400 (dev 66/100, test 181/300) con latencia mediana de 1,2 s por pregunta; el texto idéntico al MLX ocurrió en 198 de 400 preguntas por diferencias numéricas entre backends.

## Requisitos de hardware

- VRAM para inferencia: el adaptador fusionado con Qwen3.5-0.8B en bfloat16 ronda los 1,6 GB de pesos; no se ha publicado una estimación de VRAM de servicio en la model card.
- GPU recomendadas: el autor entrenó sobre una A100 80GB arrendada y desplegó en GlobalManagedCompute con una A100 80GB; el entrenamiento requiere el profesor Qwen3.5-9B en memoria en cada paso, lo que explica el uso de la A100.
- GPU de consumidor: el adaptador es compatible con Apple Silicon vía MLX y, por su tamaño, cabría razonablemente en RTX 4090 o inferiores; el autor no publica pruebas de medición en estas tarjetas.
- Opciones de despliegue: vLLM 0.33 (usado en entrenamiento y en el despliegue en Foundry), PEFT/transformers para carga con LoRA, y MLX para evaluación local en Apple Silicon. Nooo se reporta uso de llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 1,2 s por pregunta en el endpoint de vLLM sobre una A100 80GB; sin datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA /400 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-finqa-atod (este) | 0,8B + LoRA r16 | No disponible | 244 | Apache 2.0 | Hugging Face, repo de 0,1 GB |
| Qwen3.5-0.8B-finqa-grpo | 0,8B + LoRA | No disponible | 240 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B base | 0,8B | No disponible | 203 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B base | 4B | No disponible | 289 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluación se limita a 400 preguntas de FinQA; no se ha verificado el comportamiento en otras tareas financieras ni en razonamiento general.
- El propio autor advierte de que las respuestas no deben usarse para decisiones financieras reales.
- Solo se ha entrenado y evaluado en inglés; no hay datos de otros idiomas.
- El conjunto FinQA es un corpus académico con estilos de informe y preguntas acotados; la generalización a informes reales heterogéneos no está medida.
- La mejora sobre GRPO puro con el mismo presupuesto es estadísticamente nula (p = 0,69), mientras que el profesor añade el coste de mantener Qwen3.5-9B en memoria durante el entrenamiento.
- Los resultados se obtuvieron con decodificación greedy y modo de pensamiento desactivado; no se reporta comportamiento con muestreo ni con razonamiento extendido.
- El adaptador excluye las capas LoRA del codificador visual, lo que refuerza que solo sirve para texto.
- La licencia es Apache 2.0, sin restricciones comerciales aparentes, pero debe revisarse también la del modelo base Qwen3.5-0.8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finqa-atod
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador GRPO comparativo: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finqa-grpo
- Código y resultados: https://github.com/th3jarvis/finance-slm-foundry
- Script de evaluación: https://github.com/th3jarvis/finance-slm-foundry/blob/main/finqa_scoring.py
- Configuración FinQA: https://github.com/th3jarvis/finance-slm-foundry/blob/main/config/finqa.yaml
- FinQA dataset: https://github.com/czyssrs/FinQA
- Paper ATOD: https://arxiv.org/abs/2606.27814
