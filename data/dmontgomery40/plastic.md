# dmontgomery40/plastic

## Resumen

`plastic` (dmotgomery40/plastic) es un modelo de investigación de tipo state-space model (SSM) con mecanismo de test-time-training (TTT). Lo desarrolla el usuario dmontgomery40 y se publica como sandbox de investigación, no como producto. El núcleo del proyecto, PlasticCore (v1 y v2), es un modelo de aproximadamente 6M de parámetros que combina una recurrencia selectiva de espacio de estados con memoria de pesos rápidos intercambiable, entrenada de extremo a extremo a través de su bucle interno. El repositorio incluye también un modelo de chat TTT-MLP preentrenado de 760M parámetros, fine-tuneado para chat, además de una pieza de estado experimental (coordinate block) estudiada sobre pruebas de física.

El problema que aborda es la seguridad de actualizar pesos durante la inferencia: cada entrada es un paso de gradiente, por lo que un input hostil no solo produce una respuesta mala, sino un peso incorrecto aprendido. Para mitigarlo, `plastic` envuelve el bucle interno en un arnés transaccional a nivel de chunk, que decide si confirmar, amortiguar, proyectar, revertir o poner en cuarentena cada actualización usando señales nativas del modelo (loss, sorpresa, tasa de escritura, coste de actualización, curvatura, deriva de sondas y riqueza de riesgo). Además, el sistema soporta consolidación de pesos rápidos a lentos con persistencia verificada por recarga desde disco (S = 0).

Su relevancia actual radica en que resume y sistematiza enfoques recientes de state-space/hybrid TTT (DeltaNet, DeltaProduct, TTT-MLP, Titans, LaCT), añade un componente de supervisión de actualizaciones online inexistente en otros y ofrece un marco reproducible de investigación. El tamaño del repositorio es de 17,4 GB y el modelo solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | State-space model selectivo + memoria de pesos rápidos intercambiable (delta, deltaproduct, swiglu/MLP, riccati); además modelo TTT-MLP de 760M |
| Parámetros totales | ~6M (PlasticCore v1/v2); 760M (TTT-MLP de Sun et al., conversión RetentionLabs) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la memoria se comprime en pesos rápidos de tamaño fijo O(1) en lugar de KV cache) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | mit-with-commercial-use-restriction (campo license: other) |
| Formato de pesos | Safetensors y PyTorch (.pt) |

## Arquitectura y entrenamiento

PlasticCore es un modelo desde cero de aproximadamente 6M de parámetros formado por una recurrencia selectiva de espacio de estados junto a memoria de pesos rápidos enchufable. Las variantes de memoria incluyen `delta`, `chunk`, `deltaproduct` (v2) con acotamiento uniforme acoplado a energía, un flujo de bola de operadores `riccati` opcional y `memory="mlp"` con SwiGLU causal (v2). El modelo se meta-entrena de extremo a extremo a través del bucle interno; la misma pila de bloques sirve tanto para texto como para la física de fricción oculta (physics).

El segundo modelo es un TTT-MLP de 760M parámetros (conversión del modelo de Sun et al., RetentionLabs) cuya capa de secuencia es un MLP de dos capas actualizado con pasos internos de gradiente cada mini-lote de 16 tokens. Se fine-tuneó para chat durante 250 pasos sobre 8.000 conversaciones de SmolTalk. Como componente experimental adicional aparece un "coordinate block": una recurrencia selectiva cuyos pesos rápidos no lineales modifican las coordenadas de su propio estado con transporte canónico exacto, evaluada en un banco de pruebas de mecanismos físicos.

La innovación central es el arnés transaccional: cada chunk se trata como una transacción que mide señales nativas del modelo (pérdida, sorpresa, tasa de escritura, norma de actualización, curvatura, deriva de sondas y riqueza de riesgo anytime-valid) y decide confirmar, amortiguar, proyectar, revertir o poner en cuarentena, sin heurísticas de regex ni palabras clave. Las sesiones se persisten y son ramificables, como un sistema de control de versiones de los pesos plásticos. La consolidación de pesos (sleep v2 SDFT, v3 transplant sin optimizador, v4 ajuste ridge de activaciones multi-documento) se verifica mediante recarga fría desde disco (S = 0). No se han publicado datos sobre el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto autoregresiva mediante recurrencia SSM con memoria de pesos rápidos de tamaño fijo.
- Aprendizaje en tiempo de inferencia (test-time learning): actualización de pesos rápidos durante la lectura de la secuencia, sin KV cache creciente.
- Arnés de seguridad transaccional por chunks: decisión de commit, damp, proyección, rollback o cuarentena.
- Persistencia y ramificación de sesiones (control de versiones de pesos plásticos).
- Consolidación de pesos rápidos a lentos verificada por recarga (S = 0).
- Modelo de chat TTT-MLP de 760M (fine-tune sobre SmolTalk) para conversación.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el aprendizaje test-time en línea es conceptualmente aplicable.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: el arnés transaccional combina un e-process PRM y un QCQP Woodbury con canarios para rollback `I1-strict`.
- Versión v5 experimental en curso (16–17 de diciembre de 2026) con pesos firmados S±; no hay checkpoints publicados.

## Casos de uso

- Investigación en aprendizaje test-time: el modelo permite reproducir y comparar substratos de pesos rápidos (`delta`, `deltaproduct`, `swiglu`, `riccati`) bajo un mismo arnés, lo que facilita el estudio comparativo de cómo se incorpora el contexto en pesos en lugar de en KV cache.
- Estudio de seguridad de actualización online: el arnés transaccional mide sorpresa, tasa de escritura, norma de actualización y deriva de sondas por chunk, por lo que sirve para evaluar ataques de envenenamiento por prompts y estrategias de cuarentena.
- Benchmark de consolidación y persistencia: los bloques Sleep v2/v3/v4, verificados por recarga fría desde disco (S = 0), permiten experimentar con transferencia de pesos rápidos a lentos sin reentrenar.
- Testbeds de física y mecánica: PlasticCore también se entrenó sobre la pila de bloques para "hidden-friction physics", útil para pruebas de modelos recurrentes en dominios de físicas controladas.
- Modelo de chat de referencia a 760M: el TTT-MLP fine-tuneado sobre 8.000 conversaciones de SmolTalk sirve como base conversacional comparable frente a transformers de tamaño similar.
- Evaluación de latencia/memoria conceptual: el uso de memoria O(1) (pesos rápidos de tamaño fijo frente a KV cache O(T)) es adecuado para escenarios de contexto muy largo donde la memoria debe mantenerse constante.
- Docencia y demostraciones: el Live Workbench (plastic.dtmont.com) y el Space de Hugging Face permiten inspeccionar en vivo el comportamiento de las transacciones y la consolidación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona paneles de SQuAD/HotpotQA en la versión v4, pero los considera "expuestos" y excluidos de las afirmaciones v5; no se aportan cifras.

## Requisitos de hardware

- VRAM estimada: no disponible para PlasticCore (~6M; cabría en cualquier GPU o incluso CPU). Para el TTT-MLP de 760M, tampoco se especifica una cifra, pero a fp16 rondaría ~1,5 GB de pesos.
- GPU recomendadas: la model card indica que puede ejecutarse en PyTorch sobre un portátil Apple Silicon o una sola GPU en la nube; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en consumer GPU: sí, según la descripción general (portátil Apple Silicon), aunque sin datos numéricos de VRAM.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparativa cualitativa, sin cifras de rendimiento:

| Dimensión | Standard Transformer | Linear Fast-Weight RNNs (DeltaNet / DeltaProduct / KDA+) | Nonlinear TTT / TTL (TTT-MLP / Titans / LaCT / E²-TTT / TTT-E2E) | plastic (Core + Harness + Sleep) |
|---|---|---|---|---|
| Estado de contexto | KV cache O(T) y atención O(T²) | Matriz S_t fija O(1) | MLP/SwiGLU W_t fijo O(1) + conv/SWA | SSM selectivo h_t + S_t/W_t O(1) y sesiones versionadas |
| Actualización interna | Ninguna | GD online de 1 paso (o rango m) | SGD/momentum/Muon sobre pérdida KV o CE | `delta`/`deltaproduct`/`swiglu`/`riccati` o TTT-MLP de 760M |
| Seguridad de pesos online | Filtros externos, sin mutación | Ninguna | Ninguna (reseteo por documento) | Arnés atómico de 3 copias, e-process PRM → CPC γ_t, QCQP Woodbury + canarios, rollback I1-strict |
| Persistencia en frío (S=0) | Contexto borrado | Resetea S_t | Resetea W_t (salvo RL/KD offline en SLEEP de Google) | Sleep v2 SDFT, v3 zero-optimizer transplant, v4 multi-doc ridge fit |

Además, la model card menciona un Qwen de modelo comparativo observacional (sin capa de test-time-training), pero no concreta la variante ni las cifras de comparación.

## Limitaciones y advertencias

- Modelo de investigación, no producto: la model card lo declara explícitamente como sandbox.
- No hay checkpoints v5 publicados; las afirmaciones v5 son solo provisionales.
- Los paneles de SQuAD/HotpotQA de la versión v4 se consideran expuestos y se excluyen de las afirmaciones v5.
- Solo soporta inglés.
- No se han aportado resultados de benchmarks; no se puede estimar el rendimiento frente a modelos comparables.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Restricciones de licencia: `mit-with-commercial-use-restriction`, lo que implica que el uso comercial está restringido pese al nombre mit; conviene revisar el archivo LICENSE del repositorio.
- La seguridad del aprendizaje en tiempo de inferencia sigue siendo un "superficie" abierta: el arnés mitiga, no elimina, el riesgo de aprender contenido hostil.
- El estado de contexto no es un KV cache clásico; los desarrolladores deben adaptar expectativas y, en su caso, herramientas estándar de despliegue.
- Algunos mecanismos (v3/v4/v5, coordinate block) figuran como experimentales o en curso.

## Enlaces

- Hugging Face: https://huggingface.co/dmontgomery40/plastic
- Live Workbench: https://plastic.dtmont.com
- GitHub: https://github.com/DMontgomery40/plastic
- Space: https://huggingface.co/spaces/dmontgomery40/plastic
- Checkpoint v3-consolidation: https://huggingface.co/dmontgomery40/plastic/tree/b310ae581c2c4eb596d27279bcf3324033cebd91/checkpoints/v3-consolidation
- TTT chat safetensors: https://huggingface.co/dmontgomery40/plastic/blob/main/text-chat/model.safetensors
- PlasticCore texto: https://huggingface.co/dmontgomery40/plastic/blob/main/text/checkpoint.pt
- PlasticCore física: https://huggingface.co/dmontgomery40/plastic/blob/main/physics/checkpoint.pt
- Instrucciones de descarga: docs/checkpoints.md (en el repositorio)
- Referencias arXiv citadas en tags: arxiv:2306.09306, arxiv:2407.04620, arxiv:2411.12537, arxiv:2502.10297, arxiv:2601.19897, arxiv:2602.15799, arxiv:2602.16093, arxiv:2603.02196, arxiv:2603.04549, arxiv:2604.17691, arxiv:2605.20616, arxiv:2605.22791, arxiv:2606.03979, arxiv:2607.22962, arxiv:2607.28322, arxiv:2608.21308, arxiv:2609.00536, arxiv:2610.13267, arxiv:2610.26834, arxiv:2611.13680, arxiv:2611.34051.
