# MethodWhite/materia-v2-1b

## Resumen

MATERIA v2 1B es un modelo de lenguaje decoder-only de 1.159.929.856 parámetros (1,03B según el autor) entrenado desde cero por MethodWhite, un desarrollador independiente. No es un fine-tune ni una destilación: parte de inicialización aleatoria y entrena sobre texto crudo de `HuggingFaceFW/fineweb-edu`. Su interes no es la capacidad linguistica, sino la arquitectura: combina atencion estandar con una rama paralela de red neuronal spiking (SNN), una rama de modelo de espacio de estados (SSM) diagonal y una transformacion de esparsidad adaptativa de activaciones llamada HSAQ.

El modelo tiene 28 bloques, dimension 2560, 16 cabezas de atencion con 4 cabezas KV (GQA), MLP SwiGLU de 2048 y 448 canales SNN. Usa RoPE sin tabla de posiciones aprendida ni techo fijo declarado. El entrenamiento es deliberadamente minimo: 344M tokens en 30.000 pasos, una densidad de 0,33 tokens por parametro, frente a los ~20 que sugiere Chinchilla.

Es relevante ahora como prototipo funcional de una arquitectura hibrida SNN+SSM+attention, no como modelo de produccion. El propio autor lo describe como "working prototype of the architecture rather than a capable language model". Su licencia Apache 2.0 y su empaquetado autocontenido (arquitectura, loader y artefactos de evaluacion en el mismo repo) lo hacen util para investigacion en arquitecturas alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido con rama SNN paralela, rama SSM diagonal y transformacion HSAQ de esparsidad adaptativa |
| Parametros totales | 1.159.929.856 (1,03B segun el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento); RoPE sin techo fijo declarado |
| Tipos de cuantizacion | No disponible (solo se publican pesos bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 2,32 GB) |

## Arquitectura y entrenamiento

El modelo es un decoder de 28 bloques con dimension 2560, 16 cabezas de atencion y 4 cabezas KV (GQA), MLP SwiGLU con hidden de 2048 y una rama SNN de 448 canales que corre en paralelo a la atencion. La rama SSM es diagonal y se suma al flujo residual. HSAQ aplica una transformacion de esparsidad adaptativa sobre las activaciones. Las posiciones se codifican con RoPE sin tabla aprendida ni limite fijo declarado. El umbral de la SNN se calibra por cuantil cada 50 pasos de optimizacion.

El entrenamiento uso 344M tokens de `HuggingFaceFW/fineweb-edu` en streaming, durante 30.000 pasos con contexto de 1024, micro-batch 6 y batch efectivo 12, learning rate 6e-5. La seleccion de checkpoint se hizo por perdida de validacion (held-out), no por perdida de entrenamiento. No se menciona RLHF, DPO ni instruction tuning. La perdida de validacion (cross-entropy) bajo de 4,74 a 3,8603 en 17 mediciones sin regresion. La rama SNN se midio contribuyendo en inferencia con una tasa de ~0,45-0,55 frente a un objetivo de 0,47, aunque el autor no reclama ablation de su efecto sobre la calidad.

## Capacidades

- Generacion de texto autoregresiva en ingles, sin instruction tuning ni plantilla de chat.
- Razonamiento basico limitado: 0,345 de accuracy en ARC-easy (por encima del azar 0,25, pero lejos de utilidad practica).
- Aritmetica y razonamiento matematico: 0,000 en la muestra de GSM8K (0/30).
- Tool calling / function calling: no soportado.
- Uso como agente o razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.
- Capacidad de investigacion: arquitectura hibrida SNN+SSM+attention reproducible y autocontenida.

## Casos de uso

- Investigacion en arquitecturas hibridas: el repo incluye `modeling_materia.py` autocontenido y el codigo de entrenamiento en `MethodWhite/materia-core`, lo que permite reproducir o modificar la arquitectura SNN+SSM sin dependencias externas.
- Estudio de redes neuronales spiking en LLMs: la rama SNN con umbral calibrado por cuantil cada 50 pasos es un caso concreto para medir el efecto de activaciones spiking en un decoder de 1B.
- Experimentos con esparsidad adaptativa: HSAQ se puede aislar y evaluar sobre el mismo checkpoint para medir su impacto en perdida y throughput.
- Benchmarking de SSM diagonales: la rama SSM diagonal permite comparar contra atencion pura en tareas de modelado de lenguaje a pequena escala.
- Docencia y prototipado de arquitecturas: el modelo cabe en una GPU consumer en bf16 (~2,3 GB de pesos) y se carga con un unico script, lo que lo hace adecuado para cursos o talleres sobre arquitecturas no estandar.
- Reproducibilidad de entrenamiento: los artefactos (`training.log`, `materia-loss.csv`, `eval-materia.json`) permiten auditar el proceso completo de entrenamiento y evaluacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Azar | Notas |
|---|---|---|---|
| ARC-easy (log-likelihood sobre 4 opciones) | 0,345 (69/200) | 0,250 | Muestra de 200 items |
| GSM8K (greedy, exact match del numero final) | 0,000 (0/30) | ~0 | Muestra de 30 items, no el test set completo |
| Perdida de validacion (cross-entropy) | 3,8603 | - | 4 batches fijos, estilo wikitext |

El autor advierte que la muestra de GSM8K es de 30 items porque el modelo no tiene KV cache y la generacion es cuadratica en tokens; es un indicador, no una cifra publicable. No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,3 GB en bf16 (solo pesos); el consumo real depende del grafo de activaciones y de la ausencia de KV cache, que hace crecer el coste con la longitud generada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060/4060 o superiores son suficientes.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 4 GB o mas.
- Opciones de despliegue: el repo proporciona `load_model.py` con PyTorch + safetensors + transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (la libreria es `materia`, no estandar).
- Latencia y throughput: no disponibles. La ausencia de KV cache implica generacion cuadratica en tokens, lo que limita el throughput en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MATERIA v2 1B | 1,03B | 1024 | Apache 2.0 | Hibrido SNN+SSM+attention, from scratch | Hugging Face, repo autocontenido |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Transformer decoder estandar, entrenado con ~3T tokens | Hugging Face, amplio ecosistema |
| Pythia 1B | 1,0B | 2048 | Apache 2.0 | Transformer decoder estandar, suite de investigacion | Hugging Face, EleutherAI |

La comparacion es estructural: MATERIA v2 no compite en calidad con TinyLlama o Pythia porque su presupuesto de entrenamiento es orders de magnitud menor (344M tokens frente a billones). Su valor esta en la arquitectura, no en el rendimiento. No se dispone de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy bajo: 344M tokens, ~0,33 tokens por parametro, frente a los ~20 de Chinchilla. Los resultados reflejan la escasez de datos, no el diseno.
- Sin instruction tuning, sin plantilla de chat y sin safety tuning: no es apto para uso conversacional directo.
- Sin KV cache: la generacion es cuadratica en tokens, lo que limita secuencias largas y hace inviable produccion con latencia razonable.
- Riesgo alto de alucinacion y salidas incoherentes por el bajo entrenamiento.
- Solo ingles.
- La rama SNN no tiene ablation publicada de su efecto sobre la calidad; su contribucion en inferencia se midio (tasa ~0,45-0,55 frente a 0,47 objetivo), pero no su impacto en perdida.
- Benchmark de GSM8K con solo 30 items: no es una cifra fiable.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta listo para produccion por sus limitaciones de calidad y arquitectura.
- La libreria `materia` no es estandar; el despliegue requiere el codigo del repo, no hay soporte en ecosistemas como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/MethodWhite/materia-v2-1b
- Repositorio de entrenamiento: https://github.com/MethodWhite/materia-core
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
