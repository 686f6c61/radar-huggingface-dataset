# moltherm2/ChemLLM-7B-Chat-1_5-DPO

## Resumen
ChemLLM-7B-Chat-1.5-DPO es un modelo de lenguaje de 7.000 millones de parametros especializado en quimica y ciencia de moleculas, desarrollado por el Shanghai AI Laboratory (AI4Physics Science) y publicado en la cuenta de Hugging Face `moltherm2`. Se presenta como "The First Open-source Large Language Model for Chemistry and Molecule Science" y se construye a partir de InternLM-2, adaptado mediante entrenamiento especifico de dominio y una fase de alineacion con DPO (Direct Preference Optimization) en esta version 1.5.

El modelo resuelve la escasez de LLMs con conocimiento quimico profundo: en lugar de un modelo generalista, ofrece un modelo abierto afinado sobre tareas de quimica de moleculas y ciencias experimentales. Es relevante ahora porque la version 1.5 actualiza el modelo original (enero de 2024) con DPO, y el proyecto ofrece demo online y API publica, lo que facilita su evaluacion sin infraestructura propia. El modelo se distribuye en formatos nativos del ecosistema InternLM (pesos con codigo personalizado, `trust_remote_code`).

Segun la model card no se detallan la arquitectura interna ni la longitud de contexto exacta en los datos disponibles; el tamaño del repositorio (11,7 GB) es coherente con un checkpoint de 7B en precision de 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, base InternLM-2 (no se detallan capas ni configuracion exacta) |
| Parametros totales | 7B (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de InternLM-2, sin dato explicito) |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene pesos sin cuantizar (11,7 GB) |
| Idiomas soportados | en, zh |
| Licencia | other (pesos abiertos para investigacion academica y uso comercial gratuito; contacto para licencia comercial) |
| Formato de pesos | pesos propios de InternLM con `custom_code` (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo parte de InternLM-2, un transformer decoder-only de la familia chino-estadounidense desarrollada por Shanghai AI Laboratory. Sobre esa base, ChemLLM aplica un entrenamiento de dominio en quimica y ciencia de moleculas cuyos detalles de corpus, numero de tokens y composicion no estan disponibles en la informacion recuperada. La model card indica que esta variante 1.5 anade DPO (Direct Preference Optimization), una tecnica de alineacion que ajusta el modelo con pares de respuestas preferidas/no preferidas para mejorar la utilidad y el formato de sus respuestas de chat.

El articulo asociado (arXiv:2402.06852, "ChemLLM: A Chemical Large Language Model") es la referencia tecnica principal. En la informacion disponible no se documentan innovaciones como decodificacion especulativa, atencion lineal ni arquitecturas hibridas. La distribucion se realiza como codigo y pesos con `custom_code`, obligando a ejecutar el modelo con las librerias y configuracion de InternLM.

## Capacidades
- Generacion de texto en conversaciones multi-turno (formato chat).
- Conocimiento especializado en quimica: moleculas, reacciones y ciencia de moleculas, segun el enfasis declarado del proyecto.
- Razonamiento general y respuesta a preguntas en ingles y chino.
- Afinamiento con DPO para respuestas alineadas con preferencias humanas.
- Capacidad de ser desplegado via API propio (api.chemllm.org) o localmente.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, vision, audio, thinking mode ni codigo especializado mas alla de lo anterior.

## Casos de uso
- Asistente de quimica en plataformas educativas: el modelo puede responder preguntas de estudiantes sobre moleculas y reacciones en conversaciones multi-turno con el formato de chat de InternLM, reduciendo la necesidad de un modelo generalista con prompt engineering.
- Generacion de explicaciones quimicas para articulos tecnicos: dado el enfasis de dominio, se usa para redactar borradores de fichas de compuestos o explicaciones de propiedades moleculares, siempre con revision humana.
- Chatbot interno para laboratorios de investigacion: el modelo puede integrarse en herramientas internas para consultas rapidas sobre terminologia y conceptos quimicos en ingles y chino, aprovechando su licencia permisiva para uso academico.
- Prototipado con la API publica: los equipos pueden evaluar el modelo via api.chemllm.org antes de decidir un despliegue local, sin coste de infraestructura.
- Traduccion tecnica EN-ZH en contexto quimico: el soporte bilingue permite traducir resumenes y notas de compuestos entre ingles y chino, tarea de alto interes para investigacion sino-desarrollada.
- Aplicaciones de la demo "Agent Chepybara" como base: el proyecto ofrece un asistente de agente; ChemLLM-7B-Chat-1.5-DPO puede servir como modelo de chat en ese tipo de flujo para tareas de quimica.
- Fine-tuning posterior por instituciones: con pesos abiertos para investigacion, se puede reentrenar para tareas especificas (extraccion de informacion de papers, clasificacion de reacciones) siempre que se respete la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 14-16 GB en FP16/BF16 para pesos de 7B; por estimacion estandar, unos 4-5 GB en cuantizacion de 4 bits, aunque la model card no ofrece recetas de cuantizacion.
- GPU recomendadas: A100 40GB o H100 para despliegue en FP16 con buena concurrencia; L4/L40S o A10G como alternativas.
- Compatibilidad con GPU de consumo: previsiblemente si en RTX 3090/4090 (24 GB) a 16 bits; en GPUs de 8-12 GB solo mediante cuantizacion, no documentada en la model card.
- Opciones de despliegue: API y demo oficiales (chemllm.org, api.chemllm.org); despliegue local con el ecosistema InternLM (lmdeploy o transformers con `trust_remote_code=True`). No hay informacion sobre soporte GGUF, Ollama, vLLM o llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemLLM-7B-Chat-1.5-DPO | 7B | no disponible | Quimica / moleculas | other (investigacion y comercial gratuito bajo solicitud/contacto) | Hugging Face, demo y API |
| ChemLLM-7B-Chat v1.0 | 7B | no disponible | Quimica / moleculas | abierta (proyecto ChemLLM) | chemllm.org |
| InternLM-2 (7B) | 7B | no disponible | Generalista (base) | propia de InternLM | repositorios de InternLM |
| Modelos generalistas 7B (por ejemplo Llama 3 8B) | 7-8B | hasta 8K en Llama 3 8B | Generalista | licencia comunitaria propia | amplia |

La comparativa se limita a los datos disponibles: no hay resultados de benchmarks que permitan contrastar rendimiento en tareas quimicas frente a modelos generalistas. Las versiones previas de ChemLLM comparten base; la 1.5 destaca por anadir DPO.

## Limitaciones y advertencias
- Riesgo de alucinacion: la propia model card advierte de que un LLM puede generar respuestas incorrectas y recomienda revision; en quimica las consecuencias de errores factuales son elevadas.
- Contexto y arquitectura sin documentar: no se indica la ventana de contexto efectiva ni se significa la compatibilidad fuera del codigo personalizado de InternLM, lo que dificulta evaluar su idoneidad para documentos largos.
- Idiomas limitados: solo en y zh; puede degradarse en castellano u otros idiomas.
- Licencia "other" con ambiguedad operativa: los pesos son abiertos para investigacion y para uso comercial gratuito, pero la model card pide contactar a support@chemllm.org para licencia comercial; conviene verificar el texto exacto antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca evidencia comunitaria de calidad, mantenimiento o incidencias, lo que aumenta el riesgo en produccion.
- Dependencia de `trust_remote_code`: ejecutar codigo remoto plantea implicaciones de seguridad y de mantenimiento.
- No hay datos sobre sesgos, longitudes maximas de salida ni cuantizaciones validadas.

## Enlaces
- Hugging Face: https://huggingface.co/moltherm2/ChemLLM-7B-Chat-1_5-DPO
- Articulo: https://arxiv.org/abs/2402.06852
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2402.06852
- Demo: https://chemllm.org/
- Chat demo: https://chemllm.org/#/chat
- API: https://api.chemllm.org/docs
- Noticia de Shanghai AI Lab: https://mp.weixin.qq.com/s/u-i7lQxJzrytipek4a87fw
- Contacto del proyecto: support@chemllm.org
