# nagur-shareef-shaik/MERIT

## Resumen

MERIT es un modelo de lenguaje especializado en codificación clínica, facturación médica y ajuste de riesgo, desarrollado por el investigador nagur-shareef-shaik. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-4B, orientado a tareas de asignación de códigos ICD-10 y cálculo de puntuaciones CMS-HCC (Hierarchical Condition Categories) a partir de documentación clínica. El modelo incorpora mecanismos de evidencia y predicción conformal, lo que sugiere un diseño orientado a la trazabilidad de las decisiones y al control de la incertidumbre en un dominio donde los errores tienen consecuencias administrativas y regulatorias directas.

La relevancia de MERIT radica en su enfoque sobre un problema concreto y costoso en el sector sanitario estadounidense: la traducción de notas clínicas en códigos facturables y categorías de riesgo. Frente a modelos generalistas, un modelo afinado específicamente para este dominio puede reducir la carga de revisión manual y mejorar la consistencia de la codificación. El modelo fue entrenado con datos de MIMIC-IV, una base de datos de acceso restringido que requiere credenciales de PhysioNet.

El acceso al modelo está restringido (gated) y su licencia es la de datos sanitarios acreditados de PhysioNet (versión 1.5.0), lo que limita su uso a entornos que cumplan con los requisitos de dicha acreditación. El repositorio ocupa 0,6 GB y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B) |
| Parametros totales | 4B (aproximado, segun modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | physionet-credentialed-health-data-1.5.0 |
| Formato de pesos | safetensors (inferido del tamano del repo; no confirmado) |

## Arquitectura y entrenamiento

MERIT se construye mediante fine-tuning supervisado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. La información disponible no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. Los tags del repositorio indican el uso de MIMIC-IV como fuente de datos clínicos, junto con componentes de "evidence" y "conformal prediction".

La incorporación de predicción conformal es el elemento técnico más destacable: este marco proporciona conjuntos de predicción con garantías de cobertura estadística, lo que permite cuantificar la incertidumbre de las asignaciones de código. El tag "evidence" sugiere que el modelo puede generar justificaciones o referencias al texto clínico que respaldan cada código asignado, una capacidad valiosa para auditorías. No se dispone de información sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Asignación de códigos ICD-10 a partir de documentación clínica en inglés.
- Cálculo y asignación de categorías de riesgo CMS-HCC para ajuste de riesgo.
- Generación de evidencia o justificación textual que respalda cada código propuesto.
- Predicción conformal: producción de conjuntos de códigos con garantías de cobertura estadística.
- Procesamiento de texto clínico en inglés (notas, informes, historiales).
- No se ha confirmado soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se ha confirmado soporte multilingüe más allá del inglés.
- No se ha confirmado modo de razonamiento extendido (thinking mode), visión ni audio.

## Casos de uso

- Codificación automática de informes de alta hospitalaria: el modelo traduce notas clínicas en códigos ICD-10, reduciendo el tiempo de revisión manual por parte de codificadores certificados y permitiendo priorizar los casos de mayor incertidumbre mediante los conjuntos conformales.
- Auditoría de facturación médica: la capacidad de generar evidencia textual permite verificar que cada código asignado está respaldado por el texto clínico, facilitando las revisiones internas y las auditorías de cumplimiento.
- Ajuste de riesgo en planes de salud: el modelo asigna categorías CMS-HCC a poblaciones de pacientes, apoyando el cálculo de primas y la planificación de recursos en aseguradoras y sistemas de salud.
- Detección de infra-codificación: al comparar los códigos propuestos por MERIT con los códigos facturados históricamente, se pueden identificar diagnósticos documentados pero no codificados, recuperando ingresos legítimos.
- Investigación clínica retrospectiva: la codificación estructurada de grandes corpus de notas (como MIMIC-IV) permite construir cohortes y variables de ajuste para estudios observacionales.
- Formación de codificadores: el modelo puede actuar como asistente que sugiere códigos y muestra la evidencia correspondiente, sirviendo como herramienta de aprendizaje supervisado para personal en formación.
- Triaje de documentación para revisión humana: los casos con conjuntos conformales amplios (alta incertidumbre) se derivan automáticamente a revisión experta, optimizando el flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB para un modelo de 4B parámetros.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones teóricas, no confirmadas para este modelo).
- GPU recomendadas: A100 o H100 para despliegues de producción con alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en FP16 y en tarjetas con 4-6 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se generen pesos en formato compatible (no confirmado para este repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| MERIT | ~4B | no disponible | Codificacion clinica (ICD-10, CMS-HCC) | PhysioNet credentialed 1.5.0 | Restringido (gated) |
| Qwen3.5-4B (base) | ~4B | no disponible | Generalista | segun Qwen | Abierto |
| Modelos medicos generalistas (p. ej. Meditron, BioMistral) | 7B-70B | variable | Medicina general | variable | Abierto |
| Herramientas comerciales de codificacion (p. ej. Optum, 3M) | propietario | no aplica | Codificacion clinica | Propietaria | Comercial |

La comparación directa con alternativas específicas de codificación clínica es limitada, ya que la mayoría de soluciones en este nicho son propietarias. Frente a modelos médicos generalistas de mayor tamaño, MERIT ofrece especialización y trazabilidad, pero carece de datos públicos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones en Hugging Face y cumplir con la acreditación de PhysioNet, lo que limita su uso a entidades autorizadas.
- Licencia de datos sanitarios: la licencia physionet-credentialed-health-data-1.5.0 impone restricciones estrictas sobre el uso, la redistribución y el despliegue comercial; es imprescindible revisar los términos completos antes de cualquier uso en producción.
- Entrenado exclusivamente con datos estadounidenses (MIMIC-IV, CMS-HCC): su aplicabilidad a otros sistemas sanitarios o codificaciones (CIE-10 español, por ejemplo) no está validada.
- Solo inglés: no se ha confirmado soporte para otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede asignar códigos no respaldados por el texto clínico; la supervisión humana sigue siendo obligatoria en contextos de facturación.
- Sesgos potenciales: MIMIC-IV proviene de un único centro hospitalario (Beth Israel Deaconess Medical Center), lo que puede introducir sesgos demográficos y de práctica clínica.
- Ausencia de benchmarks públicos: no hay evidencia cuantitativa publicada sobre su precisión en codificación, lo que dificulta evaluar su idoneidad frente a alternativas.
- Sin datos de contexto: se desconoce la longitud máxima de contexto, un factor crítico para procesar historiales clínicos extensos.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente o de baja adopción, sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nagur-shareef-shaik/MERIT
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- PhysioNet (acreditación y MIMIC-IV): https://physionet.org/
- Documentación CMS-HCC: https://www.cms.gov/medicare/payment/medicare-advantage-rates-statistics/risk-adjustment
