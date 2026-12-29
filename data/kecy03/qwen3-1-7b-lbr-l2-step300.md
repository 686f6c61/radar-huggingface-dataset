# kecy03/Qwen3-1.7B-LBR-L2-step300

## Resumen

Qwen3-1.7B-LBR-L2-step300 es un checkpoint experimental publicado por el usuario kecy03 que combina los pesos del modelo base Qwen/Qwen3-1.7B con un router entrenado denominado LBR (Local Branch Routing), en su variante de profundidad L=2. Se trata de una exportación de inferencia en BF16 que incluye, además de los pesos del transformer, el router entrenado (fichero lbr_router.pt), el tokenizador y la configuración del modelo. El objetivo declarado es evaluar el enrutado dinámico de rutas locales sobre un modelo de razonamiento de 1.720 millones de parámetros.

El checkpoint corresponde al paso 300 de entrenamiento del router, lo que lo sitúa como un artefacto intermedio de investigación más que como un modelo listo para producción. No añade parámetros al backbone: los 1.720.574.976 parámetros del repositorio coinciden con los del Qwen3-1.7B original, de modo que la única capa nueva es el router LBR, que decide qué ramas locales se activan en la inferencia.

Su relevancia es limitada pero concreta: sirve como referencia reproducible para probar si el enrutado jerárquico por conjuntos (hierarchical_set) con umbral 0.5 reduce el coste de cómputo manteniendo capacidades de razonamiento en modelos pequeños. El modelo requiere una implementación de SGLang parcheada con soporte LBR; no funciona en librerías estándar sin ese código, y el repositorio no documenta licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 con router LBR (Local Branch Routing) acoplado; el backbone no se modifica |
| Parametros totales | 1.720.574.976 (según metadatos del Hub) |
| Parametros activos | No es MoE; el router selecciona ramas locales por capa (lbr_depth=2, lbr_width=3, lbr_prune_width=10) |
| Longitud de contexto | No disponible en la model card; el límite de respuesta empleado en la evaluación fue de 4096 tokens |
| Tipos de cuantizacion | No disponible; exportación en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (más lbr_router.pt en formato PyTorch); biblioteca transformers |

## Arquitectura y entrenamiento

El modelo parte del Qwen3-1.7B, un transformer causal estándar de 1.720 millones de parámetros, y le superpone un mecanismo LBR que se ejecuta únicamente durante la inferencia con un runtime compatible. El router se configura con cinco hiperparámetros explícitos en la model card: `enable_lbr=True`, `lbr_depth=2`, `lbr_width=3`, `lbr_prune_width=10`, `lbr_threshold=0.5` y `lbr_router_type="hierarchical_set"`. Con L=2 y ancho 3, el router gestiona hasta 3 ramas locales en 2 niveles de profundidad, podando 10 candidatas y descartando aquellas cuya puntuación quede por debajo de 0,5. El checkpoint corresponde al paso 300 del entrenamiento del router; el procedimiento de entrenamiento completo, el dataset y el número de tokens no están documentados en la model card.

No se menciona en la información disponible ningún proceso de RLHF, DPO ni ajuste por preferencias posterior. La evaluación reportada por el autor empleó BF16, temperatura 1.0, top-p 0.95, top-k -1 y un límite de 4096 tokens por respuesta, lo que indica un ajuste orientado a medir el efecto del enrutado sobre generaciones largas y razonamiento abierto, no a una evaluación cerrada de conocimiento.

## Capacidades

- Generación de texto autoregresiva en inglés y, potencialmente, multilingüe por herencia del Qwen3-1.7B (no confirmado en la model card).
- Razonamiento en modo thinking: la model card etiqueta el modelo con "reasoning", aunque no se especifican resultados que lo cuantifiquen.
- Conversación multi-turno: el modelo se publica con pipeline text-generation y tag "conversational".
- Razonamiento en varios pasos y respuesta de hasta 4096 tokens en la configuración de evaluación.
- Enrutado dinámico local (LBR) activable en runtime: no es una capacidad funcional visible para el usuario, sino un mecanismo de eficiencia estructural.
- Soporte de tool calling y de agentes: no confirmado en la información disponible (el modelo base Qwen3 sí lo soporta, pero este checkpoint no lo documenta).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre enrutado dinámico: el caso principal del checkpoint es reproducir el experimento LBR. Con `lbr_router_checkpoint="<model directory>/lbr_router.pt"` y los parámetros de la model card se puede medir cuántas ramas se activan y cómo varía la calidad frente al Qwen3-1.7B sin router en prompts de razonamiento de hasta 4096 tokens.
- Estudio del efecto del umbral: `lbr_threshold=0.5` y `lbr_prune_width=10` permiten barrer valores y analizar la curva calidad/coste del enrutado en un modelo de 1.7B, un tamaño asequible para cargas experimentales repetidas.
- Evaluación comparativa de checkpoints intermedios: al estar etiquetado como step 300, encaja en un protocolo de seguimiento de la convergencia del router, con evaluaciones a temperatura 1.0 y top-p 0.95 coherentes con la configuración del autor.
- Generación de texto conversacional en laboratorio: con 1.720 millones de parámetros en BF16 (unos 3,44 GB de pesos), el modelo cabe en una GPU de 8 GB y permite prototipar asistentes conversacionales con contexto de trabajo de 4096 tokens.
- Desarrollo de extensiones de servidor: el checkpoint incluye `lbr_router.pt` y la configuración con los hiperparámetros de enrutado, útil para portar el mecanismo LBR a otros runtimes o a versiones más recientes de SGLang.
- Validación de integridad de exportación: la model card describe el contenido exacto del repositorio (pesos Qwen3-1.7B, router, tokenizador y config), lo que permite usarlo como referencia de un formato de exportación reproducible antes de publicar checkpoints LBR definitivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta los parámetros de evaluación (BF16, temperature 1.0, top-p 0.95, top-k -1, límite de 4096 tokens) sin incluir tablas de resultados ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 3,44 GB de pesos más overhead de activaciones, KV cache y memoria del runtime; con 4096 tokens de contexto por respuesta, se recomienda al menos 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090); para servir en producción, A10G, L4 o A100 si se prioriza tamaño de batch y latencia.
- GPU de consumo: sí cabe en GPUs consumer de gama media con 8 GB o más en BF16. No hay cifras de cuantización publicadas para este checkpoint (el repositorio solo contiene BF16), por lo que no se pueden confirmar tamaños GGUF o AWQ.
- Opciones de despliegue: el autor exige "an LBR-enabled SGLang implementation"; además, la model card indica `library_name: transformers` y el Hub marca el modelo como compatible con text-generation-inference y endpoints. Sin el parche LBR de SGLang, el router `lbr_router.pt` no se ejecuta y la inferencia se reduce al Qwen3-1.7B base.
- Latencia y throughput: no disponibles. No hay mediciones publicadas, y el LBR introduce un coste adicional de selección de ramas que dependerá del hardware y del umbral configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kecy03/Qwen3-1.7B-LBR-L2-step300 | 1.720.574.976 | No disponible (evaluado con 4096 tokens de respuesta) | Transformer + router LBR experimental | No disponible | Hugging Face, 0 descargas, requiere SGLang con LBR |
| Qwen/Qwen3-1.7B (modelo base) | 1.720.574.976 (aprox.) | No disponible en esta ficha | Transformer denso con thinking mode | No disponible en la información proporcionada | Hugging Face, ampliamente disponible |
| Modelos densos de ~1.5-2B de la familia Qwen3 / alternativas locales | No disponible en la información proporcionada | No disponible | Transformer denso | No disponible | No disponible |

La comparación cuantitativa con el Qwen3-1.7B base no es posible con los datos disponibles: el checkpoint no publica métricas de calidad, y la información de la model card se limita a los hiperparámetros de enrutado y de evaluación. Funcionalmente comparten pesos y tokenizador, así que cualquier diferencia medible se atribuiría únicamente al router LBR.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 300 del entrenamiento del router; no hay evidencia de convergencia ni de selección por mejor rendimiento.
- Dependencia de software no estándar: requiere una implementación de SGLang con soporte LBR y los parámetros exactos de la model card; con transformers estándar no se aprovecha el router.
- Ausencia total de benchmarks: no se publican resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede garantizar calidad frente al Qwen3-1.7B sin router.
- Licencia no disponible: no se puede confirmar el uso comercial, la redistribución ni la compatibilidad con licencias de terceros. Antes de cualquier uso en producción hay que contactar con el autor y revisar la licencia heredada del Qwen3-1.7B.
- Idiomas no documentados: aunque el modelo base es multilingüe, este checkpoint no declara idiomas soportados.
- Riesgo de alucinación: inherente a un modelo de 1.7B sin métricas de evaluación disponibles; no hay resultados de fiabilidad factual.
- Repositorio recién publicado: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide el funcionamiento del checkpoint ni la reproducibilidad del enrutado.
- Menor popularidad e integraciones: al ser un artefacto de investigación con un runtime específico, no está cubierto por herramientas estándar como llama.cpp, Ollama o TGI sin trabajo de adaptación.
- El modelo base Qwen3-1.7B puede emitir etiquetas think de razonamiento; con el router LBR activado, el comportamiento de esas etiquetas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kecy03/Qwen3-1.7B-LBR-L2-step300
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos asociados a este modelo.
