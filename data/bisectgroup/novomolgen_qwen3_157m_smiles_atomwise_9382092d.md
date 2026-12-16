# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_9382092d

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_9382092d es un checkpoint de un modelo de lenguaje químico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y orientado a la generación de moléculas representadas como cadenas SMILES. Con 158.240.256 parámetros totales y una anchura de modelo (`d_model`) de 768, se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la librería `transformers` y con text-generation-inference.

Su relevancia radica en que aplica la parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que permite escalar la anchura del modelo sin reajustar hiperparámetros de entrenamiento. El checkpoint está especializado en una variante "atomwise" sobre SMILES, lo que sugiere un tratamiento token a nivel de átomo en la representación molecular. El repositorio ocupa 5,1 GB, un tamaño desproporcionado frente a los 158 M de parámetros, lo que apunta a que incluye artefactos adicionales además de los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), con parametrización muP |
| Parametros totales | 158.240.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | No disponible (modelo de dominio químico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con `d_model = 768` y 158 M de parámetros. Se entrenó bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, de modo que la escala de lectura de logits debe multiplicarse por `384 / d_model` (en este checkpoint, 0,5). Esta corrección es imprescindible para que la temperatura efectiva del muestreo sea la esperada.

La variante se denomina `smiles_atomwise`, lo que indica que el modelado se realiza sobre representaciones SMILES con tokenización o tratamiento a nivel de átomo. No se han publicado detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron etapas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el dominio químico, concretamente generación de moléculas en notación SMILES.
- Modelado de secuencias moleculares con representación atomwise.
- Compatibilidad con `transformers` y con text-generation-inference (endpoints compatibles).
- Carga mediante la utilidad `load_novomolgen`, que instala automáticamente el hook de escalado muP de la lectura de logits.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Generación de librerías moleculares virtuales: el modelo puede muestrear cadenas SMILES válidas para construir colecciones de compuestos candidatos en campañas de cribado virtual, aprovechando su especialización atomwise en representaciones moleculares.
- Diseño de moléculas guiado por prefijo: dado un fragmento SMILES inicial, el modelo puede completar la estructura para explorar análogos alrededor de un scaffold conocido en proyectos de química médica.
- Priorización en pipelines de descubrimiento de fármacos: integrado como generador de candidatos antes de etapas de filtrado y docking, reduce el espacio de búsqueda a moléculas plausibles según la distribución aprendida.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos de QSAR o de predicción de actividad.
- Exploración de espacio químico en investigación académica: estudiar la distribución aprendida por el modelo sobre SMILES y analizar sesgos hacia ciertas familias estructurales.
- Prototipado de modelos de lenguaje químico: servir como checkpoint base de 158 M parámetros para fine-tuning en tareas específicas de generación molecular con requisitos de cómputo moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 0,6 GB solo para pesos, más overhead de activaciones y contexto; aproximadamente 1-2 GB en la práctica.
- En fp16/bf16: alrededor de 0,32 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU consumer sin problemas, incluidas GPUs de gama de entrada.
- Opciones de despliegue: `transformers` con la utilidad `load_novomolgen` (obligatoria para aplicar el escalado muP), text-generation-inference (el modelo está marcado como endpoints_compatible); no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existen modelos de lenguaje químico como ChemGPT o MolT5, pero no se han aportado datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- El uso directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 0,5`) produce logits con temperatura efectiva incorrecta; es obligatorio cargar mediante `load_novomolgen`.
- No se documenta la longitud de contexto soportada, lo que limita la planificación de generaciones largas.
- No hay información sobre sesgos del modelo ni sobre la distribución química del corpus de entrenamiento.
- Riesgo de alucinación en el sentido de generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con herramientas de quimioinformática (por ejemplo, RDKit) antes de usar las moléculas generadas.
- No se documenta el rendimiento en tareas fuera del dominio químico; no debe asumirse capacidad de lenguaje natural general.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y sin documentación de evaluación.
- El repositorio ocupa 5,1 GB frente a los 158 M de parámetros, lo que sugiere artefactos adicionales no descritos; conviene revisar el contenido antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_9382092d
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
