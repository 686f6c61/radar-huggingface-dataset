# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-010

## Resumen
Se trata de un checkpoint de ajuste fino derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 dentro de un flujo de investigacion sobre evaluacion con rubricas en linea para el dominio de medicina. El modelo tiene 4.022.468.096 parametros en precision BF16 y mantiene la arquitectura Qwen3 densa del modelo base, con licencia Apache 2.0 y formato de pesos safetensors para transformers. El identificador del repositorio indica que corresponde al paso 10 de un entrenamiento realizado con veRL, seed 11, bajo el nombre interno de "phase1-online-rubrics-medicine-full-dense-20260919". Es relevante para desarrolladores e investigadores que quieran reproducir o auditar el efecto de entrenamientos con RL sobre modelos de razonamiento medico de tamano 4B; no obstante, es un artefacto experimental sin benchmarks publicados ni documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (base: Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en BF16; cuantizaciones no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 para inferencia; original_checkpoint/ con ficheros veRL) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3 densa de 4B del base Qwen/Qwen3-4B-Instruct-2507, con pesos en BF16 y compatibilidad con la libreria transformers. El identificador del run (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) y la referencia a veRL indican un ajuste mediante aprendizaje por refuerzo con rubricas en linea ("online rubrics") sobre un corpus o tarea del dominio medico, ejecutado con la semilla 11. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, las tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas adicionales. El repositorio incluye, junto al modelo BF16 de inferencia en la raiz, una carpeta `original_checkpoint/` con los ficheros originales de veRL (solo parametros del modelo).

## Capacidades
- Generacion de texto conversacional en el dominio general y medico, heredada del base Qwen3-4B-Instruct-2507.
- Razonamiento de multi-paso y modos de pensamiento propios de la familia Qwen3 (etiquetas think), sujeto a la verificacion de comportamiento tras el ajuste.
- Generacion de codigo y matematicas en la medida en que el base las soporta.
- Soporte de tool calling / function calling heredado del base Instruct.
- Capacidades multilingues no documentadas en esta ficha.
- No se documentan capacidades de vision, audio ni agentes avanzados en la informacion disponible.

## Casos de uso
- Investigacion academica en evaluacion con rubricas: reproduccion del experimento `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y comparacion del checkpoint step-010 frente a checkpoints intermedios y al base.
- Auditoria de RL con veRL: analisis de la carpeta `original_checkpoint/` para inspeccionar parametros entrenados y trayectorias de entrenamiento.
- Generacion de respuestas medicas de referencia en entornos de evaluacion interna, aprovechando el dominio del ajuste, con supervision humana obligatoria.
- Desarrollo de prototipos de asistente clinico de bajo coste en GPU consumer, dado el tamano de 4B en BF16 y la licencia Apache 2.0.
- Ajuste posterior (SFT o cuantizacion) como punto de partida para experimentos en dominios biomedicos, gracias a la licencia permisiva.
- Evaluacion comparativa de robustez de modelos Qwen3-4B bajo RL, usando este checkpoint como control experimental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 8-10 GB para pesos mas activaciones segun longitud de contexto (cifra orientativa, no publicada).
- En cuantizacion 4/8 bits (no distribuidas oficialmente) el modelo podria operar en 3-5 GB, pero no hay cuantizaciones GGUF ni AWQ verificadas.
- GPU recomendadas para BF16: A100 40/80 GB, H100 80 GB, L40S, L4 (para despliegues menores).
- Cabe en GPUs consumer con al menos 10-12 GB (RTX 3080 12 GB, RTX 4070, RTX 4080, RTX 4090) si se cuantiza o se usa BF16 con contexto moderado.
- Opciones de despliegue: transformers (compatible con la libreria declarada), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles; llama.cpp/Ollama no tienen artefactos publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-010 | 4.02B | No disponible | No disponible | Apache 2.0 | Hub (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en esta ficha | No disponible | Apache 2.0 | Hub, muy utilizado |
| Qwen/Qwen3-4B (base original) | 4B | No disponible en esta ficha | No disponible | Apache 2.0 | Hub |
| Otros ajustes Qwen3-4B medicos | No disponible | No disponible | No disponible | Apache 2.0 | Hub |

El checkpoint es estrictamente comparable al base Qwen/Qwen3-4B-Instruct-2507 en tamano y licencia; no hay benchmarks que permitan afirmar mejoras o degradaciones.

## Limitaciones y advertencias
- Artefacto experimental de investigacion: la propia model card indica "Research use only", aunque la licencia Apache 2.0 permitiria uso comercial; se recomienda no asumir comportamiento de produccion.
- Sin benchmarks publicados ni evaluacion clinica: no hay evidencia empirica de mejora sobre el base en tareas medicas.
- Riesgo elevado de alucinacion en contenido medico; no debe usarse como herramienta diagnostica ni terapeutica sin supervisacion profesional.
- Sin informacion sobre sesgos, idiomas soportados ni longitud de contexto; el comportamiento multilingue no esta verificado.
- Zero descargas y zero likes en el Hub: probablemente no revisado por terceros.
- Tamano del repositorio (25.7 GB) muy superior a los ~8 GB de pesos BF16, debido a la carpeta `original_checkpoint/`; esto puede consumir cuota de almacenamiento y complicar el despliegue.
- No hay cuantizaciones ni artefactos GGUF: la inferencia en hardware modesto requiere convertir los pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-010
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de veRL (framework de entrenamiento referenciado en el README): no facilitado en la busqueda; disponible publicamente bajo el proyecto veRL.
- Paper y blog oficiales del modelo Qwen3: no facilitados en la informacion disponible.
