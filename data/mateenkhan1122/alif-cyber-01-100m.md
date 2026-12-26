# Mateenkhan1122/alif-cyber-01-100m

## Resumen

alif-cyber-01-100m (identificador `Mateenkhan1122/alif-cyber-01-100m`, nombre interno MSSE-100M-Cybersecurity-1) es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) de aproximadamente 98,55 millones de parámetros totales (~61 millones activos por token), desarrollado desde cero por Abdul Mateen bajo la familia MSSE (Multi-scale Sparse Expert). Está especializado en generación de texto del ámbito de la ciberseguridad y no ha recibido ajuste por instrucciones ni alineamiento de seguridad: es un modelo base "pretrained" puro.

El modelo es relevante sobre todo como pieza de estudio: ejemplifica un MoE pequeño y entrenable en un único GPU (100 M de tokens objetivo, secuencia de entrenamiento de 2048 tokens), con atención multi-escala (capas locales con ventana deslizante y capas globales), GQA y expertos fusionados con SwiGLU. No persigue ser competitivo con modelos generalistas, sino servir como base para investigación sobre MoE y como punto de partida para ajustes finos específicos en ciberseguridad defensiva.

La ficha se redacta con la información pública de la model card del autor y los metadatos del Hub; donde no hay datos ciertos se indica "no disponible" y no se estiman cifras inventadas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) causal, tipo transformer denso por capa con 1 experto compartido + 6 expertos enrutados (top-2), instalación multi-escala (atención local deslizante + global), GQA, RMSNorm pre-norm, RoPE (theta 500 000) |
| Parámetros totales | 98 550 272 |
| Parámetros activos | ~61 millones por token |
| Longitud de contexto | Entrenado con secuencias de 2048 tokens; configuración máxima 8192 (no entrenado por encima de 2048) |
| Tipos de cuantización | FP16 safetensors oficial; soporte de cuantización externa (GGUF, etc.) no disponible / no publicado |
| Idiomas soportados | Inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (FP16) |
| Capas / tamaño oculto | 12 capas, hidden size 512 |
| Vocabulario | 48 000 tokens (tokenizer MSSE-Tokenizer) |
| Atención | 8 cabezas Q, 2 cabezas KV; capas locales con ventana deslizante de 4096; capas globales en índices 3, 7 y 11 |
| Bloque experto | SwiGLU, tamaño intermedio 512; router con pérdida de load-balancing (coef. 0.01) |
| Embeddings | 24 576 000 (tied input/output) |
| Dataset de entrenamiento | mateenkhan1122/MSSE-Dataset-Cybersecurity; objetivo 100 M tokens |

## Arquitectura y entrenamiento

El modelo sigue un diseño MoE de 12 capas con dimensión 512, atención GQA (8 cabezas Q, 2 KV) y RoPE (theta 500 000). La atención es multi-escala: las capas 3, 7 y 11 usan atención global y el resto usa ventana deslizante de 4096 tokens, aunque las secuencias de entrenamiento solo llegaron a 2048. Cada capa mezcla 1 experto compartido que se ejecuta siempre con 6 expertos enrutados entre los que se seleccionan los top-2 por token; los expertos son bloques SwiGLU de tamaño intermedio 512. El router incorpora una pérdida auxiliar de balanceo con coeficiente 0.01. La normalización es RMSNorm pre-norm, sin sesgo en las capas lineales, y los embeddings de entrada y salida están atados (24 576 000 parámetros).

El entrenamiento se realizó con AdamW (betas 0.9/0.95), LR pico 6e-4, warmup de 200 pasos y decaimiento coseno al 10 %, weight decay 0.1, clipping de gradiente 1.0, 131 072 tokens por paso y unas 763 pasos previstos (objetivo 100 M tokens), en precisión mixta (bfloat16 o float16) con semilla 1234. La pérdida reportada se sitúa aproximadamente en 2-3. Los documentos del dataset se tokenizaron y empaquetaron en secuencias fijas, concatenando campos como instrucción y respuesta; no hay RLHF, DPO ni ajuste por instrucciones. Los datos provienen del dataset MSSE-Dataset-Cybersecurity del propio autor, descrito en su página del Hub.

## Capacidades

- Generación de texto causal en inglés, orientada a contenido técnico de ciberseguridad (contenidos defensivos, educational, análisis de configuración, etc.).
- Modelo base sin alineamiento: no está ajustado para seguir instrucciones de manera fiable.
- Capacidad de continuación de texto y modelado de secuencias con contexto efectivo de 2048 tokens (configuración máxima 8192 no entrenada).
- No se ha publicado soporte de tool calling/function calling, ni de modos de razonamiento (thinking), ni de visión, audio o modalidades adicionales.
- Multilingüe limitado: declarado solo inglés; calidad fuera de inglés no garantizada.
- Tokenizer propio (MSSE-Tokenizer, 48 000 tokens) y código de modelo propio (`model.py`), no compatible con `AutoModelForCausalLM` de Hugging Face.

## Casos de uso

- Estudio e investigación de arquitecturas MoE pequeñas: por su tamaño (98,55 M totales, ~61 M activos) y código propio, es útil para experimentar con enrutamiento de expertos, atención multi-escala y balanceo de carga en un único GPU.
- Punto de partida para fine-tuning específico en ciberseguridad defensiva: se puede continuar el preentrenamiento o ajustar con datos propios (por ejemplo, guías de hardening, detección de phishing, análisis de logs) siempre que se respete la licencia CC-BY 4.0 y se evalúe cuidadosamente la calidad.
- Generación de texto de apoyo en documentación de seguridad: continuar fragmentos técnicos en inglés (por ejemplo, descripciones de configuración de servidores, explicaciones de vulnerabilidades conocidas) como borradores que un revisor humano valida.
- Experimentación educativa con tokenizers y entrenamiento desde cero: sirve para enseñar el ciclo completo (tokenización, empaquetado, entrenamiento con AdamW y precisión mixta, carga de safetensors).
- Evaluación de metodología: la model card declara pérdida ~2-3 sin benchmarks, lo que convierte al modelo en un caso práctico para discutir métricas de evaluación y su insuficiencia en modelos pequeños.
- Uso como línea base (baseline) en comparativas de modelos especializados en ciberseguridad: al ser público y con licencia abierta, puede servir como referencia de tamaño y coste computacional en estudios reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada es una pérdida aproximada de 2 a 3 durante el entrenamiento, que el propio autor advierte que no muestra la utilidad ni la precisión de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos (98,55 M × 2 bytes) más memoria de activaciones y caché KV; cabe con holgura en cualquier GPU consumer con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2-4 GB de VRAM (RTX 3050, RTX 3060, RTX 4090, A100, H100); el modelo no necesita GPUs de gama alta.
- Cabe en GPU consumer: sí, en modelos muy modestos (por ejemplo, una GTX 1650 de 4 GB o una RTX 3050 de 8 GB son más que suficientes); también funciona en CPU para pruebas de baja latencia.
- Opciones de despliegue: el modelo usa código propio (`model.py`) y tokenizer propio, por lo que no se integra directamente con vLLM, TGI, llama.cpp ni Ollama tal cual; sería necesario convertidor o adaptación manual. El script de la model card usa `safetensors`, `tokenizers`, `huggingface_hub` y PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño, la inferencia secuencial token a token con el código de ejemplo es viable en CPU o GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han publicado resultados de benchmarks ni comparativas con otros modelos en la información proporcionada; los únicos modelos de la misma familia mencionados son MSSE-100M-Urdu-1 a -6 (familia MSSE, especializados en urdu), que sirven como referencia de escala pero no están evaluados en ciberseguridad ni frente a alternativas generalistas.

## Limitaciones y advertencias

- Modelo base pequeño: puede generar texto falso, repetitivo o incoherente; la pérdida ~2-3 no garantiza calidad.
- No sigue instrucciones de forma fiable: no hay ajuste supervisado, RLHF ni DPO.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado solo para una categoría (ciberseguridad); se esperan resultados pobres fuera de ese ámbito y fuera del inglés.
- Contexto efectivo de 2048 tokens; la configuración máxima de 8192 no ha sido entrenada y no debe considerarse fiable.
- Licencia CC-BY 4.0: permite uso comercial y modificación con atribución; no añade restricciones, pero el propio autor pide uso responsable (no malware, no ataques sin autorización, no engaño).
- Riesgo de alucinación alta: no se debe utilizar para decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana.
- Desalineamiento de seguridad: al ser pretrained sin alineamiento, el modelo podría producir contenido inseguro o engañoso si se le induce.
- Uso de código propio (`model.py`) en lugar de la interfaz estándar de `transformers`: requiere revisión del código antes de producción.
- El repositorio tiene 0 descargas y 0 likes: no existe validación externa de la comunidad sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-cyber-01-100m
- Tokenizer MSSE: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Cybersecurity: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Cybersecurity
- Modelos de la familia MSSE-100M-Urdu: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1 (y -2 a -6)
- Paper, blog o demo adicionales: no disponibles
