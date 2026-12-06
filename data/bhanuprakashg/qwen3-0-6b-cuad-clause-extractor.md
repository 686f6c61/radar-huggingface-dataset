# bhanuprakashg/qwen3-0.6b-cuad-clause-extractor

## Resumen

El modelo `bhanuprakashg/qwen3-0.6b-cuad-clause-extractor` es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base Qwen3-0.6B de Alibaba. Su propósito es la extracción de cláusulas contractuales: recibe un fragmento de un contrato comercial y devuelve una lista JSON con las cláusulas identificadas y el pasaje copiado de forma literal. Forma parte del proyecto Supplier Contract Risk GraphRAG, donde alimenta la parte de cláusulas de un grafo de conocimiento para responder preguntas sobre riesgos en contratos de proveedores.

El adaptador se entrena con el conjunto de datos CUAD (Atticus Project) más un dataset propio de QA sobre contratos. La arquitectura subyacente es un transformer decoder-only de 0,6 mil millones de parámetros, y el adaptador LoRA se aplica sobre las proyecciones de atención y MLP (q, k, v, o, gate, up, down). El contexto del modelo base es de 32 768 tokens según la familia Qwen3, aunque la model card no lo confirma explícitamente para este adaptador.

La relevancia de esta ficha es doble: por un lado, documenta un caso de extracción de información estructurada con un modelo pequeño; por otro, el autor publica explícitamente un resultado negativo (span F1 de 0,0 % en el conjunto de test) como ejercicio de transparencia. Esto lo convierte en un ejemplo útil de lo que no funciona a pequeña escala y de la importancia de validar antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen3 soporta 32 768 tokens, pero no se confirma para este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización a 8 y 4 bits, pero no se documenta aquí) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre el modelo base Qwen3-0.6B. La configuración de LoRA es r=16, alpha=32, dropout=0.05, y se aplica a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El modo de pensamiento (thinking mode) del modelo base está desactivado. El entrenamiento se realizó con 300 filas de entrenamiento (de un conjunto de 4 330 fragmentos de 383 contratos de CUAD con nombres anonimizados), 1 época, y 30 filas omitidas por superar los 3 072 tokens. El tiempo de entrenamiento fue de 1 120 segundos en un dispositivo MPS (Mac). El checkpoint seleccionado corresponde al paso 270, con una pérdida de entrenamiento de 0,2847 y un F1 de validación de 0,0.

El conjunto de datos de entrenamiento es `extractor/train` del dataset `bhanuprakashg/supplier-contract-risk-qa`, que contiene 4 330 fragmentos de 383 contratos de CUAD con nombres reemplazados. Se mantuvo un 30,0 % de fragmentos sin cláusulas para que el modelo aprendiera a devolver listas vacías. Se cubren 35 tipos de cláusulas vistas en entrenamiento y 6 tipos reservados para test (Change Of Control, Insurance, Ip Ownership Assignment, Liquidated Damages, Non-Compete, Post-Termination Services). No se menciona el uso de RLHF ni DPO; el entrenamiento es supervisado con ejemplos de extracción.

## Capacidades

- Extracción de cláusulas contractuales: recibe un fragmento de contrato y devuelve una lista JSON con el tipo de cláusula y el pasaje literal.
- Generación de texto estructurado en formato JSON, con instrucciones específicas sobre el formato de salida.
- Manejo de listas vacías cuando no se detectan cláusulas del tipo solicitado.
- Capacidad de copiar texto de forma literal (verbatim) del fragmento de entrada.
- Soporte de 35 tipos de cláusulas vistos en entrenamiento (Affiliate License, Anti-Assignment, Audit Rights, Cap On Liability, etc.).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras capacidades especiales.
- Capacidad multilingüe limitada al inglés, según la model card.
- El modelo base Qwen3-0.6B tiene capacidades generales de generación de texto y razonamiento, pero el adaptador está especializado y no se evalúan esas capacidades en la model card.

## Casos de uso

- Extracción de cláusulas en contratos de proveedores: el adaptador puede procesar fragmentos de contratos y devolver una lista JSON de cláusulas, que luego se integra en un grafo de conocimiento para GraphRAG. Es adecuado por su bajo coste computacional (8,7 segundos por contrato en MPS) y su formato de salida estructurado.
- Construcción de grafos de conocimiento legales: las cláusulas extraídas se pueden usar como nodos y aristas en un grafo para responder preguntas sobre riesgos contractuales, aunque el rendimiento actual (F1 de 0,0 %) limita su utilidad en producción.
- Prototipado rápido de pipelines de extracción de información: sirve como ejemplo de integración de un adaptador LoRA con PEFT y transformers para tareas de extracción, y como línea base para comparar con modelos más grandes.
- Investigación sobre resultados negativos en modelos pequeños: el modelo documenta explícitamente que un modelo de 0,6B con 300 filas de entrenamiento no es suficiente para extracción de cláusulas, lo que es útil para calibrar expectativas en proyectos de investigación.
- Evaluación de la relación coste-rendimiento: el adaptador es un 48,2 % más rápido que un modelo prompted de 4B (8,7 s frente a 16,8 s por contrato) y cuesta aproximadamente la mitad (0,0024 USD frente a 0,0047 USD por contrato), lo que permite comparar alternativas en términos de eficiencia.
- Generación de datos sintéticos o aumentación de datasets: aunque no está diseñado para ello, el formato de salida JSON y la capacidad de copiar texto literal podrían usarse para generar ejemplos etiquetados en un pipeline de aumentación, siempre que se valide la calidad.
- Educación y formación en extracción de información legal: el código de uso y la configuración de LoRA sirven como material didáctico para entender cómo se entrena y despliega un adaptador PEFT en un dominio especializado.

## Benchmarks y rendimiento

| Extractor | Span F1, test_contracts (tipos vistos) | Span F1, test_heldout_types | Exact-match F1, test_contracts | Fallos de parseo | Segundos por contrato | Coste por contrato | Dispositivo |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 prompted (solo instrucciones; muestra fija de 60 fragmentos) | 1,1 % | 2,8 % | 0,2 % | 1,7 % | 16,8 | 0,0047 USD | mps |
| Este adaptador (LoRA sobre Qwen3-0.6B) | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 8,7 | 0,0024 USD | mps |

El coste por contrato se calcula como segundos de GPU por contrato multiplicado por 1,0 USD por hora (precio de referencia de una GPU en la nube pequeña; la GPU de Kaggle usada es gratuita). La relación de tiempo entre fine-tuned y prompted es de 0,518. La precisión de respuesta downstream con grafos de cada extractor (mismo modelo de respuesta, conjunto de evaluación extendido) es: GraphRAG con este adaptador 22,6 %, con el grafo gold 39,6 % (el grafo del extractor prompted no se ejecutó por cómputo).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en bfloat16 requiere aproximadamente 1,2 GB de VRAM; el adaptador LoRA añade una cantidad mínima (el repositorio ocupa 0,1 GB). En cuantización de 8 bits, la VRAM se reduce a aproximadamente 0,6 GB; en 4 bits, a unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en bfloat16. Se ha probado en MPS (Mac) y en GPU de Kaggle (gratuita). Para producción, se recomienda una GPU T4, RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el adaptador se puede cargar con `peft` y `transformers` (como se muestra en la model card). También se puede convertir a GGUF para usarlo con llama.cpp u Ollama, aunque no se documenta en la model card. Para servir en producción, se puede usar vLLM o TGI con el modelo base y el adaptador, pero no se proporcionan configuraciones específicas.
- Latencia y throughput estimados: 8,7 segundos por contrato en MPS para el adaptador, según la tabla de resultados. No se proporcionan datos de throughput (tokens por segundo) ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (span F1 en test_contracts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3-0.6B) | 0,6B | No disponible | 0,0 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 prompted | 4B | No disponible | 1,1 % | Apache-2.0 | Hugging Face |
| Modelo gold (grafo de referencia) | No aplica | No aplica | No disponible (se usa como referencia para downstream) | No aplica | No aplica |

No se dispone de comparación con otros adaptadores LoRA específicos para extracción de cláusulas CUAD en la información proporcionada. El modelo base Qwen3-0.6B es comparable a otros modelos pequeños como Llama-3.2-1B o Gemma-2-2B, pero no se han evaluado en esta tarea.

## Limitaciones y advertencias

- Resultado negativo explícito: el adaptador tiene un span F1 de 0,0 % en contratos de test no vistos; devuelve principalmente listas vacías. No debe usarse para construir un grafo de conocimiento en producción.
- Entrenamiento reducido: solo 300 filas, 1 época, y 30 filas omitidas por longitud. El autor indica que la receta a escala completa (Qwen3-1.7B, 1 200+ filas) está en el repositorio del proyecto, pero no se incluye aquí.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con CUAD (contratos en inglés de Estados Unidos) puede tener sesgos hacia ese tipo de contratos y jurisdicción.
- Riesgo de alucinación: el modelo puede generar pasajes que no están literalmente en el fragmento, aunque el entrenamiento enfatiza la copia literal. No se ha medido la tasa de alucinación.
- Limitaciones de contexto: el entrenamiento omitió fragmentos de más de 3 072 tokens, por lo que el modelo puede fallar con fragmentos largos. No se confirma la longitud de contexto efectiva del adaptador.
- Limitaciones de idioma: solo inglés; no se ha entrenado ni evaluado en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara que es investigación personal y experimental, sin garantías. No es asesoramiento legal, financiero ni de cumplimiento.
- Caveat para producción: el autor advierte explícitamente que no se use para construir un grafo. Cualquier uso en producción requiere validación exhaustiva y probablemente un modelo de mayor tamaño o más datos.

## Enlaces

- Hugging Face: https://huggingface.co/bhanuprakashg/qwen3-0.6b-cuad-clause-extractor
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/bhanuprakashg/supplier-contract-risk-qa
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad
- Repositorio del proyecto (mencionado en la model card, no se proporciona URL directa): no disponible
- Paper de CUAD (Atticus Project): no disponible en la información proporcionada
