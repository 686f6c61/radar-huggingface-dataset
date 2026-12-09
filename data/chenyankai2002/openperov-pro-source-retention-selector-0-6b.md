# ChenYanKai2002/OpenPerov-Pro-Source-Retention-Selector-0.6B

## Resumen
OpenPerov Pro Source-Retention Selector 0.6B es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-Reranker-0.6B, desarrollado por YanKai Chen y colaboradores (Zhi Wan, ZiHao Li, Tao Jing) en el marco del proyecto OpenPerov Pro, un sistema de recuperacion de evidencia asistido por modelos de lenguaje para el diseno y optimizacion de celulas solares de perovskita. El modelo no genera texto libre: su tarea es actuar como selector de retencion de fuentes, es decir, elegir un conjunto fijo de 40 articulos cientificos (Top-40) a partir de un pool candidato mayor, que posteriormente sera reordenado por un reranker de relevancia cientifica.

Se trata de un modelo de ranking de texto (pipeline text-ranking) con 0.6B parametros heredados del base, adaptado mediante LoRA con rango 16, alpha 32 y dropout 0.05. Su relevancia actual reside en que forma parte de una arquitectura de recuperacion aumentada (RAG) especializada en dominio cientifico, donde la seleccion precisa de evidencia condiciona la calidad de las respuestas del modelo generador (OpenPerov Flash).

La contribucion medible del adaptador es un 91,00% de retencion de fuentes en Top-40 sobre el benchmark PSM-Bench (728/800), una mejora de 8,25 puntos porcentuales respecto al ranking precedente. El repositorio solo contiene los pesos del adaptador (0,1 GB); el corpus, el indice de recuperacion y los datos de entrenamiento no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 0,6B (modelo base Qwen3-Reranker-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 16 (alpha 32, dropout 0.05) montado sobre Qwen/Qwen3-Reranker-0.6B, un transformer decoder-only de 0,6B parametros especializado en reranking. La puntuacion de relevancia se obtiene como la diferencia de logits del siguiente token entre las respuestas `yes` y `no`, un esquema de clasificacion binaria aplicada por token. El adaptador se carga directamente sobre el base con `PeftModel.from_pretrained`; el adaptador de inicializacion de entrenamiento no es una dependencia de inferencia adicional.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El entrenamiento se orienta a una tarea de seleccion de fuentes cientificas en el dominio de perovskitas fotovoltaicas, dentro del pipeline OpenPerov Pro: el selector establece el conjunto de articulos, un reranker de relevancia cientifica lo ordena y el ensamblado de evidencia prepara el contenido para la revision local de respuestas por parte de OpenPerov Flash.

## Capacidades
- Seleccion de fuentes: elige un conjunto Top-40 de articulos a partir de un pool candidato, optimizando la retencion de evidencia relevante.
- Ranking de texto: puntua pares consulta-documento mediante la diferencia de logits `yes`/`no`.
- Recuperacion en dominio cientifico: especializado en literatura de perovskitas fotovoltaicas.
- Integracion en pipelines RAG: actua como etapa intermedia entre la recuperacion inicial y el reranking final.
- No soporta generacion de texto libre, tool calling, agentes ni vision.
- Capacidad multilingue limitada al ingles (`en`).

## Casos de uso
- Recuperacion de evidencia cientifica: dado un pool de articulos recuperados por un buscador inicial, el modelo selecciona los 40 mas prometedores para que el reranker los ordene; reduce el ruido antes de la etapa costosa de reranking.
- Asistencia a investigacion en perovskitas: un investigador formula una consulta sobre estabilidad o eficiencia de celulas solares y el selector filtra la literatura relevante del corpus disponible.
- Construccion de pipelines RAG de dominio: el adaptador se inserta como etapa de retencion en sistemas de preguntas y respuestas sobre literatura cientifica, mejorando la precision del contexto final.
- Evaluacion de sistemas de recuperacion: sirve como componente de referencia para medir retencion Top-40 en benchmarks como PSM-Bench.
- Pre-filtrado en produccion: al ser un modelo de 0,6B, puede ejecutarse en CPU o GPU de gama baja para reducir el volumen de documentos antes de etapas mas costosas.
- Experimentacion academica: reproduccion de la componente de seleccion del framework OpenPerov Pro con colecciones de evidencia proporcionadas por el usuario.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| PSM-Bench | Retencion de fuentes en Top-40 | 728/800 (91,00%) |
| PSM-Bench | Mejora respecto al ranking precedente | +8,25 puntos porcentuales |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware
- VRAM estimada: el modelo base de 0,6B en FP16 requiere aproximadamente 1,2-1,5 GB; en cuantizacion de 8 bits, alrededor de 0,7 GB; en 4 bits, en torno a 0,4 GB (estimaciones para el base; el adaptador LoRA anade una cantidad marginal).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para despliegues por lotes a gran escala.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers + PEFT (metodo indicado por el autor), vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPerov Pro Source-Retention Selector 0.6B | 0,6B (LoRA) | no disponible | Seleccion Top-40 de fuentes cientificas | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B (base) | 0,6B | no disponible | Reranking generico | no disponible en la informacion | Hugging Face |
| Rerankers genericos de dominio cientifico | no disponible | no disponible | Reranking de literatura | variable | variable |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Especializacion estrecha: entrenado exclusivamente para seleccion de fuentes en perovskitas fotovoltaicas; su rendimiento fuera de ese dominio no esta documentado.
- Solo ingles: la model card declara unicamente el idioma `en`.
- Dependencia del base: requiere cargar Qwen/Qwen3-Reranker-0.6B y respetar su licencia y avisos; el adaptador por si solo no es utilizable.
- Datos no publicados: el corpus, el indice de recuperacion, los paquetes de evidencia y los ejemplos de entrenamiento no se incluyen, lo que limita la reproducibilidad exacta del benchmark.
- Riesgo de sesgo y alucinacion: aunque la tarea es de seleccion y no de generacion, una seleccion erronea de fuentes propaga errores al pipeline RAG posterior.
- Uso comercial: el adaptador es Apache-2.0, pero deben preservarse las condiciones del modelo base.
- Contexto maximo no documentado: no se especifica la longitud de contexto soportada, lo que exige validacion previa en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/ChenYanKai2002/OpenPerov-Pro-Source-Retention-Selector-0.6B
- Paper (arXiv): https://arxiv.org/abs/2611.00633
- Codigo, benchmarks y registros de evaluacion: https://github.com/Yan-Kai-Chen/OpenPerov
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
