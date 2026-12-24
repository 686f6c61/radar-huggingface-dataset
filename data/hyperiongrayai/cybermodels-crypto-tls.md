# HyperionGrayAI/cybermodels-crypto-tls

## Resumen

HyperionGrayAI/cybermodels-crypto-tls (v0.4) es un adaptador LoRA de PEFT orientado a seguridad defensiva, especializado en criptografía aplicada y endurecimiento de TLS 1.3. Lo desarrolla HyperionGrayAI y se construye sobre el modelo base Qwen/Qwen3-Coder-Next, del que hereda arquitectura, tamaño y ventana de contexto (no detallados en la información disponible).

El modelo resuelve la necesidad de respuestas técnicamente fiables y "source-grounded" sobre disciplina de nonces en AEAD, hashing de contraseñas, verificación en tiempo constante, configuración de TLS 1.3 y gestión de claves. Su entrenamiento emplea una técnica poco habitual: adaptación de rango 4 sobre `lm_head` con MeZO nativo sin GPU y pTPU VNNI ("GPUless"), lo que lo hace relevante para equipos que quieren ajustar modelos sin infraestructura de GPU dedicada.

La evaluación held-out publicada, con cero fuga de pasajes entre entrenamiento y test, muestra mejoras modestas sobre el modelo base en NLL y precisión top-1, tanto en modo cerrado como con recuperación FTS5. El repositorio incluye el adaptador en safetensors, la configuración PEFT, un índice SQLite FTS5 offline y artefactos de procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre modelo base transformer (Qwen/Qwen3-Coder-Next); rango 4 con adaptación dispersa de `lm_head` |
| Parametros totales | No disponible (depende del modelo base Qwen3-Coder-Next; el adaptador LoRA no declara recuento) |
| Parametros activos | No disponible (no es MoE en el adaptador; el base no se especifica) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantización dependería del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter_model.safetensors + adapter_config.json) |
| Libreria | peft |
| Aviso GPUless | Entrenado sin GPU mediante MeZO nativo + pTPU VNNI |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 que modifica principalmente la cabeza de salida (`lm_head`) del modelo base Qwen/Qwen3-Coder-Next, mediante adaptación dispersa. El entrenamiento se realizó con una variante de MeZO (zeroth-order optimization) "nativa" combinada con pTPU VNNI, sin uso de GPU, y con la premisa explícita de cero fuga de pasajes entre splits de entrenamiento y validación. El dataset de entrenamiento no se describe en detalle más allá de referencias al conjunto y catálogo Cybermodels v0.4.

La finalidad del ajuste es inyectar conocimiento técnico defensivo concreto sobre criptografía y TLS 1.3, complementado por un índice de referencia offline en SQLite con FTS5 (references.sqlite) para escenarios de generación aumentada por recuperación. La evaluación held-out se ejecutó en dos condiciones: sin recuperación (test-closed) y con recuperación FTS5 (test-rag), lo que permite medir el efecto del adaptador y del RAG por separado.

## Capacidades

- Generación de texto técnico en inglés sobre seguridad defensiva.
- Conocimiento especializado en criptografía aplicada: disciplina de nonces en cifrado AEAD, hashing de contraseñas, verificación en tiempo constante.
- Conocimiento especializado en TLS 1.3: configuración, gestión de claves y endurecimiento.
- Integración con un índice de referencia offline (SQLite FTS5) para respuestas con recuperación de pasajes.
- Hereda las capacidades del modelo base Qwen/Qwen3-Coder-Next (generación de texto y razonamiento), aunque el adaptador se centra en un dominio estrecho.
- Soporte de tool calling / function calling, agentes, capacidades multilingües y visión: no disponibles como capacidades declaradas específicamente para este adaptador.
- Capacidades especiales: adaptación ligera (LoRA rango 4) combinable con el modelo base; entrenamiento GPUless.

## Casos de uso

- Asistente de revisión de configuración TLS 1.3: el modelo puede responder preguntas sobre cifrados permitidos, gestión de claves y parámetros de endurecimiento, apoyándose en el índice FTS5 para citar pasajes de referencia.
- Auditoría de disciplina de nonces en códigos AEAD: útil para detectar reutilización de nonces o patrones inseguros en revisiones de código, dado su entrenamiento específico en esa materia.
- Recomendaciones de hashing de contraseñas: apoyo a guías internas de seguridad para elegir algoritmos y parámetros (p. ej., funciones de derivación de claves de contraseñas).
- Verificación en tiempo constante: consultoría para equipos que implementan comparaciones de secretos y necesitan evitar canalizaciones laterales.
- Formación y documentación interna de seguridad: generación de material técnico defensivo en inglés, con trazabilidad hacia pasajes de referencia.
- Pipeline de soporte a analistas SOC: respuestas asistidas por recuperación sobre configuraciones seguras, reduciendo alucinaciones mediante el índice offline.
- Prototipado de asistentes de seguridad con presupuesto de GPU reducido: al ser un adaptador LoRA entrenado GPUless, puede desplegarse sobre el base en entornos limitados.

## Benchmarks y rendimiento

Datos de evaluación held-out publicados en la model card (cero fuga de pasajes entre train y test):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 262 | 49.62% | 52.29% | 3.157 | 3.028 |
| Con recuperación FTS5 (`test-rag`) | 665 | 75.04% | 75.19% | 1.894 | 1.836 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA es de tamaño reducido (repo declarado como 0.0 GB), pero el modelo base Qwen/Qwen3-Coder-Next determina la mayor parte del consumo.
- GPU recomendadas: no disponibles; el autor enfatiza entrenamiento GPUless (MeZO + pTPU VNNI), lo que sugiere despliegue en hardware sin GPU o con aceleradores alternativos, aunque no se detallan.
- Cabe en GPU de consumo: no disponible (depende del base).
- Opciones de despliegue: PEFT sobre Transformers; no se declaran integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables en la misma categoría (adaptadores LoRA de seguridad defensiva sobre Qwen3-Coder-Next) ni de datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Dominio muy estrecho: el adaptador está especializado en criptografía aplicada y TLS 1.3; fuera de ese ámbito su utilidad y calidad dependerán del modelo base.
- Idioma: entrenado y evaluado solo en inglés (en).
- Riesgo de alucinación: como cualquier modelo generativo, aunque el uso con recuperación FTS5 (`test-rag`) reduce la NLL respecto a la condición cerrada.
- Mejoras moderadas: en `test-closed` la mejora top-1 es de ~2,7 puntos y en `test-rag` apenas ~0,15 puntos; el valor añadido del adaptador es limitado cuando se usa con recuperación.
- Licencia Apache 2.0: permisiva para uso comercial, siempre respetando los términos del modelo base Qwen/Qwen3-Coder-Next.
- Tamaño de evaluación reducido (262 y 665 tokens en los conjuntos held-out), lo que limita la generalización de las cifras.
- No se detallan sesgos conocidos ni restricciones adicionales de producción.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-crypto-tls
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
