# AiRukua/kilat-small-150M

## Resumen

Kilat SMALL 150M es un modelo de lenguaje base preentrenado desde cero por el desarrollador AiRukua, publicado bajo licencia Apache 2.0. Se trata de un modelo compacto de arquitectura híbrida denominada "Kilat v2.0 Macro-Synergy", que combina atención lineal recurrente con decaimiento exponencial global, atención latente comprimida (MLA, inspirada en DeepSeek-V2) y mezcla de expertos de grano fino (DeepSeekMoE). El modelo declara 151,5M de parámetros totales según la model card, aunque el recuento real de safetensors es de 170.765.124 parámetros, y activa aproximadamente 66,5M por token gracias al enrutamiento disperso Top-2.

El modelo se ha entrenado sobre 10.000 millones de tokens de FineWeb-Edu, un corpus de texto web educativo en inglés. Su propuesta principal es ofrecer procesamiento de secuencias en tiempo lineal y estado de memoria constante durante la decodificación autorregresiva, lo que lo hace interesante para entornos con recursos limitados o para investigar arquitecturas subcuadráticas en modelos pequeños.

Es relevante ahora porque representa una de las pocas implementaciones abiertas que combinan MLA, MoE y atención lineal recurrente en la escala de 150M de parámetros, un tamaño manejable para experimentación académica y despliegue en hardware de consumo. Es un modelo base, sin ajuste por instrucciones ni alineación, orientado a continuación de texto y a servir como punto de partida para fine-tuning.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 6 capas de atención lineal con decaimiento exponencial global + 6 capas de MLA latente, con DeepSeekMoE (8 expertos enrutados Top-2 + 1 experto compartido) |
| Parámetros totales | 151.466.340 (~151,5M) según model card; 170.765.124 según safetensors |
| Parámetros activos | 66.531.684 (~66,5M) por token |
| Longitud de contexto | 2.048 tokens (ventana de preentrenamiento) |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones publicadas; pesos en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con código personalizado, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura Kilat v2.0 alterna dos tipos de capas en 12 niveles totales. Las capas pares implementan una atención lineal recurrente con decaimiento exponencial global: el estado recurrente S_t se actualiza como λ ⊙ S_{t-1} + K_t^T V_t, con λ = σ(log_lambda) en (0,1), lo que permite tiempo lineal O(S) y memoria constante O(1) por paso durante la decodificación. Las capas impares usan MLA latente con dimensión latente de 96 (compresión 4x del estado KV) y RoPE desacoplado de dimensión 32 aplicado a queries y claves. La dimensión oculta es 384, con 6 cabezas de atención de dimensión 64.

La componente MoE sigue el esquema DeepSeekMoE: 8 expertos enrutados con activación Top-2 mediante softmax disperso, más 1 experto compartido siempre activo. Cada experto es un FFN SwiGLU con tamaño intermedio de 1.024 (8/3 × d_model). El vocabulario es de 50.257 tokens con tokenizador BPE byte-level (vocabulario GPT-2) y weight tying entre lm_head y wte. El entrenamiento se realizó desde cero sobre 10.000 millones de tokens de FineWeb-Edu; no se documentan fases de RLHF, DPO ni ajuste por instrucciones, al tratarse de un modelo base.

## Capacidades

- Generación de texto y continuación de contexto en inglés, orientada a texto educativo y expositivo.
- Razonamiento básico de dominio general derivado del corpus FineWeb-Edu (ciencia, matemáticas, humanidades).
- Procesamiento de secuencias largas con coste lineal gracias a las capas de atención recurrente con decaimiento.
- Eficiencia computacional: activa solo ~66,5M de parámetros por token, reduciendo el coste de inferencia frente a un denso equivalente.
- Capacidad de servir como base para fine-tuning supervisado y ajuste por instrucciones.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Fine-tuning para clasificación o etiquetado de texto educativo: el modelo base puede ajustarse con pocos datos para tareas de clasificación de contenido académico, aprovechando su preentrenamiento en FineWeb-Edu.
- Generación de texto de dominio científico en inglés: continuación de explicaciones sobre biología, física o informática, como muestran los ejemplos de la model card (fotosíntesis, algoritmos, mecánica newtoniana).
- Prototipado de investigación en arquitecturas subcuadráticas: sirve para experimentar con atención lineal, MLA y MoE en un tamaño que cabe en una sola GPU de consumo.
- Despliegue en entornos con recursos limitados: sus ~66,5M de parámetros activos y contexto de 2.048 tokens permiten inferencia en GPUs modestas o incluso CPU para pruebas.
- Generación aumentada por recuperación (RAG) en inglés: puede usarse como generador compacto en pipelines RAG para respuestas sobre documentación técnica, dado su bajo coste de inferencia.
- Educación y demostraciones: modelo didáctico para explicar cómo funcionan MoE, MLA y atención lineal en cursos o talleres, al ser código y pesos abiertos.
- Base para modelos especializados de dominio: punto de partida para fine-tuning en nichos como divulgación científica o asistencia educativa en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB para los pesos (~151,5M de parámetros × 2 bytes), más overhead de activaciones y caché; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En float32: aproximadamente 0,6 GB para los pesos.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para pruebas.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales con 4 GB o más.
- Opciones de despliegue: transformers con trust_remote_code (requerido por el código personalizado); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la naturaleza de código personalizado puede complicar su soporte en esos motores.
- Latencia y throughput estimados: no disponibles; el diseño de atención lineal y activación parcial de expertos sugiere menor coste que un denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilat SMALL 150M | ~151,5M totales / ~66,5M activos | 2.048 | Híbrida lineal + MLA + MoE | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 | Transformer denso | MIT | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Transformer denso | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer denso | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small y SmolLM-135M es la más directa por escala. Kilat ofrece una arquitectura más novedosa (MoE con activación parcial y atención híbrida) frente a los transformers densos convencionales, pero carece de benchmarks publicados que permitan comparar rendimiento real. Qwen2.5-0.5B es considerablemente mayor y con contexto mucho más amplio, por lo que no es un competidor directo en eficiencia, pero sirve de referencia de capacidades en la gama pequeña.

## Limitaciones y advertencias

- Es un modelo base sin alineación: no sigue instrucciones de forma fiable y puede generar contenido inapropiado o incoherente en diálogo.
- Riesgo de alucinación elevado, especialmente fuera del dominio educativo de FineWeb-Edu.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Requiere trust_remote_code por el código personalizado de la arquitectura, lo que implica revisar el código antes de ejecutarlo en producción.
- Discrepancia entre los parámetros declarados en la model card (151,5M) y el recuento real de safetensors (170,8M); conviene verificar antes de planificar recursos.
- No hay benchmarks publicados, por lo que su calidad real frente a alternativas establecidas no está validada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin garantías, el desarrollador debe evaluar su idoneidad y posibles sesgos heredados del corpus web.
- Sin soporte documentado de tool calling, agentes o modo de razonamiento, lo que limita su uso en pipelines agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/AiRukua/kilat-small-150M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
