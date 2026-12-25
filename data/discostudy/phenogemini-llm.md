# DISCOStudy/PhenoGemini-LLM

## Resumen

PhenoGemini-LLM es un modelo especializado en diagnóstico de enfermedades genéticas desarrollado por DISCOStudy, un ajuste fino del modelo MoE Qwen/Qwen3-30B-A3B. Su tarea no es la generación de texto libre, sino el ranking de genes candidatos causantes de enfermedad a partir de la información fenotípica de un paciente. Para ello, en lugar de decodificar una respuesta completa, restringe los logits de la última posición a un subespacio de tokens especiales que codifican identificadores Entrez de genes, y devuelve una lista priorizada.

Es relevante porque aborda una tarea clínica concreta (priorización genética) mediante un enfoque de ranking sobre el vocabulario en lugar de generación autoregresiva, lo que reduce el riesgo de alucinación textual y permite integrar el modelo en un flujo de trabajo diagnóstico asistido. El sistema se complementa con PhenoGemini Atlas (phenogemini.org), que recupera pacientes fenotípicamente similares de la literatura para construir el prompt con "pacientes gemelos". La licencia MIT y el tamaño de 30B totales con 3B activos lo hacen desplegable en hardware relativamente modesto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3-30B-A3B) |
| Parametros totales | 30B (según modelo base Qwen3-30B-A3B) |
| Parametros activos | 3B (según modelo base Qwen3-30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-30B-A3B, un transformer de mezcla de expertos con 30 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Sobre esta base, DISCOStudy ha realizado un ajuste fino orientado a una tarea de clasificación/ranking: el vocabulario se ha extendido con tokens especiales con el prefijo `<|PhenoGemini-Special-Token-Entrez-ID-` seguido del identificador Entrez del gen, de modo que cada gen candidato se representa como un token único en la salida.

Durante la inferencia no se genera texto: se toma el logit de la última posición, se enmascaran todos los tokens que no pertenecen al subespacio de genes y se ordenan los logits para producir la lista priorizada. El prompt se construye con un formato específico que separa la descripción del paciente, los "pacientes gemelos" recuperados y una frase de cierre; el modelo utiliza además etiquetas think en el prompt. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Ranking de genes candidatos causantes de enfermedad a partir de fenotipos clínicos (tarea principal).
- Salida estructurada como lista priorizada de identificadores Entrez con puntuaciones (logits).
- Integración con prompts enriquecidos con pacientes fenotípicamente similares recuperados por PhenoGemini Atlas.
- Comprensión de descripciones fenotípicas en inglés (lenguaje clínico, HPO-like).
- Soporte de chat template de Qwen3 con etiquetas think en el prompt.
- No está diseñado para generación de texto libre ni para conversación general.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en esta ficha.

## Casos de uso

- Priorización diagnóstica en consulta genética: dado un paciente con una lista de fenotipos, el modelo devuelve un ranking de genes candidatos que el genetista puede contrastar con pruebas dirigidas, reduciendo el espacio de búsqueda frente a un panel completo.
- Apoyo a la interpretación de exomas: tras obtener variantes de un exoma, el ranking del modelo sirve para priorizar qué genes revisar primero, integrando la evidencia fenotípica del paciente.
- Investigación en enfermedades raras: para cohortes sin diagnóstico, el modelo puede sugerir genes candidatos a partir de descripciones fenotípicas publicadas, acelerando la generación de hipótesis.
- Enriquecimiento con literatura: combinado con PhenoGemini Atlas, el prompt incluye pacientes "gemelos" de la literatura, lo que permite aprovechar casos análogos documentados para mejorar la priorización.
- Sistemas de soporte a la decisión clínica (CDSS): el ranking puede integrarse como módulo adicional en un CDSS que combine datos fenotípicos, variantes y evidencia bibliográfica.
- Evaluación comparativa de modelos clínicos: sirve como referencia para investigar técnicas de ranking sobre vocabulario extendido en lugar de generación de texto en tareas biomédicas.
- Educación y formación: útil para ilustrar cómo un LLM puede reorientarse de generación de texto a clasificación estructurada mediante tokens especiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 60-65 GB para 30B parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 30-35 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 16-20 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples RTX 4090 (24 GB) con paralelismo por tensor.
- En consumer GPU: posible en configuraciones multi-GPU (por ejemplo, dos RTX 4090) con cuantización de 4 u 8 bits; no cabe en una única GPU de 24 GB en bf16.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), vLLM y TGI para servir; llama.cpp/Ollama requerirían conversión a GGUF y soporte de los tokens especiales de gen, no confirmado en la información disponible.
- Latencia y throughput: no disponibles; al ser un modelo MoE con 3B activos, el coste por token es menor que en un denso de 30B, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhenoGemini-LLM | 30B totales / 3B activos | no disponible | Ranking de genes por fenotipos | MIT | Hugging Face |
| Qwen/Qwen3-30B-A3B (base) | 30B / 3B activos | no disponible | LLM generalista | según Qwen3 (no disponible en esta ficha) | Hugging Face |
| Modelos de priorización genética (p. ej. herramientas tipo Phenolyzer, Exomiser) | no comparable (no son LLM) | no disponible | Priorización de genes | variable | publicaciones y software |

No se dispone de otros modelos comparables de la misma categoría con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier uso que requiera explicación en lenguaje natural debe complementarse con otro sistema.
- El prompt debe terminar sin espacios, saltos de línea ni caracteres en blanco finales; de lo contrario el ranking se ve comprometido (advertencia explícita de la model card).
- El modelo está entrenado y evaluado en inglés; su rendimiento con descripciones fenotípicas en español u otros idiomas no está documentado.
- Es un modelo de apoyo diagnóstico, no un dispositivo médico; sus resultados no deben usarse como diagnóstico definitivo sin validación clínica.
- Riesgo de sesgos derivados de los datos de entrenamiento (cohortes y literatura sesgadas hacia enfermedades y poblaciones sobrerrepresentadas en bases de datos genéticas).
- La dependencia de tokens especiales de genes implica que el tokenizador debe coincidir con el del repositorio; usar otro tokenizador o convertir a formatos que los alteren invalida el ranking.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3-30B-A3B tiene su propia licencia que debe revisarse adicionalmente.
- El tamaño del repositorio (129,5 GB) sugiere múltiples ficheros o precisión completa; la descarga y el despliegue pueden ser costosos.

## Enlaces

- Hugging Face: https://huggingface.co/DISCOStudy/PhenoGemini-LLM
- Repositorio GitHub: https://github.com/discostudy/phenogemini
- Plataforma PhenoGemini Atlas: https://phenogemini.org/
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
