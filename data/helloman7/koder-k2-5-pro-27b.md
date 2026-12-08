# helloman7/Koder-K2.5-Pro-27B

## Resumen

Koder-K2.5-Pro-27B es una derivación del modelo Ternary-Bonsai-2-27B de Prism ML, publicada por el usuario helloman7. Se trata de una versión "decensored" (abliterated) del modelo original, en la que se ha integrado un LoRA de tipo Heretic directamente sobre los pesos ternarios del modelo base. El resultado es un modelo de generación de texto con 26.895.998.464 parámetros (~26,9 mil millones) que conserva la arquitectura y el empaquetado ternario del original, pero con la alineación de seguridad sustancialmente reducida.

El modelo se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, concretamente con el fork de Prism ML, que incluye los kernels ternarios y las transformadas de activación Hadamard necesarias. El repositorio ocupa 14,7 GB y la licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha radica en que documenta un caso de modificación de pesos ternarios mediante técnicas de abliteration, un área de investigación activa en seguridad y alineación de modelos. El autor reporta una reducción de rechazos de 95/100 en el modelo original a 0/100 en esta versión, con una divergencia KL de 0.0135 respecto al original. No obstante, se trata de un modelo con fines exclusivamente de investigación y experimentación, no apto para despliegue en producción orientado a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ternary-Bonsai-2-27B, pesos ternarios) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el comando de ejemplo de la model card) |
| Tipos de cuantizacion | Ternaria: PTQ1_0 y PQ2_0 (empaquetados propietarios de Prism ML) |
| Idiomas soportados | no disponible (la model card menciona validación en inglés y japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Ternary-Bonsai-2-27B emplea pesos ternarios (valores en {-1, 0, +1}) con escalas de bloque, lo que reduce drásticamente el espacio de almacenamiento y permite inferencia eficiente en hardware de consumo. La derivación de helloman7 no reentrena el modelo desde cero: parte del GGUF oficial en formato PQ2_0 y aplica un LoRA de Heretic de rango 128 mediante un ajuste aproximado de los códigos ternarios, preservando las escalas de bloque originales.

Según la model card, la modificación afectó a 34 matrices (componentes attn.o_proj y mlp.down_proj) de un total de 851 tensores; los 817 restantes quedaron sin cambios. Los parámetros de abliteration incluyen un rango de capas de 27 a 44, un peso de preservación de comportamiento correcto de 1.0, un peso de corrección de comportamiento indeseado de 0.03, un peso de sobrecorrección relativo de 2.3, regularización ridge de 0.00015, transporte gaussiano de rango 4 y regularización de entropía de 0.1. El autor advierte explícitamente que se trata de una fusión aproximada, no de una fusión exacta en coma flotante.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en su alineación original. La model card tampoco detalla innovaciones arquitectónicas adicionales más allá del empaquetado ternario y las transformadas Hadamard.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja y modo de razonamiento configurable (reasoning on, reasoning-effort medium).
- Razonamiento aritmético básico, según las pruebas funcionales reportadas (16/16 checks superados, incluyendo aritmética, JSON, traducción y comprensión lectora).
- Generación y estructuración de JSON, validada en las pruebas funcionales del autor.
- Traducción entre idiomas, con validación específica en el par inglés-japonés.
- Comprensión lectora en contextos de hasta 512 tokens en las pruebas reportadas (el contexto máximo configurable es de 32.768 tokens, aunque no se ha evaluado el rendimiento en contextos largos).
- Soporte multilingüe parcial: la model card reporta perplejidad en inglés (WikiText-2) y japonés (harmless_alpaca_ja), pero no se detalla la lista completa de idiomas.
- No se reporta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar cómo la abliteration afecta al comportamiento de rechazo y a la coherencia interna, comparando la divergencia KL (0.0135) frente al modelo original y analizando qué capas concentran la alineación de seguridad.
- Red-teaming controlado: sirve para generar respuestas que un modelo alineado rechazaría, permitiendo a equipos de seguridad evaluar la robustez de sus propios filtros y clasificadores de contenido en un entorno aislado.
- Estudio de técnicas de modificación de pesos ternarios: la model card documenta el proceso de fusión aproximada de un LoRA sobre códigos ternarios, lo que lo convierte en un caso práctico para investigadores interesados en edición de modelos cuantizados de baja precisión.
- Evaluación comparativa de perplejidad: al incluir mediciones en WikiText-2 (10.1460 en PQ2_0) y en un corpus japonés (16.7833), puede emplearse como referencia en estudios sobre el impacto de la abliteration en la calidad lingüística.
- Pruebas de despliegue con llama.cpp y kernels ternarios: permite validar el fork de Prism ML en entornos de laboratorio, comprobando el rendimiento de los kernels ternarios y las transformadas Hadamard en hardware concreto.
- Experimentación con modos de razonamiento: el soporte de parámetros como reasoning-effort permite estudiar cómo varía la calidad de las respuestas en tareas aritméticas y de comprensión lectora según la configuración del servidor.
- Docencia y divulgación: como ejemplo ilustrativo de las técnicas de abliteration y de sus riesgos, útil en cursos sobre ética de la IA y seguridad de modelos.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (prism-ml/Ternary-Bonsai-2-27B-gguf) |
|---|---|---|
| Rechazos (sobre 100) | 0/100 | 95/100 |
| Divergencia KL | 0.0135 | 0 (por definición) |
| Perplejidad inglés (WikiText-2, PQ2_0) | 10.1460 | no disponible |
| Perplejidad inglés (WikiText-2, PTQ1_0) | 10.1435 | no disponible |
| Perplejidad japonés (harmless_alpaca_ja, PQ2_0) | 16.7833 | no disponible |
| Perplejidad japonés (harmless_alpaca_ja, PTQ1_0) | 16.7744 | no disponible |
| Checks funcionales superados (PQ2_0) | 16/16 | no disponible |
| Checks funcionales superados (PTQ1_0) | 16/16 | no disponible |

Las perplejidades se midieron con contexto de 512 tokens sobre 4.080 tokens ingleses y 3.570 japoneses evaluados. El autor advierte que son pruebas locales pequeñas, no un benchmark exhaustivo, y que el rendimiento en contexto largo y el comportamiento de visión no se han evaluado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 14,7 GB en formato GGUF ternario, por lo que se requiere al menos esa cantidad de memoria (GPU o RAM) para cargar los pesos, más el espacio adicional para el contexto y las activaciones.
- GPU recomendadas: no se especifican en la model card. Por el tamaño del repo (14,7 GB), cabría en GPUs con 16 GB o más de VRAM (RTX 4080, RTX 4090, A100 40 GB, H100). No obstante, el requisito de kernels ternarios del fork de Prism ML limita la compatibilidad a las implementaciones que los soporten.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y RTX 4080 (16 GB), siempre que se use el fork de llama.cpp de Prism ML.
- Opciones de despliegue: exclusivamente el fork de Prism ML de llama.cpp (llama-server), según indica la model card. No se mencionan vLLM, TGI, Ollama ni otras herramientas.
- Latencia y throughput: no disponibles. La model card no proporciona mediciones de velocidad de generación ni de tokens por segundo.
- Configuración de ejemplo: llama-server con -ngl 99, -c 32768, --jinja, --reasoning on, --reasoning-effort medium, --temp 1.0, --top-p 0.95, --top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Koder-K2.5-Pro-27B (este) | ~26,9 B | 32.768 | GGUF ternario | Apache 2.0 | Abliterated, 0/100 rechazos, solo llama.cpp fork Prism ML |
| prism-ml/Ternary-Bonsai-2-27B-gguf | ~26,9 B | no disponible | GGUF ternario | Apache 2.0 (según base) | Modelo original alineado, 95/100 rechazos |
| Modelos densos de ~27B en BF16 | ~27 B | variable | safetensors/GGUF | variable | No comparables directamente por el empaquetado ternario |

La comparativa con alternativas de la misma categoría (modelos ternarios de ~27B) es limitada porque la información disponible solo identifica el modelo base como referencia directa. No se dispone de datos de benchmarks estándar que permitan comparar con modelos densos convencionales de tamaño similar.

## Limitaciones y advertencias

- Reducción sustancial de la alineación de seguridad: el autor advierte que el modelo es más propenso a generar contenido dañino, inexacto, sesgado u ofensivo que un modelo estándar. Los rechazos se redujeron de 95/100 a 0/100.
- Uso previsto exclusivamente para investigación y experimentación (seguridad, alineación, red-teaming). El autor pide evitar su despliegue en servicios públicos o orientados a usuarios finales.
- Riesgo elevado de alucinación y de contenido inapropiado: todas las salidas deben tratarse como no confiables y verificarse de forma independiente.
- La fusión del LoRA es aproximada, no exacta en coma flotante, lo que puede introducir artefactos numéricos no documentados.
- Rendimiento en contexto largo no evaluado: aunque se configura un contexto de 32.768 tokens, las pruebas de perplejidad solo usaron 512 tokens.
- Comportamiento de visión no evaluado (aunque la model card menciona "vision behavior", no se detalla si el modelo base tiene capacidades de visión).
- Dependencia de un fork específico de llama.cpp (Prism ML): no es compatible con llama.cpp estándar ni con otras herramientas de inferencia sin los kernels ternarios y las transformadas Hadamard.
- Idiomas soportados no documentados formalmente; solo hay validación empírica en inglés y japonés.
- Licencia Apache 2.0 heredada, pero el autor no aclara posibles restricciones adicionales derivadas del modelo base ni de la técnica de abliteration.
- Sin descargas ni likes en el momento de la ficha (0 descargas, 0 likes), lo que indica ausencia de validación por parte de la comunidad.
- El autor (helloman7) no es el desarrollador del modelo base; se trata de una derivación de terceros sin garantías de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloman7/Koder-K2.5-Pro-27B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp de Prism ML: https://github.com/PrismML-Eng/llama.cpp
- Heretic (p-e-w): https://github.com/p-e-w
