# nagur-shareef-shaik/MERIT-Coder-4B-GRPO

## Resumen

MERIT-Coder-4B-GRPO es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en codificación clínica médica, desarrollado por el usuario nagur-shareef-shaik. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B, entrenado mediante GRPO (Group Relative Policy Optimization) para tareas de codificación ICD-10, risk adjustment y CMS-HCC, empleando datos derivados de MIMIC-IV. El modelo se publica con acceso restringido en Hugging Face y bajo la licencia PhysioNet Credentialed Health Data 1.5.0.

El modelo aborda un problema muy concreto del ámbito sanitario: la asignación automática de códigos diagnósticos y de complejidad de pacientes a partir de texto clínico. La elección de un modelo compacto de 4B parámetros resulta relevante porque permite desplegar capacidades de codificación clínica en infraestructura modesta, algo crítico en entornos hospitalarios con requisitos estrictos de privacidad y donde no siempre es viable servir modelos de mayor tamaño.

La relevancia actual del modelo radica en la creciente demanda de automatización de flujos de codificación médica y en el uso de técnicas de RL (GRPO) para alinear el comportamiento del modelo con objetivos específicos de dominio, en lugar de recurrir únicamente a supervisión. No obstante, la información pública disponible sobre el modelo es muy escasa: no se han publicado detalles sobre el dataset de entrenamiento, hiperparámetros, benchmarks ni composición de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos safetensors; el tag incluye vLLM) |
| Idiomas soportados | en (inglés) |
| Licencia | physionet-credentialed-health-data-1.5.0 (acceso restringido / gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.5 en su variante de 4B parámetros, un transformer decoder-only para generación de texto. El tag `qwen3_5_text` confirma que se utiliza la torre de texto del modelo base. El ajuste se realizó mediante GRPO, un algoritmo de optimización de política relativa a grupos que, a diferencia de RLHF clásico con modelo de recompensa separado, estima ventajas comparando respuestas dentro de un mismo grupo de muestras generadas. Este enfoque se ha popularizado para tareas de razonamiento y de dominio específico donde es posible definir una función de recompensa verificable (por ejemplo, coincidencia exacta con el código ICD-10 o HCC correcto).

Los datos de entrenamiento proceden de MIMIC-IV, según los tags del repositorio, orientados a codificación clínica, ICD-10, risk adjustment y CMS-HCC. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, la función de recompensa empleada ni si hubo fases previas de SFT. La información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) no está disponible en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (`text-generation`, tag `conversational`).
- Codificación clínica: asignación de códigos ICD-10 a partir de descripciones o notas clínicas.
- Risk adjustment y codificación CMS-HCC (modelos de complejidad de pacientes para ajuste de riesgo).
- Razonamiento multi-paso orientado a tareas de codificación, presumiblemente reforzado mediante GRPO.
- Compatibilidad con endpoints y despliegue con vLLM (tags `endpoints_compatible` y `vllm`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible.
- Capacidades multilingües: limitadas a inglés según el campo de idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Codificación automática de diagnósticos ICD-10: el modelo recibe texto clínico (descripciones de diagnóstico, resúmenes de alta) y devuelve el código ICD-10 correspondiente, reduciendo el trabajo manual de los codificadores y acelerando el ciclo de facturación.
- Cálculo de risk adjustment y CMS-HCC: a partir de la lista de diagnósticos de un paciente, el modelo puede ayudar a mapear a las categorías HCC utilizadas en los modelos de pago de Medicare Advantage, apoyando la revisión de documentación clínica.
- Auditoría de codificación existente: uso del modelo para revisar registros ya codificados y detectar discrepancias entre la documentación clínica y los códigos asignados, como paso previo a la revisión humana.
- Asistencia a codificadores profesionales: integración en herramientas de codificación como sugeridor de códigos candidatos, con el codificador humano validando la propuesta final; el tamaño de 4B permite desplegarlo en infraestructura hospitalaria local.
- Procesamiento por lotes de notas clínicas: al ser un modelo compacto, puede ejecutarse sobre grandes volúmenes de notas en pipelines internos con vLLM, manteniendo los datos dentro del perímetro del hospital (requisito coherente con la licencia PhysioNet).
- Extracción estructurada para investigación clínica: conversión de texto libre de MIMIC-IV en códigos estructurados para cohortes y análisis retrospectivos, siempre dentro del marco de acceso credentialed a los datos.
- Prototipado de asistentes clínicos conversacionales: dado su carácter conversacional en inglés, puede servir para construir interfaces de consulta sobre terminología de codificación médica en entornos de formación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP16/BF16, el modelo requiere aproximadamente 8,4 GB solo para pesos, más overhead de KV cache; en cuantización de 8 bits rondaría 4-5 GB y en 4 bits unos 2,5-3 GB (estimaciones basadas en el tamaño de parámetros, ya que no se publican cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en FP16, y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: vLLM (soportado según tags), transformers; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MERIT-Coder-4B-GRPO | 4,2B | no disponible | Codificación clínica ICD-10 / HCC | PhysioNet credentialed (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Propósito general | según modelo base | Público |
| Modelos clínicos de 7-8B (p. ej. variantes de Llama o Mistral ajustadas en dominio médico) | 7-8B | variable | Clínico general | variable | variable |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia PhysioNet Credentialed Health Data 1.5.0: impone restricciones estrictas derivadas del uso de datos de MIMIC-IV; el uso comercial y la redistribución están fuertemente limitados y requieren cumplir las condiciones de PhysioNet.
- Entrenado exclusivamente en inglés: no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- Dominio muy estrecho: fuera de codificación clínica, el modelo puede degradarse respecto al Qwen3.5-4B original.
- Riesgo de alucinación de códigos: en un dominio donde un código incorrecto tiene consecuencias económicas y clínicas, cualquier salida debe validarse contra catálogos oficiales (ICD-10-CM, CMS-HCC) y revisarse por personal cualificado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en codificación, lo que impide evaluar su fiabilidad frente a alternativas.
- Sesgos potenciales heredados de MIMIC-IV: la población del dataset (pacientes de un sistema hospitalario concreto) puede no representar otras poblaciones, lo que afecta a la generalización.
- Documentación mínima: sin model card detallada, hiperparámetros ni función de recompensa documentada, la reproducibilidad es baja.
- Uso clínico: no debe emplearse como sustituto del codificador certificado ni para decisiones clínicas directas sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nagur-shareef-shaik/MERIT-Coder-4B-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- PhysioNet Credentialed Health Data License 1.5.0: https://physionet.org/content/mimiciv/view-license/1.5.0/
- MIMIC-IV: https://physionet.org/content/mimiciv/
- vLLM: https://github.com/vllm-project/vllm
