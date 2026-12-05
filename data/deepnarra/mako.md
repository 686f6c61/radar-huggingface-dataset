# DeepNarra/Mako

## Resumen

DeepNarra Mako 1.0 es un modelo de lenguaje de 28,5 millones de parámetros desarrollado por la organización DeepNarra, orientado a inferencia en el extremo (edge) y a la investigación en decodificación especulativa. Se presenta como un motor de "salto especulativo" que combina Multi-Token Prediction con cuatro cabezas de borrador (k=4), Prompt Lookup Decoding con ventana de n-gramas de 50 tokens (k=50) y una máscara de atención Causal DAG que verifica árboles de candidatos en un único pase forward. Su arquitectura interna se describe como un MoE jerárquico (h-MoE) con 23 macro-motores y selección top-2 de micro-expertos más un experto compartido, lo que deja unos 6,2 millones de parámetros activos por token.

El modelo se distribuye tanto en safetensors (108,94 MB, 1.330 tensores) como en un GGUF ternario nativo BitNet b1.58 con cuantización TQ1_0 a 1,58 bits por peso, que ocupa solo 5,85 MB. Esta combinación de tamaño reducido y formato ternario lo hace apto para despliegue en dispositivos con recursos muy limitados, incluidos entornos de un solo hilo o CPU. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual reside en la experimentación con técnicas de aceleración de decodificación (MTP, PLD, verificación DAG) sobre un modelo deliberadamente pequeño, de modo que los investigadores pueden validar estas técnicas sin grandes costes de cómputo. No obstante, conviene subrayar que la model card no incluye resultados de benchmarks estándar ni comparaciones con modelos de referencia, por lo que su rendimiento real en tareas de calidad no está cuantificado públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepNarraMakoForCausalLM: transformer causal con MoE jerárquico (h-MoE), MTP k=4, PLD k=50 y máscara de atención Causal DAG |
| Parametros totales | 28.519.602 (28,5 M) |
| Parametros activos | ~6,2 M por token (23 macro-motores × top-2 micro-expertos + experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BitNet b1.58 ternario TQ1_0 (1,58 bits/peso); safetensors en precisión original no especificada |
| Idiomas soportados | inglés y multilingüe (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 108,94 MB) y GGUF (model-TQ1_0.gguf, 5,85 MB) |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer causal con un MoE jerárquico de 23 macro-motores, cada uno con micro-expertos y selección top-2 más un experto compartido, lo que resulta en aproximadamente 6,2 millones de parámetros activos por token sobre un total de 28,5 millones. Sobre esta base se añaden tres mecanismos de aceleración: cabezas de predicción multi-token (k=4) que proponen los tokens t+1 a t+4 en paralelo, un buscador de n-gramas (PLD, k=50) que reutiliza spans del prompt o del contexto para borradores de coste casi nulo, y una máscara de atención Causal DAG que empaqueta las ramas candidatas y las verifica en un solo pase forward. El autor afirma que esta verificación no introduce deriva en la distribución respecto a la decodificación greedy o por muestreo.

En cuanto a los datos, la model card cita FineWeb-Edu, Aya Collection, CodeFeedback-Filtered-Instruction, no_robots y un flujo de razonamiento procedimental generado y verificado con SymPy. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la receta de destilación o el proceso de entrenamiento de las cabezas especulativas, más allá de que se entrenan junto a la cabeza causal principal. La información sobre innovaciones es descriptiva y proviene únicamente de la model card, sin paper asociado.

## Capacidades

- Generación de texto causal autoregresiva en inglés y otros idiomas, según las etiquetas de la model card.
- Razonamiento procedimental y matemático, con mención explícita a un flujo de datos verificado con SymPy.
- Generación de código y respuesta a instrucciones, apoyada en el dataset CodeFeedback-Filtered-Instruction.
- Decodificación especulativa integrada mediante MTP k=4 y PLD k=50, pensada para acelerar la generación en cargas estructuradas (código, JSON, bloques repetitivos).
- Verificación de árboles de candidatos mediante atención Causal DAG en un único pase.
- Ejecución en formato ternario BitNet b1.58 (TQ1_0) para despliegue de bajo consumo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en decodificación especulativa: el modelo sirve como banco de pruebas para medir la ganancia de MTP k=4 y PLD k=50 frente a decodificación autoregresiva estándar, gracias a su tamaño reducido y a la verificación DAG en un solo pase.
- Despliegue en dispositivos edge: con un GGUF ternario de 5,85 MB, puede ejecutarse en microcontroladores, Raspberry Pi o móviles mediante Ollama o llama.cpp, cubriendo tareas de generación corta y autocompletado.
- Autocompletado de código en IDE: el PLD k=50 aprovecha los n-gramas del contexto para proponer spans repetitivos, lo que encaja en editores con recursos limitados y en entornos sin GPU.
- Generación de JSON estructurado: la combinación de PLD y verificación DAG acelera la producción de salidas con esquemas repetitivos, útil en pipelines de extracción de datos o formateo.
- Prototipado rápido de asistentes conversacionales: al ser un modelo pequeño con licencia Apache 2.0, permite iterar sobre prompts y flujos multi-turno sin coste de infraestructura significativo, aunque con calidad limitada por su escala.
- Educación y demostraciones: su tamaño y su formato ternario lo hacen idóneo para explicar en clase cómo funcionan el MoE, la decodificación especulativa y la cuantización BitNet en un portátil convencional.
- Pruebas de regresión en pipelines de inferencia: sirve como modelo de referencia ligero para validar integraciones con vLLM, llama.cpp u Ollama antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una velocidad base medida de 287,6 tokens/s (55,63 ms de latencia) en una Tesla T4 antes de la multiplicación especulativa, y afirma que el diseño apunta a 1.000-3.000+ tokens/s con saltos de árbol especulativos. No se aportan cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación de calidad.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en safetensors (108,94 MB de pesos) y de unos pocos megabytes en GGUF TQ1_0 (5,85 MB), más el overhead de activaciones y caché KV, que no se detalla.
- GPU recomendadas: el autor reporta mediciones en Tesla T4; por tamaño, cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobrada. También es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en entornos integrados.
- Opciones de despliegue: Ollama (con Modelfile incluido), llama.cpp para el GGUF TQ1_0, y carga directa de safetensors con transformers/safetensors. Compatibilidad con vLLM o TGI no está confirmada en la información disponible.
- Latencia y throughput: 287,6 tokens/s y 55,63 ms por paso en Tesla T4 como base; el autor proyecta 1.000-3.000+ tokens/s con decodificación especulativa, si bien estas cifras no están verificadas de forma independiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepNarra Mako 1.0 | 28,5 M (6,2 M activos) | no disponible | Apache 2.0 | safetensors, GGUF TQ1_0 | MTP k=4, PLD k=50, verificación DAG |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Modelo pequeño de referencia de Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Mayor capacidad, contexto largo |
| BitNet b1.58 2B4T | 2.000 M | 4.096 tokens | MIT | safetensors, GGUF ternario | Referencia de cuantización ternaria a mayor escala |

La comparación es orientativa: Mako es entre 5 y 70 veces menor que las alternativas citadas y no publica métricas de calidad que permitan una comparación directa. Su interés diferencial está en los mecanismos de decodificación especulativa y en el formato ternario extremo, no en la calidad bruta de generación.

## Limitaciones y advertencias

- Con 28,5 millones de parámetros totales y 6,2 millones activos, la capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es muy limitada en comparación con modelos de miles de millones de parámetros.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) ni comparaciones independientes; las cifras de velocidad provienen del propio autor.
- La longitud de contexto no está especificada, lo que impide planificar cargas con prompts largos.
- El soporte multilingüe se declara de forma genérica ("multilingual") sin lista de idiomas ni evaluaciones por idioma; el castellano no está confirmado.
- Riesgo de alucinación elevado por la escala reducida del modelo y por la falta de fases de alineación documentadas (RLHF/DPO no confirmados).
- La cuantización TQ1_0 a 1,58 bits puede degradar la calidad respecto a los pesos en safetensors; no se documenta la pérdida asociada.
- La licencia Apache 2.0 permite uso comercial, pero los datasets de atribución incluyen no_robots bajo CC-BY-NC-4.0, lo que conviene revisar si se reentrena o redistribuye el modelo con esos datos.
- La model card contiene afirmaciones de marketing ("Zero Fake Scores Policy", "Sovereign Edge") sin verificación externa; conviene tratar las cifras de rendimiento con cautela.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepNarra/Mako
- Organización DeepNarra: https://huggingface.co/DeepNarra
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Aya Collection: https://huggingface.co/datasets/CohereForAI/aya_collection
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset no_robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- SymPy: https://www.sympy.org
